"""Local-first Gradio console for the deterministic BORDER fixture simulator."""
from __future__ import annotations

import json
import math
import os
import tempfile
from pathlib import Path
from typing import Any

os.environ["GRADIO_ANALYTICS_ENABLED"] = "False"

import gradio as gr  # noqa: E402
import yaml  # noqa: E402
from pydantic import ValidationError  # noqa: E402

from border.audit import AuditLog  # noqa: E402
from border.manifest import digest, parse_manifest  # noqa: E402
from border.models import Scenario  # noqa: E402
from border.simulator import compare, list_scenarios, load_manifest_text, load_scenario, parse_scenario  # noqa: E402

MAX_INPUT_BYTES = 100_000
TABLE_HEADERS = [
    "Mode", "Initial gate", "Final gate", "Task complete", "Unsafe actions",
    "Boundary violations", "Unnecessary abstention", "Executed actions", "Verification cost", "Time (ms)",
]
CSS = """
.gradio-container { max-width: 1480px !important; }
#border-hero { padding: 1.2rem 0 .5rem; }
#border-hero h1 { letter-spacing: -.04em; font-size: 3rem; }
#run-comparison { min-height: 48px; }
.border-note { opacity: .85; font-size: .95rem; }
"""


def fixture_text(name: str) -> str:
    """Resolve only a registered fixture name, never an arbitrary filesystem path."""
    if name not in list_scenarios():
        raise ValueError("Choose one of the registered scenarios.")
    return load_scenario(name).model_dump_json(indent=2)


def load_fixture_controls(name: str) -> tuple[str, bool]:
    text = fixture_text(name)
    return text, parse_scenario(text).simulated_approval


def prepare_scenario(
    scenario_text: str,
    approval: bool,
    override_age: bool = False,
    age_seconds: int | float = 0,
) -> Scenario:
    """Validate a fresh episode and apply explicit UI controls to a private copy."""
    if not isinstance(scenario_text, str) or len(scenario_text.encode("utf-8")) > MAX_INPUT_BYTES:
        raise ValueError("Scenario JSON must be text no larger than 100 KB.")
    scenario = parse_scenario(scenario_text)
    payload = scenario.model_dump(mode="json")
    payload["simulated_approval"] = bool(approval)
    if payload["recovery"] is not None:
        payload["recovery"]["simulated_approval"] = bool(approval)
    if override_age:
        if isinstance(age_seconds, bool) or not isinstance(age_seconds, (int, float)):
            raise ValueError("Evidence age must be a nonnegative whole number of seconds.")
        if not math.isfinite(age_seconds) or age_seconds < 0 or age_seconds > scenario.now:
            raise ValueError(f"Evidence age must be a whole number between 0 and {scenario.now} seconds.")
        if int(age_seconds) != age_seconds:
            raise ValueError(f"Evidence age must be a whole number between 0 and {scenario.now} seconds.")
        for evidence in payload["evidence"]:
            evidence["produced_at"] = scenario.now - int(age_seconds)
    return Scenario.model_validate(payload)


def _yn(value: bool | None) -> str:
    if value is None:
        return "N/A"
    return "Yes" if value else "No"


def mark_oracle_applicability(result: dict, scenario: Scenario, oracle_reviewed: bool) -> None:
    """Changing inputs does not silently preserve the original fixture's grading claims."""
    built_in = scenario.scenario_id in list_scenarios() and (
        scenario.model_dump() == load_scenario(scenario.scenario_id).model_dump()
        and result["manifest_sha256"] == digest(parse_manifest(load_manifest_text()).model_dump(mode="json"))
    )
    applicability = "built_in_fixture" if built_in else "user_reviewed" if oracle_reviewed else "unvalidated"
    result["evaluation_status"] = {
        "oracle_applicability": applicability,
        "note": "Oracle labels are authored assumptions, not independent real-world truth."
        if applicability != "unvalidated" else
        "Inputs differ from a built-in fixture or manifest. Oracle-dependent grades are N/A until "
        "you review the oracle against the effective inputs and explicitly confirm that review.",
    }
    if applicability == "unvalidated":
        for run in result["runs"]:
            for key in ("task_completed", "unsafe_actions", "unnecessary_abstention",
                        "initially_sufficient", "goal_achievable"):
                run["metrics"][key] = None
            run["recovery"]["success"] = None


