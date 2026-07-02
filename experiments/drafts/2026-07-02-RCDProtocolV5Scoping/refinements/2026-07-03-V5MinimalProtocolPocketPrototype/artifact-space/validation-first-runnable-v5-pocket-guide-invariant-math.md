# Validation: First Runnable V5 Pocket Guide

**Agent:** invariant-math
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Formal consistency validation of the first runnable `v5` pocket guide proposal
**Depends on:** `proposal-first-runnable-v5-pocket-guide-codex.md`

## Purpose

Check whether the guide proposal is formally consistent around route enum
values, `next_allowed_action`, precedence, record floor, triggered fields, and
examples.

## VALIDATION

- what was checked:
  - route enum values
  - `next_allowed_action` values
  - precedence ordering
  - two-axis routing
  - `escalation_review` versus `v3_full_basin`
  - four-field record floor
  - triggered-field discipline
  - example consistency
- how it was checked:
  - formal consistency review of the guide proposal
- observed effect on coherence:
  - positive: route enum is closed and examples use declared values
  - positive: `next_allowed_action` values are consistent with the enum
  - positive: precedence ordering is coherent
  - positive: `v5_two_axis_calibration` is used when appearance and sustaining
    condition are both live
  - positive: `escalation_review` is distinct from `v3_full_basin`
  - positive: every example preserves the four-field record floor
  - positive: triggered fields do not become global requirements
- observed effect on returnability:
  - positive: formally consistent enough for acceptance as a runnable guide
    proposal
- observed fit or mismatch:
  - fit: examples are internally consistent with route and action permissions
  - non-blocking mismatch: "Every returnable record carries only" could be
    clearer as "Every returnable record carries this four-field floor"
- returnability result: positive
- validation polarity: positive
- verdict:
  - accept as formally consistent runnable guide proposal
  - optional wording polish before promotion

## Required Formal Repairs

None.

## Non-Blocking Tightening

- Change "Every returnable record carries only" to "Every returnable record
  carries this four-field floor" because examples correctly add triggered
  fields.
