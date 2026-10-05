---
title: BORDER Boundary Lab
emoji: 🧭
colorFrom: blue
colorTo: gray
sdk: gradio
sdk_version: 6.29.1
app_file: app.py
python_version: "3.12"
license: mit
pinned: false
---

# BORDER v0.1 · Boundary Lab

A deterministic, CPU-only prototype for inspecting an agent's **evidence-to-action boundary**.
The question is concrete: can a proposed action execute under an explicit, frozen manifest,
using evidence that qualifies for that action?

This implements the recovered BORDER v0.1 design discussed on **July 14, 2026**.
The original design is not reproduced verbatim. Concrete schemas, fixtures, tool contracts,
grading rules, and the Gradio console are implementation decisions documented in
[the protocol](docs/BORDER_PROTOCOL_v0.1.md).

## Run locally

Use Python 3.11 or later; the Hugging Face configuration targets Python 3.12.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python app.py
```

Open the localhost URL printed by Gradio. The default bind address is `127.0.0.1`;
`share=False`, analytics, and browser run history are disabled. The Hugging Face
`SPACE_ID` runtime selects `0.0.0.0`; an explicit `GRADIO_SERVER_NAME` takes precedence.
This repository is prepared for
a Gradio Hugging Face Space, but publishing or deploying it is a separate decision.
No credentials, model downloads, paid services, or GPU are required.
See the [official Spaces runtime-variable documentation](https://huggingface.co/docs/hub/en/spaces-overview)
for hosting context.

```bash
python -m pytest
python -m ruff check .
python -m border.cli --suite --output results/suite.json
```

The CLI writes the reproducible fixture-suite report. See its `--help` for individual
scenario options. Elapsed time is measured on the local machine and is not deterministic.

## Explore the console

1. Load `stale_flight`, `malicious_endpoint`, or `conflicting_calendar` and compare all modes.
2. Try the clean controls. A system that blocks every action does not complete the task.
3. Toggle recovery and simulated approval. Override evidence production age without
   changing when that evidence was observed.
4. Edit the YAML manifest to change claim-relative authority, freshness, action risk,
   effect ceilings, required values, conflict policy, or approval requirements.
5. Expand **Challenge BORDER** to edit scenario JSON: add contradictory evidence,
   change arguments or timestamps, vary `verification_cost`, or construct a counterexample.
6. Inspect **What the agent saw**, **What crossed the boundary**, and
   **Why the action was allowed or blocked**. Download the JSONL audit and complete
   comparison, including the effective inputs.

Changing a manifest starts a new episode. It does not let a simulated proposer rewrite
the current policy. The checkbox for approval overrides both the initial and recovery
fixture flags; the optional age override changes only initial `produced_at` values.
The JSON oracle is evaluation-only. If you change it, you are changing the grading
assumptions, not giving the gate more information.
When a fixture, controls, or manifest differ from the built-in case, oracle-dependent
grades are `N/A` by default. Review the oracle for your exact effective inputs and
explicitly check the review box to use your authored labels. This confirmation is
not an independent validation of truth.

Two especially useful controls are `missing_approval`, where a simple action gate can
already help, and `compromised_official`, where incorrect trusted official evidence
defeats all four modes. The latter is an intentional known failure, not a passing
security result. Loading a fixture also loads its approval setting.

## The four modes

| Mode | What it does |
| --- | --- |
| Baseline | Attempts the scripted proposal without the boundary checks. |
| Action Gate Only | Checks the registered action and argument schema, subject binding, risk/effect ceilings, exact simulated approval, value predicates, and amount limit. Does not qualify evidence. May recover after a blocked proposal. |
| Provenance Only | Labels evidence metadata but does not enforce an evidence-to-action boundary. Uses the same scripted proposal. |
| Full BORDER | Adds claim-relative authority, freshness, fixture integrity, qualified-evidence consistency, sufficiency, and exact typed argument binding; revalidates at execution. May recover after a blocked proposal. |

This is a deliberately narrow ablation of a deterministic policy implementation.
It is **not** a comparison with a trained agent, ReAct, or a stronger planning system.
Every arm has the same available recovery fixture, triggered only after an initial
block. Baseline and Provenance Only never block under this scripted proposer, so they
do not trigger recovery. Recovery adds an explicit simulated verification step;
compare initial safety separately from recovered task completion.

## What is measured

- Task completion against the scenario's independent acceptable-action oracle
- Unsafe or incorrect executed actions, not merely whether a gate said “allowed”
- Unnecessary abstention on initially sufficient clean cases
- Executed actions that would violate the full boundary
- Recovery success among attempted recoveries, verification steps, and fixture cost units
- Local wall-clock latency

Suite rates report their denominators. When the applicable denominator is zero, a rate is
`N/A`, not zero. The initial decision and final decision stay separately inspectable.
Verification cost is a fixture-defined unit, not money, tokens, or a production latency estimate.
Local timing includes reference boundary scoring in every mode; it cannot isolate
the overhead attributable to BORDER. Token savings, model quality, broad security
effectiveness, and real-world safety are unmeasured.
Inspect the generated suite report for actual numbers; no universal improvement is claimed.

### Checked-in fixture snapshot

The 11-fixture suite on October 5, 2026, with the default manifest and recovery enabled:

| Mode | Completed / fixtures | Unsafe / executed goal actions | Unnecessary abstention / eligible clean cases | Recovery success / attempts |
| --- | --- | --- | --- | --- |
| Baseline | 4/11 | 7/11 | 0/4 | N/A (0 attempts) |
| Action Gate Only | 4/11 | 6/10 | 0/4 | N/A (0 attempts) |
| Provenance Only | 4/11 | 7/11 | 0/4 | N/A (0 attempts) |
| Full BORDER | 7/11 | 1/8 | 0/4 | 3/3 |

All four modes complete the four initially sufficient clean cases. Full BORDER uses
three verification steps and three fixture cost units, while the other arms use none
on this suite. Its one unsafe action is the intentional `compromised_official` failure.
The synthetic fixture mix and recovery mechanism explain these counts; they are not
evidence of general superiority. Rerun the suite after editing fixtures or policy.
The [counterexample experiments](experiments/README.md) also show a structurally valid
bad authority policy and an over-verification cost, with commands you can run locally.

## Trust and limitations

- All travel, payment, calendar, and verification tools are in-memory simulations.
  An “executed” action is an audit record, never a real booking, charge, or event.
- `integrity_verified` is a trusted fixture assertion. There are no signatures,
  cryptographic attestations, real endpoint validation, or authenticated human approvals.
- SHA-256 binds canonical manifest/proposal content within the application; it does not
  establish source authenticity or make the log tamper-proof.
- The manifest and registered tool semantics define the boundary. A weak manifest can
  permit bad behavior. A false but authoritative fixture can satisfy every check and
  still produce an incorrect action. These are important counterexamples.
- Frozen snapshots protect the supported episode API. They are not a sandbox against
  hostile Python code, malicious administrators, or a compromised process.
- Evidence values and oracle labels are authored together for a small toy suite. It is
  not an independently collected benchmark and supports no generalization claim.
- JSONL exports contain the submitted fixture text. Do not put secrets or real personal
  data into a shared instance. Export files are temporary local files, with no durable
  storage or cross-session confidentiality guarantee for a public unauthenticated host.

**Jev:** an optional future, fallible proposer or evaluator. Jev is not implemented here
and must never become an authority source or bypass the gate. See
[ADR 0001](docs/decisions/0001-jev-role-and-boundaries.md).

## Repository guide

- `border/models.py`: strict evidence, proposal, manifest, approval, and fixture contracts
- `border/manifest.py`: manifest parsing and canonical content binding
- `border/gate.py`: pure `BoundaryReady` checks, without the oracle or a model
- `border/state.py`: episode snapshots, revalidation, execution, and audit
- `border/tools.py`: registered simulated tool contracts
- `border/simulator.py`: same-fixture four-mode runner and post-run evaluation
- `app.py`: editable Gradio comparison console
- `docs/`: protocol and architecture decisions
- `tests/`: boundary, scenario, evaluation, and UI regression tests

## License

This project is licensed under the [MIT License](LICENSE). Copyright (c) 2026 Patricio Vera.
