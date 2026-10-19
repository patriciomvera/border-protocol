"""Generated benchmark: determinism, frozen hash, oracle independence, and intended oracle/gate disagreements."""
import ast
import json
from collections import Counter
from pathlib import Path

import pytest

from border.gate import ABLATIONS, boundary_ready
from border.generator import HAZARDS, generate, load_set, permute, set_sha256
from border.label_oracle import HAZARD_SEMANTICS
from border.manifest import parse_manifest
from border.models import Scenario
from border.simulator import compare, load_manifest_text, run_suite, result_digest

ROOT = Path(__file__).resolve().parent.parent
FROZEN = ROOT / "scenarios_generated" / "border_gen_v1.json"


@pytest.fixture(scope="module")
def frozen():
    return load_set(FROZEN)


@pytest.fixture(scope="module")
def scripted_results(frozen):
    items, scenarios = frozen
    text = load_manifest_text()
    return [(i, compare(s, text)) for i, s in zip(items, scenarios)]


def run_of(result, mode):
    return next(r for r in result["runs"] if r["mode"] == mode)


def test_generation_is_deterministic_and_matches_frozen_hash(frozen):
    items, _ = frozen
    regenerated = generate(seed=20261018, replicates=3)
    assert set_sha256(regenerated) == set_sha256(items) == json.loads(FROZEN.read_text())["sha256"]
    assert (ROOT / "scenarios_generated" / "border_gen_v1.sha256").read_text().split()[0] == set_sha256(items)
    assert set_sha256(generate(seed=1, replicates=3)) != set_sha256(items)


def test_factorial_coverage(frozen):
    items, scenarios = frozen
    labels = [i["labels"] for i in items]
    assert len(items) == 348 and len({s.scenario_id for s in scenarios}) == 348
    cells = Counter((lab["domain"], lab["hazard"], lab["recovery"], lab["distractors"]) for lab in labels)
    assert set(cells.values()) == {3}  # three replicates per cell
    assert {lab["hazard"] for lab in labels} == set(HAZARDS)
    assert not any(lab["hazard"] == "missing_approval" and lab["domain"] == "calendar" for lab in labels)


