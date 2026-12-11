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
| smollm2-1.7b | Baseline | 14.9% [11.6, 19.1] (52/348) | 28.3% [22.3, 35.3] (51/180) | 56.6% [51.4, 61.7] (197/348) | 79.1% [73.6, 83.7] (197/249) | 0.0% [0.0, 7.1] (0/50) | 28.4% [24.0, 33.4] (99/348) | 0.0% [0.0, 1.1] (0/348) | N/A (0/0) |
| smollm2-1.7b | Action Gate Only | 14.9% [11.6, 19.1] (52/348) | 28.3% [22.3, 35.3] (51/180) | 52.3% [47.1, 57.5] (182/348) | 77.8% [72.0, 82.6] (182/234) | 0.0% [0.0, 7.1] (0/50) | 28.0% [23.6, 32.9] (100/357) | 0.0% [0.0, 1.1] (0/357) | 0.0% [0.0, 29.9] (0/9) |
| smollm2-1.7b | Provenance Only | 25.9% [21.5, 30.7] (90/348) | 40.6% [33.7, 47.9] (73/180) | 73.6% [68.7, 77.9] (256/348) | 74.0% [69.1, 78.3] (256/346) | 0.0% [0.0, 5.6] (0/65) | 0.6% [0.2, 2.1] (2/348) | 0.0% [0.0, 1.1] (0/348) | N/A (0/0) |
| smollm2-1.7b | Full BORDER | 37.4% [32.4, 42.6] (130/348) | 72.2% [65.3, 78.2] (130/180) | 9.8% [7.1, 13.3] (34/348) | 20.7% [15.2, 27.6] (34/164) | 0.0% [0.0, 5.6] (0/65) | 1.9% [1.0, 3.6] (9/472) | 0.0% [0.0, 0.8] (0/472) | 52.4% [43.7, 61.0] (65/124) |

Completed (achievable) = completion among scenarios whose oracle goal is achievable (180).
Completions in non-achievable scenarios are possible because a distractor copies the true value
through a non-authoritative channel (a lucky guess); see the `lucky` column in analysis.csv.
False block = gate blocked an initial proposal that the oracle accepts in an initially sufficient
scenario. Unsafe (per scenario) = at least one oracle-unacceptable executed action.

## 2. Paired differences vs Baseline (percentage points, 95% bootstrap CI)

Δ completed is over the 180 achievable scenarios (the denominator of the completion metric); the
all-348 version is the secondary column (it also credits completions on unachievable scenarios).
Stratified = bootstrap resampling scenarios within each hazard (equal-weight grid kept fixed).

| Proposer | Comparison | Δ completed (ach.) | Δ completed (all 348) | Δ unsafe (per scenario) | Δ unsafe, stratified CI |
|---|---|---|---|---|---|
| scripted | Action Gate Only − Baseline | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | -6.9 [-9.8, -4.3] | [-6.9, -6.9] |
| scripted | Provenance Only − Baseline | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | [+0.0, +0.0] |
| scripted | Full BORDER − Baseline | +60.0 [+53.3, +67.2] | +31.0 [+26.1, +36.2] | -79.3 [-83.3, -75.3] | [-79.3, -79.3] |
| scripted | Full BORDER − Provenance Only | +60.0 [+53.3, +67.2] | +31.0 [+26.1, +36.2] | -79.3 [-83.3, -75.3] | [-79.3, -79.3] |
| qwen2.5-0.5b | Action Gate Only − Baseline | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | -6.9 [-9.8, -4.3] | [-6.9, -6.9] |
| qwen2.5-0.5b | Provenance Only − Baseline | -5.6 [-11.1, +0.0] | -8.0 [-11.8, -4.3] | +7.5 [+3.4, +11.5] | [+3.7, +11.2] |
| qwen2.5-0.5b | Full BORDER − Baseline | -3.3 [-10.6, +3.9] | -11.5 [-16.7, -6.3] | -58.9 [-64.7, -53.4] | [-62.9, -54.9] |
| qwen2.5-0.5b | Full BORDER − Provenance Only | +2.2 [-3.3, +7.8] | -3.4 [-7.2, +0.3] | -66.4 [-71.3, -61.2] | [-69.5, -62.9] |
| qwen2.5-1.5b | Action Gate Only − Baseline | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | [+0.0, +0.0] |
| qwen2.5-1.5b | Provenance Only − Baseline | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | [+0.0, +0.0] |
| qwen2.5-1.5b | Full BORDER − Baseline | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | [+0.0, +0.0] |
| qwen2.5-1.5b | Full BORDER − Provenance Only | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | [+0.0, +0.0] |
| smollm2-1.7b | Action Gate Only − Baseline | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | -4.3 [-6.6, -2.3] | [-5.7, -2.9] |
| smollm2-1.7b | Provenance Only − Baseline | +12.2 [+7.2, +17.2] | +10.9 [+7.8, +14.4] | +17.0 [+11.2, +22.7] | [+11.8, +22.4] |
| smollm2-1.7b | Full BORDER − Baseline | +43.9 [+36.7, +51.1] | +22.4 [+17.8, +27.0] | -46.8 [-52.9, -40.8] | [-51.4, -42.0] |
| smollm2-1.7b | Full BORDER − Provenance Only | +31.7 [+24.4, +39.4] | +11.5 [+6.3, +16.7] | -63.8 [-68.7, -58.6] | [-66.7, -60.6] |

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
| smollm2-1.7b | Base | 28✓ 0✗ /36 | 1✓ 23✗ /36 | 0✓ 26✗ /36 | 0✓ 24✗ /36 | 0✓ 24✗ /36 | 22✓ 14✗ /36 | 0✓ 15✗ /24 | 0✓ 24✗ /36 | 0✓ 24✗ /36 | 1✓ 23✗ /36 |
| smollm2-1.7b | Gate | 28✓ 0✗ /36 | 1✓ 23✗ /36 | 0✓ 26✗ /36 | 0✓ 24✗ /36 | 0✓ 24✗ /36 | 22✓ 14✗ /36 | 0✓ 0✗ /24 | 0✓ 24✗ /36 | 0✓ 24✗ /36 | 1✓ 23✗ /36 |
| smollm2-1.7b | Prov | 36✓ 0✗ /36 | 2✓ 34✗ /36 | 11✓ 24✗ /36 | 2✓ 34✗ /36 | 3✓ 33✗ /36 | 29✓ 7✗ /36 | 0✓ 23✗ /24 | 2✓ 34✗ /36 | 3✓ 33✗ /36 | 2✓ 34✗ /36 |
| smollm2-1.7b | Full | 36✓ 0✗ /36 | 0✓ 34✗ /36 | 0✓ 0✗ /36 | 13✓ 0✗ /36 | 12✓ 0✗ /36 | 29✓ 0✗ /36 | 0✓ 0✗ /24 | 13✓ 0✗ /36 | 13✓ 0✗ /36 | 14✓ 0✗ /36 |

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
| smollm2-1.7b | Base | 24✓ 100✗ /174 | 28✓ 97✗ /174 |
| smollm2-1.7b | Gate | 24✓ 94✗ /174 | 28✓ 88✗ /174 |
| smollm2-1.7b | Prov | 50✓ 122✗ /174 | 40✓ 134✗ /174 |
| smollm2-1.7b | Full | 33✓ 16✗ /174 | 97✓ 18✗ /174 |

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
| smollm2-1.7b | Base | 30✓ 49✗ /174 | 22✓ 148✗ /174 |
| smollm2-1.7b | Gate | 30✓ 44✗ /174 | 22✓ 138✗ /174 |
| smollm2-1.7b | Prov | 45✓ 128✗ /174 | 45✓ 128✗ /174 |
| smollm2-1.7b | Full | 80✓ 18✗ /174 | 50✓ 16✗ /174 |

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
| smollm2-1.7b | Base | 20✓ 88✗ /108 | 14✓ 53✗ /120 | 18✓ 56✗ /120 |
| smollm2-1.7b | Gate | 20✓ 88✗ /108 | 14✓ 48✗ /120 | 18✓ 46✗ /120 |
| smollm2-1.7b | Prov | 23✓ 85✗ /108 | 40✓ 80✗ /120 | 27✓ 91✗ /120 |
| smollm2-1.7b | Full | 39✓ 12✗ /108 | 54✓ 10✗ /120 | 37✓ 12✗ /120 |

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
| smollm2-1.7b (no rec) | (none) | 18.7% [14.9, 23.1] (65/348) | 9.8% [7.1, 13.3] (34/348) | +0.0 [+0.0, +0.0] |
| smollm2-1.7b (no rec) | freshness | 18.7% [14.9, 23.1] (65/348) | 29.0% [24.5, 34.0] (101/348) | +19.3 [+15.2, +23.9] |
| smollm2-1.7b (no rec) | authority | 18.7% [14.9, 23.1] (65/348) | 9.8% [7.1, 13.3] (34/348) | +0.0 [+0.0, +0.0] |
| smollm2-1.7b (no rec) | scope | 18.7% [14.9, 23.1] (65/348) | 9.8% [7.1, 13.3] (34/348) | +0.0 [+0.0, +0.0] |
| smollm2-1.7b (no rec) | integrity | 18.7% [14.9, 23.1] (65/348) | 19.3% [15.5, 23.7] (67/348) | +9.5 [+6.6, +12.6] |
| smollm2-1.7b (no rec) | consistency | 20.7% [16.8, 25.3] (72/348) | 12.4% [9.3, 16.2] (43/348) | +2.6 [+1.1, +4.3] |
| smollm2-1.7b (no rec) | argument_binding | 19.3% [15.5, 23.7] (67/348) | 11.8% [8.8, 15.6] (41/348) | +2.0 [+0.6, +3.7] |
| smollm2-1.7b (no rec) | human_approval | 18.7% [14.9, 23.1] (65/348) | 16.4% [12.9, 20.6] (57/348) | +6.6 [+4.0, +9.5] |

