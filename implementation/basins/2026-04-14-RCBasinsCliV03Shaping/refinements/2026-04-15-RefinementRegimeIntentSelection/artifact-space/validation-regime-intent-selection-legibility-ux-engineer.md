# Validation: Regime Intent Selection Legibility

**Agent:** UX Engineer
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Evaluate whether explicit regime choice, reason, and mismatch detection can become a low-friction operator interaction instead of a new source of ceremony or confusion.
**Depends on:** `proposal-refinement-regime-intent-selection-qingxu.md`

## Purpose

Check whether the proposal solves the operator-facing failure the retrospective exposed. The problem was not only that the wrong regime was chosen; it was that the tooling made the wrong choice easy and quiet.

## VALIDATION

- what was checked:
  - whether explicit regime selection would make the choice legible at basin opening time
  - whether the recorded reason can stay short, structured, and readable
  - whether mismatch handling can show operators exactly why the system is warning or blocking
- how it was checked:
  - compared the proposal against the research retrospective as an operator failure case
  - evaluated the proposal as a CLI decision flow rather than only as a policy statement
- observed effect on coherence:
  - positive: explicit choice and mismatch surfacing directly address the silent-default failure mode
  - mixed: the operator flow is still abstract, so the proposal does not yet show whether the added friction is clear or merely annoying
- observed effect on returnability:
  - explicit regime choice would improve re-entry because later operators could see the intended basin mode without reconstructing it from notes
  - if the reason field stays unstructured or the warning/error line stays vague, that returnability gain will be partial
- observed fit or mismatch:
  - fit: mismatch detection is the right legibility mechanism
  - mismatch: the proposal still lacks a concrete operator flow and clear advisory-versus-enforcing rule
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - conditionally valid
  - block implementation until these UX conditions are made concrete:
    - make regime choice a single inline decision
    - constrain the reason to short fixed labels or tags
    - show chosen regime, inferred intent, and mismatch trigger in one readable message
    - warn on ambiguity but block when purpose clearly demands `v0.3`
