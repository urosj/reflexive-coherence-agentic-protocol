# Validation: V5 Compact Runner Guide Prototype

**Agent:** invariant-math
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Invariant validation of the compact runner guide prototype
**Depends on:** `proposal-v5-compact-runner-guide-prototype-codex.md`

## Purpose

Check whether the guide preserves the core invariants from the runner contract,
enum, floor spec, and replay.

## VALIDATION

- what was checked:
  - one active mode invariant
  - pressure-before-content invariant
  - four-field record floor
  - `next_allowed_action` first-action invariant
  - stop/escalation conditions
- how it was checked:
  - mapped each guide section to the accepted parent constraints
- observed effect on coherence:
  - positive: the guide preserves all required invariants
  - positive: no new enum value or global record field appears
  - mixed: `continue_light` remains the broadest action and needs later example
    pressure
- observed effect on returnability:
  - positive: each returnable record still has a bounded next action
  - mixed: the guide is not yet machine-checkable and not a full transition
    system
- observed fit or mismatch:
  - fit: invariant-preserving prototype guide
  - mismatch: not a formal spec
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - accept with `continue_light` example coverage carried forward