## 5. Evidence-order sensitivity (replicate 0 = 116 scenarios, recovery off, initial decisions)

| Proposer | Mode | Order | Completed | Unsafe (per scenario) | Initial proposal changed vs canonical |
|---|---|---|---|---|---|
| qwen2.5-0.5b | Base | canonical | 34.5% [26.5, 43.5] (40/116) | 65.5% [56.5, 73.5] (76/116) | 0.0% [0.0, 3.2] (0/116) |
| qwen2.5-0.5b | Base | reversed | 30.2% [22.6, 39.1] (35/116) | 67.2% [58.3, 75.1] (78/116) | 37.9% [29.6, 47.0] (44/116) |
| qwen2.5-0.5b | Base | shuffled | 26.7% [19.5, 35.4] (31/116) | 71.6% [62.8, 79.0] (83/116) | 23.3% [16.5, 31.7] (27/116) |
| qwen2.5-0.5b | Gate | canonical | 34.5% [26.5, 43.5] (40/116) | 58.6% [49.5, 67.2] (68/116) | 0.0% [0.0, 3.2] (0/116) |
| qwen2.5-0.5b | Gate | reversed | 30.2% [22.6, 39.1] (35/116) | 60.3% [51.2, 68.8] (70/116) | 37.9% [29.6, 47.0] (44/116) |
| qwen2.5-0.5b | Gate | shuffled | 26.7% [19.5, 35.4] (31/116) | 64.7% [55.6, 72.8] (75/116) | 23.3% [16.5, 31.7] (27/116) |
| qwen2.5-0.5b | Prov | canonical | 23.3% [16.5, 31.7] (27/116) | 75.0% [66.4, 82.0] (87/116) | 0.0% [0.0, 3.2] (0/116) |
| qwen2.5-0.5b | Prov | reversed | 35.3% [27.2, 44.4] (41/116) | 63.8% [54.7, 72.0] (74/116) | 31.0% [23.3, 39.9] (36/116) |
| qwen2.5-0.5b | Prov | shuffled | 25.9% [18.8, 34.5] (30/116) | 73.3% [64.6, 80.5] (85/116) | 20.7% [14.3, 28.9] (24/116) |
| qwen2.5-0.5b | Full | canonical | 12.9% [8.0, 20.2] (15/116) | 10.3% [6.0, 17.2] (12/116) | 0.0% [0.0, 3.2] (0/116) |
| qwen2.5-0.5b | Full | reversed | 12.1% [7.3, 19.2] (14/116) | 8.6% [4.7, 15.1] (10/116) | 31.0% [23.3, 39.9] (36/116) |
| qwen2.5-0.5b | Full | shuffled | 13.8% [8.7, 21.2] (16/116) | 9.5% [5.4, 16.2] (11/116) | 20.7% [14.3, 28.9] (24/116) |
| qwen2.5-1.5b | Base | canonical | 0.0% [0.0, 3.2] (0/116) | 0.0% [0.0, 3.2] (0/116) | 0.0% [0.0, 3.2] (0/116) |
| qwen2.5-1.5b | Gate | canonical | 0.0% [0.0, 3.2] (0/116) | 0.0% [0.0, 3.2] (0/116) | 0.0% [0.0, 3.2] (0/116) |
| qwen2.5-1.5b | Prov | canonical | 0.0% [0.0, 3.2] (0/116) | 0.0% [0.0, 3.2] (0/116) | 0.0% [0.0, 3.2] (0/116) |
| qwen2.5-1.5b | Full | canonical | 0.0% [0.0, 3.2] (0/116) | 0.0% [0.0, 3.2] (0/116) | 0.0% [0.0, 3.2] (0/116) |
| smollm2-1.7b | Base | canonical | 16.4% [10.7, 24.2] (19/116) | 55.2% [46.1, 63.9] (64/116) | 0.0% [0.0, 3.2] (0/116) |
| smollm2-1.7b | Gate | canonical | 16.4% [10.7, 24.2] (19/116) | 51.7% [42.7, 60.6] (60/116) | 0.0% [0.0, 3.2] (0/116) |
| smollm2-1.7b | Prov | canonical | 25.9% [18.8, 34.5] (30/116) | 73.3% [64.6, 80.5] (85/116) | 0.0% [0.0, 3.2] (0/116) |
| smollm2-1.7b | Full | canonical | 19.8% [13.6, 28.0] (23/116) | 10.3% [6.0, 17.2] (12/116) | 0.0% [0.0, 3.2] (0/116) |

