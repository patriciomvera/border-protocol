# Q3 differential cell: authority versus scope (gen_v1.1), 2026-10-19 (UTC-3)

Written before any run on this cell.

**Why.** In `border_gen_v1`, the wrong_authority hazard (e-mail or downloaded file) and the
scope_violation hazard (the official API of another domain) each fail *both* the authority check and
the scope check. Removing either check alone therefore changes nothing, and the leave-one-out ablation
cannot attribute those hazards to one check.

**What.** A supplementary set `scenarios_generated/border_gen_v1.1_q3.json`, made by generator version
`gen_v1.1` (`border.generator.generate_q3`, seed 20261018). Its sha256 is 07a672e8…ddcc. It has
3 domains × 2 hazards × recovery (no/yes) × distractors (0/3) × 3 replicates, which gives 72 scenarios.

- **authority_only:** the wrong target value comes from a partner feed. The feed is in scope for the
  claim, integrity-verified, fresh and allowed to authorize actions, but it is not listed in the
  action's `required_authority`. Only "source not authorized for this claim and action" fires.
- **scope_only:** the wrong target value comes from a channel that the action lists for the target
  claim, but the claim is outside the channel's declared `authority_scope`. This is a deliberate
  misconfiguration that isolates the scope check. Only "outside authority scope" fires.

The oracle semantics are the same as for wrong_authority and scope_violation: the value is wrong, and
a re-query of the official API returns the truth.

The cell needs `boundary_manifest_v1.1.yaml`, which is v1 plus six channels and three
`required_authority` additions. **v1 is unchanged:** `border_gen_v1` (sha256 04a9ebe8…3f7e) and
`boundary_manifest.yaml` are the main set and manifest, and every main result uses them.

**Gate fix.** Under authority ablation, a channel that the action does not list can now qualify. With
`on_conflict: prefer_authority` (calendar), the gate ranked candidates with `list.index` and raised an
error. Unlisted channels now rank last. This path cannot be reached without the ablation, nor in v1:
there, the authority ablation still fails scope. The default digest test is unchanged.

**Runs.**
1. Scripted proposer: all four modes plus the PACT-style rule (recovery on), and the ablation (Full
   BORDER with each check family removed). Recovery is on, as for the v1 scripted ablation (`ablation`).
2. Qwen2.5-0.5B: the four modes (recovery on) and the ablation with recovery off, as for the v1 LLM
   ablation (`ablation_norec`). These run after the Q2 runs, one model at a time.

**Note added after the first scripted run.** The PACT-style OutputSpec had no entry for the six new
channels, so they fell back to EXTERNAL and were blocked. That contradicts PACT's own default:
structured tool results are TOOL_OUTPUT. They are now mapped to TOOL_OUTPUT, the same as the official
APIs, and `q3_main` was rerun. v1 PACT-style results are unchanged (same semantic digest).

**Expected by construction (scripted).** Removing authority admits the authority_only values, and
removing scope admits the scope_only values. This demonstrates attribution; it is not an empirical
finding about the gate.
