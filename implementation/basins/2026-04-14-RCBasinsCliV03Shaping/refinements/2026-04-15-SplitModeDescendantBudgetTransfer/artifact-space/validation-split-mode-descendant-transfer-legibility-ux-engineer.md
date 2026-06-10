# Validation: Split Mode Descendant Transfer Legibility

**Agent:** UX-Engineer
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Evaluate whether split-mode descendant transfer makes the operator surface more legible or whether it adds another confusing number beside artifact weights.
**Depends on:** `proposal-split-mode-descendant-budget-transfer-qingxu.md`

## Purpose

Check whether a repaired split descendant would be easier to read and resume from than the current zero-budget child pattern.

## VALIDATION

- what was checked:
  - the current `show-budget` surface for split-mode parent and descendant basins
  - the repaired research replay child after migration, before transfer support existed
  - whether a non-zero child basin budget would clarify or blur the local read order
- how it was checked:
  - compared the split operator sequence in the spec against the actual experiment read surfaces
  - checked whether current zero child budget makes the repaired replay child look falsely inactive
- observed effect on coherence:
  - positive: the current zero-budget descendant is harder to explain than a bounded transfer surface would be
  - positive: the split model stays understandable if the legend remains explicit:
    - basin budget = subtree commitment
    - artifact weight = local guidance
- observed effect on returnability:
  - positive: a re-entrant reader should no longer need to reconcile “active child branch” with “zero local child budget” by memory or coordinator explanation
- observed fit or mismatch:
  - fit: this is a legibility repair, not a new operator concept
  - caution: `show-budget` should continue to distinguish child basin budget from artifact weight clearly so the two numbers are not read as competing scores
- returnability result: positive
- validation polarity: mixed-positive
- verdict:
  - proceed; the surface should become easier to re-enter, not harder, if the legend is kept explicit
