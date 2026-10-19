# Paper draft (Trust4RSI-Agent @ AAAI-27)

- Template: official AAAI-27 Author Kit (`aaai2027.sty`, `aaai2027.bst`, TemplateVersion 2027.1), anonymous submission.
- Workshop limit: 8 pages for full papers (references/appendices usually excluded), double-blind.
- `refs.bib` is a copy of the verified bibliography (`border-protocol-report/refs.bib`).
- Everything in `generated/` is produced by `scripts/make_tables.py` from `results/generated/analysis.csv`; do not edit by hand.

Build:
```bash
python experiments/analyze_generated.py      # CSV from run logs
python paper/scripts/make_tables.py          # tables, figure, in-text numbers
cd paper && latexmk -pdf main.tex            # needs pdflatex + newtx (aaai2027.sty requires newtxtext)
```
