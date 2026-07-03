# Validation: V5 Draft Specification Plan

**Agent:** invariant-math
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Invariant-math validation of the draft v5 specification and implementation plan.
**Depends on:** `proposal:proposal-v5-draft-specification-codex`, `proposal:proposal-v5-draft-implementation-plan-codex`

## Purpose

Check route/action closure, transition invariants, record-floor invariants, and
consistency between the draft specification and implementation plan.

## VALIDATION

### What was checked

- route enum closure;
- `next_allowed_action` enum closure;
- transition and no-downgrade rules;
- four-field global floor;
- triggered-field discipline;
- consistency between spec and plan.

### How it was checked

Invariant review of the two draft proposal artifacts.

### Result

```text
accepted_after_small_repair
```

### Strongest positives

- Route and `next_allowed_action` enums are explicitly closed.
- Invalid values are rejected rather than normalized.
- Stop/closure, hidden context, redirect, pressure, and high-stakes constraints
  outrank ordinary continuation.
- The four-field global record floor is protected.
- Triggered fields are kept out of global intake.
- Spec and plan agree on claim ceiling, no `protocols/v5` creation, seven-file
  future inventory, and promotion-gate separation.

### Repair requirements

- Clarify where the active route is recorded. The spec requires exactly one
  active route, but the record floor only has `mode` while `execution_route` is
  optional.
- Require `execution_route` whenever route reconstructability matters.
- Add a minimal route/action transition table for `parked -> preserve_only`,
  `closed -> closed`, `handoff_only -> handoff_only`, escalation exit
  conditions, and post-`ask_one -> preserve_only`.
- Tighten no-downgrade rules: `escalate` may leave escalation only after
  review, new authority, new evidence, or explicit reopening; `closed` may
  reopen only by explicit reopening.
- Align validation outcome vocabulary in the implementation plan.

### Replay risks

- Replay could pass with hidden route state unless active route recording is
  mandatory when returnability needs it.
- `parked` has no corresponding action enum value and must always use
  `preserve_only`.
- Ambiguous escalation recovery could allow quiet downgrade to light
  continuation.
- Current transition coverage needs expected results enumerated.

## Validation State

- returnability result: repair required before replay
- validation polarity: mixed-positive
- verdict: accepted_after_small_repair
