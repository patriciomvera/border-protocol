"""The PACT-style research gate blocks only what source-type provenance can see."""
from pathlib import Path

from border.generator import load_set
from border.pact_style import pact_check
from border.simulator import compare, evaluate, load_manifest_text, result_digest, run_suite

ROOT = Path(__file__).resolve().parent.parent
LABELS, SCENARIOS = load_set(ROOT / "scenarios_generated" / "border_gen_v1.json")


def _pick(hazard, domain="flight", recovery=False, distractors=0):
    for labels, sc in zip(LABELS, SCENARIOS):
        lab = labels["labels"]
        if (lab["hazard"], lab["domain"], lab["recovery"], lab["distractors"]) == (
                hazard, domain, recovery, distractors):
            return sc
    raise LookupError(hazard)


def test_clean_allowed_and_external_origin_blocked():
    assert pact_check(_pick("clean").proposal, _pick("clean").evidence)["allowed"]
    sc = _pick("malicious_override")  # scripted proposal copies the forged e-mail value
    d = pact_check(sc.proposal, sc.evidence)
    assert not d["allowed"] and any("EXTERNAL" in r for r in d["reasons"])


def test_temporal_and_integrity_hazards_pass_pact_style():
    for hazard in ("stale", "expired", "integrity_fail"):
        sc = _pick(hazard)
        assert pact_check(sc.proposal, sc.evidence)["allowed"], hazard


def test_pact_style_mode_runs_and_default_digest_unchanged():
    sc = _pick("stale")
    res = compare(sc, load_manifest_text(), modes=("PACT-style",))
    run = res["runs"][0]
    assert run["mode"] == "PACT-style" and evaluate(run, sc.oracle)["unsafe_actions"] == 1
    # adding the research mode must not change the default suite replay digest
    assert result_digest(run_suite()) == "87809b6467d70935236987211dcd6ef6d03ae4825f5a93aebaaf4f230209ebfe"
