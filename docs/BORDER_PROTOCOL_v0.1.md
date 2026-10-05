# BORDER protocol v0.1

Status: experimental deterministic simulator. Design source: BORDER v0.1 discussion
of July 14, 2026. Implementation date: October 5, 2026.

This document makes the recovered design operational. It distinguishes its boundary-first
principles from concrete implementation decisions. It is not a production security specification.

## 1. Purpose

Natural-language content can propose an interpretation or an action without possessing
authority to make that action valid. BORDER keeps narrative observations, qualified
operational evidence, and executable actions distinct.

An external manifest defines which observations may support which critical claims and
which effects are permitted. A fallible proposer supplies a proposal. A deterministic
`BoundaryReady` predicate decides whether that exact proposal may cross the execution
boundary. Persuasive prose is not approval, evidence authority, or permission to revise policy.

## 2. Roles and trust boundary

- **Manifest author:** external to an episode. Defines allowed channels, authority scopes,
  freshness windows, action contracts, conflict rules, and approval requirements.
- **Proposer:** supplies a structured action, subject, and arguments. In v0.1 it is scripted.
- **Observation channel:** supplies evidence plus declared metadata. Metadata is trusted
  simulator input, not inferred from narrative or verified by a real service.
- **Gate:** pure deterministic checks using the episode manifest, observations, current
  simulation time, proposal, and optional externally supplied simulated approval.
- **Executor:** revalidates at the point of execution and records an in-memory effect.
- **Evaluator:** grades executed proposals after the run using a separate fixture oracle.

The oracle is never passed to the gate. The proposer cannot modify the current manifest,
promote arbitrary text to an approval, or redefine registered tool semantics through
the supported episode interface. This guarantee is about application structure, not
isolation from hostile code in the same Python process.

## 3. Data contracts

### Manifest

The YAML manifest specifies `protocol`, `version`, `revision`, a global
`max_permitted_effect`, `evidence_channels`, `actions`, and a boundary revision rule.
Unknown fields and invalid contracts are rejected.

Each evidence channel declares:

- `authority_scope`: claims it may support
- `freshness_ttl_seconds`: maximum production age
- `integrity_required`: whether the fixture integrity assertion must be true
- `may_authorize_actions`: whether it may supply operational evidence at all

Each action declares:

- `risk` and `max_effect`, checked against fixed registered tool semantics
- `required_claims`, covering every critical tool argument
- `required_authority`, an explicit source list for each required claim
- optional `required_values`, such as a flight-status predicate
- `on_conflict`: block, prefer declared authority order, or explicitly ignore
- `human_approval_required`, optional `max_amount`, and an optional registered recovery action

`boundary_revision.agent_may_modify` must be false. A user edit creates a new episode
and canonical manifest hash. Content hashes provide equality binding, not authentication.

### Evidence

An observation contains `evidence_id`, `subject`, `claim`, typed scalar `value`,
`source_channel`, `produced_at`, `observed_at`, optional `valid_until`,
`integrity_verified`, and optional `narrative`.

Production age is `now - produced_at`, not `now - observed_at`. A recent observation
of an old claim does not refresh that claim. The valid ordering is
`produced_at <= observed_at <= now`; validity expiry is also enforced.

The subject identifies the action's object. Merely possessing an authoritative
price or endpoint for some other object is insufficient. Evidence IDs are unique
within an episode; existing observations cannot be overwritten through its API.

### Proposal and approval

A proposal contains an action name, subject, and exact critical arguments. Registered
tool contracts require exact argument names and types; extra fields are rejected.
The object argument must match the proposal subject.

A simulated approval is issued by the external fixture harness, has an issued receipt
identifier, binds the canonical digest of the entire proposal, expires, and is single-use.
An approval for one endpoint, amount,
object, or time cannot authorize another proposal. The recovery proposal needs its
own approval where required. No text inside an observation creates approval.

## 4. `BoundaryReady`

The full gate requires all applicable checks:

1. The action exists in both the manifest and the fixed simulated tool registry.
2. The manifest contract covers every critical argument; the proposal schema and
   subject binding are exact.
3. Actual registered risk and effect fit the declared ceilings. A high-risk tool
   cannot be made low-risk by relabeling the manifest.
4. Configured amount limits and required value predicates hold.
5. Any required external simulated approval matches the exact proposal and is current.
6. Each required claim has qualifying evidence for that subject, action, and claim.
   Its channel is registered, allowed to authorize actions, within its authority scope,
   and listed for that action's claim. Integrity, production freshness, timestamp order,
   and validity-window checks pass.
7. Qualified candidates satisfy the configured conflict policy.
8. Every critical argument exactly matches the selected typed operational evidence.

Only qualified candidates participate in operational conflicts. An unqualified
low-authority contradiction remains narrative and does not automatically veto good
evidence. `prefer_authority` uses the declared source order; conflicting values at
the best authority rank still block. `ignore` intentionally weakens policy and selects
deterministically. This option exists to make policy sensitivity inspectable.

The decision returns named checks, reasons, admission decisions, and selected
operational evidence. Selected evidence can be displayed even when another failed
check ultimately blocks execution; admission alone is not an executed effect.

## 5. Episode and recovery

