# Interpretation: V5 Executable Runtime Qingxu Reconciliation

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Reconcile Qingxu's independent executable review with the frozen V3 source, runtime dispatch, and five-lens synthesis
**Depends on:** `validation:validation-v5-executable-runtime-candidate-qingxu`, `interpretation:interpretation-v5-executable-runtime-five-lens-synthesis-codex`

## Purpose

Preserve the additional evaluation without allowing branch-local inspection or
one boundary example to override the complete event-dispatch contract and the
stronger counterexamples already established by five-lens validation.

## Interpretation

### 1. What Qingxu confirms

The evaluation independently confirms several important facts:

- the seven normative source hashes match;
- all closed enums, field inventories, and compatibility maps align;
- all 27 full normative examples have fixtures;
- the supplied candidate suite passes 28 of 28 tests;
- the renewed-question reason check is incomplete;
- event-family tests need additional negative cases.

These findings reinforce the existing conclusion that the candidate has a
viable structural core but cannot yet claim complete V3 mechanical
conformance.

### 2. Findings incorporated into the successor repair

- Preserve the already-required check that a post-response `ask_one` changes
  `state_summary`.
- Add Qingxu's named negative cases to the larger protected state/event matrix:
  invalid `execution_started` source route, invalid `escalation_resolved`
  source route, receiver acceptance without a prior offer, and redirect
  without both evidence fields.
- Keep exact 27-example fixture parity; either exercise
  `boundary_invalid_input_last_valid` directly or document why aggregate
  fixture parity is its only role.

These are bounded test and traceability additions. They do not reopen V3 or
change the consolidated verdict.

### 3. Findings corrected by full-contract context

#### Redirect does not have one closed destination

The redirect boundary example routes a particular redirect to
`handoff_only`; it does not define every redirect as a handoff. V3 says a
redirect changes the task, releases preservation as a named event, and then
requires precedence to be re-evaluated into a conforming route/action pair.
The destination remains a caller/runner judgment.

Therefore the successor must:

- require the declared redirect evidence and a fresh conforming record;
- retain the general state-aware and closed-authority guards;
- explain that contract acceptance does not verify semantic narrowing;
- not hard-code every redirect to `handoff_only` or attempt to infer whether
  open-text scope widened.

Qingxu's redirect observation is useful interface pressure, but its proposed
fixed structural postcondition is not a V3 requirement.

#### Explicit reopening is not closed-only

The branch-local observation misses event dispatch: the frozen contract maps
`explicit_reopen` only from `closed`, so it cannot currently fire from an
ordinary quick-guidance state. The existing candidate is actually too narrow,
not too broad, because V3 also names explicit reopening as a release from
`preserve_only`.

The successor rule is:

- authorize `explicit_reopen` from `closed` and from `preserve_only`, but not
  from unrelated actionable states;
- from `closed`, require a fresh non-closed record and retain the historical
  closed record;
- from `preserve_only`, require a fresh conforming record after precedence
  re-evaluation.

#### Human-response protection is not merely latent

Compatibility tables ensure that human-owned records use `preserve_only`, but
they do not distinguish ordinary waiting from pending handoff or pending
escalation. The five-lens probes showed that generic `human_response` can
bypass receiver acceptance and escalation-decision evidence. The successor
must keep the stronger route/evidence-aware release matrix; action/owner
compatibility alone is insufficient.

### 4. Process observations

Validation-report byte size is not evidence quality. The reports now contain
complete findings and satisfy the basin's validation-template checks. The
reported size difference neither weakens nor strengthens the executable
verdict.

### 5. Consolidated effect

Qingxu's review does not displace any previously recorded repair. It adds
specific negative tests and independently confirms the structural core and
repeat-question defect. Two claimed implementation gaps are corrected by the
full V3 and dispatch context.

The basin decision remains:

```text
v3_oracle_sufficient_with_named-event-interpretation
frozen_executable_candidate_not_accepted
bounded_successor_repair_required
promotion_not_authorized
```

### 6. Next likely move

Build the already-planned basin-local successor candidate using the five-lens
repair set plus Qingxu's four named negative tests. Preserve the frozen
candidate and all validation reports, freeze the successor separately, and
target revalidate it before any integration or protocol derivation.
