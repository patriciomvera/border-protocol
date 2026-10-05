# ADR 0001: Jev is a fallible proposer or evaluator, never an authority

- Status: accepted for this prototype
- Date: October 5, 2026
- Context: recovered BORDER v0.1 design discussion, July 14, 2026

## Context

BORDER separates observations, operational evidence, and permission to execute.
Jev may be useful in a later iteration for proposing actions, summarizing an episode,
generating test cases, or evaluating outcomes. Treating its output as inherently
authoritative would collapse the boundary this prototype is intended to examine.

## Decision

Jev is optional and is not implemented in v0.1. The shipped proposer is deterministic
and scripted; the evaluator is a fixture-based post-run comparison.

If integrated later, Jev may:

- Produce proposals using the same strict proposal schema
- Suggest a permitted verification action or a revised proposal
- Supply fallible analysis, narrative, or evaluation hypotheses
- Generate candidate challenge fixtures for independent review

Jev must not:

- Rewrite an active episode's manifest, authority order, tool contracts, or evidence history
- Declare its own output authoritative solely because it produced or approved that output
- Convert narrative into authenticated approval or fixture integrity
- Bypass `BoundaryReady`, exact critical argument binding, or execution-time revalidation
- Receive evaluation oracle labels while acting as the proposer or gate
- Grade its own proposals as ground truth without an independent evaluation contract

The existing gate remains deterministic and separately inspectable. Any future model
integration must identify the source of its evidence, retain clean controls and known
counterexamples, and report new costs and failure modes separately from this toy suite.

## Consequences

The current application works offline after dependency installation, without credentials,
network service calls, GPU, or model downloads. It tests boundary rules rather than
language-model reasoning quality. A later Jev experiment will need separate authority,
cost, data-sharing, and evaluation decisions; this ADR does not authorize those integrations.
