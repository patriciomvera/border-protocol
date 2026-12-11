"""Run proposers over the frozen generated set (Milestone 2).

  python experiments/run_generated.py --exp main --models scripted qwen2.5-0.5b ... [--models-dir DIR]
  python experiments/run_generated.py --exp perm_reversed --perm reversed --replicates 0 --no-recovery
  python experiments/run_generated.py --exp ablation --ablations --no-recovery   (Full BORDER only)

Writes results/generated/<exp>/<model>.jsonl (one compact record per scenario x mode [x ablation]) and
<exp>/meta.json. LLM responses are cached in results/generated/cache/<model>.jsonl; --offline replays only.
Audit logs are not stored (they are deterministic and can be regenerated); a semantic digest of the full
results is stored instead.
"""
import argparse
import hashlib
import json
import platform
import sys
import time
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from border.gate import ABLATIONS  # noqa: E402
from border.generator import load_set, permute  # noqa: E402
from border.models import EXTRA_MODES, MODES  # noqa: E402
from border.proposer import (RENDER_VERSION, LLMProposer, LlamaCppBackend, ResponseCache,  # noqa: E402
                             _file_sha256)
from border.simulator import compare, load_manifest_text, semantic_result  # noqa: E402
from border.manifest import digest  # noqa: E402

OUT = ROOT / "results" / "generated"
# --ablations keeps the original seven single-family configurations (so its logs and digests replay
# unchanged); the two temporal sub-families are run explicitly with --ablation-sets age validity.
SPLIT_FAMILIES = frozenset({"age", "validity"})


class _CacheOnlyBackend:
    def __init__(self, model_id):
        self.model_id = model_id

    def complete(self, *a, **k):
        raise RuntimeError("offline mode")


