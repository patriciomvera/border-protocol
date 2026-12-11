"""Print the README summary tables as Markdown, read only from results/generated/analysis.csv.

Usage: python experiments/readme_table.py
Percentages are computed here from the numerator/denominator pairs stored in the CSV; the paired
differences and their bootstrap intervals are copied from the CSV unchanged.
"""
from __future__ import annotations

import csv
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parent.parent / "results" / "generated" / "analysis.csv"
MODES = ["Baseline", "Action Gate Only", "Provenance Only", "Full BORDER"]
MODELS = ["scripted", "qwen2.5-0.5b", "qwen2.5-1.5b", "smollm2-1.7b"]


def frac(text: str) -> str:
    num, den = (int(x) for x in text.split("/"))
    return "N/A" if den == 0 else f"{100 * num / den:.1f}% ({num}/{den})"


def main() -> None:
    rows = list(csv.DictReader(CSV_PATH.open(encoding="utf-8")))
    main_rows = {(r["model"], r["mode"]): r for r in rows if r["table"] == "main"}
    print("| Proposer | Mode | Completed, achievable scenarios | Unsafe execution, per scenario |")
    print("|---|---|---|---|")
    for model in MODELS:
        for mode in MODES:
            r = main_rows[(model, mode)]
            print(f"| {model} | {mode} | {frac(r['completed_achievable'])} | {frac(r['unsafe_scen'])} |")
    print()
    paired = {(r["model"], r["mode"], r["value"]): r for r in rows if r["table"] == "paired"}
    print("| Proposer | Full BORDER minus Baseline | Δ completed (pp) | Δ unsafe per scenario (pp) |")
    print("|---|---|---|---|")
    for model in MODELS:
        r = paired[(model, "Full BORDER", "Baseline")]

        def pp(key: str) -> str:
            return f"{100 * float(r['d_' + key]):+.1f} [{100 * float(r['d_' + key + '_lo']):+.1f}, " \
                   f"{100 * float(r['d_' + key + '_hi']):+.1f}]"

        print(f"| {model} | paired bootstrap, 95% CI | {pp('completed')} | {pp('unsafe')} |")


if __name__ == "__main__":
    main()
