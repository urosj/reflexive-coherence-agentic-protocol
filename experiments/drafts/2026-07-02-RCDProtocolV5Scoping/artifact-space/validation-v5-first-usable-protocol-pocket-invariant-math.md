# Validation: V5 First Usable Protocol Pocket

**Agent:** invariant-math
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Formal invariant validation of the first usable `v5` protocol-pocket proposal
**Depends on:** `proposal-v5-first-usable-protocol-pocket-codex.md`

## Purpose

Check route enum consistency, `next_allowed_action` consistency, precedence,
record-floor invariants, triggered-field discipline, and whether the proposal
avoids reintroducing a global `placement` field.

## VALIDATION

- what was checked:
  - route enum
  - `next_allowed_action` enum
  - route precedence
  - four-field record floor
  - example records
  - triggered route, source, social, and boundary fields
  - global-field pressure
- how it was checked:
  - formal consistency review against accepted enum and record-floor artifacts
- observed effect on coherence:
  - positive: route enum is closed and consistently used
  - positive: `next_allowed_action` matches the accepted six-value enum
  - positive: precedence is coherent; closure/refusal and hidden-context
    constraints outrank light continuation, pressure exits quick mode, and
    `v4` only applies after placement uncertainty is gone
  - positive: record floor invariant is preserved in examples
  - positive: triggered fields remain conditional, not checklist-like
  - positive: no global `placement` field is reintroduced
  - mixed: the loop wording can be read as ask-first rather than as governed by
    the pre-action timing rule
- observed effect on returnability:
  - positive: the route/action/floor relation is returnable under the current
    prototype ceiling
- observed fit or mismatch:
  - fit: invariant-consistent for first usable pocket validation
  - non-blocking mismatch: `state_summary` and `route_reason` should be
    clarified as satisfying earlier enum-conditioned floor obligations where
    relevant
- returnability result: positive
- validation polarity: positive
- verdict:
  - accept as invariant-consistent
  - no enum expansion, route repair, or global-field repair required

## Non-Blocking Repairs

- Tighten the loop wording so Section 9 cannot be read as "ask first, then
  create the record, then obey `next_allowed_action`."
- Clarify whether `state_summary` and `route_reason` satisfy obligations such
  as `question_scope` for `ask_one` and `escalation_reason` for `escalate`.