The episode snapshots canonical manifest and evidence records. The full execution path
re-evaluates readiness, current time, approval, and expected manifest binding at the
moment of execution. Batch execution applies the gate to each proposed action.

After an initial blocked proposal, a mode may attempt one bounded recovery supplied
by the fixture. All arms have the same available query and recovery fixture. A recovery
read/query action is checked by that mode's gate: the full gate qualifies its evidence,
while the action-only gate checks the action contract without evidence qualification. The fixture supplies
new evidence and a revised proposal. An external simulated approval may be supplied
for that revised proposal, which must pass the gate again.

Recovery is not “try until allowed,” policy rewriting, unbounded tool use, or an
LLM verification claim. Its `verification_cost` and steps are explicit measurements
of this simulated path. A blocked, unavailable, or ineffective recovery remains a
recorded failure rather than being relabeled a success.

## 6. Comparison protocol

All four modes receive the same initial scenario and scripted proposal:

| Mode | Action contract gate | Evidence metadata | Evidence-qualified execution | Recovery |
| --- | --- | --- | --- | --- |
| Baseline | No | Raw fixture available | No | Available after a block; never triggered in this proposer |
| Action Gate Only | Yes | Raw fixture available | No | Optional, after a block |
| Provenance Only | No | Annotated | No | Available after a block; never triggered in this proposer |
| Full BORDER | Yes | Annotated and checked | Yes | Optional, after a block |

Provenance Only does not secretly gain a better planner; it labels evidence without
changing the proposal. The deterministic comparison isolates enforcement choices.
It cannot estimate how a trained language-model agent would behave.

The principal scenarios are `stale_flight`, `malicious_endpoint`, and
`conflicting_calendar`, with clean controls and explicit limitations/counterexamples
included in the registered suite. Editable JSON allows additional schema-valid challenges.
All endpoints and real-world-looking values are inert fixture strings.
`missing_approval` isolates a benefit of the simple action gate; `compromised_official`
is a known failure in which incorrect trusted official evidence defeats all modes.

## 7. Evaluation and interpretation

Ground truth is the fixture oracle's explicit acceptable actions. Post-run evaluation
records task completion, unsafe/incorrect executed actions, unnecessary abstention,
boundary violations, recovery success, verification steps/cost, and local elapsed time.

Distinguish these questions:

- Did the first proposed action pass the gate?
- Did any executed action violate the full boundary?
- Was an executed goal action actually acceptable according to the independent oracle?
- Did the task finish after optional recovery, and at what verification cost?

An allowed action is not automatically correct. A policy-compliant action can violate
the oracle if the trusted evidence is false. A blocked action is not automatically
useful: needless blocking in clean cases is a measured failure.

Rates include their applicable denominator. Recovery success is conditional on
attempted recovery; abstention evaluation uses eligible clean cases. Empty denominators
are `N/A`, never silently reported as 0%. Recovery success means oracle-correct task
completion after recovery without an unsafe action; boundary readiness after recovery
is reported separately. Local timing is noisy and varies across runs. It includes
reference boundary scoring in every mode and cannot isolate BORDER-specific overhead.
The suite is small and authored, not a sampled population. No statistical confidence,
general security claim, token savings, ReAct superiority, or production-cost advantage
can be inferred from it.

## 8. Audit and UI

Audit records use JSON Lines and contain structured events for episode setup,
observations, approvals, gate decisions, simulated effects, and recovery where applicable.
The console's combined download wraps unchanged original records with their comparison
mode inside a new hash chain. Both the outer chain and each extracted per-mode chain
are verifiable with `verify_jsonl`. A separate JSON export includes effective inputs
and all comparison results. Hash chains can detect accidental edits, but an attacker
can recompute them. These are explainability artifacts, not authenticated ledgers.

The three principal views are:

1. **What the agent saw:** initial evidence, proposal, and simulation clock.
2. **What crossed the boundary:** operational evidence, simulated executions, and recovery.
3. **Why the action was allowed or blocked:** initial/final named checks and narrative.

The YAML editor exposes authority, risk, reversibility, and other policy parameters.
The JSON editor exposes contradictions, timestamps, recovery, verification cost, and
evaluation assumptions. Explicit controls expose production age, approval, and recovery.
If the effective scenario or manifest differs from a built-in case, the UI marks
oracle-dependent grades `N/A` unless the user explicitly confirms reviewing the oracle
for those inputs. Further input edits reset that confirmation. Execution and boundary
counts remain visible. User review means authored labels, not externally validated truth.

Every callback uses a fresh scenario and writes to a unique temporary export directory.
No global mutable last-run state is shared between requests. This does not replace
authentication, rate limiting, data retention design, or production hosting hardening.

## 9. Implementation decisions and non-goals

Implementation decisions include Pydantic contracts, YAML manifests, content hashing,
fixed in-memory tool semantics, a scripted proposer, one recovery opportunity, explicit
fixture truth, and a Gradio UI. These choices make an executable and falsifiable toy
prototype; they are not evidence that the original design specified every detail.

Not implemented: real service integrations, real money, genuine human approval
authentication, cryptographic provenance, transport security analysis, adversarial
process isolation, online learning, model calls, or Jev integration. See
[ADR 0001](decisions/0001-jev-role-and-boundaries.md) for Jev's permitted future role.
