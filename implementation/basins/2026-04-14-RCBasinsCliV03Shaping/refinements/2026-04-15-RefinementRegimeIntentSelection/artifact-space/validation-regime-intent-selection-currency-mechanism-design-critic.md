# Validation: Regime Intent Selection Currency

**Agent:** Mechanism Design Critic
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Evaluate whether explicit regime choice, reason, and mismatch detection actually reduce convenience drift or merely make it easier to rationalize after the fact.
**Depends on:** `proposal-refinement-regime-intent-selection-qingxu.md`

## Purpose

Check whether the proposal changes incentives or only improves audit language. The research replay miss matters here because it already happened in the presence of coherent intent, which means explanation alone may be too weak.

## VALIDATION

- what was checked:
  - whether explicit regime selection removes the silent default failure mode
  - whether a short recorded reason creates real friction or just cheap talk
  - whether mismatch detection changes the cost of choosing convenience over intended structure
- how it was checked:
  - compared the proposal against the retrospective evidence from the research replay branch
  - asked whether each proposed mechanism constrains behavior or simply narrates it better
- observed effect on coherence:
  - positive: silent defaulting is correctly identified as the core mechanism failure
  - negative: free-form reasons and warning-only mismatch detection would mostly legitimize the same drift in a more visible form
- observed effect on returnability:
  - auditability would improve because later readers could challenge the recorded reason
  - returnability would still be structurally weak if the easiest path remains selecting `0.1` and justifying it afterward
- observed fit or mismatch:
  - fit: explicit selection and mismatch detection are the right boundary concepts
  - mismatch: the proposal does not yet alter the payoff to convenience-driven `0.1` use for replay, re-entry, or visible-geometry work
- returnability result: mixed
- validation polarity: mixed-negative
- verdict:
  - the problem statement survives
  - the current proposal does not yet pass because it needs stronger friction:
    - constrain reasons to machine-checkable categories
    - make clear `v0.3`-intent mismatches escalate beyond warnings
    - log mismatch events as protocol misses
    - add an explicit override path when `0.1` is chosen against `v0.3`-leaning intent
