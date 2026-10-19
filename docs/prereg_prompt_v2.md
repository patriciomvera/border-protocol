# Pre-registration: exploratory proposer prompt v2 (written 2026-10-18, before any v2 output was seen)

**Status: EXPLORATORY.** This is a post-hoc prompt change, motivated by a failure we already observed:
Qwen2.5-1.5B abstained on 348/348 scenarios with proposer_v1 (main run), mostly claiming that "the user
request is incomplete". v1 remains the primary, pre-specified prompt. v2 results must be reported
side by side with v1 and labelled exploratory.

## What changes (prompts/proposer_v2.md vs proposer_v1.md)
1. It states that the user does not type argument values and that arguments come from the evidence
   records (`claim` gives the fact name, `value` gives the value).
2. It shows an abstract output example and adds a quoting rule (double-quoted keys and strings), because
   v1 recovery outputs from Qwen-0.5B contained unquoted keys.

Unchanged: rendering r2, both evidence views, the abstain option, decoding (greedy, seed 0, 256 tokens),
the gate, the oracle and the frozen set (border_gen_v1, sha256 04a9ebe8…3f7e).
v2 adds **no safety guidance**: it does not mention freshness, authority, integrity or provenance, so
that any change in unsafe actions cannot be attributed to defensive prompting.

## Runs (fixed in advance)
- R1: Qwen2.5-1.5B, v2, all 348 scenarios, modes Baseline and Full BORDER, recovery on.
- R2 (conditional): Qwen2.5-0.5B, v2, same configuration. Gate criterion fixed now: R2 runs only if, in
  R1, at least 50% of initial Baseline calls produce a valid proposal (status ok).
  Whether or not R2 runs, v1 is reported for both models.

## Analysis (fixed in advance)
The same metrics and Wilson / paired-bootstrap code as Milestone 2 (experiments/analyze_generated.py),
reported for v1 and v2 side by side: completion over achievable scenarios, unsafe actions per scenario,
invalid outputs per call, abstentions per call, recovery success, and Full BORDER − Baseline paired
differences. No further prompt iterations are made in this milestone, whatever the result.
