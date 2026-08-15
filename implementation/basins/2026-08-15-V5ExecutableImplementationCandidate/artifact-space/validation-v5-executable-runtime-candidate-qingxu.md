# Validation: V5 Executable Runtime Candidate

**Agent:** Qingxu
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Independent comparison of the frozen V3 specification candidate with the basin-local executable implementation, fixtures, and tests
**Depends on:** `implementation-v5-executable-runtime-candidate-codex.md`, `artifact-v5-executable-runtime-candidate-freeze.md`

## Purpose

Determine whether the executable candidate is structurally aligned with the
accepted V3 source and identify concrete implementation or coverage gaps before
any repair or promotion move.

## VALIDATION

- what was checked:
  - all seven normative files under the accepted V3 `protocols/v5` candidate;
  - the JSON contract, Python runtime, 27-record fixture set, and 28 authored
    tests under the frozen executable candidate;
  - closed enums, required and triggered fields, route/action compatibility,
    action/owner compatibility, event branches, diagnostics, and fixture/test
    coverage.
- how it was checked:
  - recomputed the seven normative source hashes and compared them with the
    frozen source lock;
  - compared every machine-readable closed set and compatibility map with the
    protocol fingerprint;
  - read the transition branches against the V3 event and timing rules;
  - ran the candidate suite, which passed 28 of 28 tests;
  - mapped all 27 full normative record examples to named fixtures;
  - inspected negative-event test coverage.
- positive invariant(s) checked:
  - all seven V3 source hashes match;
  - ten routes, seven actions, four owners, six globally required fields, 33
    triggered fields, and both compatibility maps match exactly;
  - all 27 full normative record examples have fixture counterparts;
  - `escalation_started`, `receiver_accepted` as a distinct handoff event,
    owner changes during preservation, single-step consumption,
    `foreground_axis`, CLI status-2 handling, and terminal execution rejection
    were judged aligned after inspection;
  - the complete authored suite passes.
- negative invariant(s) checked:
  - a renewed `ask_one` should carry a new reason in `state_summary`;
  - explicit reopening should have an appropriate source state;
  - a redirect should not silently preserve or widen the superseded task;
  - event-specific negative paths should be executable rather than assumed.
- live produced state inspected:
  - 28 passing candidate tests;
  - exact seven-file source lock;
  - exact 27-example fixture inventory.
- observed effect on coherence:
  - the implementation is well aligned at the record and compatibility level;
  - the review identifies three claimed transition gaps: redirect
    postconditions are not structurally constrained, `explicit_reopen` does
    not check a closed predecessor inside its event branch, and a post-response
    `ask_one` may retain the old `state_summary` reason.
- observed effect on returnability:
  - the core record model is recoverable and source locked, but the claimed
    transition gaps and missing negative tests weaken confidence that every
    accepted event preserves the intended authority boundary.
- observed fit or mismatch:
  - fit: exact closed-contract translation, fixture completeness, and green
    supplied suite;
  - mismatch claimed by this review: `redirected` checks only
    `redirected_from` and `redirected_to`; `explicit_reopen` checks only the
    candidate's non-closed route inside its branch; a renewed question checks
    whole-record change rather than changed reason evidence;
  - missing tests: `execution_started` from a non-V3/V4 route,
    `escalation_resolved` from a non-escalation route, receiver acceptance
    without a prior offer, and redirect with missing evidence fields;
  - non-blocking observations: one fixture is unused directly, and validation
    report sizes differ.
- returnability result: mixed
- validation polarity: mixed
- verdict: `accept_after_bounded_repair`

## Suggested continuation

Repair the claimed redirect, explicit-reopen, and renewed-question guards; add
the four named negative tests; then re-evaluate before installation or
promotion.

## Consensus notes

- arguments for continuation:
  - the source lock, closed contract, fixture inventory, and supplied suite are
    strongly aligned;
  - the reported gaps are bounded and testable.
- arguments against accepting the frozen candidate:
  - transition postconditions and negative coverage are not complete enough
    for a full implementation claim.
- consensus reached:
  - none; this is Qingxu's independent evaluation and its findings require
    reconciliation with the already-recorded role-lens synthesis.
