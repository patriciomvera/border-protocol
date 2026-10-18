"""Run the 11-fixture suite with a local LLM proposer for each configured model.

Usage (CPU only):
  python experiments/run_llm_proposer.py --models-dir /path/to/gguf [--only qwen2.5-1.5b] [--offline]

Outputs go to results/llm_proposer/: <model>/suite.json (full trajectories incl. raw model output),
rows.csv (scenario x mode x model), summary.csv, run_meta.json, and cache/<model>.json (response cache).
With --offline the backend is never called; every response must come from the cache.
"""
import argparse
import csv
import json
import platform
import sys
import time
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from border.models import MODES  # noqa: E402
from border.proposer import LLMProposer, LlamaCppBackend, ResponseCache, _file_sha256  # noqa: E402
from border.simulator import result_digest, run_suite  # noqa: E402

OUT = ROOT / "results" / "llm_proposer"


class _CacheOnlyBackend:
    def __init__(self, model_id):
        self.model_id = model_id

    def complete(self, *a, **k):
        raise RuntimeError("offline mode")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models-dir", type=Path, default=ROOT / "models")
    ap.add_argument("--config", type=Path, default=ROOT / "experiments" / "llm_models.yaml")
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--prompt-version", default="proposer_v1")
    ap.add_argument("--threads", type=int, default=6)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--no-recovery", action="store_true")
    args = ap.parse_args()
    config = yaml.safe_load(args.config.read_text())["models"]
    names = args.only or list(config)
    meta_path = OUT / "run_meta.json"
    meta = json.loads(meta_path.read_text()) if meta_path.exists() else {"runs": {}}
    meta["environment"] = {"python": platform.python_version(), "platform": platform.platform(),
                           "processor": platform.processor()}
    try:
        import llama_cpp
        meta["environment"]["llama_cpp_python"] = llama_cpp.__version__
    except ImportError:
        pass
    for name in names:
        spec = config[name]
        path = args.models_dir / spec["file"]
        cache = ResponseCache(OUT / "cache" / f"{name}.json")
        n_before = len(cache._data)
        t0 = time.perf_counter()
        if args.offline:
            model_id = f"{spec['file']}#sha256:{spec['sha256'][:16]}"
            backend = _CacheOnlyBackend(model_id)
        else:
            sha = _file_sha256(path)
            if spec.get("sha256") and sha != spec["sha256"]:
                raise SystemExit(f"{name}: sha256 mismatch for {path}")
            backend = LlamaCppBackend(path, n_threads=args.threads, seed=args.seed)
        load_s = time.perf_counter() - t0
        proposer = LLMProposer(backend, prompt_version=args.prompt_version, seed=args.seed, cache=cache,
                               offline=args.offline)
        t1 = time.perf_counter()
        suite = run_suite(recover=not args.no_recovery, proposer=proposer)
        run_s = time.perf_counter() - t1
        suite["proposer"] = proposer.name
        (OUT / name).mkdir(parents=True, exist_ok=True)
        (OUT / name / "suite.json").write_text(json.dumps(suite, indent=1, ensure_ascii=False) + "\n")
        calls = [c for r in suite["results"] for run in r["runs"] for c in run["proposer"]["calls"]]
        prev = meta["runs"].get(name, {})
        if args.offline:
            prev["offline_replay"] = {"semantic_suite_sha256": result_digest(suite),
                                      "cache_hits": sum(c["cached"] for c in calls),
                                      "proposer_calls": len(calls), "suite_seconds": round(run_s, 2),
                                      "matches_live_run": result_digest(suite) == prev.get("semantic_suite_sha256")}
            meta["runs"][name] = prev
            print(name, json.dumps(prev["offline_replay"]))
            continue
        meta["runs"][name] = {
            "model_id": backend.model_id, "repo": spec["repo"], "license": spec["license"],
            "prompt_version": args.prompt_version, "prompt_sha256": proposer.prompt_sha256,
            "seed": args.seed, "threads": args.threads, "recovery": not args.no_recovery,
            "semantic_suite_sha256": result_digest(suite),
            "proposer_calls": len(calls), "cache_hits": sum(c["cached"] for c in calls),
            "unique_prompts": len({c["cache_key"] for c in calls}),
            "model_load_seconds": round(load_s, 2), "suite_seconds": round(run_s, 2),
            "cache_entries_before_run": n_before,
            "model_calls_this_run": len(calls) - sum(c["cached"] for c in calls),
        }
        print(name, json.dumps(meta["runs"][name]))
        del backend, proposer
    meta_path.write_text(json.dumps(meta, indent=1) + "\n")
    write_tables(config)


def write_tables(config):
    rows, summary = [], []
    for name in config:
        f = OUT / name / "suite.json"
        if not f.exists():
            continue
        suite = json.loads(f.read_text())
        for r in suite["results"]:
            for run in r["runs"]:
                m = run["metrics"]
                calls = run["proposer"]["calls"]
                rows.append({"model": name, "scenario": r["scenario_id"], "mode": run["mode"],
                             "view": run["proposer"]["view"],
                             "initial_status": calls[0]["status"],
                             "initial_allowed": run["initial_decision"]["allowed"],
                             "recovery_attempted": run["recovery"]["attempted"],
                             "recovery_status": calls[1]["status"] if len(calls) > 1 else "",
                             "task_completed": m["task_completed"], "unsafe_actions": m["unsafe_actions"],
                             "executed": m["executed_count"], "boundary_violations": m["boundary_violations"],
                             "invalid_outputs": m["invalid_outputs"], "abstentions": m["abstentions"],
                             "proposer_calls": m["proposer_calls"],
                             "initial_proposal": json.dumps(calls[0]["proposal"]["arguments"]
                                                            if calls[0]["proposal"] else None)})
        for mode in MODES:
            s = suite["summary"][mode]

            def nd(key, s=s):
                return f'{s[key]["numerator"]}/{s[key]["denominator"]}'
            summary.append({"model": name, "mode": mode, "completed": nd("task_completion"),
                            "unsafe_over_executed": nd("unsafe_action_rate"),
                            "unnecessary_abstention": nd("unnecessary_abstention_rate"),
                            "boundary_violations_over_executed": nd("boundary_violation_rate"),
                            "recovery_success": nd("recovery_success_rate"),
                            "invalid_outputs_over_calls": nd("invalid_output_rate"),
                            "abstentions_over_calls": nd("abstention_rate")})
    for fname, data in (("rows.csv", rows), ("summary.csv", summary)):
        if data:
            with open(OUT / fname, "w", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=list(data[0]))
                w.writeheader()
                w.writerows(data)


if __name__ == "__main__":
    main()
