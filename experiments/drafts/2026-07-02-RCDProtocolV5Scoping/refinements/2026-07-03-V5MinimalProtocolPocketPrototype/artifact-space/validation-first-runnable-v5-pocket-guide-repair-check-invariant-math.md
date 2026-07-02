# Validation: First Runnable V5 Pocket Guide Repair Check

**Agent:** invariant-math
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Invariant check after first runnable guide repair
**Depends on:** `proposal-first-runnable-v5-pocket-guide-codex.md`

## Purpose

Check whether the repair preserved the route enum, `next_allowed_action` enum,
record-floor invariant, triggered-field discipline, and precedence semantics.

## VALIDATION

- what was checked:
  - route values
  - `next_allowed_action` values
  - `closed` versus `parked`
  - `escalation_review` versus `v3_full_basin`
  - `foreground_axis` value definitions
  - record floor wording
  - example timing rule
- how it was checked:
  - compared the repaired guide against the accepted enum/floor constraints
    already carried by the prototype basin
- observed effect on coherence:
  - positive: no new route value was introduced
  - positive: no new `next_allowed_action` value was introduced
  - positive: the timing rule constrains `ask_one` without changing the enum
  - positive: `closed` and `parked` now have non-overlapping route meanings
  - positive: `escalation_review` and `v3_full_basin` now have non-overlapping
    route meanings
  - positive: `foreground_axis` values are defined as runner-side attention
    notes, not global record requirements
  - positive: "four-field floor" wording resolves the earlier "only" mismatch
- observed effect on returnability:
  - positive: the repaired guide preserves the four global fields and keeps
    route/source/social/boundary fields triggered
- observed fit or mismatch:
  - fit: formally consistent for prototype guide replay
  - non-blocking mismatch: `preserve_only` doubles as post-question waiting
    preservation; acceptable under prototype ceiling, but do not treat it as a
    final interaction-state enum
- returnability result: positive
- validation polarity: positive
- verdict:
  - accept the repaired guide as invariant-consistent for first runnable guide
    replay
  - no formal repair or enum expansion is required now
