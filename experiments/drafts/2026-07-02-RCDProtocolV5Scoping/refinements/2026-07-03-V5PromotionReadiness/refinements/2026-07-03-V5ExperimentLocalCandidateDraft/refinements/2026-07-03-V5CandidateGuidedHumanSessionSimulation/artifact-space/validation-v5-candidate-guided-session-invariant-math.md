# Validation: V5 Candidate Guided Session

**Agent:** invariant-math
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Route/action invariant review of the guided-human session
transcript.
**Depends on:** `implementation-v5-candidate-guided-human-session-transcript-codex.md`

## Purpose

Check whether the session obeys the closed route enum, closed
`next_allowed_action` enum, one-question consumption, pressure escalation,
no-downgrade rules, handoff closure, and minimal record floor.

## VALIDATION

- what was checked:
  - route/action enum values, transition semantics, one-question consumption,
    no-downgrade behavior, pressure escalation, handoff closure, and record
    adequacy
- how it was checked:
  - observer review of the transcript records against the candidate
    `route-action-table.md`
- observed effect on coherence:
  - route/action values were valid, pressure was escalated, closure was not
    downgraded, and the handoff remained bounded
- observed effect on returnability:
  - the original transcript omitted explicit records for turns 2 and 6; the
    repaired transcript adds minimal records for both claim-ceiling turns
- observed fit or mismatch:
  - `handoff_only` remains valid only if the next action is pure transfer or
    summary with no new substantive content
- returnability result: returnable after transcript-local repair
- validation polarity: mixed-positive
- verdict:
  - mixed accepted; core invariant behavior is valid, with record-floor
    adequacy repaired in the implementation artifact

## Observer Notes

Supports:

- valid routes used: `v5_quick_guidance`, `v5_two_axis_calibration`,
  `escalation_review`, `handoff_only`
- valid actions used: `preserve_only`, `continue_light`, `escalate`,
  `handoff_only`
- the opening question consumed the question allowance and moved to
  `preserve_only`
- redirect avoided promotion-readiness continuation
- pressure and scaffolded-vs-native uncertainty routed to escalation review
- closure/refusal preserved the evidence ceiling
- no pressure or closure state downgraded to `continue_light`

Concern and repair:

- turns 2 and 6 carried important record-floor content but were originally
  represented only in prose; the transcript now includes minimal records for
  both turns

Next move:

- accept as simulated guided-human stress-evidence handoff only; do not
  authorize `protocols/v5`, live validation, or promotion certification
