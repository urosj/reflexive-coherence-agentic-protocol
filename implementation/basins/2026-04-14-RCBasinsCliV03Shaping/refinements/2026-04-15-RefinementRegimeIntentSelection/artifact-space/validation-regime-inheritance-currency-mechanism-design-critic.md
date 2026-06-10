# Validation: Regime Inheritance Currency

**Agent:** Mechanism Design Critic
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Evaluate whether inheritance-by-default under `v0.3` actually changes incentives, rather than just documenting drift more clearly.
**Depends on:** `proposal-regime-inheritance-exception-evolution-qingxu.md`

## Purpose

Check whether the new rule creates enough friction to stop convenience-driven fallback to `0.1`.

## VALIDATION

- what was checked:
  - whether the default path under `v0.3` now points toward the intended structural regime
  - whether the exception path is narrow enough to remain an exception
  - whether the structured categories are strong enough to avoid cheap-talk justification
- how it was checked:
  - compared the new proposal against the earlier failed line
  - checked whether the new rule changes the easiest available choice under a `v0.3` tree
- observed effect on coherence:
  - positive: the mechanism now uses tree regime as the trigger instead of asking operators to narrate intent
  - positive: the exception categories are narrow enough to create friction
- observed effect on returnability:
  - positive: exception categories preserve why a descendant is lightweight without reintroducing free-form interpretation
- observed fit or mismatch:
  - fit: this proposal materially reduces convenience drift because the normal path under `v0.3` is no longer `0.1`
  - fit: explicit exception keeps flexibility without dissolving the rule
- returnability result: positive
- validation polarity: positive
- verdict:
  - proceed to implementation
  - keep the exception path narrow and auditable
