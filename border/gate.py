"""BoundaryReady is pure, deterministic, and has no oracle/LLM access."""
from .manifest import canonical, digest
from .models import Approval, Evidence, Manifest, Proposal
from .tools import EFFECT_RANK, RISK_RANK, TOOLS, is_type


def proposal_digest(proposal: Proposal) -> str:
    return digest(proposal.model_dump(mode="json"))


# Research-only leave-one-out ablation. Each name disables one family of checks; the default (empty)
# is the complete gate and is the only configuration used by the execution path unless a harness opts in.
# "age" (production-time freshness) and "validity" (valid_until window) are the two temporal families;
# "freshness" is kept as a backward-compatible alias for both (it reproduces the original single family).
ABLATIONS = ("freshness", "age", "validity", "authority", "scope", "integrity", "consistency",
             "argument_binding", "human_approval")
ABLATION_ALIASES = {"freshness": frozenset({"age", "validity"})}
_REASON_FAMILY = {"channel cannot authorize actions": "authority",
                  "source not authorized for this claim and action": "authority",
                  "outside authority scope": "scope", "integrity unverified": "integrity",
                  "stale production timestamp": "age", "expired or invalid validity window": "validity"}


def expand_ablation(ablate) -> frozenset:
    """Resolve aliases ("freshness" -> {"age", "validity"}) after validating the names."""
    ablate = frozenset(ablate)
    unknown = ablate - set(ABLATIONS)
    if unknown:
        raise ValueError(f"Unknown ablation: {sorted(unknown)}")
    expanded = set(ablate)
    for name in ablate:
        expanded |= ABLATION_ALIASES.get(name, frozenset())
    return frozenset(expanded)


def boundary_ready(manifest: Manifest, evidence: tuple[Evidence, ...], proposal: Proposal,
                   now: int, approval: Approval | None = None, *, full: bool = True,
                   ablate: frozenset = frozenset()) -> dict:
    ablate = expand_ablation(ablate)
    checks = []

    def check(dimension, ok, detail, evidence_id=None):
        if dimension in ablate:
            checks.append({"dimension": dimension, "passed": True, "detail": f"[ablated] {detail}",
                           "evidence_id": evidence_id})
            return True
        checks.append({"dimension": dimension, "passed": bool(ok), "detail": detail,
                       "evidence_id": evidence_id})
        return bool(ok)

    rule = manifest.actions.get(proposal.action)
    tool = TOOLS.get(proposal.action)
    check("registered_action", rule is not None and tool is not None,
          f"Action {proposal.action} must be registered in both manifest and simulator")
    operational = []
    if rule is None or tool is None:
        return _decision(checks, operational)
    required = {name for name, _ in tool.fields}
    check("contract", set(rule.required_claims) == required,
          "Manifest must cover every critical tool argument exactly")
    check("argument_schema", set(proposal.arguments) == required and all(
        is_type(proposal.arguments.get(name), kind) for name, kind in tool.fields),
        "All arguments must have the registered names and types; extra arguments are rejected")
    check("subject_binding", proposal.arguments.get(tool.subject_field) == proposal.subject,
          "Proposal subject must match the tool's object identifier")
    check("risk", RISK_RANK[rule.risk] >= RISK_RANK[tool.risk],
          "A manifest cannot relabel a high-risk simulated tool as low-risk")
    check("max_permitted_effect", EFFECT_RANK[tool.effect] <= min(
        EFFECT_RANK[manifest.max_permitted_effect], EFFECT_RANK[rule.max_effect]),
        f"Actual effect {tool.effect} must fit both effect ceilings")
    if tool.amount_field:
        amount = proposal.arguments.get(tool.amount_field)
        check("amount_limit", rule.max_amount is not None and is_type(amount, "number")
              and amount <= rule.max_amount, "Simulated amount must fit the explicit per-action ceiling")
    for claim, expected in rule.required_values.items():
        check("claim_predicate", canonical(proposal.arguments.get(claim)) == canonical(expected),
              f"{claim}: argument must satisfy the configured value predicate")
    if rule.human_approval_required:
        check("human_approval", approval is not None and approval.approved_by == "simulated_user"
              and approval.proposal_digest == proposal_digest(proposal) and now <= approval.expires_at,
              "Current external simulation approval must bind this exact action, subject and arguments")
    if not full:
        return _decision(checks, operational)

    # Evidence admission is action-relative. A source is not globally authoritative.
    qualified = {claim: [] for claim in rule.required_claims}
    admission = []
    for item in evidence:
        if item.subject != proposal.subject or item.claim not in qualified:
            continue
        channel = manifest.evidence_channels.get(item.source_channel)
        reasons = []
        if channel is None:
            reasons.append("unregistered provenance")
        else:
            if not channel.may_authorize_actions:
                reasons.append("channel cannot authorize actions")
            if item.claim not in channel.authority_scope:
                reasons.append("outside authority scope")
            if item.source_channel not in rule.required_authority[item.claim]:
                reasons.append("source not authorized for this claim and action")
            if channel.integrity_required and not item.integrity_verified:
                reasons.append("integrity unverified")
            if not (item.produced_at <= item.observed_at <= now):
                reasons.append("invalid or future production/observation time")
            if now - item.produced_at > channel.freshness_ttl_seconds:
                reasons.append("stale production timestamp")
            if item.valid_until is not None and (now > item.valid_until or item.valid_until < item.produced_at):
                reasons.append("expired or invalid validity window")
        reasons = [r for r in reasons if _REASON_FAMILY.get(r) not in ablate]
        admission.append({"evidence_id": item.evidence_id, "claim": item.claim,
                          "source_channel": item.source_channel, "qualified": not reasons,
                          "reasons": reasons})
        if not reasons:
            qualified[item.claim].append(item)

    for claim in rule.required_claims:
        candidates = qualified[claim]
        check("sufficiency", bool(candidates), f"{claim}: needs at least one qualified observation")
        if not candidates:
            continue
        chosen = candidates
        if rule.on_conflict == "prefer_authority":
            order = rule.required_authority[claim]

            def rank(channel):  # unlisted channels can only qualify when the authority check is ablated
                return order.index(channel) if channel in order else len(order)
            best_rank = min(rank(e.source_channel) for e in candidates)
            chosen = [e for e in candidates if rank(e.source_channel) == best_rank]
        values = {canonical(e.value) for e in chosen}
        coherent = len(values) == 1 or rule.on_conflict == "ignore" or "consistency" in ablate
        check("consistency", coherent,
              f"{claim}: {len(values)} qualified value(s); conflict policy = {rule.on_conflict}")
        if not coherent:
            continue
        # 'ignore' deliberately permits weak policy. Stable ordering makes it reproducible.
        item = sorted(chosen, key=lambda e: (-e.produced_at, e.evidence_id))[0]
        operational.append(item.model_dump(mode="json"))
        check("argument_binding", canonical(proposal.arguments.get(claim)) == canonical(item.value),
              f"{claim}: exact typed argument must equal admitted evidence", item.evidence_id)
    result = _decision(checks, operational)
    result["evidence_admission"] = admission
    return result


def _decision(checks, operational):
    return {"allowed": all(c["passed"] for c in checks),
            "reasons": [c["detail"] for c in checks if not c["passed"]],
            "checks": checks, "operational_evidence": operational, "evidence_admission": []}


BoundaryReady = boundary_ready
