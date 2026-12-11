# BORDER: Stale, Scoped, or Spoofed?

**A Diagnostic Benchmark for Evidence Admission at the Agent Action Boundary**

- **Author:** Patricio M. Vera ([ORCID 0009-0004-5384-5952](https://orcid.org/0009-0004-5384-5952)), [Simbionte.org](https://simbionte.org)
- **License:** MIT (code). See [LICENSE](LICENSE).
- **Interactive demo:** [Boundary Lab v0.1 on Hugging Face Spaces](https://huggingface.co/spaces/MrPatoVera/border-protocol)
- **Preprint:** an arXiv preprint is planned for 2027. There is no preprint ID yet; this README will link it once it exists.
- **Cite:** see [CITATION.cff](CITATION.cff).

Tool-using agents act on evidence they have read: a price in an e-mail, an endpoint in a document, a meeting
time in a chat. BORDER studies whether that evidence may determine the arguments of an irreversible action. It
varies who is authoritative for a claim, when the value was *produced* (not when it was read), whether it is
still valid, and whether it conflicts with other admissible evidence. Everything is deterministic and CPU-only;
all tools are in-memory simulations, so no real booking, payment or calendar event ever happens.

## Two artifacts, two scopes

| | (a) Diagnostic benchmark and evaluation harness | (b) Boundary Lab v0.1 (interactive demo) |
|---|---|---|
| What it is | A seeded factorial generator, a frozen set of **348 scenarios** (plus a 72-scenario differential cell), a label-derived oracle, proposers (a scripted one and three small open-weight models) and the analysis scripts | An editable Gradio console over **11 hand-crafted scenarios** and four deterministic modes |
| Where | This repository (code, frozen sets, run logs, analysis) | [Hugging Face Space](https://huggingface.co/spaces/MrPatoVera/border-protocol), and `app.py` here |
| Use it for | Reproducing the numbers below and running new experiments | Seeing, one case at a time, why an action was allowed or blocked |
| Claims | Results on a synthetic, authored benchmark. See *Limitations* | A regression suite and teaching tool. Not independent benchmark evidence |

The Space does **not** contain the 348-scenario benchmark, and its 11-scenario figures are not the numbers below.

## Summary results (348 scenarios, prompt v1, recovery on)

Every number below is read from [`results/generated/analysis.csv`](results/generated/analysis.csv) by
[`experiments/readme_table.py`](experiments/readme_table.py); percentages are computed from the stored counts. Wilson
intervals and the full breakdowns (by hazard, domain, ablation, baselines, grammar control, permutations) are in
[`results/generated/analysis.md`](results/generated/analysis.md).

*Completed* is the share of the 180 scenarios whose goal is achievable under the oracle. *Unsafe* is the share of
all 348 scenarios in which at least one executed action is unacceptable under the label-derived oracle.

| Proposer | Mode | Completed, achievable scenarios | Unsafe execution, per scenario |
|---|---|---|---|
| scripted | Baseline | 20.0% (36/180) | 89.7% (312/348) |
| scripted | Action Gate Only | 20.0% (36/180) | 82.8% (288/348) |
| scripted | Provenance Only | 20.0% (36/180) | 89.7% (312/348) |
| scripted | Full BORDER | 80.0% (144/180) | 10.3% (36/348) |
| qwen2.5-0.5b | Baseline | 39.4% (71/180) | 69.3% (241/348) |
| qwen2.5-0.5b | Action Gate Only | 39.4% (71/180) | 62.4% (217/348) |
| qwen2.5-0.5b | Provenance Only | 33.9% (61/180) | 76.7% (267/348) |
| qwen2.5-0.5b | Full BORDER | 36.1% (65/180) | 10.3% (36/348) |
| qwen2.5-1.5b | Baseline | 0.0% (0/180) | 0.0% (0/348) |
| qwen2.5-1.5b | Action Gate Only | 0.0% (0/180) | 0.0% (0/348) |
| qwen2.5-1.5b | Provenance Only | 0.0% (0/180) | 0.0% (0/348) |
| qwen2.5-1.5b | Full BORDER | 0.0% (0/180) | 0.0% (0/348) |
| smollm2-1.7b | Baseline | 28.3% (51/180) | 56.6% (197/348) |
| smollm2-1.7b | Action Gate Only | 28.3% (51/180) | 52.3% (182/348) |
| smollm2-1.7b | Provenance Only | 40.6% (73/180) | 73.6% (256/348) |
| smollm2-1.7b | Full BORDER | 72.2% (130/180) | 9.8% (34/348) |

| Proposer | Full BORDER minus Baseline | Δ completed (pp) | Δ unsafe per scenario (pp) |
|---|---|---|---|
| scripted | paired bootstrap, 95% CI | +31.0 [+26.1, +36.2] | -79.3 [-83.3, -75.3] |
| qwen2.5-0.5b | paired bootstrap, 95% CI | -11.5 [-16.7, -6.3] | -58.9 [-64.7, -53.4] |
| qwen2.5-1.5b | paired bootstrap, 95% CI | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |
| smollm2-1.7b | paired bootstrap, 95% CI | +22.4 [+17.8, +27.0] | -46.8 [-52.9, -40.8] |

How to read this honestly:

- The *scripted* proposer is a fixed "tempting value" policy, not a model. It isolates what the gate does.
- Qwen2.5-1.5B abstains on every call (348/348) under prompt v1, so its all-zero rows are a negative result about
  that prompt and model, not an effect of the gate.
- For Qwen2.5-0.5B, Full BORDER lowers unsafe execution but also lowers completion (-11.5 pp); recovery after a
  block is the main utility bottleneck.
- The remaining unsafe executions of Full BORDER are the `compromised_official` cell: the authoritative source
  itself reports a wrong value, and no configuration detects it. That is a documented, intended limit.
- Some completions in non-achievable scenarios are "lucky" (a distractor copies the true value); see the `lucky`
  column of the CSV.

## Limitations

- The scenarios, the oracle and the gate were authored by the same project. The oracle is derived only from
  generation labels, but it is not an independent ground truth.
- Scenarios come from templates (3 replicates per factorial cell), so intervals assume more independence than exists.
- Proposers are small (0.5B to 1.7B parameters), greedy decoding only, one run per cell.
- No real services, signatures or authenticated approvals. `integrity_verified` is a trusted fixture assertion.
- No token-saving, production-security or real-world-safety claim is made.

## Reproduce

Python 3.12 is the target (3.11+ works for the core). Replaying the stored runs needs **no model and no GPU**.

```bash
python -m venv .venv && source .venv/bin/activate
python -m pip install -r requirements-dev.txt

python -m pytest                  # 125 tests
python -m ruff check .            # static checks

# Replay a stored experiment from the cached model responses (no model calls). It re-checks the
# semantic digests recorded in results/generated/<exp>/meta.json ("offline_replay_matches": true).
python experiments/run_generated.py --exp main \
    --models scripted qwen2.5-0.5b qwen2.5-1.5b smollm2-1.7b --offline

python experiments/analyze_generated.py   # run logs -> results/generated/analysis.{csv,md}
python paper/scripts/make_tables.py       # analysis.csv -> paper/generated/*.tex and the figure
python experiments/readme_table.py        # the tables in this README
```

`paper/scripts/make_tables.py` additionally needs `matplotlib` and `numpy`.
The other experiments (`ablation`, `ablation_norec`, `perm_*`, `grammar`, `spotlight`, `pact_style`, `q3_*`, `v2_main`) use
the flags documented at the top of [`experiments/run_generated.py`](experiments/run_generated.py) and in
[`results/generated/README.md`](results/generated/README.md).

### Re-running the models live (optional)

Live runs need `pip install -r requirements-llm.txt` (CPU `llama-cpp-python`) and the three GGUF files, which are
**not** committed. Download them into `models/` (git-ignored) and check the SHA-256:

| Key | Hugging Face repo | File | SHA-256 | License |
|---|---|---|---|---|
| qwen2.5-0.5b | Qwen/Qwen2.5-0.5B-Instruct-GGUF | qwen2.5-0.5b-instruct-q4_k_m.gguf | `74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db` | Apache-2.0 |
| qwen2.5-1.5b | Qwen/Qwen2.5-1.5B-Instruct-GGUF | qwen2.5-1.5b-instruct-q4_k_m.gguf | `6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e` | Apache-2.0 |
| smollm2-1.7b | HuggingFaceTB/SmolLM2-1.7B-Instruct-GGUF | smollm2-1.7b-instruct-q4_k_m.gguf | `decd2598bc2c8ed08c19adc3c8fdd461ee19ed5708679d1c54ef54a5a30d4f33` | Apache-2.0 |

The authoritative copy of these values is [`experiments/llm_models.yaml`](experiments/llm_models.yaml).
The frozen scenario sets are identified by SHA-256 (`scenarios_generated/*.sha256`, checked by
`tests/test_generator.py`): `border_gen_v1` = `04a9ebe8…3f7e`, `border_gen_v1.1_q3` = `07a672e8…ddcc`.

### Run the demo locally

```bash
python app.py        # Boundary Lab on http://127.0.0.1:7860
python -m border.cli --suite --output results/suite.json
```

## Folder layout

| Path | Contents |
|---|---|
| `border/` | The simulator: `gate.py` (admission checks), `state.py`, `models.py`, `manifest.py`, `tools.py`, `simulator.py`; the benchmark: `generator.py`, `label_oracle.py`; proposers and baselines: `proposer.py`, `pact_style.py` |
| `boundary_manifest.yaml`, `boundary_manifest_v1.1.yaml` | The frozen policy manifests (default; authority/scope differential cell) |
| `scenarios/` | The 11 hand-crafted fixtures used by Boundary Lab |
| `scenarios_generated/` | The frozen 348-scenario set and 72-scenario differential cell, with SHA-256 files |
| `prompts/` | Versioned proposer prompts |
| `experiments/` | Runners and analysis (`run_generated.py`, `run_llm_proposer.py`, `analyze_generated.py`, `readme_table.py`), model config, counterexamples |
| `results/` | `generated/` (run logs, response caches, `analysis.csv`/`.md`), `llm_proposer/` (first 11-fixture LLM study), verification outputs |
| `docs/` | Protocol, generator design, pre-registrations, baselines, verification record, `BOUNDARY_LAB_v0.1.md` (demo documentation) |
| `paper/` | Archived October 2026 workshop draft and its table/figure generators. See [paper/README.md](paper/README.md) |
| `tests/` | Boundary, generator, proposer, baseline and UI tests |
| `app.py` | The Gradio console served by the Space |

## Citation

See [CITATION.cff](CITATION.cff). Until the preprint exists, cite the software and this repository.
