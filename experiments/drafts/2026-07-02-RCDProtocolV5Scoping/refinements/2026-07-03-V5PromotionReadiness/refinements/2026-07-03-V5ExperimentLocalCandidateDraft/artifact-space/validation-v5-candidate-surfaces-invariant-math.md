# Validation: V5 Candidate Surfaces

**Agent:** invariant-math
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Invariant validation of route/action, transition, and record-floor
constraints in the candidate `v5` surfaces.
**Depends on:** `implementation-v5-experiment-local-candidate-draft-codex.md`

## Purpose

Check whether the candidate files preserve the accepted compact runtime
invariants strongly enough for transition replay.

## VALIDATION

- what was checked:
  - closed route enum
  - closed `next_allowed_action` enum
  - route precedence
  - transition rules
  - no-downgrade rules
  - four-field record floor
  - triggered-field discipline
- how it was checked:
  - table consistency scan across `route-action-table.md`,
    `record-floor.md`, and `protocol-fingerprint.json`
- observed effect on coherence:
  - positive: route enum is closed and repeated consistently
  - positive: action enum is closed and repeated consistently
  - positive: `ask_one` consumption is explicit
  - positive: `closed` and `escalate` have no-downgrade rules
- observed effect on returnability:
  - positive: every route can leave a four-field floor, with triggered fields
    only when needed
- observed fit or mismatch:
  - fit: invalid enum rejection is explicitly stated and ready for replay
  - non-blocking caution: `protocol-fingerprint.json` is metadata, not an
    entry surface, so replay should not treat its omission from entry order as
    a failure
- returnability result: positive
- validation polarity: positive
- verdict:
  - accept for transition coverage replay
  - no blocker repair required
