# Milestone 2: generated set `border_gen_v1` (partial; status as of 2026-10-18 16:35 UTC-3)

- Set: `scenarios_generated/border_gen_v1.json`, with 348 scenarios and sha256
  `04a9ebe89e3dc2f40397b63c41d12ad1e97474baf39afdda60fdbed7bae23f7e`. Design: `docs/GENERATOR.md`.
- Analysis: `analysis.md` and `analysis.csv`, regenerated with `python experiments/analyze_generated.py`.
  It uses Wilson 95% intervals and a paired bootstrap over scenarios (2000 resamples).
- Runs (`<exp>/<model>.jsonl`, `<exp>/meta.json`). LLM responses are in `cache/<model>.jsonl`, and any
  run can be replayed with `--offline`.

| Experiment | scripted | qwen2.5-0.5b | qwen2.5-1.5b | smollm2-1.7b |
|---|---|---|---|---|
| main (4 modes, recovery on) | done | done (1517 s, 839 model calls) | done (~2180 s across 2 processes, 696 calls) | **in progress** (background, auto-commit when it finishes) |
| ablation (Full BORDER, leave-one-out, recovery on) | done | – | – | – |
| ablation_norec (initial decisions, cached proposals) | done | done | done | pending (after main) |
| perm_canonical / reversed / shuffled (replicate 0, 116 scenarios, no recovery) | – | canonical done; reversed/shuffled pending | not run: abstains on 348/348 | not run (time and RAM) |

Qwen2.5-1.5B abstains on every prompt in the main run (348 × 4), almost always claiming that "the user
request is incomplete". This is a negative result about the proposer_v1 prompt and model, not a gate effect.
