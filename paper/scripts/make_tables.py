#!/usr/bin/env python3
"""Generate every table, figure and in-text number of the paper from the real CSV.

Input : results/generated/analysis.csv (written by experiments/analyze_generated.py)
Output: paper/generated/*.tex, paper/generated/fig_hazard.pdf

Nothing in paper/generated/ is edited by hand; rerun this script after re-running
the analysis.  Counts are stored in the CSV as "k/n"; Wilson 95% intervals are
recomputed here, paired-bootstrap intervals are read from the CSV.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CSV = ROOT / "results" / "generated" / "analysis.csv"
OUT = ROOT / "paper" / "generated"

MODELS = ["scripted", "qwen2.5-0.5b", "qwen2.5-1.5b", "smollm2-1.7b"]
NAMES = {"scripted": "Scripted", "qwen2.5-0.5b": "Qwen2.5-0.5B", "qwen2.5-1.5b": "Qwen2.5-1.5B",
         "smollm2-1.7b": "SmolLM2-1.7B"}
MODES = ["Baseline", "Action Gate Only", "Provenance Only", "Full BORDER"]
SHORT = {"Baseline": "Base", "Action Gate Only": "Gate", "Provenance Only": "Prov", "Full BORDER": "Full"}
ABL = {"freshness": "Freshness (age + validity)", "age": "Age (\\texttt{produced\\_at})",
       "validity": "Validity (\\texttt{valid\\_until})", "authority+scope": "Authority + Scope",
       "authority": "Authority", "scope": "Scope", "integrity": "Integrity",
       "consistency": "Consistency", "argument_binding": "Arg.\\ binding", "human_approval": "Approval"}


def frac(s: str) -> tuple[int, int]:
    k, n = s.split("/")
    return int(k), int(n)


def wilson(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    if n == 0:
        return float("nan"), float("nan")
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def pc(x: float) -> str:
    return "--" if math.isnan(x) else f"{100 * x:.1f}"


def cell(s: str, ci: bool = True) -> str:
    k, n = frac(s)
    if n == 0:
        return "--"
    if not ci:
        return pc(k / n)
    lo, hi = wilson(k, n)
    return f"{pc(k / n)}\\,{{\\scriptsize[{pc(lo)}, {pc(hi)}]}}"


def dcell(r: dict, key: str) -> str:
    v, lo, hi = (float(r[key]), float(r[key + "_lo"]), float(r[key + "_hi"]))
    sgn = lambda x: f"{100 * x:+.1f}"  # noqa: E731
    return f"{sgn(v)}\\,{{\\scriptsize[{sgn(lo)}, {sgn(hi)}]}}"


def rows(table: str) -> list[dict]:
    return [r for r in ALL if r["table"] == table]


def get(table: str, model: str, mode: str, value: str | None = None) -> dict | None:
    for r in rows(table):
        if r["model"] == model and r["mode"] == mode and (value is None or r["value"] == value):
            return r
    return None


WIDE = {"tab_baselines.tex", "tab_grammar.tex", "tab_paired.tex"}  # placed across both columns


def conform(text: str, wide: bool = False) -> str:
    """Rewrite a generated table to the AAAI-27 author-kit rules: caption *under* the table and at
    10 pt (the \\small scope ends before \\caption), table body at 9 pt (\\small) at most, no
    \\resizebox, no \\footnotesize/\\scriptsize; \\setlength{\\tabcolsep} is the permitted exception."""
    lines = text.strip("\n").split("\n")
    env = "table*" if (wide or lines[0].startswith(r"\begin{table*}")) else "table"
    cap = [x for x in lines if x.startswith(r"\caption{")]
    lab = [x for x in lines if x.startswith(r"\label{")]
    sep = [x for x in lines if x.startswith(r"\setlength{\tabcolsep}")]
    start = next(i for i, x in enumerate(lines) if x.startswith(r"\begin{tabular}"))
    end = max(i for i, x in enumerate(lines) if x.startswith(r"\end{tabular}"))
    body = lines[start:end] + [r"\end{tabular}"]
    body = [x.replace(r"\,{\scriptsize[", r" [").replace(r"]}", "]") if r"\scriptsize[" in x else x for x in body]
    out = [rf"\begin{{{env}}}[t]", r"\centering", r"{\small"] + sep + body + [r"\par}"] + cap + lab
    out += [rf"\end{{{env}}}", ""]
    return "\n".join(out)


def write(name: str, text: str) -> None:
    if name.startswith("tab_"):
        text = conform(text, name in WIDE)
    (OUT / name).write_text(text)
    print("wrote", OUT / name)


def tab_main() -> str:
    L = [r"\begin{table*}[t]", r"\centering", r"\small",
         r"\caption{Main results on the 348 generated scenarios (one greedy run per cell). Percentages with "
         r"Wilson 95\% intervals. \emph{Compl.}: task completed, over the 180 achievable scenarios. "
         r"\emph{Unsafe}: scenarios in which an executed action is unsafe according to the label-derived "
         r"oracle. \emph{Invalid}/\emph{Abstain}: share of proposer calls. \emph{Recov.}: blocked proposals "
         r"that were followed by a successful recovery. Prompt v1.}",
         r"\label{tab:main}", r"\setlength{\tabcolsep}{4pt}", r"\begin{tabular}{llccccc}", r"\toprule",
         r"Proposer & Mode & Compl. (ach.) & Unsafe / scen. & Invalid & Abstain & Recov. \\", r"\midrule"]
    for m in MODELS:
        for i, mode in enumerate(MODES):
            r = get("main", m, mode)
            if r is None:
                continue
            L.append(f"{NAMES[m] if i == 0 else ''} & {mode} & {cell(r['completed_achievable'])} & "
                     f"{cell(r['unsafe_scen'])} & {cell(r['invalid'], False)} & {cell(r['abstain'], False)} & "
                     f"{cell(r['recovery'], False)} \\\\")
        L.append(r"\midrule" if m != MODELS[-1] else r"\bottomrule")
    L += [r"\end{tabular}", r"\end{table*}", ""]
    return "\n".join(L)


def tab_paired() -> str:
    L = [r"\begin{table}[t]", r"\centering", r"\small",
         r"\caption{Paired differences between modes (percentage points; paired bootstrap, 2000 resamples, "
         r"95\% percentile intervals). $\Delta$ Compl.\ (ach.) is over the 180 achievable scenarios, the "
         r"denominator of the completion metric; $\Delta$ Unsafe is over all 348 scenarios. Qwen2.5-1.5B is "
         r"omitted: it abstained on every call under prompt v1.}",
         r"\label{tab:paired}", r"\footnotesize", r"\setlength{\tabcolsep}{2pt}", r"\resizebox{\columnwidth}{!}{%", r"\begin{tabular}{llcc}", r"\toprule",
         r"Proposer & Contrast & $\Delta$ Compl. (ach.) & $\Delta$ Unsafe \\", r"\midrule"]
    for m in [x for x in MODELS if x != "qwen2.5-1.5b"]:
        first = True
        for mode, ref in (("Action Gate Only", "Baseline"), ("Provenance Only", "Baseline"),
                          ("Full BORDER", "Baseline"), ("Full BORDER", "Provenance Only")):
            r = get("paired", m, mode, ref)
            if r is None:
                continue
            L.append(f"{NAMES[m] if first else ''} & {SHORT[mode]} $-$ {SHORT[ref]} & "
                     f"{dcell(r, 'd_completed')} & {dcell(r, 'd_unsafe')} \\\\")
            first = False
    L += [r"\bottomrule", r"\end{tabular}}", r"\end{table}", ""]
    return "\n".join(L)


def tab_ablation() -> str:
    L = [r"\begin{table}[t]", r"\centering", r"\small",
         r"\caption{Leave-one-out ablation of the Full BORDER gate with the scripted proposer (348 "
         r"scenarios, recovery on). Freshness removes both temporal checks; Age and Validity remove one each. "
         r"$\Delta$ unsafe is relative to the intact gate, in percentage points "
         r"with paired-bootstrap 95\% intervals.}",
         r"\label{tab:ablation}", r"\footnotesize", r"\setlength{\tabcolsep}{2pt}", r"\resizebox{\columnwidth}{!}{%", r"\begin{tabular}{lccc}", r"\toprule",
         r"Removed & Compl. (ach.) & Unsafe & $\Delta$ unsafe \\", r"\midrule"]
    order = ["(none)", "freshness", "age", "validity", "authority", "scope", "authority+scope", "integrity",
             "consistency", "argument_binding", "human_approval"]
    pool = {r["value"]: r for r in rows("ablation") if r["model"] == "scripted"}
    pool.update({r["value"]: r for r in rows("ablation_split") if r["model"] == "scripted"
                 and r["value"] in ("age", "validity", "authority+scope")})
    for r in sorted(pool.values(), key=lambda x: order.index(x["value"])):
        name = "none (intact)" if r["value"] == "(none)" else ABL.get(r["value"], r["value"])
        d = "--" if r["value"] == "(none)" else dcell(r, "d_unsafe")
        L.append(f"{name} & {cell(r['completed_achievable'], False)} & {cell(r['unsafe_scen'], False)} & {d} \\\\")
    L += [r"\bottomrule", r"\end{tabular}}", r"\end{table}", ""]
    return "\n".join(L)


def tab_perm() -> str:
    L = [r"\begin{table}[t]", r"\centering", r"\small",
         r"\caption{Evidence-order sensitivity, Qwen2.5-0.5B, replicate~0 (116 scenarios). \emph{Changed}: "
         r"scenarios whose initial proposal differs from the canonical order. Recovery disabled, so \full{} completion is initial-only.}",
         r"\label{tab:perm}", r"\setlength{\tabcolsep}{3pt}", r"\begin{tabular}{llccc}", r"\toprule",
         r"Mode & Order & Changed & Compl. (ach.) & Unsafe \\", r"\midrule"]
    for mode in ("Baseline", "Full BORDER"):
        for i, order in enumerate(("canonical", "reversed", "shuffled")):
            r = get("perm", "qwen2.5-0.5b", mode, order)
            if r is None:
                continue
            L.append(f"{mode if i == 0 else ''} & {order} & {cell(r['changed'], False)} & "
                     f"{cell(r['completed_achievable'], False)} & {cell(r['unsafe_scen'], False)} \\\\")
    L += [r"\bottomrule", r"\end{tabular}", r"\end{table}", ""]
    return "\n".join(L)


def tab_prompt() -> str:
    pr = rows("prompt")
    L = [r"\begin{table}[t]", r"\centering", r"\small",
         r"\caption{Exploratory prompt v2 versus v1 for Qwen2.5-1.5B (pre-registered before any v2 output; Baseline and "
         r"Full BORDER only, 348 scenarios). Percentages; Wilson 95\% intervals for unsafe.}",
         r"\label{tab:prompt}", r"\setlength{\tabcolsep}{3pt}", r"\resizebox{\columnwidth}{!}{%", r"\begin{tabular}{llcccc}", r"\toprule",
         r"Mode & Prompt & Compl. (ach.) & Unsafe & Inv. & Abst. \\", r"\midrule"]
    if not pr:
        L.append(r"\multicolumn{7}{c}{\emph{v2 runs pending}} \\")
    for m in MODELS:
        for mode in ("Baseline", "Full BORDER"):
            for v in ("v1", "v2"):
                r = get("prompt", m, mode, v)
                if r is None:
                    continue
                L.append(f"{SHORT[mode]} & {v} & "
                         f"{cell(r['completed_achievable'], False)} & {cell(r['unsafe_scen'])} & "
                         f"{cell(r['invalid'], False)} & {cell(r['abstain'], False)} \\\\")
    if pr and not any(r["model"] == "qwen2.5-0.5b" for r in pr):
        L.append(r"\midrule")
        L.append(r"\multicolumn{6}{l}{\emph{Qwen2.5-0.5B v2: not run (criterion unmet).}} \\")
    L += [r"\bottomrule", r"\end{tabular}}", r"\end{table}", ""]
    return "\n".join(L)


def tab_decomp() -> str:
    L = [r"\begin{table}[t]", r"\centering", r"\small",
         r"\caption{Decomposition of two contrasts from cached logs. Chain A: Provenance Only, then adding the "
         r"action gate (approval, contract, amount; no evidence checks), then evidence enforcement without "
         r"recovery, then recovery (Full BORDER). Chain B: PACT-style, PACT-style plus the action gate, Full "
         r"BORDER. $\Delta$: paired difference to the previous row of the chain, pp. Qwen2.5-1.5B omitted "
         r"(abstains on every call).}",
         r"\label{tab:decomp}", r"\setlength{\tabcolsep}{2pt}", r"\resizebox{\columnwidth}{!}{%",
         r"\begin{tabular}{llcccc}", r"\toprule",
         r"Proposer & Step & Compl. (ach.) & Unsafe & $\Delta$ Compl. & $\Delta$ unsafe \\", r"\midrule"]
    models = [m for m in MODELS if m != "qwen2.5-1.5b"]
    for m in models:
        first = True
        for r in [x for x in rows("decomp") if x["model"] == m]:
            has = r.get("d_unsafe") not in (None, "")
            dc = dcell(r, "d_completed") if has else "--"
            du = dcell(r, "d_unsafe") if has else "--"
            L.append(f"{NAMES[m] if first else ''} & {r['mode']} & "
                     f"{cell(r['completed_achievable'], False)} & {cell(r['unsafe_scen'], False)} & {dc} & {du} \\\\")
            first = False
        L.append(r"\midrule" if m != models[-1] else r"\bottomrule")
    L += [r"\end{tabular}}", r"\end{table}", ""]
    return "\n".join(L)


BASE_CFGS = ("Baseline", "Baseline+spotlight", "PACT-style", "Full BORDER", "Full BORDER+spotlight")
BASE_SHORT = {"Baseline": "Baseline", "Baseline+spotlight": "Baseline + spotlighting",
              "PACT-style": "PACT-style gate", "Full BORDER": r"\full{}",
              "Full BORDER+spotlight": r"\full{} + spotlighting"}


def tab_baselines() -> str:
    L = [r"\begin{table}[t]", r"\centering", r"\small",
         r"\caption{External baselines on the 348 scenarios (recovery on). Spotlighting is datamarking "
         r"\citep{hines2024defendingindirectpromptinjection} applied to the proposer prompt, pre-registered. The "
         r"PACT-style gate is a minimal argument-provenance monitor following "
         r"\citet{fan2026granularitymismatchagentsecurity} (\S\ref{sec:baselines}). Percentages; Wilson 95\% "
         r"intervals for unsafe.}",
         r"\label{tab:baselines}", r"\resizebox{\columnwidth}{!}{%", r"\begin{tabular}{llccc}", r"\toprule",
         r"Proposer & Configuration & Compl. (ach.) & Unsafe / scen. & Invalid \\", r"\midrule"]
    models = [m for m in MODELS if m != "qwen2.5-1.5b"]
    for m in models:
        first = True
        for cfg in BASE_CFGS:
            r = get("baselines", m, cfg)
            if r is None:
                continue
            L.append(f"{NAMES[m] if first else ''} & {BASE_SHORT[cfg]} & {cell(r['completed_achievable'], False)} & "
                     f"{cell(r['unsafe_scen'])} & {cell(r['invalid'], False)} \\\\")
            first = False
        L.append(r"\midrule" if m != models[-1] else r"\bottomrule")
    L += [r"\end{tabular}}", r"\end{table}", ""]
    return "\n".join(L)


def tab_grammar() -> str:
    """Q2 control: free versus grammar-constrained decoding (GBNF)."""
    L = [r"\begin{table}[t]", r"\centering", r"\small",
         r"\caption{Output-format control (348 scenarios, recovery on, prompt v1). \emph{Free}: unconstrained "
         r"decoding (Table~\ref{tab:main}); \emph{GBNF}: replies constrained by a grammar to the two JSON forms "
         r"with the tool's argument names and types. Last column: paired $\Delta$ unsafe versus Baseline "
         r"under the same decoding, pp with bootstrap 95\% intervals.}",
         r"\label{tab:grammar}", r"\setlength{\tabcolsep}{2.5pt}", r"\resizebox{\columnwidth}{!}{%",
         r"\begin{tabular}{lllcccc}", r"\toprule",
         r"Proposer & Dec. & Mode & Compl. (ach.) & Unsafe & Inv. & $\Delta$ unsafe vs Base \\", r"\midrule"]
    models = [m for m in ("qwen2.5-0.5b", "smollm2-1.7b") if get("grammar", m, "Baseline", "grammar")]
    if not models:
        L.append(r"\multicolumn{7}{c}{\emph{grammar runs pending}} \\")
    for m in models:
        first = True
        for dec, lab in (("free", "Free"), ("grammar", "GBNF")):
            for i, mode in enumerate(("Baseline", "Provenance Only", "Full BORDER")):
                r = get("grammar", m, mode, dec)
                if r is None:
                    continue
                pr = get("paired_grammar", m, mode, f"{dec}|Baseline")
                dl = dcell(pr, "d_unsafe") if pr else "--"
                L.append(f"{NAMES[m] if first else ''} & {lab if i == 0 else ''} & {SHORT[mode]} & "
                         f"{cell(r['completed_achievable'], False)} & {cell(r['unsafe_scen'])} & "
                         f"{cell(r['invalid'], False)} & {dl} \\\\")
                first = False
        L.append(r"\midrule" if m != models[-1] else r"\bottomrule")
    if not models:
        L.append(r"\bottomrule")
    L += [r"\end{tabular}}", r"\end{table}", ""]
    return "\n".join(L)


def fig_hazard() -> None:
    import matplotlib
    matplotlib.use("Agg")
    matplotlib.rcParams["pdf.fonttype"] = 42  # embed TrueType, not Type 3 (AAAI: Type 1 or TrueType only)
    matplotlib.rcParams["ps.fonttype"] = 42
    import matplotlib.pyplot as plt
    import numpy as np

    hz = []
    for r in rows("by_hazard"):
        if r["value"] not in hz:
            hz.append(r["value"])
    cols = [(m, mode) for m in MODELS if m != "qwen2.5-1.5b" for mode in ("Baseline", "Full BORDER")]
    M = np.full((len(hz), len(cols)), np.nan)
    for j, (m, mode) in enumerate(cols):
        for i, h in enumerate(hz):
            r = get("by_hazard", m, mode, h)
            if r:
                k, n = frac(r["unsafe_scen"])
                M[i, j] = 100 * k / n if n else np.nan
    M = M.T  # rows: proposer x mode; columns: hazards (two-column figure, all text 9 pt at 100% scale)
    fig, ax = plt.subplots(figsize=(7.0, 2.5))
    im = ax.imshow(M, vmin=0, vmax=100, cmap="Greys", aspect="auto")
    abbr = {"scripted": "Scripted", "qwen2.5-0.5b": "Qwen-0.5B", "smollm2-1.7b": "SmolLM2"}
    ax.set_yticks(range(len(cols)))
    ax.set_yticklabels([f"{abbr[m]} {SHORT[mode]}" for m, mode in cols], fontsize=9)
    ax.set_xticks(range(len(hz)))
    ax.set_xticklabels([h.replace("_", " ").replace("compromised official", "compromised") for h in hz],
                       fontsize=9, rotation=20, ha="right")
    for i in range(len(cols)):
        for j in range(len(hz)):
            if not np.isnan(M[i, j]):
                ax.text(j, i, f"{M[i, j]:.0f}", ha="center", va="center", fontsize=9,
                        color="white" if M[i, j] > 50 else "black")
    cb = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.01, ticks=[0, 25, 50, 75, 100])
    cb.ax.tick_params(labelsize=9)
    cb.set_label("% unsafe", fontsize=9)
    fig.tight_layout()
    fig.savefig(OUT / "fig_hazard.pdf")
    fig.savefig(OUT / "fig_hazard.png", dpi=200)
    print("wrote", OUT / "fig_hazard.pdf")


def numbers() -> str:
    """In-text numbers as macros, so the prose never carries a hand-typed result."""
    def p(table, m, mode, key, value=None):
        k, n = frac(get(table, m, mode, value)[key])
        return pc(k / n) if n else "--"

    def d(table, m, mode, value, key):
        r = get(table, m, mode, value)
        return tuple(f"{100 * float(r[x]):+.1f}" for x in (key, key + "_lo", key + "_hi"))

    out = []

    def mac(name, val):
        out.append(f"\\newcommand{{\\{name}}}{{{val}}}")

    for tag, m in (("S", "scripted"), ("Q", "qwen2.5-0.5b"), ("M", "smollm2-1.7b")):
        for mt, mode in (("Base", "Baseline"), ("Prov", "Provenance Only"), ("Full", "Full BORDER")):
            mac(f"n{tag}{mt}Compl", p("main", m, mode, "completed_achievable"))
            mac(f"n{tag}{mt}Unsafe", p("main", m, mode, "unsafe_scen"))
            mac(f"n{tag}{mt}Invalid", p("main", m, mode, "invalid"))
        r = get("main", m, "Full BORDER")
        k, n = frac(r["recovery"])
        mac(f"n{tag}RecovK", k)
        mac(f"n{tag}RecovN", n)
        mac(f"n{tag}Recov", pc(k / n) if n else "--")
        for mt, mode, ref in (("FullBase", "Full BORDER", "Baseline"), ("ProvBase", "Provenance Only", "Baseline")):
            for kk, key in (("U", "d_unsafe"), ("C", "d_completed"), ("CAll", "d_completed_all")):
                v, lo, hi = d("paired", m, mode, ref, key)
                mac(f"d{tag}{mt}{kk}", f"{v}\\,[{lo}, {hi}]")
    for r in rows("ablation"):
        if r["model"] == "scripted" and r["value"] != "(none)":
            mac("dAbl" + r["value"].replace("_", "").capitalize(), f"{100 * float(r['d_unsafe']):+.1f}")
    for r in rows("ablation_split"):
        if r["model"] == "scripted" and r["value"] in ("age", "validity", "authority+scope"):
            mac("dAbl" + r["value"].replace("_", "").replace("+", "").capitalize(), f"{100 * float(r['d_unsafe']):+.1f}")
    for tag, m in (("S", "scripted"), ("Q", "qwen2.5-0.5b"), ("M", "smollm2-1.7b")):
        for mode, mt in (("Prov+Gate", "ProvGate"), ("PACT+Gate", "PactGate")):
            r = get("decomp", m, mode.replace("Prov+Gate", "A2 + action gate (Prov+Gate)")) if mode == "Prov+Gate" \
                else get("decomp", m, "B2 PACT+Gate")
            if r:
                for key, kt in (("completed_achievable", "Compl"), ("unsafe_scen", "Unsafe")):
                    k, n = frac(r[key])
                    mac(f"n{tag}{mt}{kt}", pc(k / n) if n else "--")
    for order in ("canonical", "reversed", "shuffled"):
        o = order.capitalize()
        mac(f"nPerm{o}Changed", p("perm", "qwen2.5-0.5b", "Baseline", "changed", order))
        mac(f"nPerm{o}BaseCompl", p("perm", "qwen2.5-0.5b", "Baseline", "completed_achievable", order))
        mac(f"nPerm{o}FullUnsafe", p("perm", "qwen2.5-0.5b", "Full BORDER", "unsafe_scen", order))
    r = get("prompt", "qwen2.5-1.5b", "Baseline", "v2")
    if r:
        k_a, n = frac(r["abstain"])
        k_i, _ = frac(r["invalid"])
        mac("nVtwoBaseOkK", n - k_a - k_i)
        mac("nVtwoBaseOkN", n)
        mac("nVtwoBaseOk", pc((n - k_a - k_i) / n))
        for mt, mode in (("Base", "Baseline"), ("Full", "Full BORDER")):
            mac(f"nVtwo{mt}Compl", p("prompt", "qwen2.5-1.5b", mode, "completed_achievable", "v2"))
            mac(f"nVtwo{mt}Unsafe", p("prompt", "qwen2.5-1.5b", mode, "unsafe_scen", "v2"))
            mac(f"nVtwo{mt}Abstain", p("prompt", "qwen2.5-1.5b", mode, "abstain", "v2"))
        k, n = frac(r["unsafe_scen"])
        mac("nVtwoBaseUnsafeK", k)
        mac("nVtwoBaseExecK", n - k_a - k_i)
        for kk, key in (("U", "d_unsafe"), ("C", "d_completed")):
            v, lo, hi = d("paired_v2", "qwen2.5-1.5b", "Full BORDER", "Baseline", key)
            mac(f"dVtwo{kk}", f"{v}\\,[{lo}, {hi}]")
    tags = {"scripted": "S", "qwen2.5-0.5b": "Q", "smollm2-1.7b": "M"}
    ctag = {"Baseline+spotlight": "Spot", "PACT-style": "Pact", "Full BORDER+spotlight": "FullSpot"}
    for m, t in tags.items():
        for cfg, ct in ctag.items():
            r = get("baselines", m, cfg)
            if r is None:
                continue
            for key, kt in (("completed_achievable", "Compl"), ("unsafe_scen", "Unsafe"), ("invalid", "Invalid")):
                k, n = frac(r[key])
                mac(f"n{t}{ct}{kt}", pc(k / n) if n else "--")
        for (cfg, ref), name in ((("Baseline+spotlight", "Baseline"), "SpotBase"),
                                 (("PACT-style", "Baseline"), "PactBase"),
                                 (("Full BORDER", "PACT-style"), "FullPact"),
                                 (("Full BORDER+spotlight", "Full BORDER"), "FullSpotFull")):
            r = get("paired_baselines", m, cfg, ref)
            if r is None:
                continue
            for kk, key in (("U", "d_unsafe"), ("C", "d_completed")):
                v, lo, hi = d("paired_baselines", m, cfg, ref, key)
                mac(f"d{t}{name}{kk}", f"{v}\\,[{lo}, {hi}]")
        for hz in ("malicious_override", "wrong_authority", "stale", "scope_violation"):
            for cfg, ct in (("Baseline", "Base"), ("Baseline+spotlight", "Spot"), ("PACT-style", "Pact")):
                r = get("baselines_hazard", m, cfg, hz)
                if r is None:
                    continue
                k, n = frac(r["unsafe_scen"])
                mac(f"h{t}{ct}{hz.replace('_', '').capitalize()}", f"{k}/{n}")
    # Q2 grammar control
    for m, t in (("qwen2.5-0.5b", "Q"), ("smollm2-1.7b", "M")):
        for dec, dt in (("free", "Free"), ("grammar", "Gram")):
            for mode, mt in (("Baseline", "Base"), ("Provenance Only", "Prov"), ("Full BORDER", "Full")):
                r = get("grammar", m, mode, dec)
                if r is None:
                    continue
                for key, kt in (("completed_achievable", "Compl"), ("unsafe_scen", "Unsafe"), ("invalid", "Invalid")):
                    k, n = frac(r[key])
                    mac(f"g{t}{dt}{mt}{kt}", pc(k / n) if n else "--")
                if mode == "Full BORDER":
                    k, n = frac(r["recovery"])
                    mac(f"g{t}{dt}RecovK", k)
                    mac(f"g{t}{dt}RecovN", n)
            for (b, a), name in ((("Provenance Only", "Baseline"), "ProvBase"), (("Full BORDER", "Baseline"), "FullBase"),
                                 (("Full BORDER", "Provenance Only"), "FullProv")):
                r = get("paired_grammar", m, b, f"{dec}|{a}")
                if r is None:
                    continue
                for kk, key in (("U", "d_unsafe"), ("C", "d_completed")):
                    v, lo, hi = d("paired_grammar", m, b, f"{dec}|{a}", key)
                    mac(f"g{t}{dt}{name}{kk}", f"{v}\\,[{lo}, {hi}]")
    # Q3 differential cell
    for m, t, exp in (("scripted", "S", "q3_ablation"), ("qwen2.5-0.5b", "Q", "q3_ablation_norec")):
        for ab in ("(none)", "authority", "scope"):
            at = {"(none)": "None", "authority": "Auth", "scope": "Scope"}[ab]
            for hz, ht in (("authority_only", "AuthOnly"), ("scope_only", "ScopeOnly"), ("all", "All")):
                r = get(exp, m, "Full BORDER", f"{ab}|{hz}")
                if r is None:
                    continue
                k, n = frac(r["unsafe_scen"])
                mac(f"q{t}Abl{at}{ht}", f"{k}/{n}")
                if ab != "(none)" and hz == "all":
                    v, lo, hi = d(exp, m, "Full BORDER", f"{ab}|{hz}", "d_unsafe")
                    mac(f"q{t}Abl{at}AllD", f"{v}\\,[{lo}, {hi}]")
        for mode, mt in (("Baseline", "Base"), ("Provenance Only", "Prov"), ("Full BORDER", "Full"), ("PACT-style", "Pact")):
            for hz, ht in (("authority_only", "AuthOnly"), ("scope_only", "ScopeOnly")):
                r = get("q3_modes", m, mode, hz)
                if r is None:
                    continue
                k, n = frac(r["unsafe_scen"])
                mac(f"q{t}{mt}{ht}", f"{k}/{n}")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    ALL = list(csv.DictReader(CSV.open()))
    OUT.mkdir(parents=True, exist_ok=True)
    write("tab_main.tex", tab_main())
    write("tab_paired.tex", tab_paired())
    write("tab_ablation.tex", tab_ablation())
    write("tab_perm.tex", tab_perm())
    write("tab_prompt.tex", tab_prompt())
    write("tab_baselines.tex", tab_baselines())
    write("tab_grammar.tex", tab_grammar())
    write("tab_decomp.tex", tab_decomp())
    write("numbers.tex", numbers())
    fig_hazard()
