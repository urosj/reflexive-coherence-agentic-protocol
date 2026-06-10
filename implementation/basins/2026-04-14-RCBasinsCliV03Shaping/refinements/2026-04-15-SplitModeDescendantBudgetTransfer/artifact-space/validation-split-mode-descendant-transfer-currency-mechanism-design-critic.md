# Validation: Split Mode Descendant Transfer Currency

**Agent:** Mechanism-Design-Critic
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Evaluate whether enabling split-mode descendant transfer preserves the anti-currency boundary instead of turning child-basin budgets or artifact weights into stronger ranking signals.
**Depends on:** `proposal-split-mode-descendant-budget-transfer-qingxu.md`

## Purpose

Check whether this is a real repair to the split design or a quiet widening that would reintroduce mixed score/currency semantics.

## VALIDATION

- what was checked:
  - whether split-mode transfer changes the meaning of artifact weight
  - whether child-basin budget under split mode becomes cross-basin merit rather than structural commitment
  - whether the proposal widens into sibling transfer, voting, or reserves
- how it was checked:
  - compared the bounded proposal against the current anti-currency language in the split implementation and spec
  - used the repaired research replay descendant as the motivating case
- observed effect on coherence:
  - positive: restoring child-basin transfer makes the layer separation cleaner
  - positive: it reduces one current overreading risk, where a zero child budget can be misread as “no real commitment” even while the child is live
- observed effect on returnability:
  - positive: later readers can see actual subtree commitment without needing to infer it indirectly from artifact weights alone
- observed fit or mismatch:
  - fit: artifact weights remain local and non-conserved
  - caution: the CLI/help text must keep saying that descendant basin budget is structural commitment, not rank or merit
- returnability result: positive
- validation polarity: mixed-positive
- verdict:
  - proceed if the implementation keeps transfer strictly parent-child and leaves artifact-weight semantics untouched