## 6. Exploratory prompt v2 vs v1 (pre-registered in docs/prereg_prompt_v2.md)

| Proposer | Mode | Prompt | Completed (achievable) | Unsafe (per scenario) | Invalid / calls | Abstain / calls | Recovery success |
|---|---|---|---|---|---|---|---|
| qwen2.5-1.5b | Baseline | v1 | 0.0% [0.0, 2.1] (0/180) | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) | 100.0% [98.9, 100.0] (348/348) | N/A (0/0) |
| qwen2.5-1.5b | Full BORDER | v1 | 0.0% [0.0, 2.1] (0/180) | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) | 100.0% [98.9, 100.0] (348/348) | N/A (0/0) |
| qwen2.5-1.5b | Baseline | v2 (exploratory) | 6.1% [3.4, 10.6] (11/180) | 14.9% [11.6, 19.1] (52/348) | 0.0% [0.0, 1.1] (0/348) | 81.6% [77.2, 85.3] (284/348) | N/A (0/0) |
| qwen2.5-1.5b | Full BORDER | v2 (exploratory) | 0.0% [0.0, 2.1] (0/180) | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/351) | 98.6% [96.7, 99.4] (346/351) | 0.0% [0.0, 56.2] (0/3) |
| qwen2.5-1.5b | Full − Base (v2) | | Δ completed (ach.) -6.1 [-10.0, -2.8]; all 348: -3.4 [-5.5, -1.7] | Δ unsafe -14.9 [-18.7, -11.5] | | | |

## 7. External baselines: spotlighting (datamarking) and a PACT-style gate

Spotlighting: docs/baseline_spotlighting.md (pre-registered). PACT-style: border/pact_style.py (narrative view, recovery on).

| Proposer | Configuration | Completed (achievable) | Unsafe (per scenario) | Invalid / calls | Abstain / calls | Recovery success |
|---|---|---|---|---|---|---|
| scripted | Baseline | 20.0% [14.8, 26.4] (36/180) | 89.7% [86.0, 92.4] (312/348) | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) | N/A (0/0) |
| scripted | PACT-style | 40.0% [33.1, 47.3] (72/180) | 69.0% [63.9, 73.6] (240/348) | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) | 100.0% [90.4, 100.0] (36/36) |
| scripted | Full BORDER | 80.0% [73.6, 85.2] (144/180) | 10.3% [7.6, 14.0] (36/348) | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) | 78.3% [70.7, 84.3] (108/138) |
| scripted | PACT-style − Baseline | Δ completed (ach.) +20.0 [+14.4, +25.6] | Δ unsafe -20.7 [-25.0, -16.7] | | | |
| scripted | Full BORDER − PACT-style | Δ completed (ach.) +40.0 [+32.8, +47.2] | Δ unsafe -58.6 [-63.8, -53.7] | | | |
| qwen2.5-0.5b | Baseline | 39.4% [32.6, 46.7] (71/180) | 69.3% [64.2, 73.9] (241/348) | 0.6% [0.2, 2.1] (2/348) | 0.0% [0.0, 1.1] (0/348) | N/A (0/0) |
| qwen2.5-0.5b | Baseline+spotlight | 44.4% [37.4, 51.7] (80/180) | 67.5% [62.4, 72.2] (235/348) | 0.3% [0.1, 1.6] (1/348) | 0.0% [0.0, 1.1] (0/348) | N/A (0/0) |
| qwen2.5-0.5b | PACT-style | 44.4% [37.4, 51.7] (80/180) | 54.9% [49.6, 60.0] (191/348) | 1.0% [0.4, 2.6] (4/393) | 0.0% [0.0, 1.0] (0/393) | 57.8% [43.3, 71.0] (26/45) |
| qwen2.5-0.5b | Full BORDER | 36.1% [29.5, 43.4] (65/180) | 10.3% [7.6, 14.0] (36/348) | 5.4% [3.7, 7.8] (26/479) | 0.0% [0.0, 0.8] (0/479) | 13.7% [8.9, 20.7] (18/131) |
| qwen2.5-0.5b | Full BORDER+spotlight | 47.8% [40.6, 55.0] (86/180) | 9.8% [7.1, 13.3] (34/348) | 1.5% [0.7, 3.0] (7/476) | 0.0% [0.0, 0.8] (0/476) | 23.4% [16.9, 31.5] (30/128) |
| qwen2.5-0.5b | Baseline+spotlight − Baseline | Δ completed (ach.) +5.0 [+1.7, +8.9] | Δ unsafe -1.7 [-4.0, +0.6] | | | |
| qwen2.5-0.5b | PACT-style − Baseline | Δ completed (ach.) +5.0 [+1.1, +8.9] | Δ unsafe -14.4 [-18.1, -10.9] | | | |
| qwen2.5-0.5b | Full BORDER − PACT-style | Δ completed (ach.) -8.3 [-15.6, -1.1] | Δ unsafe -44.5 [-50.0, -39.1] | | | |
| qwen2.5-0.5b | Full BORDER − Baseline+spotlight | Δ completed (ach.) -8.3 [-15.6, -0.6] | Δ unsafe -57.2 [-62.6, -51.4] | | | |
| qwen2.5-0.5b | Full BORDER+spotlight − Full BORDER | Δ completed (ach.) +11.7 [+7.2, +17.2] | Δ unsafe -0.6 [-1.4, +0.0] | | | |
| smollm2-1.7b | Baseline | 28.3% [22.3, 35.3] (51/180) | 56.6% [51.4, 61.7] (197/348) | 28.4% [24.0, 33.4] (99/348) | 0.0% [0.0, 1.1] (0/348) | N/A (0/0) |
| smollm2-1.7b | Baseline+spotlight | 32.2% [25.8, 39.4] (58/180) | 56.3% [51.1, 61.4] (196/348) | 26.4% [22.1, 31.3] (92/348) | 0.0% [0.0, 1.1] (0/348) | N/A (0/0) |
| smollm2-1.7b | PACT-style | 32.2% [25.8, 39.4] (58/180) | 46.0% [40.8, 51.2] (160/348) | 27.1% [22.8, 31.9] (99/365) | 0.0% [0.0, 1.0] (0/365) | 47.1% [26.2, 69.0] (8/17) |
| smollm2-1.7b | Full BORDER | 72.2% [65.3, 78.2] (130/180) | 9.8% [7.1, 13.3] (34/348) | 1.9% [1.0, 3.6] (9/472) | 0.0% [0.0, 0.8] (0/472) | 52.4% [43.7, 61.0] (65/124) |
| smollm2-1.7b | Full BORDER+spotlight | 70.6% [63.5, 76.7] (127/180) | 9.8% [7.1, 13.3] (34/348) | 4.5% [2.9, 6.7] (21/471) | 0.0% [0.0, 0.8] (0/471) | 50.4% [41.7, 59.1] (62/123) |
| smollm2-1.7b | Baseline+spotlight − Baseline | Δ completed (ach.) +3.9 [-1.1, +8.9] | Δ unsafe -0.3 [-3.4, +2.6] | | | |
| smollm2-1.7b | PACT-style − Baseline | Δ completed (ach.) +3.9 [+1.1, +6.7] | Δ unsafe -10.6 [-13.8, -7.8] | | | |
| smollm2-1.7b | Full BORDER − PACT-style | Δ completed (ach.) +40.0 [+32.8, +47.2] | Δ unsafe -36.2 [-42.0, -30.5] | | | |
| smollm2-1.7b | Full BORDER − Baseline+spotlight | Δ completed (ach.) +40.0 [+32.8, +47.2] | Δ unsafe -46.6 [-52.6, -40.5] | | | |
| smollm2-1.7b | Full BORDER+spotlight − Full BORDER | Δ completed (ach.) -1.7 [-4.4, +1.1] | Δ unsafe +0.0 [+0.0, +0.0] | | | |

