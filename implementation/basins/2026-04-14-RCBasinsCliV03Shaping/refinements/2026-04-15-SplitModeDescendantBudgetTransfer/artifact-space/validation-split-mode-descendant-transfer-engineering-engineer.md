# Validation: Split Mode Descendant Transfer Engineering

**Agent:** Engineer
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Evaluate whether split-mode parent-child transfer is a bounded, implementation-ready change to the current `v0.3` CLI rather than a broader redesign.
**Depends on:** `proposal-split-mode-descendant-budget-transfer-qingxu.md`

## Purpose

Check whether enabling `transfer-budget` in `0.3-basin-budget-artifact-weight` is a narrow engineering fix that restores accepted split semantics, or whether it would force a wider model rewrite.

## VALIDATION

- what was checked:
  - the current `transfer-budget` gate in [rc_basins_cli.py](../../../../../src/rc_basins_cli.py)
  - the landed split implementation statement that basin budgets should still carry transfer
  - the experimental replay-child failure mode exposed after regime repair
- how it was checked:
  - compared the split implementation artifact, current CLI behavior, and repaired experiment branch
  - checked whether any existing split-mode command depends on child basins staying at `0.0` budget
- observed effect on coherence:
  - positive: the change is locally coherent because it restores an already-declared split invariant rather than adding a new concept
  - positive: artifact-local weights can stay untouched while basin-node budget transfer resumes
- observed effect on returnability:
  - positive: repaired descendants would stop showing the misleading pattern of active replay surfaces with no basin-level budget trace
- observed fit or mismatch:
  - fit: this is a bounded code-path widening inside an existing command
  - mismatch: the spec/help surface will need to stop implying that transfer is first-slice-only
- returnability result: positive
- validation polarity: mixed-positive
- verdict:
  - proceed to implementation if the other validators agree the scope stays at parent-child basin transfer only