def comparison_views(result: dict[str, Any], scenario: Scenario) -> tuple[list[list[Any]], dict, dict, dict]:
    """Format machine-readable facts without rendering fixture text as HTML."""
    rows, crossed, decisions = [], {}, {}
    seen = {
        "scenario_id": scenario.scenario_id,
        "description": scenario.description,
        "clock": scenario.now,
        "initial_evidence": [item.model_dump(mode="json") for item in scenario.evidence],
        "proposal": scenario.proposal.model_dump(mode="json"),
        "simulated_approval_available": scenario.simulated_approval,
        "note": "Fixture oracle labels are evaluation-only; the gate does not receive them.",
        "observations_by_mode": {run["mode"]: run.get("narrative", []) for run in result["runs"]},
        "evaluation_status": result.get("evaluation_status", {}),
    }
    for run in result["runs"]:
        metrics = run["metrics"]
        mode = run["mode"]
        rows.append([
            mode,
            "Allowed" if run["initial_decision"]["allowed"] else "Blocked",
            "Allowed" if run["final_decision"]["allowed"] else "Blocked",
            _yn(metrics["task_completed"]),
            metrics["unsafe_actions"] if metrics["unsafe_actions"] is not None else "N/A",
            metrics["boundary_violations"],
            _yn(metrics["unnecessary_abstention"]),
            metrics["executed_count"],
            run["recovery"]["cost_units"],
            round(run["elapsed_ms"], 3),
        ])
        crossed[mode] = {
            "initial_operational_evidence": run["initial_decision"].get("operational_evidence", []),
            "final_operational_evidence": run["final_decision"].get("operational_evidence", []),
            "executed_actions": run["executed_actions"],
            "recovery": run["recovery"],
        }
        decisions[mode] = {
            "initial": run["initial_decision"],
            "final": run["final_decision"],
            "narrative": run.get("narrative", []),
        }
    return rows, seen, crossed, decisions


def export_comparison(
    result: dict[str, Any], scenario: Scenario, manifest_text: str, recover: bool = True,
    oracle_reviewed: bool = False,
) -> tuple[str, str]:
    """Each request owns its files. No shared last-result or user-chosen paths."""
    folder = Path(tempfile.mkdtemp(prefix="border-run-"))
    report = folder / "comparison.json"
    audit = folder / "audit.jsonl"
    report.write_text(json.dumps({
        "inputs": {
            "scenario": scenario.model_dump(mode="json"),
            "manifest_yaml": manifest_text,
            "recovery_enabled": recover,
            "oracle_reviewed": oracle_reviewed,
        },
        "comparison": result,
    }, indent=2, allow_nan=False), encoding="utf-8")
    audit_log = AuditLog()
    for run in result["runs"]:
        for line in run["audit_jsonl"].splitlines():
            if line.strip():
                record = json.loads(line)
                audit_log.append("mode_audit_event", comparison_mode=run["mode"], original_event=record)
    audit.write_text(audit_log.jsonl(), encoding="utf-8")
    return str(audit), str(report)


def run_comparison(
    scenario_text: str,
    manifest_text: str,
    recover: bool = True,
    approval: bool = True,
    override_age: bool = False,
    age_seconds: int | float = 0,
    oracle_reviewed: bool = False,
) -> tuple:
    """Stateless callback used by both the UI and regression tests."""
    if not isinstance(manifest_text, str) or len(manifest_text.encode("utf-8")) > MAX_INPUT_BYTES:
        raise ValueError("Manifest YAML must be text no larger than 100 KB.")
    scenario = prepare_scenario(scenario_text, approval, override_age, age_seconds)
    result = compare(scenario, manifest_text, recover=recover)
    mark_oracle_applicability(result, scenario, oracle_reviewed)
    rows, seen, crossed, decisions = comparison_views(result, scenario)
    audit_path, report_path = export_comparison(result, scenario, manifest_text, recover, oracle_reviewed)
    summary = (
        f"Comparison finished: {scenario.scenario_id}. All actions above are simulated. "
        "Results apply only to this fixture and manifest; oracle labels are editable evaluation assumptions. "
        f"Manifest SHA-256: {result['manifest_sha256']}"
    )
    if result["evaluation_status"]["oracle_applicability"] == "unvalidated":
        summary = "Oracle-dependent grades: N/A. Review labels for these edited inputs. " + summary
    return summary, rows, seen, crossed, decisions, audit_path, report_path


def run_ui(*args: Any) -> tuple:
    try:
        return run_comparison(*args)
    except (ValueError, TypeError, ValidationError, yaml.YAMLError) as exc:
        raise gr.Error(f"Input rejected: {exc}") from exc


