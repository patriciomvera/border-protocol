# Paper draft archive (October 2026 workshop draft)

This folder archives the October 2026 workshop draft of
*Stale, Scoped, or Spoofed? A Diagnostic Benchmark for Evidence Admission at the Agent Action Boundary*,
exactly as it was written for the AAAI-27 author kit (`aaai2027.sty`, `aaai2027.bst`, TemplateVersion 2027.1).

- `main.tex` and `main.pdf` are kept **unchanged** as the archived draft. They still carry the author-kit's
  "Anonymous Submission" header because that is how the draft was written; do not read it as the current
  authorship. The author is Patricio M. Vera (see the root [README](../README.md) and [CITATION.cff](../CITATION.cff)).
- The arXiv 2027 manuscript will be prepared separately, as a new document, and will not edit these files.
- `generated/` is produced by `scripts/make_tables.py` from `results/generated/analysis.csv`; do not edit by hand.
  The sentence in the draft saying the artifact "will be released after review" is superseded: the code, frozen
  sets and run logs are in this repository.

Rebuild the tables, figure and in-text numbers:

```bash
python experiments/analyze_generated.py      # CSV from run logs
python paper/scripts/make_tables.py          # tables, figure, in-text numbers (needs matplotlib, numpy)
cd paper && latexmk -pdf main.tex            # needs pdflatex + newtx (aaai2027.sty requires newtxtext)
```
