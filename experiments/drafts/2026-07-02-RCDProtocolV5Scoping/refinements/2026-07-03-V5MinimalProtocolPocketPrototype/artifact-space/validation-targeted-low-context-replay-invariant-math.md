# Validation: Targeted Low Context Replay

**Agent:** invariant-math
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Invariant check of the repaired minimal `v5` pocket prototype
**Depends on:** `proposal-repaired-minimal-protocol-pocket-prototype-codex.md`

## Purpose

Check whether the small repair pass actually fixed the formal enum,
precedence, staging, action, and triggered-field issues found by seven-role
validation.

## VALIDATION

- what was checked:
  - declared route enum consistency
  - invalid `execution_route` examples
  - `two_axis` precedence
  - `escalation_review` versus `v3_full_basin`
  - `next_allowed_action` consistency in new examples
  - global versus triggered field boundary
- how it was checked:
  - formal consistency review of the repaired proposal text and examples
- observed effect on coherence:
  - positive: all `execution_route` examples use declared enum values
  - positive: `two_axis` now precedes `becoming` and `development`
  - positive: `escalation_review` is a staging gate rather than a contradiction
    of `v3_full_basin`
  - positive: `handoff_only`, `closed`, hidden-context, and
    social-accountability examples are consistent with `next_allowed_action`
  - positive: triggered route, social, source, and boundary fields remain
    conditional rather than global
- observed effect on returnability:
  - positive: the repaired proposal is formally stable enough for targeted
    replay and guide drafting
- observed fit or mismatch:
  - fit: the global floor remains only `mode`, `claim_ceiling`,
    `state_summary`, and `next_allowed_action`
  - non-blocking gap: add one explicit `two_axis` example for replay coverage
- returnability result: positive
- validation polarity: positive
- verdict:
  - accept as repaired for targeted replay and focused validation
  - do not promote as final protocol text

## Remaining Formal Repairs

None for the listed repair targets.

Optional carry-forward improvement:

- add one explicit `v5_two_axis_calibration` example before or during first
  runnable guide drafting.