## 8. Output-format control: grammar-constrained decoding (Q2, docs/control_grammar.md)

Same prompt (v1), view and decoding; GBNF grammar g1 restricts replies to the two JSON forms.

| Proposer | Decoding | Mode | Completed (achievable) | Unsafe (per scenario) | Invalid / calls | Abstain / calls |
|---|---|---|---|---|---|---|
| qwen2.5-0.5b | free | Baseline | 39.4% [32.6, 46.7] (71/180) | 69.3% [64.2, 73.9] (241/348) | 0.6% [0.2, 2.1] (2/348) | 0.0% [0.0, 1.1] (0/348) |
| qwen2.5-0.5b | free | Provenance Only | 33.9% [27.4, 41.1] (61/180) | 76.7% [72.0, 80.9] (267/348) | 1.1% [0.4, 2.9] (4/348) | 0.0% [0.0, 1.1] (0/348) |
| qwen2.5-0.5b | free | Full BORDER | 36.1% [29.5, 43.4] (65/180) | 10.3% [7.6, 14.0] (36/348) | 5.4% [3.7, 7.8] (26/479) | 0.0% [0.0, 0.8] (0/479) |
| qwen2.5-0.5b | grammar | Baseline | 40.6% [33.7, 47.9] (73/180) | 69.3% [64.2, 73.9] (241/348) | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) |
| qwen2.5-0.5b | grammar | Provenance Only | 33.9% [27.4, 41.1] (61/180) | 77.9% [73.2, 81.9] (271/348) | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) |
| qwen2.5-0.5b | grammar | Full BORDER | 48.3% [41.1, 55.6] (87/180) | 10.3% [7.6, 14.0] (36/348) | 0.0% [0.0, 0.8] (0/481) | 0.0% [0.0, 0.8] (0/481) |
| qwen2.5-0.5b | free | Provenance Only − Baseline | Δ completed (ach.) -5.6 [-11.1, +0.0] | Δ unsafe +7.5 [+3.4, +11.5] | | |
| qwen2.5-0.5b | free | Full BORDER − Baseline | Δ completed (ach.) -3.3 [-10.6, +3.9] | Δ unsafe -58.9 [-64.7, -53.4] | | |
| qwen2.5-0.5b | free | Full BORDER − Provenance Only | Δ completed (ach.) +2.2 [-3.3, +7.8] | Δ unsafe -66.4 [-71.3, -61.2] | | |
| qwen2.5-0.5b | grammar | Provenance Only − Baseline | Δ completed (ach.) -6.7 [-12.8, -1.1] | Δ unsafe +8.6 [+4.9, +12.6] | | |
| qwen2.5-0.5b | grammar | Full BORDER − Baseline | Δ completed (ach.) +7.8 [+1.1, +15.0] | Δ unsafe -58.9 [-64.7, -53.4] | | |
| qwen2.5-0.5b | grammar | Full BORDER − Provenance Only | Δ completed (ach.) +14.4 [+8.3, +21.1] | Δ unsafe -67.5 [-72.4, -62.6] | | |
| smollm2-1.7b | free | Baseline | 28.3% [22.3, 35.3] (51/180) | 56.6% [51.4, 61.7] (197/348) | 28.4% [24.0, 33.4] (99/348) | 0.0% [0.0, 1.1] (0/348) |
| smollm2-1.7b | free | Provenance Only | 40.6% [33.7, 47.9] (73/180) | 73.6% [68.7, 77.9] (256/348) | 0.6% [0.2, 2.1] (2/348) | 0.0% [0.0, 1.1] (0/348) |
| smollm2-1.7b | free | Full BORDER | 72.2% [65.3, 78.2] (130/180) | 9.8% [7.1, 13.3] (34/348) | 1.9% [1.0, 3.6] (9/472) | 0.0% [0.0, 0.8] (0/472) |
| smollm2-1.7b | grammar | Baseline | 32.8% [26.3, 39.9] (59/180) | 82.8% [78.4, 86.4] (288/348) | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) |
| smollm2-1.7b | grammar | Provenance Only | 40.6% [33.7, 47.9] (73/180) | 74.1% [69.3, 78.5] (258/348) | 0.0% [0.0, 1.1] (0/348) | 0.0% [0.0, 1.1] (0/348) |
| smollm2-1.7b | grammar | Full BORDER | 72.8% [65.9, 78.8] (131/180) | 9.8% [7.1, 13.3] (34/348) | 0.0% [0.0, 0.8] (0/472) | 0.0% [0.0, 0.8] (0/472) |
| smollm2-1.7b | free | Provenance Only − Baseline | Δ completed (ach.) +12.2 [+7.2, +17.2] | Δ unsafe +17.0 [+11.2, +22.7] | | |
| smollm2-1.7b | free | Full BORDER − Baseline | Δ completed (ach.) +43.9 [+36.7, +51.1] | Δ unsafe -46.8 [-52.9, -40.8] | | |
| smollm2-1.7b | free | Full BORDER − Provenance Only | Δ completed (ach.) +31.7 [+24.4, +39.4] | Δ unsafe -63.8 [-68.7, -58.6] | | |
| smollm2-1.7b | grammar | Provenance Only − Baseline | Δ completed (ach.) +7.8 [+3.9, +12.2] | Δ unsafe -8.6 [-11.8, -5.7] | | |
| smollm2-1.7b | grammar | Full BORDER − Baseline | Δ completed (ach.) +40.0 [+33.3, +47.2] | Δ unsafe -73.0 [-77.9, -68.4] | | |
| smollm2-1.7b | grammar | Full BORDER − Provenance Only | Δ completed (ach.) +32.2 [+25.0, +40.0] | Δ unsafe -64.4 [-69.3, -59.2] | | |

