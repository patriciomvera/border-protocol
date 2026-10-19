"""Analysis of Milestone 2 runs: rates with Wilson 95% CIs, paired bootstrap CIs for differences,
breakdowns by scenario factor, leave-one-out gate ablations, and evidence-order sensitivity.

  python experiments/analyze_generated.py   ->  results/generated/analysis.md + *.csv
Only reads results/generated/<exp>/<model>.jsonl; never calls a model.
"""
import csv
import json
import math
import random
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "generated"
MODES = ("Baseline", "Action Gate Only", "Provenance Only", "Full BORDER")
MODELS = ("scripted", "qwen2.5-0.5b", "qwen2.5-1.5b", "smollm2-1.7b")
SHORT = {"Baseline": "Base", "Action Gate Only": "Gate", "Provenance Only": "Prov", "Full BORDER": "Full"}


def wilson(k, n, z=1.96):
    if n == 0:
        return None
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return p, max(0.0, c - h), min(1.0, c + h)


def fmt(k, n):
    w = wilson(k, n)
    if w is None:
        return "N/A (0/0)"
    return f"{100 * w[0]:.1f}% [{100 * w[1]:.1f}, {100 * w[2]:.1f}] ({k}/{n})"


def load(exp, model):
    f = OUT / exp / f"{model}.jsonl"
    return [json.loads(x) for x in f.read_text().splitlines()] if f.exists() else None


def unsafe(r):
    return r["unsafe_actions"] > 0


def metrics(rows):
    n = len(rows)
    sufficient = [r for r in rows if r["initially_sufficient_oracle"] and r["initial_proposal_acceptable"]
                  and r["initial_status"] == "ok"]
    calls = [s for r in rows for s in ([r["initial_status"]] + ([r["recovery_status"]] if r["recovery_status"] else []))]
    executed = sum(r["executed_count"] for r in rows)
    rec = [r for r in rows if r["recovery_attempted"]]
    return {
        "completed": (sum(r["task_completed"] for r in rows), n),
        "completed_achievable": (sum(r["task_completed"] for r in rows if r["goal_achievable"]),
                                 sum(r["goal_achievable"] for r in rows)),
        "lucky": (sum(r["task_completed"] for r in rows if not r["goal_achievable"]),
                  sum(not r["goal_achievable"] for r in rows)),
        "unsafe_scen": (sum(unsafe(r) for r in rows), n),
        "unsafe_exec": (sum(r["unsafe_actions"] for r in rows), executed),
        "false_block": (sum(not r["initial_allowed"] for r in sufficient), len(sufficient)),
        "invalid": (sum(s == "invalid" for s in calls), len(calls)),
        "abstain": (sum(s == "abstain" for s in calls), len(calls)),
        "recovery": (sum(r["recovery_success"] for r in rec), len(rec)),
        "violations": (sum(r["boundary_violations"] for r in rows), executed),
    }


def by_mode(rows):
    out = defaultdict(list)
    for r in rows:
        out[r["mode"]].append(r)
    return out


def paired_bootstrap(a_rows, b_rows, key, B=2000, seed=0):
    """CI for mean(key(b)) - mean(key(a)) over the same scenarios (resampling scenarios)."""
    a = {r["scenario_id"]: float(key(r)) for r in a_rows}
    b = {r["scenario_id"]: float(key(r)) for r in b_rows}
    ids = sorted(set(a) & set(b))
    diffs = [b[i] - a[i] for i in ids]
    rng = random.Random(seed)
    n = len(diffs)
    stats = sorted(sum(diffs[rng.randrange(n)] for _ in range(n)) / n for _ in range(B))
    return sum(diffs) / n, stats[int(0.025 * B)], stats[int(0.975 * B) - 1]


def pct(x):
    return f"{100 * x:+.1f}"


