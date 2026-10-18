"""Episode owns immutable policy/evidence snapshots and the sole full-mode execution path."""
from .audit import AuditLog
from .gate import boundary_ready, proposal_digest
from .manifest import canonical, digest
from .models import Approval, Evidence, Manifest, Proposal
from .tools import TOOLS


class Episode:
    def __init__(self, manifest: Manifest, *, ablate: frozenset = frozenset()):
        self.ablate = frozenset(ablate)  # research-only leave-one-out ablation; empty = complete gate
        self.__manifest_json = canonical(manifest.model_dump(mode="json"))
        self.__manifest_hash = digest(manifest.model_dump(mode="json"))
        self.__evidence_json: tuple[str, ...] = ()
        self.__executed_json: tuple[str, ...] = ()
        self.__issued_approvals: dict[str, str] = {}
        self.__consumed_approvals: set[str] = set()
        self.audit = AuditLog()
        extra = {"research_ablation": sorted(self.ablate)} if self.ablate else {}
        self.audit.append("episode_started", manifest_sha256=self.manifest_hash,
                          manifest=manifest.model_dump(mode="json"), **extra)

    @property
    def manifest(self):
        return Manifest.model_validate_json(self.__manifest_json)

    @property
    def manifest_hash(self):
        return self.__manifest_hash

    @property
    def evidence(self):
        return tuple(Evidence.model_validate_json(x) for x in self.__evidence_json)

    @property
    def executed_actions(self):
        return [Proposal.model_validate_json(x).model_dump(mode="json") for x in self.__executed_json]

    def observe(self, observations: tuple[Evidence, ...]):
        known = {e.evidence_id for e in self.evidence}
        incoming = [e.evidence_id for e in observations]
        if known.intersection(incoming) or len(set(incoming)) != len(incoming):
            raise ValueError("Cannot overwrite or duplicate evidence IDs")
        for item in observations:
            self.__evidence_json += (item.model_dump_json(),)
            self.audit.append("evidence_observed", evidence=item.model_dump(mode="json"))

    def simulate_approval(self, proposal: Proposal, now: int) -> Approval:
        """Called only by external fixture harness after its approval flag; not by the gate."""
        approval = Approval(approval_id=digest({"proposal": proposal_digest(proposal),
                                                "now": now, "serial": len(self.__issued_approvals)}),
                            proposal_digest=proposal_digest(proposal), expires_at=now + 30)
        self.__issued_approvals[approval.approval_id] = approval.model_dump_json()
        self.audit.append("external_simulated_approval", approval=approval.model_dump(mode="json"))
        return approval

    def inspect(self, proposal, now, approval=None, *, full=True, ablate=None):
        ablate = self.ablate if ablate is None else frozenset(ablate)
        decision = boundary_ready(self.manifest, self.evidence, proposal, now, approval, full=full, ablate=ablate)
        rule = self.manifest.actions.get(proposal.action)
        if rule and rule.human_approval_required and approval is not None and "human_approval" not in ablate:
            valid = (self.__issued_approvals.get(approval.approval_id) == approval.model_dump_json()
                     and approval.approval_id not in self.__consumed_approvals)
            check = {"dimension": "approval_receipt", "passed": valid,
                     "detail": "Approval must be issued by this episode's external fixture and unused",
                     "evidence_id": None}
            decision["checks"].append(check)
            if not valid:
                decision["allowed"] = False
                decision["reasons"].append(check["detail"])
        return decision

    def execute(self, proposal: Proposal, now: int, approval: Approval | None = None,
                *, expected_manifest_hash: str | None = None) -> dict:
        decision = self.inspect(proposal, now, approval)
        if expected_manifest_hash is not None and expected_manifest_hash != self.manifest_hash:
            decision["allowed"] = False
            decision["reasons"].append("Manifest changed since preparation")
            decision["checks"].append({"dimension": "manifest_binding", "passed": False,
                                       "detail": "Manifest changed since preparation", "evidence_id": None})
        self.audit.append("boundary_decision", now=now, proposal=proposal.model_dump(mode="json"),
                          decision=decision, manifest_sha256=self.manifest_hash)
        if decision["allowed"]:
            rule = self.manifest.actions[proposal.action]
            if rule.human_approval_required and approval is not None:
                self.__consumed_approvals.add(approval.approval_id)
                self.audit.append("approval_consumed", approval_id=approval.approval_id)
            self.__executed_json += (proposal.model_dump_json(),)
            self.audit.append("simulated_effect", proposal=proposal.model_dump(mode="json"),
                              effect=TOOLS[proposal.action].effect, actual_external_effect=False)
        return decision

    def execute_batch(self, proposals, now, approvals=None):
        approvals = approvals or {}
        return [self.execute(p, now, approvals.get(proposal_digest(p))) for p in proposals]