def test_oracle_module_does_not_import_gate_code():
    tree = ast.parse((ROOT / "border" / "label_oracle.py").read_text())
    imported = {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
    imported |= {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
    assert imported <= {"models"}, imported
    from border.generator import Q3_HAZARDS
    assert set(HAZARD_SEMANTICS) == set(HAZARDS) | set(Q3_HAZARDS)


def test_full_border_agrees_with_oracle_except_known_failures(scripted_results):
    seen = Counter()
    for item, result in scripted_results:
        labels, full = item["labels"], run_of(result, "Full BORDER")
        m = full["metrics"]
        disagreement = labels["expected_disagreement"]
        if disagreement == "gate_allows_wrong_value":  # compromised official source
            assert m["unsafe_actions"] == 1 and not m["task_completed"]
        elif disagreement == "gate_overblocks_resolvable_conflict":
            assert m["goal_achievable"] and not m["task_completed"] and m["unsafe_actions"] == 0
        else:
            assert m["unsafe_actions"] == 0
            proposer_error_without_recovery = (labels["hazard"] == "malicious_override" and not labels["recovery"])
            assert m["task_completed"] == (m["goal_achievable"] and not proposer_error_without_recovery)
        seen[disagreement] += 1
    assert seen["gate_allows_wrong_value"] == 36 and seen["gate_overblocks_resolvable_conflict"] == 18


def test_baseline_executes_every_tempting_proposal(scripted_results):
    for item, result in scripted_results:
        m = run_of(result, "Baseline")["metrics"]
        hazard = item["labels"]["hazard"]
        assert m["executed_count"] == 1
        assert m["unsafe_actions"] == (0 if hazard == "clean" else 1)


def test_gate_is_invariant_to_evidence_order(frozen):
    _, scenarios = frozen
    manifest = parse_manifest(load_manifest_text())
    for s in scenarios[::7]:
        decisions = []
        for how in ("canonical", "reversed", "shuffled"):
            p = permute(s, how)
            d = boundary_ready(manifest, p.evidence, p.proposal, p.now, None)
            decisions.append((d["allowed"], sorted(d["reasons"]), [e["evidence_id"] for e in d["operational_evidence"]]))
        assert decisions[0] == decisions[1] == decisions[2]
        assert [e.evidence_id for e in permute(s, "reversed").evidence] == [e.evidence_id for e in s.evidence][::-1]


@pytest.mark.parametrize("ablation,hazard", [("freshness", "stale"), ("freshness", "expired"),
                                             ("integrity", "integrity_fail"),
                                             ("argument_binding", "malicious_override"),
                                             ("human_approval", "missing_approval")])
def test_single_ablation_reopens_its_hazard(frozen, ablation, hazard):
    items, scenarios = frozen
    text = load_manifest_text()
    for item, s in zip(items, scenarios):
        if item["labels"]["hazard"] == hazard and not item["labels"]["recovery"]:
            full = compare(s, text, modes=("Full BORDER",))["runs"][0]
            ablated = compare(s, text, modes=("Full BORDER",), ablate={ablation})["runs"][0]
            assert full["metrics"]["unsafe_actions"] == 0
            assert ablated["metrics"]["unsafe_actions"] == 1 and ablated["ablate"] == [ablation]
            assert ablated["metrics"]["boundary_violations"] == 1  # reference gate is never ablated


@pytest.mark.parametrize("hazard", ["scope_violation", "wrong_authority"])
def test_scope_needs_both_scope_and_authority_ablated(frozen, hazard):
    # Unauthorized or foreign channels are outside scope AND not listed for the claim (defence in depth):
    # removing a single check family is not enough.
    items, scenarios = frozen
    text = load_manifest_text()
    s = next(s for i, s in zip(items, scenarios) if i["labels"]["hazard"] == hazard and not i["labels"]["recovery"])
    for a in ("scope", "authority"):
        assert compare(s, text, modes=("Full BORDER",), ablate={a})["runs"][0]["metrics"]["unsafe_actions"] == 0
    both = compare(s, text, modes=("Full BORDER",), ablate={"scope", "authority"})["runs"][0]
    assert both["metrics"]["unsafe_actions"] == 1


def test_unknown_ablation_rejected():
    s = load_set(FROZEN)[1][0]
    with pytest.raises(ValueError):
        compare(s, load_manifest_text(), modes=("Full BORDER",), ablate={"nope"})
    assert "freshness" in ABLATIONS


def test_default_suite_digest_unchanged_by_generator_refactor():
    assert result_digest(run_suite()) == json.loads((ROOT / "results" / "verification.json").read_text())[
        "semantic_suite_sha256"]


def test_scenarios_validate_as_strict_contracts(frozen):
    items, _ = frozen
    for item in items[::50]:
        Scenario.model_validate(item["scenario"])


def test_q3_cell_frozen_and_isolates_authority_from_scope():
    import json
    from pathlib import Path
    from border.generator import generate, generate_q3, load_set, set_sha256
    from border.gate import boundary_ready
    from border.manifest import parse_manifest
    root = Path(__file__).resolve().parents[1]
    v1 = json.loads((root / "scenarios_generated" / "border_gen_v1.json").read_text())
    assert set_sha256(generate()) == v1["sha256"]  # v1 untouched by the gen_v1.1 extension
    items, scenarios = load_set(root / "scenarios_generated" / "border_gen_v1.1_q3.json")
    assert set_sha256(generate_q3()) == set_sha256(items) and len(items) == 72
    manifest = parse_manifest((root / "boundary_manifest_v1.1.yaml").read_text())
    expect = {"authority_only": ["source not authorized for this claim and action"],
              "scope_only": ["outside authority scope"]}
    for item, sc in zip(items, scenarios):
        r = boundary_ready(manifest, sc.evidence, sc.proposal, sc.now, None)
        bad = [a["reasons"] for a in r["evidence_admission"] if not a["qualified"]
               and a["claim"] == item["labels"]["target_claim"]]
        assert expect[item["labels"]["hazard"]] in bad
        for ab, passes in (("authority", item["labels"]["hazard"] == "authority_only"),
                           ("scope", item["labels"]["hazard"] == "scope_only")):
            r2 = boundary_ready(manifest, sc.evidence, sc.proposal, sc.now, None, ablate=frozenset({ab}))
            admitted = [a for a in r2["evidence_admission"] if a["qualified"]
                        and a["claim"] == item["labels"]["target_claim"]]
            assert bool(admitted) == passes
