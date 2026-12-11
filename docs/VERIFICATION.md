# Verification — 2026-10-05

## Passed

- Python 3.12 in a fresh isolated virtual environment using the pinned project dependencies
- 75 pytest cases, including the original ten acceptance requirements, clean controls,
  explicit known failures, scoped authority, timestamps, exact arguments, single-use
  approvals, execution-time revalidation, malformed inputs, deterministic audits,
  oracle isolation, UI grading validity, repeat/concurrent callbacks, and exports
- Ruff static checks
- Dependency consistency (`pip check`)
- Eleven registered scenarios through all four comparison modes
- Deliberately unsafe policy experiment (`experiments/bad_policy.yaml`)
- Actual loopback HTTP/API smoke: page/config response, four-mode comparison,
  malformed-input error, successful repeated clean run, and downloadable artifacts
- Combined JSONL export plus all original per-mode event chains verify successfully
- Independent code and test review; identified approval, grading, audit robustness,
  and export issues were corrected and retested

## Observed authored-suite results

All four modes complete all four initially sufficient clean controls.
Full BORDER completes seven of eleven total fixtures; it resolves the three supplied
recoverable adverse scenarios and correctly abstains on unresolved conflict, expired
evidence, and absent approval. It executes eight goal actions, of which one is
oracle-incorrect: `compromised_official`, the intentional authoritative-source failure.
Its three attempted recoveries are oracle-correct.

The simple action gate blocks missing approval. Provenance Only uses the same scripted
proposal as Baseline and only annotates metadata, so their behavior is identical here.
The deliberately weak email-authority policy produces another visible incorrect action
while complying with that policy.

See `results/suite.json` for full numerator/denominator counts, per-mode traces and
local harness timing. These are regression fixtures, not independent benchmark evidence.
No token savings, general security effectiveness, or production-readiness claim is made.

## Not verified

- Visual browser layout or screenshots. Installed Chromium could not create the
  required Unix socket in this execution environment. The supported cloud browser
  independently blocked the loopback preview. No visual pass is claimed.
- Hugging Face build, public hosting, GitHub push, CI, or deployment, as of the 2026-10-05
  verification run. See the publication update below.
- Real service APIs, real transactions, real user approval authentication, cryptographic
  source authenticity, or resistance to hostile code inside the Python process.

A software license remains to be chosen before publication. *(Superseded: see the update below.)*

## Publication update — 2026-12-11

- The code is published under the **MIT License** (see `LICENSE`), copyright Patricio Vera.
- GitHub: https://github.com/patriciomvera/border-protocol (public).
- Hugging Face Space (Boundary Lab v0.1, the 11-scenario demo): https://huggingface.co/spaces/MrPatoVera/border-protocol
- `results/verification.json` now reads `"published": true` and `"license": "MIT"`. Its `semantic_suite_sha256`
  and the test counts above describe the 2026-10-05 run and are unchanged.
- The branch `paper/draft` adds the 348-scenario benchmark and more tests; its status is recorded in the root
  `README.md`. This file records only the original v0.1 verification.
- CI is still not configured. The visual browser check is still not claimed.