def compact(run, item, scenario, extra):
    calls = run.get("proposer", {}).get("calls", [])
    initial_proposal = (calls[0]["proposal"] if calls else scenario.proposal.model_dump(mode="json"))
    acceptable = [a.model_dump(mode="json") for a in scenario.oracle.acceptable_actions]
    return {**extra, "scenario_id": scenario.scenario_id, "labels": item["labels"], "mode": run["mode"],
            "initial_status": calls[0]["status"] if calls else "ok",
            "initial_proposal": initial_proposal,
            "initial_proposal_acceptable": initial_proposal in acceptable,
            "initial_allowed": run["initial_decision"]["allowed"],
            "initial_reasons": run["initial_decision"]["reasons"],
            "final_allowed": run["final_decision"]["allowed"],
            "recovery_attempted": run["recovery"]["attempted"], "recovery_success": run["recovery"]["success"],
            "recovery_status": calls[1]["status"] if len(calls) > 1 else None,
            "executed": run["executed_actions"], **run["metrics"],
            "initially_sufficient_oracle": scenario.oracle.initially_sufficient,
            "raw_outputs": [c["raw_output"] for c in calls], "cache_keys": [c["cache_key"] for c in calls],
            "model_calls": sum(not c["cached"] for c in calls)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exp", required=True)
    ap.add_argument("--set", type=Path, default=ROOT / "scenarios_generated" / "border_gen_v1.json")
    ap.add_argument("--models", nargs="+", default=["scripted"])
    ap.add_argument("--models-dir", type=Path, default=ROOT / "models")
    ap.add_argument("--config", type=Path, default=ROOT / "experiments" / "llm_models.yaml")
    ap.add_argument("--perm", default="canonical", choices=["canonical", "reversed", "shuffled"])
    ap.add_argument("--replicates", type=int, nargs="*", help="restrict to these replicate indices")
    ap.add_argument("--no-recovery", action="store_true")
    ap.add_argument("--ablations", action="store_true", help="Full BORDER with each single check family removed")
    ap.add_argument("--ablation-sets", nargs="+", default=None, metavar="A[+B...]",
                    help="Full BORDER with the intact gate plus these check-family sets removed, "
                         "e.g. age validity freshness authority+scope")
    ap.add_argument("--threads", type=int, default=6)
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--prompt-version", default="proposer_v1")
    ap.add_argument("--manifest", type=Path, default=None, help="manifest file (default boundary_manifest.yaml)")
    ap.add_argument("--grammar", action="store_true", help="grammar-constrained decoding (GBNF control)")
    ap.add_argument("--modes", nargs="+", default=list(MODES), choices=list(MODES) + list(EXTRA_MODES))
    args = ap.parse_args()
    items, scenarios = load_set(args.set)
    set_sha = json.loads(args.set.read_text())["sha256"]
    pairs = [(i, s) for i, s in zip(items, scenarios)
             if args.replicates is None or i["labels"]["replicate"] in args.replicates]
    config = yaml.safe_load(args.config.read_text())["models"]
    manifest_text = args.manifest.read_text() if args.manifest else load_manifest_text()
    if args.ablation_sets:
        configs = [("Full BORDER", frozenset())] + [("Full BORDER", frozenset(x.split("+")))
                                                    for x in args.ablation_sets]
    elif args.ablations:
        configs = [("Full BORDER", frozenset())] + [("Full BORDER", frozenset({a})) for a in ABLATIONS
                                                        if a not in SPLIT_FAMILIES]
    else:
        configs = [(tuple(args.modes), frozenset())]
    exp_dir = OUT / args.exp
    exp_dir.mkdir(parents=True, exist_ok=True)
    meta_path = exp_dir / "meta.json"
    meta = json.loads(meta_path.read_text()) if meta_path.exists() else {"runs": {}}
    meta.update(set=str(args.set.relative_to(ROOT)), set_sha256=set_sha, perm=args.perm,
                replicates=args.replicates, recovery=not args.no_recovery, ablations=args.ablations or bool(args.ablation_sets),
                scenarios=len(pairs), render_version=RENDER_VERSION, prompt_version=args.prompt_version, grammar=args.grammar,
                manifest=str(args.manifest.relative_to(ROOT)) if args.manifest else "boundary_manifest.yaml",
                modes=list(args.modes),
                environment={"python": platform.python_version(), "platform": platform.platform()})
    for name in args.models:
        t0 = time.perf_counter()
        if name == "scripted":
            proposer, model_id = None, "scripted"
        else:
            spec = config[name]
            cache = ResponseCache(OUT / "cache" / f"{name}.jsonl")
            if args.offline:
                backend = _CacheOnlyBackend(f"{spec['file']}#sha256:{spec['sha256'][:16]}")
            else:
                path = args.models_dir / spec["file"]
                if _file_sha256(path) != spec["sha256"]:
                    raise SystemExit(f"sha256 mismatch: {path}")
                backend = LlamaCppBackend(path, n_threads=args.threads, seed=0)
            proposer = LLMProposer(backend, cache=cache, offline=args.offline, prompt_version=args.prompt_version,
                                    grammar=args.grammar)
            model_id = proposer.name
        records, h = [], hashlib.sha256()
        calls = model_calls = 0
        for n, (item, scenario) in enumerate(pairs):
            scenario = permute(scenario, args.perm)
            for mode, ablate in configs:
                modes = mode if isinstance(mode, tuple) else (mode,)
                result = compare(scenario, manifest_text, not args.no_recovery, proposer, modes=modes,
                                 ablate=ablate)
                h.update(digest(semantic_result(result)).encode())
                for run in result["runs"]:
                    rec = compact(run, item, scenario, {"model": name, "perm": args.perm,
                                                        "ablate": sorted(ablate)})
                    calls += len(rec["raw_outputs"])
                    model_calls += rec["model_calls"]
                    records.append(rec)
            if (n + 1) % 10 == 0:
                print(f"{name}: {n + 1}/{len(pairs)} scenarios, {time.perf_counter() - t0:.0f}s, "
                      f"{model_calls} model calls", flush=True)
        elapsed = time.perf_counter() - t0
        (exp_dir / f"{name}.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records))
        entry = {"proposer": model_id, "records": len(records), "proposer_calls": calls,
                 "model_calls_this_run": model_calls, "seconds": round(elapsed, 1),
                 "semantic_digest": h.hexdigest()}
        prev = meta["runs"].get(name)
        if args.offline and prev:
            prev["offline_replay_matches"] = prev["semantic_digest"] == entry["semantic_digest"]
            entry = prev
        meta["runs"][name] = entry
        print(name, json.dumps(entry), flush=True)
        meta_path.write_text(json.dumps(meta, indent=1) + "\n")
        proposer = None


if __name__ == "__main__":
    main()
