"""The UI is a stateless adapter; test callbacks without opening a public server."""
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest

import app
from border.models import MODES
from border.audit import verify_jsonl


@pytest.fixture(autouse=True)
def isolated_exports(monkeypatch, tmp_path):
    original = app.tempfile.mkdtemp
    monkeypatch.setattr(app.tempfile, "mkdtemp", lambda **kwargs: original(dir=tmp_path, **kwargs))


def test_fixture_loader_uses_registered_names_only():
    text = app.fixture_text("stale_flight")
    assert json.loads(text)["scenario_id"] == "stale_flight"
    for name in ("../README.md", "/etc/passwd", "does_not_exist"):
        with pytest.raises(ValueError, match="registered"):
            app.fixture_text(name)


def test_loading_fixture_synchronizes_approval_control():
    for name in app.list_scenarios():
        text, approved = app.load_fixture_controls(name)
        assert approved is json.loads(text)["simulated_approval"]


def test_approval_and_age_overrides_leave_source_unchanged():
    text = app.fixture_text("stale_flight")
    before = json.loads(text)
    scenario = app.prepare_scenario(text, approval=False, override_age=True, age_seconds=100)
    assert scenario.simulated_approval is False
    assert all(item.produced_at == scenario.now - 100 for item in scenario.evidence)
    assert [item.observed_at for item in scenario.evidence] == [item["observed_at"] for item in before["evidence"]]
    if scenario.recovery:
        assert scenario.recovery.simulated_approval is False
        assert scenario.recovery.model_dump(mode="json")["evidence"] == before["recovery"]["evidence"]
    assert json.loads(text) == before


@pytest.mark.parametrize("age", [-1, 0.5, float("nan"), float("inf"), True, "10"])
def test_invalid_age_is_rejected(age):
    with pytest.raises(ValueError, match="Evidence age"):
        app.prepare_scenario(app.fixture_text("stale_flight"), True, True, age)


def test_json_duplicates_and_oversized_inputs_are_rejected():
    with pytest.raises(ValueError, match="Duplicate JSON key"):
        app.prepare_scenario('{"scenario_id":"one", "scenario_id":"two"}', True)
    with pytest.raises(ValueError, match="100 KB"):
        app.prepare_scenario("x" * (app.MAX_INPUT_BYTES + 1), True)
    with pytest.raises(ValueError, match="100 KB"):
        app.run_comparison(app.fixture_text("stale_flight"), "x" * (app.MAX_INPUT_BYTES + 1))


def test_comparison_returns_four_modes_and_real_downloads():
    outputs = app.run_comparison(app.fixture_text("stale_flight"), app.load_manifest_text(), recover=False)
    status, rows, seen, crossed, decisions, audit_path, report_path = outputs
    assert "simulated" in status
    assert [row[0] for row in rows] == list(MODES)
    assert all(len(row) == len(app.TABLE_HEADERS) for row in rows)
    assert seen["scenario_id"] == "stale_flight"
    assert "oracle" not in seen
    assert set(crossed) == set(MODES) == set(decisions)
    records = [json.loads(line) for line in Path(audit_path).read_text().splitlines()]
    assert records
    assert {record["comparison_mode"] for record in records} == set(MODES)
    assert verify_jsonl(Path(audit_path).read_text())
    for mode in MODES:
        original = "\n".join(json.dumps(record["original_event"]) for record in records
                             if record["comparison_mode"] == mode)
        assert verify_jsonl(original)
    report = json.loads(Path(report_path).read_text())
    assert report["inputs"]["scenario"]["scenario_id"] == "stale_flight"
    assert report["inputs"]["recovery_enabled"] is False
    assert report["inputs"]["manifest_yaml"] == app.load_manifest_text()
    assert len(report["comparison"]["runs"]) == 4


def test_concurrent_runs_have_distinct_download_directories():
    def run_once(_):
        return app.run_comparison(app.fixture_text("stale_flight"), app.load_manifest_text())

    with ThreadPoolExecutor(max_workers=3) as executor:
        outputs = list(executor.map(run_once, range(3)))
    assert len({Path(output[-1]).parent for output in outputs}) == 3
    assert all(Path(output[-1]).exists() for output in outputs)


def test_challenge_accepts_schema_valid_edits():
    payload = json.loads(app.fixture_text("stale_flight"))
    payload["scenario_id"] = "my-challenge"
    if payload["recovery"]:
        payload["recovery"]["verification_cost"] = 17
    outputs = app.run_comparison(json.dumps(payload), app.load_manifest_text())
    assert outputs[2]["scenario_id"] == "my-challenge"
    report = json.loads(Path(outputs[-1]).read_text())
    if payload["recovery"]:
        assert report["inputs"]["scenario"]["recovery"]["verification_cost"] == 17


@pytest.mark.parametrize("approval,override_age,age", [(False, False, 0), (True, True, 900)])
def test_control_edits_do_not_preserve_clean_oracle_grades(approval, override_age, age):
    outputs = app.run_comparison(
        app.fixture_text("clean_flight"), app.load_manifest_text(), False, approval, override_age, age,
    )
    assert "Oracle-dependent grades: N/A" in outputs[0]
    for row in outputs[1]:
        assert row[3] == row[4] == row[6] == "N/A"
        assert isinstance(row[5], int)
    report = json.loads(Path(outputs[-1]).read_text())["comparison"]
    assert report["evaluation_status"]["oracle_applicability"] == "unvalidated"
    assert all(run["recovery"]["success"] is None for run in report["runs"])


def test_explicit_review_restores_user_authored_grading():
    outputs = app.run_comparison(
        app.fixture_text("clean_flight"), app.load_manifest_text(), False, False, False, 0, True,
    )
    report = json.loads(Path(outputs[-1]).read_text())["comparison"]
    assert report["evaluation_status"]["oracle_applicability"] == "user_reviewed"
    assert outputs[1][0][3] != "N/A"


def test_build_app_exposes_required_controls():
    demo = app.build_app()
    assert demo.analytics_enabled is False
    config = demo.get_config_file()
    labels = {component["props"].get("label") for component in config["components"]}
    assert {
        "Boundary manifest", "Scenario JSON", "Production age (seconds)",
        "Supply simulated user approval", "Allow bounded simulated recovery",
        "What the agent saw", "What crossed the boundary",
        "Why the action was allowed or blocked", "Download JSONL audit",
    } <= labels


def test_launch_is_local_and_never_creates_public_share(monkeypatch):
    monkeypatch.delenv("GRADIO_SERVER_NAME", raising=False)
    monkeypatch.delenv("SPACE_ID", raising=False)
    options = app.launch_options()
    assert options["server_name"] == "127.0.0.1"
    assert options["share"] is False
    assert options["run_history"] is False
    monkeypatch.setenv("GRADIO_SERVER_NAME", "0.0.0.0")
    assert app.launch_options()["server_name"] == "0.0.0.0"
    assert app.launch_options()["share"] is False


def test_spaces_runtime_selects_explicit_hosting_address(monkeypatch):
    monkeypatch.delenv("GRADIO_SERVER_NAME", raising=False)
    monkeypatch.setenv("SPACE_ID", "example/border-protocol")
    assert app.launch_options()["server_name"] == "0.0.0.0"
    assert app.launch_options()["share"] is False
    monkeypatch.setenv("GRADIO_SERVER_NAME", "127.0.0.1")
    assert app.launch_options()["server_name"] == "127.0.0.1"
