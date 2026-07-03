# Validation: V5 Minimal Record Floor Spec

**Agent:** invariant-math
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Invariant validation of the minimal record-floor proposal
**Depends on:** `proposal-v5-minimal-record-floor-spec-codex.md`

## Purpose

Check whether the record-floor proposal gives stable invariants without
pretending to be a complete formal transition system.

## VALIDATION

- what was checked:
  - global record invariant
  - enum-conditioned field obligations
  - forbidden first moves
  - closure around missing, refused, and escalated states
- how it was checked:
  - interpreted each floor as a partial function from state trigger plus
    `next_allowed_action` to minimum required fields
- observed effect on coherence:
  - positive: the four-field global floor is a useful base invariant
  - positive: each enum value has at least one extra obligation or prohibition
  - mixed: `continue_light` remains the loosest value and will need examples or
    lint rules to prevent drift
- observed effect on returnability:
  - positive: `preserve_only`, `escalate`, and `closed` now have explicit
    non-continuation constraints
  - mixed: the proposal does not yet specify machine-checkable requiredness
    across all trigger combinations
- observed fit or mismatch:
  - fit: adequate parent invariant for floor-level work
  - mismatch: not a complete automaton or schema validator
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - accept as informal invariant layer
  - require later executable examples before finalization
