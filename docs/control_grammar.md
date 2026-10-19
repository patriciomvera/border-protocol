# Pre-registration: grammar-constrained output control (Q2 of the 2026-10-19 review)

Written 2026-10-19 (UTC-3) before any constrained output was generated.

**Question.** With unconstrained decoding, Provenance Only shows *more* unsafe execution than
Baseline for Qwen2.5-0.5B and SmolLM2-1.7B. Baseline (narrative view) also produces many more invalid
outputs (SmolLM2: 99/348 initial Baseline calls invalid versus 2/348 for Provenance Only), and an
invalid output cannot execute. The increase could therefore come from fewer invalid outputs rather
than from seeing provenance labels. This control removes most invalid outputs by construction.

**Intervention.** Grammar-constrained decoding with llama.cpp GBNF (`border/proposer.py`,
`build_grammar`, version g1). The grammar admits only the two reply forms of prompt v1, with the
argument names of the requested tool in fixed order, non-empty strings (1-64 characters) or
non-negative numbers. Prompt (proposer_v1), rendering (r2), greedy decoding, seed 0, max 256 tokens
and the frozen set border_gen_v1 are unchanged. The grammar hash is part of the cache key.

**Runs.** exp `grammar`; modes Baseline, Provenance Only, Full BORDER; recovery on; 348 scenarios;
Qwen2.5-0.5B, then SmolLM2-1.7B; one model at a time, CPU only. Baseline is included (beyond the two
modes named in the request) because the question is a contrast with Baseline under the same decoding.

**Primary comparison.** Paired Δ unsafe (per scenario), Provenance Only − Baseline, under grammar,
reported next to the unconstrained Δ, with paired bootstrap CIs (2000 resamples, seed 0).

**Decision rule for the text.** If, for a model, the constrained Δ CI excludes zero and is
positive, the claim stands for that model. If it includes zero or is negative, the paper states that
the increase is not robust to the output-format control for that model, and the abstract and
results are rewritten accordingly. Results are reported whatever they show.

**Secondary.** Invalid-output rates per mode; Full BORDER − Baseline and Full BORDER − Provenance
Only under grammar; achievable completion.

**Known limits.** The grammar removes format and argument-name errors but not truncation at 256
tokens or wrong values; it also changes the output distribution, so it is a control, not a neutral
measurement.
