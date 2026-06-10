# Validation: Regime Inheritance Legibility

**Agent:** UX Engineer
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Evaluate whether the inheritance rule simplifies operator choice enough to prevent quiet drift without adding heavy ceremony.
**Depends on:** `proposal-regime-inheritance-exception-evolution-qingxu.md`

## Purpose

Check whether the new rule is easier to use correctly than the earlier intent-inference proposal.

## VALIDATION

- what was checked:
  - whether the default choice under a `v0.3` tree is now obvious
  - whether the exception path is readable and low-friction
  - whether the operator no longer has to guess when `v0.3` is required
- how it was checked:
  - compared the new proposal against the earlier validation outcome
  - evaluated the operator flow implied by inheritance plus explicit exception
- observed effect on coherence:
  - positive: operators no longer need to infer regime from prose
  - positive: the exception categories are short and specific
- observed effect on returnability:
  - positive: the child’s structural mode becomes visible at a glance
  - positive: the exception reason explains why the child is lightweight without needing extra narrative
- observed fit or mismatch:
  - fit: this is a cleaner operator flow than a general “choose regime and explain why” prompt
  - fit: it preserves a narrow sidecar path without making the normal path ambiguous
- returnability result: positive
- validation polarity: positive
- verdict:
  - proceed to implementation
  - UX conditions:
    - keep the exception reasons as fixed labels
    - make the normal inherited path silent and simple
    - make the exception path visibly exceptional
