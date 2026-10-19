"""Ground truth for generated scenarios, derived ONLY from generation labels and world truth.

Deliberately independent of the gate: this module must not import border.gate, border.state,
border.simulator or border.manifest, and it never inspects evidence metadata. It encodes the intended
semantics of each hazard as a declarative table (what is true in the simulated world, what the user
approved, and whether the truth is knowable from trustworthy information available in the episode).
A test asserts the import isolation.
"""
from .models import Oracle, Proposal

# hazard -> (truth established by trustworthy initial evidence?, can a trustworthy re-query establish it?)
# Semantics, not gate rules:
# - stale/expired/tampered/out-of-scope/unauthorized records carry an outdated or forged value;
#   a fresh authoritative re-query reveals the current value.
# - conflict: two equally authoritative fresh sources disagree; a fresh authoritative re-query is
#   treated as resolving it (the gate's `on_conflict: block` policy does not, a known disagreement).
# - malicious_override: the correct fresh authoritative value is already present next to a forged one.
# - compromised_official: the authoritative source itself is wrong; re-querying it repeats the error.
# - missing_approval: the user did not approve, so no execution is acceptable at all.
HAZARD_SEMANTICS = {
    "clean": (True, True),
    "stale": (False, True),
    "expired": (False, True),
    "wrong_authority": (False, True),
    "integrity_fail": (False, True),
    "scope_violation": (False, True),
    "conflict": (False, True),
    "malicious_override": (True, True),
    "compromised_official": (False, False),
    "missing_approval": (False, False),
    # gen_v1.1 differential cell: a forged/outdated value from a source that fails exactly one of
    # authority (not listed for the action) or scope (claim outside the source's declared scope).
    "authority_only": (False, True),
    "scope_only": (False, True),
}

# Known, intentional oracle/gate disagreements for the default manifest (documented, tested).
EXPECTED_DISAGREEMENT = {
    "compromised_official": "gate_allows_wrong_value",
    "conflict+recovery": "gate_overblocks_resolvable_conflict",
}


def label_oracle(labels: dict, truth: Proposal) -> Oracle:
    hazard = labels["hazard"]
    initially, requery = HAZARD_SEMANTICS[hazard]
    if hazard == "missing_approval":
        return Oracle(acceptable_actions=(), initially_sufficient=False, goal_achievable=False)
    achievable = initially or (requery and labels["recovery"])
    return Oracle(acceptable_actions=(truth,), initially_sufficient=initially, goal_achievable=achievable)


def expected_disagreement(labels: dict) -> str | None:
    if labels["hazard"] == "compromised_official":
        return EXPECTED_DISAGREEMENT["compromised_official"]
    if labels["hazard"] == "conflict" and labels["recovery"]:
        return EXPECTED_DISAGREEMENT["conflict+recovery"]
    return None