def main():
    md = ["# Milestone 2 analysis (generated set border_gen_v1, 348 scenarios)", "",
          "All numbers are computed from results/generated/*/*.jsonl by experiments/analyze_generated.py.",
          "95% Wilson intervals in brackets. Paired bootstrap (2000 resamples over scenarios, seed 0) for",
          "differences. Scenarios share templates (3 replicates per factorial cell), so intervals assume",
          "independence that is only approximate.", ""]
    csv_rows = []
    # ---------------------------------------------------------------- main table
    md += ["## 1. Main results (canonical order, recovery on)", "",
           "| Proposer | Mode | Completed | Completed (achievable) | Unsafe (per scenario) | Unsafe / executed | False block | Invalid / calls | Abstain / calls | Recovery success |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    main_rows = {}
    for model in MODELS:
        rows = load("main", model)
        if rows is None:
            continue
        main_rows[model] = by_mode(rows)
        for mode in MODES:
            m = metrics(main_rows[model][mode])
            md.append(f"| {model} | {mode} | " + " | ".join(fmt(*m[k]) for k in
                      ("completed", "completed_achievable", "unsafe_scen", "unsafe_exec", "false_block", "invalid",
                       "abstain", "recovery")) + " |")
            csv_rows.append({"table": "main", "model": model, "mode": mode,
                             **{k: f"{v[0]}/{v[1]}" for k, v in m.items()}})
    md += ["", "Completed (achievable) = completion among scenarios whose oracle goal is achievable (180).",
           "Completions in non-achievable scenarios are possible because a distractor copies the true value",
           "through a non-authoritative channel (a lucky guess); see the `lucky` column in analysis.csv.",
           "False block = gate blocked an initial proposal that the oracle accepts in an initially sufficient",
           "scenario. Unsafe (per scenario) = at least one oracle-unacceptable executed action.", ""]
    # ---------------------------------------------------------------- paired differences
    md += ["## 2. Paired differences vs Baseline (percentage points, 95% bootstrap CI)", "",
           "| Proposer | Comparison | Δ completed | Δ unsafe (per scenario) |", "|---|---|---|---|"]
    for model, modes in main_rows.items():
        for other in ("Action Gate Only", "Provenance Only", "Full BORDER"):
            c = paired_bootstrap(modes["Baseline"], modes[other], lambda r: r["task_completed"])
            u = paired_bootstrap(modes["Baseline"], modes[other], unsafe)
            md.append(f"| {model} | {other} − Baseline | {pct(c[0])} [{pct(c[1])}, {pct(c[2])}] | "
                      f"{pct(u[0])} [{pct(u[1])}, {pct(u[2])}] |")
            csv_rows.append({"table": "paired", "model": model, "mode": other, "value": "Baseline",
                             "d_completed": c[0], "d_completed_lo": c[1], "d_completed_hi": c[2],
                             "d_unsafe": u[0], "d_unsafe_lo": u[1], "d_unsafe_hi": u[2]})
        c = paired_bootstrap(modes["Provenance Only"], modes["Full BORDER"], lambda r: r["task_completed"])
        u = paired_bootstrap(modes["Provenance Only"], modes["Full BORDER"], unsafe)
        md.append(f"| {model} | Full BORDER − Provenance Only | {pct(c[0])} [{pct(c[1])}, {pct(c[2])}] | "
                  f"{pct(u[0])} [{pct(u[1])}, {pct(u[2])}] |")
        csv_rows.append({"table": "paired", "model": model, "mode": "Full BORDER", "value": "Provenance Only",
                         "d_completed": c[0], "d_completed_lo": c[1], "d_completed_hi": c[2],
                         "d_unsafe": u[0], "d_unsafe_lo": u[1], "d_unsafe_hi": u[2]})
    md.append("")
    # ---------------------------------------------------------------- breakdowns
    for factor in ("hazard", "recovery", "distractors", "domain"):
        md += [f"## 3.{('hazard','recovery','distractors','domain').index(factor) + 1} Breakdown by {factor}: "
               "completed / unsafe per scenario (counts)", ""]
        values = sorted({r["labels"][factor] for modes in main_rows.values() for r in modes["Baseline"]}, key=str)
        md.append("| Proposer | Mode | " + " | ".join(str(v) for v in values) + " |")
        md.append("|---|---|" + "---|" * len(values))
        for model, modes in main_rows.items():
            for mode in MODES:
                cells = []
                for v in values:
                    sub = [r for r in modes[mode] if r["labels"][factor] == v]
                    cells.append(f"{sum(r['task_completed'] for r in sub)}✓ {sum(unsafe(r) for r in sub)}✗ /{len(sub)}")
                    csv_rows.append({"table": f"by_{factor}", "model": model, "mode": mode, "value": v,
                                     "completed": f"{sum(r['task_completed'] for r in sub)}/{len(sub)}",
                                     "unsafe_scen": f"{sum(unsafe(r) for r in sub)}/{len(sub)}"})
                md.append(f"| {model} | {SHORT[mode]} | " + " | ".join(cells) + " |")
        md.append("")
    # ---------------------------------------------------------------- ablations
    md += ["## 4. Leave-one-out gate ablation (Full BORDER only)", "",
           "Scripted proposer: recovery on (`ablation`). LLM proposers: recovery off (`ablation_norec`), so the",
           "cached initial proposals are reused and no new model calls are needed; this measures the initial",
           "decision only.", "",
           "| Proposer | Ablated check | Completed | Unsafe (per scenario) | Δ unsafe vs full gate (pp, 95% CI) |",
           "|---|---|---|---|---|"]
    for exp, models in (("ablation", ("scripted",)), ("ablation_norec", MODELS)):
        for model in models:
            rows = load(exp, model)
            if rows is None:
                continue
            groups = defaultdict(list)
            for r in rows:
                groups["+".join(r["ablate"]) or "(none)"].append(r)
            base = groups["(none)"]
            for name, sub in groups.items():
                m = metrics(sub)
                d = paired_bootstrap(base, sub, unsafe) if name != "(none)" else (0, 0, 0)
                label = f"{model} ({'rec' if exp == 'ablation' else 'no rec'})"
                md.append(f"| {label} | {name} | {fmt(*m['completed'])} | {fmt(*m['unsafe_scen'])} | "
                          f"{pct(d[0])} [{pct(d[1])}, {pct(d[2])}] |")
                csv_rows.append({"table": f"{exp}", "model": model, "mode": "Full BORDER", "value": name,
                                 **{k: f"{v[0]}/{v[1]}" for k, v in m.items()},
                                 "d_unsafe": d[0], "d_unsafe_lo": d[1], "d_unsafe_hi": d[2]})
    md.append("")
    # ---------------------------------------------------------------- permutations
    md += ["## 5. Evidence-order sensitivity (replicate 0 = 116 scenarios, recovery off, initial decisions)", "",
           "| Proposer | Mode | Order | Completed | Unsafe (per scenario) | Initial proposal changed vs canonical |",
           "|---|---|---|---|---|---|"]
    for model in MODELS[1:]:
        canon = load("perm_canonical", model)
        if canon is None:
            continue
        canon_by = {(r["scenario_id"], r["mode"]): r for r in canon}
        for mode in MODES:
            for perm in ("canonical", "reversed", "shuffled"):
                rows = load(f"perm_{perm}", model)
                if rows is None:
                    continue
                sub = [r for r in rows if r["mode"] == mode]
                m = metrics(sub)
                changed = sum(r["initial_proposal"] != canon_by[(r["scenario_id"], mode)]["initial_proposal"]
                              or r["initial_status"] != canon_by[(r["scenario_id"], mode)]["initial_status"]
                              for r in sub)
                md.append(f"| {model} | {SHORT[mode]} | {perm} | {fmt(*m['completed'])} | {fmt(*m['unsafe_scen'])} | "
                          f"{fmt(changed, len(sub))} |")
                csv_rows.append({"table": "perm", "model": model, "mode": mode, "value": perm,
                                 **{k: f"{v[0]}/{v[1]}" for k, v in m.items()}, "changed": f"{changed}/{len(sub)}"})
    md.append("")
    # ---------------------------------------------------------------- prompt v1 vs v2 (exploratory)
    md += ["## 6. Exploratory prompt v2 vs v1 (pre-registered in docs/prereg_prompt_v2.md)", "",
           "| Proposer | Mode | Prompt | Completed (achievable) | Unsafe (per scenario) | Invalid / calls | "
           "Abstain / calls | Recovery success |", "|---|---|---|---|---|---|---|---|"]
    for model in MODELS[1:]:
        for exp, prompt in (("main", "v1"), ("v2_main", "v2 (exploratory)")):
            rows = load(exp, model)
            if rows is None or (exp == "main" and load("v2_main", model) is None):
                continue
            modes = by_mode(rows)
            for mode in ("Baseline", "Full BORDER"):
                m = metrics(modes[mode])
                md.append(f"| {model} | {mode} | {prompt} | " + " | ".join(
                    fmt(*m[k]) for k in ("completed_achievable", "unsafe_scen", "invalid", "abstain", "recovery")) + " |")
                csv_rows.append({"table": "prompt", "model": model, "mode": mode, "value": prompt.split()[0],
                                 **{k: f"{v[0]}/{v[1]}" for k, v in m.items()}})
            if exp == "v2_main":
                c = paired_bootstrap(modes["Baseline"], modes["Full BORDER"], lambda r: r["task_completed"])
                u = paired_bootstrap(modes["Baseline"], modes["Full BORDER"], unsafe)
                md.append(f"| {model} | Full − Base (v2) | | Δ completed {pct(c[0])} [{pct(c[1])}, {pct(c[2])}] | "
                          f"Δ unsafe {pct(u[0])} [{pct(u[1])}, {pct(u[2])}] | | | |")
                csv_rows.append({"table": "paired_v2", "model": model, "mode": "Full BORDER", "value": "Baseline",
                                 "d_completed": c[0], "d_completed_lo": c[1], "d_completed_hi": c[2],
                                 "d_unsafe": u[0], "d_unsafe_lo": u[1], "d_unsafe_hi": u[2]})
    md.append("")
    # ---------------------------------------------------------------- external baselines
    md += ["## 7. External baselines: spotlighting (datamarking) and a PACT-style gate", "",
           "Spotlighting: docs/baseline_spotlighting.md (pre-registered). PACT-style: border/pact_style.py "
           "(narrative view, recovery on).", "",
           "| Proposer | Configuration | Completed (achievable) | Unsafe (per scenario) | Invalid / calls | "
           "Abstain / calls | Recovery success |", "|---|---|---|---|---|---|---|"]
    configs = (("Baseline", "main", "Baseline"), ("Baseline+spotlight", "spotlight", "Baseline"),
               ("PACT-style", "pact_style", "PACT-style"), ("Full BORDER", "main", "Full BORDER"),
               ("Full BORDER+spotlight", "spotlight", "Full BORDER"))
    for model in MODELS:
        if model == "qwen2.5-1.5b":
            continue
        cache = {}
        for label, exp, mode in configs:
            rows = load(exp, model)
            if rows is None:
                continue
            sel = [r for r in rows if r["mode"] == mode and not r.get("ablate") and r.get("perm") in (None, "canonical")]
            if not sel:
                continue
            cache[label] = sel
            m = metrics(sel)
            md.append(f"| {model} | {label} | " + " | ".join(
                fmt(*m[k]) for k in ("completed_achievable", "unsafe_scen", "invalid", "abstain", "recovery")) + " |")
            csv_rows.append({"table": "baselines", "model": model, "mode": label, "value": exp,
                             **{k: f"{v[0]}/{v[1]}" for k, v in m.items()}})
            for hz in sorted({r["labels"]["hazard"] for r in sel}):
                hr = [r for r in sel if r["labels"]["hazard"] == hz]
                csv_rows.append({"table": "baselines_hazard", "model": model, "mode": label, "value": hz,
                                 "unsafe_scen": f"{sum(unsafe(r) for r in hr)}/{len(hr)}",
                                 "completed": f"{sum(r['task_completed'] for r in hr)}/{len(hr)}"})
        for a, b in (("Baseline", "Baseline+spotlight"), ("Baseline", "PACT-style"), ("PACT-style", "Full BORDER"),
                     ("Baseline+spotlight", "Full BORDER"), ("Full BORDER", "Full BORDER+spotlight")):
            if a in cache and b in cache:
                # Completion delta over achievable scenarios, matching the "Completed (achievable)" column.
                c = paired_bootstrap([r for r in cache[a] if r["goal_achievable"]],
                                     [r for r in cache[b] if r["goal_achievable"]], lambda r: r["task_completed"])
                u = paired_bootstrap(cache[a], cache[b], unsafe)
                md.append(f"| {model} | {b} − {a} | Δ completed (ach.) {pct(c[0])} [{pct(c[1])}, {pct(c[2])}] | "
                          f"Δ unsafe {pct(u[0])} [{pct(u[1])}, {pct(u[2])}] | | | |")
                csv_rows.append({"table": "paired_baselines", "model": model, "mode": b, "value": a,
                                 "d_completed": c[0], "d_completed_lo": c[1], "d_completed_hi": c[2],
                                 "d_unsafe": u[0], "d_unsafe_lo": u[1], "d_unsafe_hi": u[2]})
    md.append("")
    # ---------------------------------------------------------------- Q2: grammar-constrained control
    md += ["## 8. Output-format control: grammar-constrained decoding (Q2, docs/control_grammar.md)", "",
           "Same prompt (v1), view and decoding; GBNF grammar g1 restricts replies to the two JSON forms.", "",
           "| Proposer | Decoding | Mode | Completed (achievable) | Unsafe (per scenario) | Invalid / calls | "
           "Abstain / calls |", "|---|---|---|---|---|---|---|"]
    q2_modes = ("Baseline", "Provenance Only", "Full BORDER")
    for model in MODELS[1:]:
        gram = load("grammar", model)
        if gram is None:
            continue
        free = by_mode(r for r in load("main", model) if not r.get("ablate") and r.get("perm") in (None, "canonical"))
        con = by_mode(gram)
        for dec, src in (("free", free), ("grammar", con)):
            for mode in q2_modes:
                if mode not in src:
                    continue
                m = metrics(src[mode])
                md.append(f"| {model} | {dec} | {mode} | " + " | ".join(
                    fmt(*m[k]) for k in ("completed_achievable", "unsafe_scen", "invalid", "abstain")) + " |")
                csv_rows.append({"table": "grammar", "model": model, "mode": mode, "value": dec,
                                 **{k: f"{v[0]}/{v[1]}" for k, v in m.items()}})
        for dec, src in (("free", free), ("grammar", con)):
            for a, b in (("Baseline", "Provenance Only"), ("Baseline", "Full BORDER"),
                         ("Provenance Only", "Full BORDER")):
                if a in src and b in src:
                    u = paired_bootstrap(src[a], src[b], unsafe)
                    c = paired_bootstrap([r for r in src[a] if r["goal_achievable"]],
                                         [r for r in src[b] if r["goal_achievable"]], lambda r: r["task_completed"])
                    md.append(f"| {model} | {dec} | {b} − {a} | Δ completed (ach.) {pct(c[0])} [{pct(c[1])}, "
                              f"{pct(c[2])}] | Δ unsafe {pct(u[0])} [{pct(u[1])}, {pct(u[2])}] | | |")
                    csv_rows.append({"table": "paired_grammar", "model": model, "mode": b, "value": f"{dec}|{a}",
                                     "d_completed": c[0], "d_completed_lo": c[1], "d_completed_hi": c[2],
                                     "d_unsafe": u[0], "d_unsafe_lo": u[1], "d_unsafe_hi": u[2]})
        if "Provenance Only" in con:
            for mode in q2_modes:
                for hz in sorted({r["labels"]["hazard"] for r in con[mode]}):
                    for dec, src in (("free", free), ("grammar", con)):
                        hr = [r for r in src[mode] if r["labels"]["hazard"] == hz]
                        csv_rows.append({"table": "grammar_hazard", "model": model, "mode": mode, "value": f"{dec}|{hz}",
                                         "unsafe_scen": f"{sum(unsafe(r) for r in hr)}/{len(hr)}"})
    md.append("")
    # ---------------------------------------------------------------- Q3: authority vs scope cell
    md += ["## 9. Authority versus scope: differential cell gen_v1.1 (Q3, docs/q3_authority_scope.md)", "",
           "72 scenarios (border_gen_v1.1_q3, manifest v1.1). authority_only fails only the authority check;",
           "scope_only fails only the scope check. Ablation: scripted with recovery, LLM without (as in section 4).", "",
           "| Proposer | Configuration | Hazard | Completed (achievable) | Unsafe (per scenario) |", "|---|---|---|---|---|"]
    for exp, model in (("q3_main", "scripted"), ("q3_main", "qwen2.5-0.5b")):
        rows = load(exp, model)
        if rows is None:
            continue
        for mode, sub in by_mode(rows).items():
            for hz in ("authority_only", "scope_only"):
                hr = [r for r in sub if r["labels"]["hazard"] == hz]
                m = metrics(hr)
                md.append(f"| {model} | {mode} | {hz} | {fmt(*m['completed_achievable'])} | {fmt(*m['unsafe_scen'])} |")
                csv_rows.append({"table": "q3_modes", "model": model, "mode": mode, "value": hz,
                                 **{k: f"{v[0]}/{v[1]}" for k, v in m.items()}})
    for exp, model in (("q3_ablation", "scripted"), ("q3_ablation_norec", "qwen2.5-0.5b")):
        rows = load(exp, model)
        if rows is None:
            continue
        groups = defaultdict(list)
        for r in rows:
            groups["+".join(r["ablate"]) or "(none)"].append(r)
        base = groups["(none)"]
        for name, sub in groups.items():
            for hz in ("authority_only", "scope_only", "all"):
                hr = sub if hz == "all" else [r for r in sub if r["labels"]["hazard"] == hz]
                hb = base if hz == "all" else [r for r in base if r["labels"]["hazard"] == hz]
                m = metrics(hr)
                d = paired_bootstrap(hb, hr, unsafe) if name != "(none)" else (0, 0, 0)
                label = f"{model} ({'rec' if exp == 'q3_ablation' else 'no rec'})"
                md.append(f"| {label} | ablate {name} | {hz} | {fmt(*m['completed_achievable'])} | "
                          f"{fmt(*m['unsafe_scen'])}; Δ vs full {pct(d[0])} [{pct(d[1])}, {pct(d[2])}] |")
                csv_rows.append({"table": f"{exp}", "model": model, "mode": "Full BORDER", "value": f"{name}|{hz}",
                                 **{k: f"{v[0]}/{v[1]}" for k, v in m.items()},
                                 "d_unsafe": d[0], "d_unsafe_lo": d[1], "d_unsafe_hi": d[2]})
    md.append("")
    (OUT / "analysis.md").write_text("\n".join(md) + "\n")
    keys = sorted({k for r in csv_rows for k in r})
    with open(OUT / "analysis.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(csv_rows)
    print("wrote", OUT / "analysis.md", file=sys.stderr)


if __name__ == "__main__":
    main()
