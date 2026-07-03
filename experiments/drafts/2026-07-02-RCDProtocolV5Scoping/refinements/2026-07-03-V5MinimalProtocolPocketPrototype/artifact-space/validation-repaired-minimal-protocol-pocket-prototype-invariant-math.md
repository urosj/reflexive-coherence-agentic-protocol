# Validation: Repaired Minimal Protocol Pocket Prototype

**Agent:** invariant-math
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Formal-coherence validation of the repaired minimal `v5` protocol-pocket prototype
**Depends on:** `proposal-repaired-minimal-protocol-pocket-prototype-codex.md`

## Purpose

Check whether the repaired prototype has coherent enum values, transition
semantics, precedence rules, and example instantiations before it is used for
low-context replay.

## VALIDATION

- what was checked:
  - `foreground_axis` enum
  - `execution_route` enum
  - `next_allowed_action` enum
  - transition invariant
  - precedence rules
  - examples against declared enum values
- how it was checked:
  - formal consistency review of values, order, and example records
- observed effect on coherence:
  - positive: the axis/route split is coherent and repairs the old overloaded
    `placement` field
  - positive: the accepted four-field global record floor remains intact
  - positive: `next_allowed_action` has usable first permitted and prohibited
    moves
  - mixed: one example uses an undeclared route value
  - mixed: `becoming` and `development` precede `two_axis`, so a strict
    first-match runner could select a single axis before reaching the both-live
    rule
  - mixed: the pressure escalation example uses `escalation_review` while the
    precedence rule sends promotion-grade/public claims to `v3_full_basin`
- observed effect on returnability:
  - mixed-positive after the enum and precedence conflicts are repaired
- observed fit or mismatch:
  - fit: triggered route/social/source fields do not violate the global floor
  - mismatch: promotion-grade escalation is not yet a single executable route
    rule
- returnability result: mixed-positive after required repairs
- validation polarity: mixed
- verdict:
  - conditionally accept after the required repairs
  - do not accept as enum-clean executable prototype until repaired

## Required Repairs

1. Replace `v5_light_rcd_placement` with `v5_rcd_placement`.
2. Move the `two_axis` precedence rule before the single-axis `becoming` and
   `development` rules, or state explicitly that `two_axis` overrides them.
3. Clarify whether `escalation_review` is a staging gate before `v3_full_basin`
   or whether promotion-grade/public claims route directly to `v3_full_basin`.

## Non-Blocking Formal Note

If the transition lifecycle is later used for schema or tests, map
`record/park/handoff/escalate/closed` explicitly to the relevant
`next_allowed_action` values.
