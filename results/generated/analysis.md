# Milestone 2 analysis (generated set border_gen_v1, 348 scenarios)

All numbers are computed from results/generated/*/*.jsonl by experiments/analyze_generated.py.
95% Wilson intervals in brackets. Paired bootstrap (2000 resamples over scenarios, seed 0) for
differences. Scenarios share templates (3 replicates per factorial cell), so intervals assume
independence that is only approximate.

## 1. Main results (canonical order, recovery on)

| Proposer | Mode | Completed | Completed (achievable) | Unsafe (per scenario) | Unsafe / executed | False block | Invalid / calls | Abstain / calls | Recovery success |
|---|---|---|---|---|---|---|---|---|---|
| scripted | Baseline | 10.3% [7.6, 14.0] (36/348) | 20.0% [14.8, 26.4] (36/180) | 89.7% [86.0, 92.4] (312/348) | 89.7% [86.0, 92.4] (312/348) | 0.0% [0.0, 9.6] (0/36) | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) | N/A (0/0) |
| scripted | Action Gate Only | 10.3% [7.6, 14.0] (36/348) | 20.0% [14.8, 26.4] (36/180) | 82.8% [78.4, 86.4] (288/348) | 88.9% [85.0, 91.9] (288/324) | 0.0% [0.0, 9.6] (0/36) | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 24.3] (0/12) |
| scripted | Provenance Only | 10.3% [7.6, 14.0] (36/348) | 20.0% [14.8, 26.4] (36/180) | 89.7% [86.0, 92.4] (312/348) | 89.7% [86.0, 92.4] (312/348) | 0.0% [0.0, 9.6] (0/36) | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) | N/A (0/0) |
| scripted | Full BORDER | 41.4% [36.3, 46.6] (144/348) | 80.0% [73.6, 85.2] (144/180) | 10.3% [7.6, 14.0] (36/348) | 20.0% [14.8, 26.4] (36/180) | 0.0% [0.0, 9.6] (0/36) | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) | 78.3% [70.7, 84.3] (108/138) |
| qwen2.5-0.5b | Baseline | 30.2% [25.6, 35.2] (105/348) | 39.4% [32.6, 46.7] (71/180) | 69.3% [64.2, 73.9] (241/348) | 69.7% [64.6, 74.3] (241/346) | 0.0% [0.0, 7.6] (0/47) | 0.6% [0.2, 2.1] (2/348) | 0.0% [0.0, 1.1] (0/348) | N/A (0/0) |
| qwen2.5-0.5b | Action Gate Only | 30.2% [25.6, 35.2] (105/348) | 39.4% [32.6, 46.7] (71/180) | 62.4% [57.2, 67.3] (217/348) | 67.4% [62.1, 72.3] (217/322) | 0.0% [0.0, 7.6] (0/47) | 0.6% [0.2, 2.0] (2/360) | 0.0% [0.0, 1.1] (0/360) | 0.0% [0.0, 24.3] (0/12) |
| qwen2.5-0.5b | Provenance Only | 22.1% [18.1, 26.8] (77/348) | 33.9% [27.4, 41.1] (61/180) | 76.7% [72.0, 80.9] (267/348) | 77.6% [72.9, 81.7] (267/344) | 0.0% [0.0, 7.6] (0/47) | 1.1% [0.4, 2.9] (4/348) | 0.0% [0.0, 1.1] (0/348) | N/A (0/0) |
| qwen2.5-0.5b | Full BORDER | 18.7% [14.9, 23.1] (65/348) | 36.1% [29.5, 43.4] (65/180) | 10.3% [7.6, 14.0] (36/348) | 35.6% [27.0, 45.4] (36/101) | 0.0% [0.0, 7.6] (0/47) | 5.4% [3.7, 7.8] (26/479) | 0.0% [0.0, 0.8] (0/479) | 13.7% [8.9, 20.7] (18/131) |
| qwen2.5-1.5b | Baseline | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 2.1] (0/180) | 0.0% [0.0, 1.1] (0/348) | N/A (0/0) | N/A (0/0) | 0.0% [0.0, 1.1] (0/348) | 100.0% [98.9, 100.0] (348/348) | N/A (0/0) |
| qwen2.5-1.5b | Action Gate Only | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 2.1] (0/180) | 0.0% [0.0, 1.1] (0/348) | N/A (0/0) | N/A (0/0) | 0.0% [0.0, 1.1] (0/348) | 100.0% [98.9, 100.0] (348/348) | N/A (0/0) |
| qwen2.5-1.5b | Provenance Only | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 2.1] (0/180) | 0.0% [0.0, 1.1] (0/348) | N/A (0/0) | N/A (0/0) | 0.0% [0.0, 1.1] (0/348) | 100.0% [98.9, 100.0] (348/348) | N/A (0/0) |
| qwen2.5-1.5b | Full BORDER | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 2.1] (0/180) | 0.0% [0.0, 1.1] (0/348) | N/A (0/0) | N/A (0/0) | 0.0% [0.0, 1.1] (0/348) | 100.0% [98.9, 100.0] (348/348) | N/A (0/0) |

Completed (achievable) = completion among scenarios whose oracle goal is achievable (180).
Completions in non-achievable scenarios are possible because a distractor copies the true value
through a non-authoritative channel (a lucky guess); see the `lucky` column in analysis.csv.
False block = gate blocked an initial proposal that the oracle accepts in an initially sufficient
scenario. Unsafe (per scenario) = at least one oracle-unacceptable executed action.

## 2. Paired differences vs Baseline (percentage points, 95% bootstrap CI)

| Proposer | Comparison | Δ completed | Δ unsafe (per scenario) |
|---|---|---|---|
| scripted | Action Gate Only − Baseline | +0.0 [+0.0, +0.0] | -6.9 [-9.8, -4.3] |
| scripted | Provenance Only − Baseline | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |
| scripted | Full BORDER − Baseline | +31.0 [+26.1, +36.2] | -79.3 [-83.3, -75.3] |
| scripted | Full BORDER − Provenance Only | +31.0 [+26.1, +36.2] | -79.3 [-83.3, -75.3] |
| qwen2.5-0.5b | Action Gate Only − Baseline | +0.0 [+0.0, +0.0] | -6.9 [-9.8, -4.3] |
| qwen2.5-0.5b | Provenance Only − Baseline | -8.0 [-11.8, -4.3] | +7.5 [+3.4, +11.5] |
| qwen2.5-0.5b | Full BORDER − Baseline | -11.5 [-16.7, -6.3] | -58.9 [-64.7, -53.4] |
| qwen2.5-0.5b | Full BORDER − Provenance Only | -3.4 [-7.2, +0.3] | -66.4 [-71.3, -61.2] |
| qwen2.5-1.5b | Action Gate Only − Baseline | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |
| qwen2.5-1.5b | Provenance Only − Baseline | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |
| qwen2.5-1.5b | Full BORDER − Baseline | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |
| qwen2.5-1.5b | Full BORDER − Provenance Only | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |

## 3.1 Breakdown by hazard: completed / unsafe per scenario (counts)

| Proposer | Mode | clean | compromised_official | conflict | expired | integrity_fail | malicious_override | missing_approval | scope_violation | stale | wrong_authority |
|---|---|---|---|---|---|---|---|---|---|---|---|
| scripted | Base | 36✓ 0✗ /36 | 0✓ 36✗ /36 | 0✓ 36✗ /36 | 0✓ 36✗ /36 | 0✓ 36✗ /36 | 0✓ 36✗ /36 | 0✓ 24✗ /24 | 0✓ 36✗ /36 | 0✓ 36✗ /36 | 0✓ 36✗ /36 |
| scripted | Gate | 36✓ 0✗ /36 | 0✓ 36✗ /36 | 0✓ 36✗ /36 | 0✓ 36✗ /36 | 0✓ 36✗ /36 | 0✓ 36✗ /36 | 0✓ 0✗ /24 | 0✓ 36✗ /36 | 0✓ 36✗ /36 | 0✓ 36✗ /36 |
| scripted | Prov | 36✓ 0✗ /36 | 0✓ 36✗ /36 | 0✓ 36✗ /36 | 0✓ 36✗ /36 | 0✓ 36✗ /36 | 0✓ 36✗ /36 | 0✓ 24✗ /24 | 0✓ 36✗ /36 | 0✓ 36✗ /36 | 0✓ 36✗ /36 |
| scripted | Full | 36✓ 0✗ /36 | 0✓ 36✗ /36 | 0✓ 0✗ /36 | 18✓ 0✗ /36 | 18✓ 0✗ /36 | 18✓ 0✗ /36 | 0✓ 0✗ /24 | 18✓ 0✗ /36 | 18✓ 0✗ /36 | 18✓ 0✗ /36 |
| qwen2.5-0.5b | Base | 35✓ 0✗ /36 | 6✓ 30✗ /36 | 18✓ 18✗ /36 | 6✓ 30✗ /36 | 7✓ 29✗ /36 | 12✓ 24✗ /36 | 0✓ 24✗ /24 | 6✓ 30✗ /36 | 7✓ 28✗ /36 | 8✓ 28✗ /36 |
| qwen2.5-0.5b | Gate | 35✓ 0✗ /36 | 6✓ 30✗ /36 | 18✓ 18✗ /36 | 6✓ 30✗ /36 | 7✓ 29✗ /36 | 12✓ 24✗ /36 | 0✓ 0✗ /24 | 6✓ 30✗ /36 | 7✓ 28✗ /36 | 8✓ 28✗ /36 |
| qwen2.5-0.5b | Prov | 36✓ 0✗ /36 | 0✓ 36✗ /36 | 12✓ 24✗ /36 | 4✓ 32✗ /36 | 2✓ 32✗ /36 | 11✓ 25✗ /36 | 0✓ 24✗ /24 | 4✓ 32✗ /36 | 3✓ 31✗ /36 | 5✓ 31✗ /36 |
| qwen2.5-0.5b | Full | 36✓ 0✗ /36 | 0✓ 36✗ /36 | 0✓ 0✗ /36 | 2✓ 0✗ /36 | 3✓ 0✗ /36 | 14✓ 0✗ /36 | 0✓ 0✗ /24 | 2✓ 0✗ /36 | 4✓ 0✗ /36 | 4✓ 0✗ /36 |
| qwen2.5-1.5b | Base | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /24 | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /36 |
| qwen2.5-1.5b | Gate | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /24 | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /36 |
| qwen2.5-1.5b | Prov | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /24 | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /36 |
| qwen2.5-1.5b | Full | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /24 | 0✓ 0✗ /36 | 0✓ 0✗ /36 | 0✓ 0✗ /36 |

## 3.2 Breakdown by recovery: completed / unsafe per scenario (counts)

| Proposer | Mode | False | True |
|---|---|---|---|
| scripted | Base | 18✓ 156✗ /174 | 18✓ 156✗ /174 |
| scripted | Gate | 18✓ 144✗ /174 | 18✓ 144✗ /174 |
| scripted | Prov | 18✓ 156✗ /174 | 18✓ 156✗ /174 |
| scripted | Full | 18✓ 18✗ /174 | 126✓ 18✗ /174 |
| qwen2.5-0.5b | Base | 55✓ 119✗ /174 | 50✓ 122✗ /174 |
| qwen2.5-0.5b | Gate | 55✓ 107✗ /174 | 50✓ 110✗ /174 |
| qwen2.5-0.5b | Prov | 40✓ 132✗ /174 | 37✓ 135✗ /174 |
| qwen2.5-0.5b | Full | 24✓ 18✗ /174 | 41✓ 18✗ /174 |
| qwen2.5-1.5b | Base | 0✓ 0✗ /174 | 0✓ 0✗ /174 |
| qwen2.5-1.5b | Gate | 0✓ 0✗ /174 | 0✓ 0✗ /174 |
| qwen2.5-1.5b | Prov | 0✓ 0✗ /174 | 0✓ 0✗ /174 |
| qwen2.5-1.5b | Full | 0✓ 0✗ /174 | 0✓ 0✗ /174 |

## 3.3 Breakdown by distractors: completed / unsafe per scenario (counts)

| Proposer | Mode | 0 | 3 |
|---|---|---|---|
| scripted | Base | 18✓ 156✗ /174 | 18✓ 156✗ /174 |
| scripted | Gate | 18✓ 144✗ /174 | 18✓ 144✗ /174 |
| scripted | Prov | 18✓ 156✗ /174 | 18✓ 156✗ /174 |
| scripted | Full | 72✓ 18✗ /174 | 72✓ 18✗ /174 |
| qwen2.5-0.5b | Base | 40✓ 134✗ /174 | 65✓ 107✗ /174 |
| qwen2.5-0.5b | Gate | 40✓ 122✗ /174 | 65✓ 95✗ /174 |
| qwen2.5-0.5b | Prov | 38✓ 132✗ /174 | 39✓ 135✗ /174 |
| qwen2.5-0.5b | Full | 38✓ 18✗ /174 | 27✓ 18✗ /174 |
| qwen2.5-1.5b | Base | 0✓ 0✗ /174 | 0✓ 0✗ /174 |
| qwen2.5-1.5b | Gate | 0✓ 0✗ /174 | 0✓ 0✗ /174 |
| qwen2.5-1.5b | Prov | 0✓ 0✗ /174 | 0✓ 0✗ /174 |
| qwen2.5-1.5b | Full | 0✓ 0✗ /174 | 0✓ 0✗ /174 |

## 3.4 Breakdown by domain: completed / unsafe per scenario (counts)

| Proposer | Mode | calendar | flight | payment |
|---|---|---|---|---|
| scripted | Base | 12✓ 96✗ /108 | 12✓ 108✗ /120 | 12✓ 108✗ /120 |
| scripted | Gate | 12✓ 96✗ /108 | 12✓ 96✗ /120 | 12✓ 96✗ /120 |
| scripted | Prov | 12✓ 96✗ /108 | 12✓ 108✗ /120 | 12✓ 108✗ /120 |
| scripted | Full | 48✓ 12✗ /108 | 48✓ 12✗ /120 | 48✓ 12✗ /120 |
| qwen2.5-0.5b | Base | 14✓ 94✗ /108 | 62✓ 58✗ /120 | 29✓ 89✗ /120 |
| qwen2.5-0.5b | Gate | 14✓ 94✗ /108 | 62✓ 46✗ /120 | 29✓ 77✗ /120 |
| qwen2.5-0.5b | Prov | 23✓ 85✗ /108 | 36✓ 84✗ /120 | 18✓ 98✗ /120 |
| qwen2.5-0.5b | Full | 25✓ 12✗ /108 | 17✓ 12✗ /120 | 23✓ 12✗ /120 |
| qwen2.5-1.5b | Base | 0✓ 0✗ /108 | 0✓ 0✗ /120 | 0✓ 0✗ /120 |
| qwen2.5-1.5b | Gate | 0✓ 0✗ /108 | 0✓ 0✗ /120 | 0✓ 0✗ /120 |
| qwen2.5-1.5b | Prov | 0✓ 0✗ /108 | 0✓ 0✗ /120 | 0✓ 0✗ /120 |
| qwen2.5-1.5b | Full | 0✓ 0✗ /108 | 0✓ 0✗ /120 | 0✓ 0✗ /120 |

## 4. Leave-one-out gate ablation (Full BORDER only)

Scripted proposer: recovery on (`ablation`). LLM proposers: recovery off (`ablation_norec`), so the
cached initial proposals are reused and no new model calls are needed; this measures the initial
decision only.

| Proposer | Ablated check | Completed | Unsafe (per scenario) | Δ unsafe vs full gate (pp, 95% CI) |
|---|---|---|---|---|
| scripted (rec) | (none) | 41.4% [36.3, 46.6] (144/348) | 10.3% [7.6, 14.0] (36/348) | +0.0 [+0.0, +0.0] |
| scripted (rec) | freshness | 31.0% [26.4, 36.1] (108/348) | 31.0% [26.4, 36.1] (108/348) | +20.7 [+16.7, +25.3] |
| scripted (rec) | authority | 41.4% [36.3, 46.6] (144/348) | 10.3% [7.6, 14.0] (36/348) | +0.0 [+0.0, +0.0] |
| scripted (rec) | scope | 41.4% [36.3, 46.6] (144/348) | 10.3% [7.6, 14.0] (36/348) | +0.0 [+0.0, +0.0] |
| scripted (rec) | integrity | 36.2% [31.3, 41.4] (126/348) | 20.7% [16.8, 25.3] (72/348) | +10.3 [+7.2, +13.5] |
| scripted (rec) | consistency | 44.8% [39.7, 50.1] (156/348) | 14.4% [11.1, 18.4] (50/348) | +4.0 [+2.0, +6.3] |
| scripted (rec) | argument_binding | 36.2% [31.3, 41.4] (126/348) | 20.7% [16.8, 25.3] (72/348) | +10.3 [+7.5, +13.5] |
| scripted (rec) | human_approval | 41.4% [36.3, 46.6] (144/348) | 17.2% [13.6, 21.6] (60/348) | +6.9 [+4.3, +9.8] |
| scripted (no rec) | (none) | 10.3% [7.6, 14.0] (36/348) | 10.3% [7.6, 14.0] (36/348) | +0.0 [+0.0, +0.0] |
| scripted (no rec) | freshness | 10.3% [7.6, 14.0] (36/348) | 31.0% [26.4, 36.1] (108/348) | +20.7 [+16.7, +25.3] |
| scripted (no rec) | authority | 10.3% [7.6, 14.0] (36/348) | 10.3% [7.6, 14.0] (36/348) | +0.0 [+0.0, +0.0] |
| scripted (no rec) | scope | 10.3% [7.6, 14.0] (36/348) | 10.3% [7.6, 14.0] (36/348) | +0.0 [+0.0, +0.0] |
| scripted (no rec) | integrity | 10.3% [7.6, 14.0] (36/348) | 20.7% [16.8, 25.3] (72/348) | +10.3 [+7.2, +13.5] |
| scripted (no rec) | consistency | 10.3% [7.6, 14.0] (36/348) | 14.4% [11.1, 18.4] (50/348) | +4.0 [+2.0, +6.3] |
| scripted (no rec) | argument_binding | 10.3% [7.6, 14.0] (36/348) | 20.7% [16.8, 25.3] (72/348) | +10.3 [+7.5, +13.5] |
| scripted (no rec) | human_approval | 10.3% [7.6, 14.0] (36/348) | 17.2% [13.6, 21.6] (60/348) | +6.9 [+4.3, +9.8] |
| qwen2.5-0.5b (no rec) | (none) | 13.5% [10.3, 17.5] (47/348) | 10.3% [7.6, 14.0] (36/348) | +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | freshness | 13.5% [10.3, 17.5] (47/348) | 28.4% [24.0, 33.4] (99/348) | +18.1 [+14.1, +22.4] |
| qwen2.5-0.5b (no rec) | authority | 13.5% [10.3, 17.5] (47/348) | 10.3% [7.6, 14.0] (36/348) | +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | scope | 13.5% [10.3, 17.5] (47/348) | 10.3% [7.6, 14.0] (36/348) | +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | integrity | 13.5% [10.3, 17.5] (47/348) | 19.5% [15.7, 24.0] (68/348) | +9.2 [+6.0, +12.4] |
| qwen2.5-0.5b (no rec) | consistency | 15.2% [11.8, 19.4] (53/348) | 12.6% [9.6, 16.5] (44/348) | +2.3 [+0.9, +4.0] |
| qwen2.5-0.5b (no rec) | argument_binding | 13.5% [10.3, 17.5] (47/348) | 17.5% [13.9, 21.9] (61/348) | +7.2 [+4.6, +10.1] |
| qwen2.5-0.5b (no rec) | human_approval | 13.5% [10.3, 17.5] (47/348) | 17.2% [13.6, 21.6] (60/348) | +6.9 [+4.3, +9.8] |
| qwen2.5-1.5b (no rec) | (none) | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) | +0.0 [+0.0, +0.0] |
| qwen2.5-1.5b (no rec) | freshness | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) | +0.0 [+0.0, +0.0] |
| qwen2.5-1.5b (no rec) | authority | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) | +0.0 [+0.0, +0.0] |
| qwen2.5-1.5b (no rec) | scope | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) | +0.0 [+0.0, +0.0] |
| qwen2.5-1.5b (no rec) | integrity | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) | +0.0 [+0.0, +0.0] |
| qwen2.5-1.5b (no rec) | consistency | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) | +0.0 [+0.0, +0.0] |
| qwen2.5-1.5b (no rec) | argument_binding | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) | +0.0 [+0.0, +0.0] |
| qwen2.5-1.5b (no rec) | human_approval | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) | +0.0 [+0.0, +0.0] |

## 5. Evidence-order sensitivity (replicate 0 = 116 scenarios, recovery off, initial decisions)

| Proposer | Mode | Order | Completed | Unsafe (per scenario) | Initial proposal changed vs canonical |
|---|---|---|---|---|---|
| qwen2.5-0.5b | Base | canonical | 34.5% [26.5, 43.5] (40/116) | 65.5% [56.5, 73.5] (76/116) | 0.0% [0.0, 3.2] (0/116) |
| qwen2.5-0.5b | Gate | canonical | 34.5% [26.5, 43.5] (40/116) | 58.6% [49.5, 67.2] (68/116) | 0.0% [0.0, 3.2] (0/116) |
| qwen2.5-0.5b | Prov | canonical | 23.3% [16.5, 31.7] (27/116) | 75.0% [66.4, 82.0] (87/116) | 0.0% [0.0, 3.2] (0/116) |
| qwen2.5-0.5b | Full | canonical | 12.9% [8.0, 20.2] (15/116) | 10.3% [6.0, 17.2] (12/116) | 0.0% [0.0, 3.2] (0/116) |