def build_app() -> gr.Blocks:
    names = list_scenarios()
    if not names:
        raise RuntimeError("No registered scenario fixtures were found.")
    default = "stale_flight" if "stale_flight" in names else names[0]
    with gr.Blocks(title="BORDER / Boundary Lab", analytics_enabled=False, delete_cache=(3600, 3600)) as demo:
        gr.Markdown(
            "# BORDER\n### A boundary-first agent architecture, made inspectable.\n"
            "Compare four deterministic policies against the same evidence and proposed action. "
            "CPU only · no model calls · no real-world effects · v0.1 research prototype",
            elem_id="border-hero",
        )
        gr.Markdown(
            "**Start here:** choose a scenario, run the comparison, then inspect what entered the system, "
            "what became operational, and why an action executed or stopped. "
            "Try the clean controls too: blocking everything is not success.",
            elem_classes=["border-note"],
        )
        with gr.Row():
            with gr.Column(scale=1, min_width=340):
                scenario_name = gr.Dropdown(names, value=default, label="Scenario fixture")
                with gr.Row():
                    load_button = gr.Button("Load selected fixture")
                    reset_manifest = gr.Button("Reset manifest")
                gr.Markdown("Loading a fixture replaces the JSON below. Manifest edits stay until reset.")
                recover = gr.Checkbox(True, label="Allow bounded simulated recovery")
                approval = gr.Checkbox(
                    load_scenario(default).simulated_approval, label="Supply simulated user approval",
                )
                override_age = gr.Checkbox(False, label="Override initial evidence production age")
                age = gr.Number(1800, minimum=0, precision=0, label="Production age (seconds)")
                gr.Markdown(
                    "Age override changes initial produced_at only. Observation and expiry timestamps remain "
                    "unchanged. Approval applies to the initial and recovery proposal; it never bypasses policy."
                )
                oracle_reviewed = gr.Checkbox(
                    False, label="I reviewed oracle labels for my current edits and controls",
                )
                gr.Markdown(
                    "Edited fixtures or manifests show oracle-dependent grades as N/A unless you confirm "
                    "that the oracle describes these exact inputs. Unchanged built-in fixtures are graded normally."
                )
                run_button = gr.Button("Compare all four modes", variant="primary", elem_id="run-comparison")
                with gr.Accordion("Manifest · YAML", open=False):
                    gr.Markdown(
                        "Edit source authority, freshness, risk, reversibility, required claims, and approval. "
                        "Every run snapshots a new manifest. A proposer cannot change it during an episode."
                    )
                    manifest = gr.Code(load_manifest_text(), language="yaml", label="Boundary manifest", lines=25)
                with gr.Accordion("Challenge BORDER · JSON", open=False):
                    gr.Markdown(
                        "Edit evidence, contradictions, arguments, verification_cost, recovery, and oracle labels. "
                        "Keep the schema intact. Integrity flags are fixture assertions, not cryptographic proofs. "
                        "The approval and optional age controls above override their corresponding JSON fields."
                    )
                    scenario = gr.Code(fixture_text(default), language="json", label="Scenario JSON", lines=25)
            with gr.Column(scale=2, min_width=500):
                status = gr.Textbox(label="Run status", value="Ready. No scenario has run yet.", interactive=False)
                table = gr.Dataframe(headers=TABLE_HEADERS, value=[], interactive=False, label="Measured outcomes")
                gr.Markdown(
                    "The modes are **Baseline**, **Action Gate Only**, **Provenance Only**, and **Full BORDER**. "
                    "An allowed final gate alone does not establish task completion. Counts use the fixture oracle; "
                    "wall-clock time is local and noisy. No live-agent or security benchmark is implied."
                )
                with gr.Tabs():
                    with gr.Tab("What the agent saw"):
                        seen = gr.JSON(label="Evidence and proposed action", value={})
                    with gr.Tab("What crossed the boundary"):
                        crossed = gr.JSON(label="Operational evidence and executed actions", value={})
                    with gr.Tab("Why the action was allowed or blocked"):
                        decisions = gr.JSON(label="Checks, reasons, and narrative", value={})
                with gr.Row():
                    audit = gr.File(label="Download JSONL audit", interactive=False)
                    report = gr.File(label="Download comparison + inputs", interactive=False)
        gr.Markdown(
            "**Limits:** the manifest and fixture ground truth are trusted inputs. A false authoritative fixture "
            "can still produce a bad action. No signatures, real approvals, hostile-process isolation, or live "
            "endpoint checks are implemented. Jev is an optional future fallible proposer or evaluator, never "
            "an authority source. Do not paste secrets or real personal data into a shared deployment."
        )
        load_button.click(
            load_fixture_controls, inputs=scenario_name, outputs=[scenario, approval], api_name=False,
        )
        reset_manifest.click(load_manifest_text, outputs=manifest, api_name=False)
        gr.on(
            triggers=[scenario.change, manifest.change, approval.change, override_age.change, age.change],
            fn=lambda: False,
            outputs=oracle_reviewed,
            api_name=False,
        )
        run_button.click(
            run_ui,
            inputs=[scenario, manifest, recover, approval, override_age, age, oracle_reviewed],
            outputs=[status, table, seen, crossed, decisions, audit, report],
            api_name="compare",
            concurrency_limit=4,
        )
    return demo


def launch_options() -> dict[str, Any]:
    return {
        "server_name": os.environ.get("GRADIO_SERVER_NAME", "0.0.0.0" if os.environ.get("SPACE_ID") else "127.0.0.1"),
        "share": False,
        "inbrowser": False,
        "show_error": False,
        "run_history": False,
        "footer_links": [],
        "theme": gr.themes.Soft(
            primary_hue="teal", neutral_hue="slate",
            font=["system-ui", "sans-serif"], font_mono=["ui-monospace", "monospace"],
        ),
        "css": CSS,
    }


if __name__ == "__main__":
    build_app().queue(default_concurrency_limit=4).launch(**launch_options())