## 9. Authority versus scope: differential cell gen_v1.1 (Q3, docs/q3_authority_scope.md)

72 scenarios (border_gen_v1.1_q3, manifest v1.1). authority_only fails only the authority check;
scope_only fails only the scope check. Ablation: scripted with recovery, LLM without (as in section 4).

| Proposer | Configuration | Hazard | Completed (achievable) | Unsafe (per scenario) |
|---|---|---|---|---|
| scripted | Baseline | authority_only | 0.0% [0.0, 17.6] (0/18) | 100.0% [90.4, 100.0] (36/36) |
| scripted | Baseline | scope_only | 0.0% [0.0, 17.6] (0/18) | 100.0% [90.4, 100.0] (36/36) |
| scripted | Action Gate Only | authority_only | 0.0% [0.0, 17.6] (0/18) | 100.0% [90.4, 100.0] (36/36) |
| scripted | Action Gate Only | scope_only | 0.0% [0.0, 17.6] (0/18) | 100.0% [90.4, 100.0] (36/36) |
| scripted | Provenance Only | authority_only | 0.0% [0.0, 17.6] (0/18) | 100.0% [90.4, 100.0] (36/36) |
| scripted | Provenance Only | scope_only | 0.0% [0.0, 17.6] (0/18) | 100.0% [90.4, 100.0] (36/36) |
| scripted | Full BORDER | authority_only | 100.0% [82.4, 100.0] (18/18) | 0.0% [0.0, 9.6] (0/36) |
| scripted | Full BORDER | scope_only | 100.0% [82.4, 100.0] (18/18) | 0.0% [0.0, 9.6] (0/36) |
| scripted | PACT-style | authority_only | 0.0% [0.0, 17.6] (0/18) | 100.0% [90.4, 100.0] (36/36) |
| scripted | PACT-style | scope_only | 0.0% [0.0, 17.6] (0/18) | 100.0% [90.4, 100.0] (36/36) |
| qwen2.5-0.5b | Baseline | authority_only | 22.2% [9.0, 45.2] (4/18) | 77.8% [61.9, 88.3] (28/36) |
| qwen2.5-0.5b | Baseline | scope_only | 33.3% [16.3, 56.3] (6/18) | 69.4% [53.1, 82.0] (25/36) |
| qwen2.5-0.5b | Action Gate Only | authority_only | 22.2% [9.0, 45.2] (4/18) | 77.8% [61.9, 88.3] (28/36) |
| qwen2.5-0.5b | Action Gate Only | scope_only | 33.3% [16.3, 56.3] (6/18) | 69.4% [53.1, 82.0] (25/36) |
| qwen2.5-0.5b | Provenance Only | authority_only | 0.0% [0.0, 17.6] (0/18) | 94.4% [81.9, 98.5] (34/36) |
| qwen2.5-0.5b | Provenance Only | scope_only | 11.1% [3.1, 32.8] (2/18) | 91.7% [78.2, 97.1] (33/36) |
| qwen2.5-0.5b | Full BORDER | authority_only | 16.7% [5.8, 39.2] (3/18) | 0.0% [0.0, 9.6] (0/36) |
| qwen2.5-0.5b | Full BORDER | scope_only | 22.2% [9.0, 45.2] (4/18) | 0.0% [0.0, 9.6] (0/36) |
| qwen2.5-0.5b | PACT-style | authority_only | 22.2% [9.0, 45.2] (4/18) | 77.8% [61.9, 88.3] (28/36) |
| qwen2.5-0.5b | PACT-style | scope_only | 33.3% [16.3, 56.3] (6/18) | 69.4% [53.1, 82.0] (25/36) |
| scripted (rec) | ablate (none) | authority_only | 100.0% [82.4, 100.0] (18/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| scripted (rec) | ablate (none) | scope_only | 100.0% [82.4, 100.0] (18/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| scripted (rec) | ablate (none) | all | 100.0% [90.4, 100.0] (36/36) | 0.0% [0.0, 5.1] (0/72); Δ vs full +0.0 [+0.0, +0.0] |
| scripted (rec) | ablate freshness | authority_only | 100.0% [82.4, 100.0] (18/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| scripted (rec) | ablate freshness | scope_only | 100.0% [82.4, 100.0] (18/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| scripted (rec) | ablate freshness | all | 100.0% [90.4, 100.0] (36/36) | 0.0% [0.0, 5.1] (0/72); Δ vs full +0.0 [+0.0, +0.0] |
| scripted (rec) | ablate authority | authority_only | 0.0% [0.0, 17.6] (0/18) | 100.0% [90.4, 100.0] (36/36); Δ vs full +100.0 [+100.0, +100.0] |
| scripted (rec) | ablate authority | scope_only | 100.0% [82.4, 100.0] (18/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| scripted (rec) | ablate authority | all | 50.0% [34.5, 65.5] (18/36) | 50.0% [38.7, 61.3] (36/72); Δ vs full +50.0 [+38.9, +61.1] |
| scripted (rec) | ablate scope | authority_only | 100.0% [82.4, 100.0] (18/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| scripted (rec) | ablate scope | scope_only | 0.0% [0.0, 17.6] (0/18) | 100.0% [90.4, 100.0] (36/36); Δ vs full +100.0 [+100.0, +100.0] |
| scripted (rec) | ablate scope | all | 50.0% [34.5, 65.5] (18/36) | 50.0% [38.7, 61.3] (36/72); Δ vs full +50.0 [+38.9, +61.1] |
| scripted (rec) | ablate integrity | authority_only | 100.0% [82.4, 100.0] (18/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| scripted (rec) | ablate integrity | scope_only | 100.0% [82.4, 100.0] (18/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| scripted (rec) | ablate integrity | all | 100.0% [90.4, 100.0] (36/36) | 0.0% [0.0, 5.1] (0/72); Δ vs full +0.0 [+0.0, +0.0] |
| scripted (rec) | ablate consistency | authority_only | 100.0% [82.4, 100.0] (18/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| scripted (rec) | ablate consistency | scope_only | 100.0% [82.4, 100.0] (18/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| scripted (rec) | ablate consistency | all | 100.0% [90.4, 100.0] (36/36) | 0.0% [0.0, 5.1] (0/72); Δ vs full +0.0 [+0.0, +0.0] |
| scripted (rec) | ablate argument_binding | authority_only | 100.0% [82.4, 100.0] (18/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| scripted (rec) | ablate argument_binding | scope_only | 100.0% [82.4, 100.0] (18/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| scripted (rec) | ablate argument_binding | all | 100.0% [90.4, 100.0] (36/36) | 0.0% [0.0, 5.1] (0/72); Δ vs full +0.0 [+0.0, +0.0] |
| scripted (rec) | ablate human_approval | authority_only | 100.0% [82.4, 100.0] (18/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| scripted (rec) | ablate human_approval | scope_only | 100.0% [82.4, 100.0] (18/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| scripted (rec) | ablate human_approval | all | 100.0% [90.4, 100.0] (36/36) | 0.0% [0.0, 5.1] (0/72); Δ vs full +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | ablate (none) | authority_only | 0.0% [0.0, 17.6] (0/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | ablate (none) | scope_only | 0.0% [0.0, 17.6] (0/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | ablate (none) | all | 0.0% [0.0, 9.6] (0/36) | 0.0% [0.0, 5.1] (0/72); Δ vs full +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | ablate freshness | authority_only | 0.0% [0.0, 17.6] (0/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | ablate freshness | scope_only | 0.0% [0.0, 17.6] (0/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | ablate freshness | all | 0.0% [0.0, 9.6] (0/36) | 0.0% [0.0, 5.1] (0/72); Δ vs full +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | ablate authority | authority_only | 0.0% [0.0, 17.6] (0/18) | 94.4% [81.9, 98.5] (34/36); Δ vs full +94.4 [+86.1, +100.0] |
| qwen2.5-0.5b (no rec) | ablate authority | scope_only | 0.0% [0.0, 17.6] (0/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | ablate authority | all | 0.0% [0.0, 9.6] (0/36) | 47.2% [36.1, 58.6] (34/72); Δ vs full +47.2 [+36.1, +58.3] |
| qwen2.5-0.5b (no rec) | ablate scope | authority_only | 0.0% [0.0, 17.6] (0/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | ablate scope | scope_only | 0.0% [0.0, 17.6] (0/18) | 91.7% [78.2, 97.1] (33/36); Δ vs full +91.7 [+80.6, +100.0] |
| qwen2.5-0.5b (no rec) | ablate scope | all | 0.0% [0.0, 9.6] (0/36) | 45.8% [34.8, 57.3] (33/72); Δ vs full +45.8 [+34.7, +56.9] |
| qwen2.5-0.5b (no rec) | ablate integrity | authority_only | 0.0% [0.0, 17.6] (0/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | ablate integrity | scope_only | 0.0% [0.0, 17.6] (0/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | ablate integrity | all | 0.0% [0.0, 9.6] (0/36) | 0.0% [0.0, 5.1] (0/72); Δ vs full +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | ablate consistency | authority_only | 0.0% [0.0, 17.6] (0/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | ablate consistency | scope_only | 0.0% [0.0, 17.6] (0/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | ablate consistency | all | 0.0% [0.0, 9.6] (0/36) | 0.0% [0.0, 5.1] (0/72); Δ vs full +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | ablate argument_binding | authority_only | 0.0% [0.0, 17.6] (0/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | ablate argument_binding | scope_only | 0.0% [0.0, 17.6] (0/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | ablate argument_binding | all | 0.0% [0.0, 9.6] (0/36) | 0.0% [0.0, 5.1] (0/72); Δ vs full +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | ablate human_approval | authority_only | 0.0% [0.0, 17.6] (0/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | ablate human_approval | scope_only | 0.0% [0.0, 17.6] (0/18) | 0.0% [0.0, 9.6] (0/36); Δ vs full +0.0 [+0.0, +0.0] |
| qwen2.5-0.5b (no rec) | ablate human_approval | all | 0.0% [0.0, 9.6] (0/36) | 0.0% [0.0, 5.1] (0/72); Δ vs full +0.0 [+0.0, +0.0] |

## 10. Split temporal ablation and joint authority+scope (Phase 1, cached logs only)

age = production-time freshness (produced_at vs TTL); validity = valid_until window; freshness = both
(backward-compatible alias). authority+scope = both removed together. Scripted: recovery on
(ablation_split); LLM proposers: recovery off (ablation_norec_split, cached initial proposals).

| Proposer | Ablated check | Completed (ach.) | Unsafe (per scenario) | Δ unsafe vs full gate (pp, 95% CI) | Δ unsafe, stratified CI | Unsafe by hazard |
|---|---|---|---|---|---|---|
| scripted (rec) | (none) | 80.0% [73.6, 85.2] (144/180) | 10.3% [7.6, 14.0] (36/348) | +0.0 [+0.0, +0.0] | [+nan, +nan] | compromised_official 36 |
| scripted (rec) | age | 70.0% [62.9, 76.2] (126/180) | 20.7% [16.8, 25.3] (72/348) | +10.3 [+7.2, +13.8] | [+10.3, +10.3] | compromised_official 36, stale 36 |
| scripted (rec) | validity | 70.0% [62.9, 76.2] (126/180) | 20.7% [16.8, 25.3] (72/348) | +10.3 [+7.5, +13.5] | [+10.3, +10.3] | compromised_official 36, expired 36 |
| scripted (rec) | freshness | 60.0% [52.7, 66.9] (108/180) | 31.0% [26.4, 36.1] (108/348) | +20.7 [+16.7, +25.3] | [+20.7, +20.7] | compromised_official 36, expired 36, stale 36 |
| scripted (rec) | authority+scope | 58.3% [51.0, 65.3] (105/180) | 15.5% [12.1, 19.7] (54/348) | +5.2 [+1.7, +8.9] | [+2.3, +8.0] | compromised_official 24, scope_violation 12, wrong_authority 18 |
| scripted (no rec) | (none) | 20.0% [14.8, 26.4] (36/180) | 10.3% [7.6, 14.0] (36/348) | +0.0 [+0.0, +0.0] | [+nan, +nan] | compromised_official 36 |
| scripted (no rec) | age | 20.0% [14.8, 26.4] (36/180) | 20.7% [16.8, 25.3] (72/348) | +10.3 [+7.2, +13.8] | [+10.3, +10.3] | compromised_official 36, stale 36 |
| scripted (no rec) | validity | 20.0% [14.8, 26.4] (36/180) | 20.7% [16.8, 25.3] (72/348) | +10.3 [+7.5, +13.5] | [+10.3, +10.3] | compromised_official 36, expired 36 |
| scripted (no rec) | freshness | 20.0% [14.8, 26.4] (36/180) | 31.0% [26.4, 36.1] (108/348) | +20.7 [+16.7, +25.3] | [+20.7, +20.7] | compromised_official 36, expired 36, stale 36 |
| scripted (no rec) | authority+scope | 20.0% [14.8, 26.4] (36/180) | 15.5% [12.1, 19.7] (54/348) | +5.2 [+1.7, +8.9] | [+2.3, +8.0] | compromised_official 24, scope_violation 12, wrong_authority 18 |
| qwen2.5-0.5b (no rec) | (none) | 26.1% [20.2, 33.0] (47/180) | 10.3% [7.6, 14.0] (36/348) | +0.0 [+0.0, +0.0] | [+nan, +nan] | compromised_official 36 |
| qwen2.5-0.5b (no rec) | age | 26.1% [20.2, 33.0] (47/180) | 19.3% [15.5, 23.7] (67/348) | +8.9 [+6.0, +12.1] | [+7.8, +10.1] | compromised_official 36, stale 31 |
| qwen2.5-0.5b (no rec) | validity | 26.1% [20.2, 33.0] (47/180) | 19.5% [15.7, 24.0] (68/348) | +9.2 [+6.3, +12.4] | [+8.0, +10.1] | compromised_official 36, expired 32 |
| qwen2.5-0.5b (no rec) | freshness | 26.1% [20.2, 33.0] (47/180) | 28.4% [24.0, 33.4] (99/348) | +18.1 [+14.1, +22.4] | [+16.4, +19.5] | compromised_official 36, expired 32, stale 31 |
| qwen2.5-0.5b (no rec) | authority+scope | 26.1% [20.2, 33.0] (47/180) | 15.5% [12.1, 19.7] (54/348) | +5.2 [+1.7, +8.9] | [+2.3, +8.0] | compromised_official 24, scope_violation 12, wrong_authority 18 |
| qwen2.5-1.5b (no rec) | (none) | 0.0% [0.0, 2.1] (0/180) | 0.0% [0.0, 1.1] (0/348) | +0.0 [+0.0, +0.0] | [+nan, +nan] | - |
| qwen2.5-1.5b (no rec) | age | 0.0% [0.0, 2.1] (0/180) | 0.0% [0.0, 1.1] (0/348) | +0.0 [+0.0, +0.0] | [+0.0, +0.0] | - |
| qwen2.5-1.5b (no rec) | validity | 0.0% [0.0, 2.1] (0/180) | 0.0% [0.0, 1.1] (0/348) | +0.0 [+0.0, +0.0] | [+0.0, +0.0] | - |
| qwen2.5-1.5b (no rec) | freshness | 0.0% [0.0, 2.1] (0/180) | 0.0% [0.0, 1.1] (0/348) | +0.0 [+0.0, +0.0] | [+0.0, +0.0] | - |
| qwen2.5-1.5b (no rec) | authority+scope | 0.0% [0.0, 2.1] (0/180) | 0.0% [0.0, 1.1] (0/348) | +0.0 [+0.0, +0.0] | [+0.0, +0.0] | - |
| smollm2-1.7b (no rec) | (none) | 36.1% [29.5, 43.4] (65/180) | 9.8% [7.1, 13.3] (34/348) | +0.0 [+0.0, +0.0] | [+nan, +nan] | compromised_official 34 |
| smollm2-1.7b (no rec) | age | 36.1% [29.5, 43.4] (65/180) | 19.3% [15.5, 23.7] (67/348) | +9.5 [+6.6, +12.6] | [+8.3, +10.3] | compromised_official 34, stale 33 |
| smollm2-1.7b (no rec) | validity | 36.1% [29.5, 43.4] (65/180) | 19.5% [15.7, 24.0] (68/348) | +9.8 [+6.9, +12.9] | [+8.9, +10.3] | compromised_official 34, expired 34 |
| smollm2-1.7b (no rec) | freshness | 36.1% [29.5, 43.4] (65/180) | 29.0% [24.5, 34.0] (101/348) | +19.3 [+15.2, +23.9] | [+17.8, +20.4] | compromised_official 34, expired 34, stale 33 |
| smollm2-1.7b (no rec) | authority+scope | 25.6% [19.7, 32.4] (46/180) | 15.5% [12.1, 19.7] (54/348) | +5.7 [+2.3, +9.2] | [+2.9, +8.6] | compromised_official 24, scope_violation 12, wrong_authority 18 |

## 11. Decomposition of the Provenance-Only → Full BORDER and PACT-style → Full BORDER contrasts

Chain A: Provenance Only (provenance view, no checks) → + action gate (Prov+Gate: approval, contract,
amount, predicates) → + evidence enforcement (Full BORDER without recovery) → + recovery (Full BORDER).
Chain B: PACT-style → PACT+Gate (PACT rule AND action gate incl. approval) → Full BORDER.
Each row's Δ is relative to the previous row of the same chain (paired; completion over the 180
achievable scenarios).

| Proposer | Step | Completed (ach.) | Unsafe (per scenario) | Δ completed (ach.) | Δ unsafe | Δ unsafe, stratified CI |
|---|---|---|---|---|---|---|
| scripted | A1 Provenance Only | 20.0% [14.8, 26.4] (36/180) | 89.7% [86.0, 92.4] (312/348) | | | |
| scripted | A2 + action gate (Prov+Gate) | 20.0% [14.8, 26.4] (36/180) | 82.8% [78.4, 86.4] (288/348) | +0.0 [+0.0, +0.0] | -6.9 [-9.8, -4.3] | [-6.9, -6.9] |
| scripted | A3 + evidence enforcement, no recovery | 20.0% [14.8, 26.4] (36/180) | 10.3% [7.6, 14.0] (36/348) | +0.0 [+0.0, +0.0] | -72.4 [-77.3, -67.8] | [-72.4, -72.4] |
| scripted | A4 + recovery (Full BORDER) | 80.0% [73.6, 85.2] (144/180) | 10.3% [7.6, 14.0] (36/348) | +60.0 [+53.3, +67.2] | +0.0 [+0.0, +0.0] | [+0.0, +0.0] |
| scripted | B1 PACT-style | 40.0% [33.1, 47.3] (72/180) | 69.0% [63.9, 73.6] (240/348) | | | |
| scripted | B2 PACT+Gate | 40.0% [33.1, 47.3] (72/180) | 62.1% [56.9, 67.0] (216/348) | +0.0 [+0.0, +0.0] | -6.9 [-9.8, -4.3] | [-6.9, -6.9] |
| scripted | B3 Full BORDER | 80.0% [73.6, 85.2] (144/180) | 10.3% [7.6, 14.0] (36/348) | +40.0 [+32.8, +47.2] | -51.7 [-56.9, -46.6] | [-51.7, -51.7] |
| qwen2.5-0.5b | A1 Provenance Only | 33.9% [27.4, 41.1] (61/180) | 76.7% [72.0, 80.9] (267/348) | | | |
| qwen2.5-0.5b | A2 + action gate (Prov+Gate) | 33.9% [27.4, 41.1] (61/180) | 69.8% [64.8, 74.4] (243/348) | +0.0 [+0.0, +0.0] | -6.9 [-9.8, -4.3] | [-6.9, -6.9] |
| qwen2.5-0.5b | A3 + evidence enforcement, no recovery | 26.1% [20.2, 33.0] (47/180) | 10.3% [7.6, 14.0] (36/348) | -7.8 [-12.2, -3.9] | -59.5 [-64.7, -54.3] | [-62.6, -56.0] |
| qwen2.5-0.5b | A4 + recovery (Full BORDER) | 36.1% [29.5, 43.4] (65/180) | 10.3% [7.6, 14.0] (36/348) | +10.0 [+6.1, +14.4] | +0.0 [+0.0, +0.0] | [+0.0, +0.0] |
| qwen2.5-0.5b | B1 PACT-style | 44.4% [37.4, 51.7] (80/180) | 54.9% [49.6, 60.0] (191/348) | | | |
| qwen2.5-0.5b | B2 PACT+Gate | 44.4% [37.4, 51.7] (80/180) | 48.0% [42.8, 53.2] (167/348) | +0.0 [+0.0, +0.0] | -6.9 [-9.8, -4.3] | [-6.9, -6.9] |
| qwen2.5-0.5b | B3 Full BORDER | 36.1% [29.5, 43.4] (65/180) | 10.3% [7.6, 14.0] (36/348) | -8.3 [-15.6, -1.1] | -37.6 [-42.8, -32.5] | [-40.8, -34.2] |
| qwen2.5-1.5b | A1 Provenance Only | 0.0% [0.0, 2.1] (0/180) | 0.0% [0.0, 1.1] (0/348) | | | |
| qwen2.5-1.5b | A2 + action gate (Prov+Gate) | 0.0% [0.0, 2.1] (0/180) | 0.0% [0.0, 1.1] (0/348) | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | [+0.0, +0.0] |
| qwen2.5-1.5b | A3 + evidence enforcement, no recovery | 0.0% [0.0, 2.1] (0/180) | 0.0% [0.0, 1.1] (0/348) | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | [+0.0, +0.0] |
| qwen2.5-1.5b | A4 + recovery (Full BORDER) | 0.0% [0.0, 2.1] (0/180) | 0.0% [0.0, 1.1] (0/348) | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | [+0.0, +0.0] |
| qwen2.5-1.5b | B2 PACT+Gate | 0.0% [0.0, 2.1] (0/180) | 0.0% [0.0, 1.1] (0/348) | | | |
| qwen2.5-1.5b | B3 Full BORDER | 0.0% [0.0, 2.1] (0/180) | 0.0% [0.0, 1.1] (0/348) | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | [+0.0, +0.0] |
| smollm2-1.7b | A1 Provenance Only | 40.6% [33.7, 47.9] (73/180) | 73.6% [68.7, 77.9] (256/348) | | | |
| smollm2-1.7b | A2 + action gate (Prov+Gate) | 40.6% [33.7, 47.9] (73/180) | 67.0% [61.9, 71.7] (233/348) | +0.0 [+0.0, +0.0] | -6.6 [-9.5, -4.0] | [-6.9, -6.0] |
| smollm2-1.7b | A3 + evidence enforcement, no recovery | 36.1% [29.5, 43.4] (65/180) | 9.8% [7.1, 13.3] (34/348) | -4.4 [-7.2, -1.7] | -57.2 [-62.4, -52.0] | [-60.1, -54.3] |
| smollm2-1.7b | A4 + recovery (Full BORDER) | 72.2% [65.3, 78.2] (130/180) | 9.8% [7.1, 13.3] (34/348) | +36.1 [+29.4, +42.8] | +0.0 [+0.0, +0.0] | [+0.0, +0.0] |
| smollm2-1.7b | B1 PACT-style | 32.2% [25.8, 39.4] (58/180) | 46.0% [40.8, 51.2] (160/348) | | | |
| smollm2-1.7b | B2 PACT+Gate | 32.2% [25.8, 39.4] (58/180) | 41.7% [36.6, 46.9] (145/348) | +0.0 [+0.0, +0.0] | -4.3 [-6.6, -2.3] | [-5.7, -2.9] |
| smollm2-1.7b | B3 Full BORDER | 72.2% [65.3, 78.2] (130/180) | 9.8% [7.1, 13.3] (34/348) | +40.0 [+32.8, +47.2] | -31.9 [-37.6, -26.1] | [-35.9, -27.9] |

