# Validation: Weight Semantics Boundary Currency

**Agent:** Mechanism Design Critic
**Date:** 2026-04-14
**Status:** Recorded
**Aspect:** Validation
**Scope:** Test whether the proposed descriptive-only semantics for divergent `weight` are narrow enough to block hidden allocative, currency-like, or reinforcement-like interpretations while preserving the current support slice.
**Depends on:** `proposal-weight-semantics-tightening-qingxu.md`

## Purpose

Validate the proposal as written, not a redesigned version of it. The question is whether the proposal keeps `weight` safely on the descriptive side of the line after the earlier slice already allowed it to diverge from `accumulated_budget_transfer`. That matters now because any visible, comparable quantity in a budgeted basin can become a proxy reward signal unless the boundary is explicit enough to resist later misuse.

## VALIDATION

- what was checked:
  - whether the proposal's proposed meaning for divergent `weight` remains descriptive and structural rather than allocative, strategic, or reward-like
  - whether the proposal leaves any path for `weight` to become a hidden currency, ranking signal, or reinforcement channel
  - whether the proposal stays narrow enough to preserve the current support-and-expressiveness slice without reopening dynamic behavior
- how it was checked:
  - read the proposal as written and tested its language against mechanism-design failure modes:
    - scoreboard drift
    - implicit merit signaling
    - hidden allocation pressure
    - semantic slack that later agents could reinterpret as policy
  - checked the proposal's explicit exclusions against the likely pressure points of visible, diverging edge values
- observed effect on coherence:
  - positive:
    - the proposal keeps the historical record in `accumulated_budget_transfer` and does not try to make `weight` the primary ledger
    - the proposed meaning is intentionally narrow and stays inside the current support slice
    - the proposal does not ask for new commands or new allocation behavior, which keeps the semantic boundary compact
  - mixed:
    - "descriptive structural emphasis" is directionally correct, but still broad enough that later operators could treat the field as a soft importance signal
    - the proposal blocks reward language, but not all forms of display-based status reading
- observed effect on returnability:
  - positive:
    - later readers get an explicit statement that `weight` is not reward, allocation target, or reinforcement policy
    - the boundary between transfer history and current emphasis is easier to recover than it was before the proposal
  - mixed:
    - if `weight` can diverge without a stronger audit vocabulary, re-entry operators may still have to infer why it differs from accumulated transfer
    - that inference cost is small now, but it is not zero
- observed fit or mismatch:
  - fit:
    - the proposal is appropriately narrow
    - it preserves the support-and-expressiveness slice instead of widening into reserves or reinforcement
    - it correctly treats `accumulated_budget_transfer` as the historical record and keeps `weight` secondary
  - mismatch:
    - the phrase "descriptive structural emphasis" is still semantically undernamed
    - without a stricter definition, later work can slide from emphasis into soft scoring without violating the proposal's wording
    - the proposal excludes explicit reinforcement commands, but it does not fully close the interpretive gap that visible divergent weight creates
- returnability result: mixed
- validation polarity: mixed
- verdict:
  - the proposal survives as a bounded continuation, but only if divergent `weight` is treated as a descriptive annotation with no allocative, merit, or policy authority
  - the boundary breaks if later agents start using the divergence as a score, signal, or future allocation proxy
  - the proposal is therefore acceptable for the next narrow step, but it still needs a stronger naming rule before anyone treats divergent `weight` as stable semantics
