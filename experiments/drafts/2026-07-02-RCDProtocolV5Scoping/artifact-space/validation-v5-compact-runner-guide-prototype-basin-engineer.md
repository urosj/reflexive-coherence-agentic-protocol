# Validation: V5 Compact Runner Guide Prototype

**Agent:** basin-engineer
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Basin-structure validation of the compact runner guide prototype
**Depends on:** `proposal-v5-compact-runner-guide-prototype-codex.md`

## Purpose

Check whether the compact runner guide prototype is a bounded parent guide
candidate rather than a premature final `v5` protocol or schema.

## VALIDATION

- what was checked:
  - guide card
  - pressure check
  - mode choice
  - record floor
  - `next_allowed_action` table
  - trigger rules and stop conditions
- how it was checked:
  - compared the guide against the accepted runner contract, enum, record
    floors, and replay findings
- observed effect on coherence:
  - positive: the guide correctly composes the accepted pieces into one
    runner-facing surface
  - positive: it keeps final schema, UI, public-evidence, and `v5` promotion
    out of scope
  - mixed: the guide should explicitly be read as a two-layer aid, not as a
    required linear checklist
- observed effect on returnability:
  - positive: the first-action guard and record floor are visible
  - mixed: guide acceptance still depends on examples or later replay under
    low-context conditions
- observed fit or mismatch:
  - fit: acceptable parent prototype guidance
  - mismatch: not final protocol text
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - accept as bounded prototype guide
  - add or carry forward the two-layer-use constraint
