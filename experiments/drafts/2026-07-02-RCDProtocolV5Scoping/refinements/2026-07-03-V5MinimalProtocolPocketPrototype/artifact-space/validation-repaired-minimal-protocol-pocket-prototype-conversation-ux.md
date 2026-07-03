# Validation: Repaired Minimal Protocol Pocket Prototype

**Agent:** conversation-ux
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Guided-usability validation of the repaired minimal `v5` protocol-pocket prototype
**Depends on:** `proposal-repaired-minimal-protocol-pocket-prototype-codex.md`

## Purpose

Check whether the repaired prototype can start conversationally and lightly,
without turning first contact into taxonomy instruction or bureaucratic intake.

## VALIDATION

- what was checked:
  - first-contact runner card
  - plain opening question
  - conversational lightness
  - runner-side taxonomy
  - human override
  - refusal, redirect, and pressure behavior
  - low-context usability of examples
- how it was checked:
  - guided-usability review against the original concern that `v3`/`v4`
    machinery is often skipped when it feels too heavy
- observed effect on coherence:
  - positive: the first-contact surface is short and action-oriented
  - positive: the default opening is plain enough for a human session
  - positive: taxonomy is runner-side by default and human override is explicit
  - positive: refusal rules block rephrasing, narrowing, confirmation loops,
    and re-elicitation
  - mixed: optional choice labels such as "full basin" and "claim ceiling" can
    still feel abstract to a low-context human
- observed effect on returnability:
  - positive: small records and triggered fields preserve the session without
    forcing a full intake
- observed fit or mismatch:
  - fit: the prototype remains non-bureaucratic because only the runner card is
    first-contact required reading
  - mismatch: some examples still speak framework language that should usually
    stay behind the runner surface
- returnability result: positive for guided first use
- validation polarity: positive
- verdict:
  - accept as a repaired prototype for next-stage validation
  - do not treat as self-serve final guidance yet

## Recommended Repairs Before Promotion

- add one fully low-context example where no Arc/RCD/`v3`/`v4`/basin taxonomy is
  spoken to the human.
- clarify that `redirected_from`, `redirected_to`, `refused_content`, and
  `missing_content` are optional triggered boundary fields.
- pair abstract choice labels with plainer runner-facing alternatives.
