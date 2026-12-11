# Milestone 2: generated set `border_gen_v1` (milestone 2 closed at 5b57a91; milestone 3 adds `v2_main`)

- Set: `scenarios_generated/border_gen_v1.json`, with 348 scenarios and sha256
  `04a9ebe89e3dc2f40397b63c41d12ad1e97474baf39afdda60fdbed7bae23f7e`. Design: `docs/GENERATOR.md`.
- Analysis: `analysis.md` and `analysis.csv`, regenerated with `python experiments/analyze_generated.py`.
  It uses Wilson 95% intervals and a paired bootstrap over scenarios (2000 resamples).
- Runs (`<exp>/<model>.jsonl`, `<exp>/meta.json`). LLM responses are in `cache/<model>.jsonl`, and any
  run can be replayed with `--offline`.

| Experiment | scripted | qwen2.5-0.5b | qwen2.5-1.5b | smollm2-1.7b |
|---|---|---|---|---|
| main (4 modes, recovery on, prompt v1) | done | done | done (abstains 100%) | done |
| ablation (Full BORDER, leave-one-out, recovery on) | done | – | – | – |
| ablation_norec (initial decisions, cached proposals) | done | done | done | done |
| perm_canonical (replicate 0, 116 scenarios, no recovery) | – | done | done | done |
| perm_reversed / perm_shuffled | – | done | – | – |
| v2_main (exploratory prompt v2, Baseline + Full BORDER, recovery on; `docs/prereg_prompt_v2.md`) | – | see `analysis.md` §6 | see `analysis.md` §6 | – |

Phase 1 additions (arXiv-2027 branch; all replayed from the cached responses, 0 model calls):

| Experiment | scripted | qwen2.5-0.5b | qwen2.5-1.5b | smollm2-1.7b |
|---|---|---|---|---|
| ablation_split (age, validity, freshness, authority+scope; recovery on) | done | – | – | – |
| ablation_norec_split (same sets, initial decisions) | done | done | done | done |
| decomp (Prov+Gate and PACT+Gate decomposition modes; recovery on) | done | done | done | done |

Qwen2.5-1.5B abstains on every prompt in the main run (348 × 4), almost always claiming that "the user
request is incomplete". This is a negative result about the proposer_v1 prompt and model, not a gate effect.
