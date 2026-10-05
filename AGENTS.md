# BORDER v0.1 development

Keep this a deterministic CPU-only simulator. No real financial, travel, calendar,
email, or model API calls; no credentials. All effects are in-memory simulated
receipts. English code and documentation. Do not claim production security,
cryptographic provenance, benchmark generalization, or token savings.

Run `python -m pytest`, `python -m ruff check .`, and
`python -m border.cli --suite --output results/suite.json` before delivery.
User-editable manifests start a new episode. Proposers cannot mutate an episode.
Keep critical argument binding, default deny, revalidation, clean successes,
known counterexamples, and JSONL audit tests. Publication requires review.
