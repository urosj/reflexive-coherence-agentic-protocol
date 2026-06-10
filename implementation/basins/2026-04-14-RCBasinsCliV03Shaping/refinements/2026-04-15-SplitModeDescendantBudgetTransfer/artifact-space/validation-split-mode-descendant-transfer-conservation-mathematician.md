# Validation: Split Mode Descendant Transfer Conservation

**Agent:** Mathematician
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Check whether split-mode descendant transfer preserves the current conservation boundary: basin-only tracked totals plus artifact-local weights outside the conserved total.
**Depends on:** `proposal-split-mode-descendant-budget-transfer-qingxu.md`

## Purpose

Determine whether restoring basin-to-basin transfer in split mode is mathematically clean, or whether it reintroduces ambiguity between conserved basin budget and non-conserved artifact weight.

## VALIDATION

- what was checked:
  - whether split-mode tracked totals can still be computed over basin nodes only
  - whether parent-child transfer on basin nodes conflicts with artifact-weight normalization
  - whether the repaired experiment case points to a missing conservation pathway rather than a contradiction in the split model
- how it was checked:
  - compared split-mode summary rules in [rc_basins_cli.py](../../../../../src/rc_basins_cli.py) and the split specification in [rc-basins-cli-v0.3.md](../../../../../specifications/rc-basins-cli-v0.3.md)
  - checked the replay child after migration, where artifact weights were active but basin transfer remained unavailable
- observed effect on coherence:
  - positive: conservation becomes cleaner, not weaker, if basin-node transfer works uniformly across both ledger modes
  - positive: artifact weights remain outside the conserved total, so no new mixed arithmetic is required
- observed effect on returnability:
  - positive: readers can distinguish actual basin commitment from local artifact emphasis without seeing a false zero on descendant basin budget
- observed fit or mismatch:
  - fit: the proposal preserves the current tracked-total rule exactly
  - caution: zero-budget descendants should remain allowed when genuinely unfunded; transfer support should not force synthetic child balances
- returnability result: positive
- validation polarity: mixed-positive
- verdict:
  - the change is mathematically safe if it remains strictly basin-node transfer and does not touch artifact-weight totals
