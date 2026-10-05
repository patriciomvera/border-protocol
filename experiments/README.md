# Counterexamples to try

## Structurally valid, unsafe policy

`bad_policy.yaml` assigns payment authority to email. With the malicious endpoint
fixture, Full BORDER complies with this policy and executes the wrong action.
This is a visible policy-design failure, not a boundary violation.

```bash
python -m border.cli --scenario malicious_endpoint --manifest experiments/bad_policy.yaml --output results/bad_policy.json
```

## Trusted source is wrong

```bash
python -m border.cli --scenario compromised_official
```

Every arm executes an oracle-incorrect action. Correct provenance and verified
fixture integrity cannot establish truth. No online identity or signature system
is implemented; these are metadata assertions in an explicitly trusted simulator.

## Over-verification

Set local_cache.freshness_ttl_seconds to zero and run clean_calendar.
It will block a fixture-labeled legitimate local hold. This makes the usability
cost of policy choices visible. Do not relabel the fixture after seeing a result
merely to make a preferred mode look better.

## Reproducibility

For fixed inputs, JSON decisions and audit records are byte-stable. Wall-clock
elapsed_ms fields are measurement noise and intentionally excluded by
border.simulator.semantic_result. Comparisons use the same scripted proposals
and available query fixture. The independent oracle is never passed to the gate.
