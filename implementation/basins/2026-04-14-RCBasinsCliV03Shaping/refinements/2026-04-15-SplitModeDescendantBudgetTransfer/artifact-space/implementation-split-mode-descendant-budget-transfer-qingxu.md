# Implementation: Split Mode Descendant Budget Transfer

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Land the bounded split-mode repair so `transfer-budget` works for root-basin `<->` child-basin transfer in `0.3-basin-budget-artifact-weight` without restoring artifact budgets.
**Depends on:** `proposal-split-mode-descendant-budget-transfer-qingxu.md`, `interpretation-split-mode-descendant-transfer-validation-synthesis-qingxu.md`

## Purpose

Record the code, spec, and test changes that restore parent-child basin transfer to split mode after the research replay experiment exposed the missing path.

## IMPLEMENTATION

- move:
  - updated [rc_basins_cli.py](../../../../../src/rc_basins_cli.py) so `transfer-budget` accepts both landed `v0.3` ledger modes:
    - `0.3-first-slice`
    - `0.3-basin-budget-artifact-weight`
  - kept transfer scope bounded to root-basin `<->` child-basin nodes only
  - kept artifact-weight split semantics unchanged:
    - artifact nodes still use `weight`
    - artifact `budget` does not return
  - updated the top-level CLI help text in [rc_basins_cli.py](../../../../../src/rc_basins_cli.py) so `v0.3` entry no longer implies transfer is first-slice-only
  - updated [rc-basins-cli-v0.3.md](../../../../../specifications/rc-basins-cli-v0.3.md) to state that transfer now works in both landed ledger modes and to show a split-mode transfer example
  - added split-mode transfer coverage in [test_rc_basins_cli.py](../../../../../src/tests/test_rc_basins_cli.py)
- reasoning:
  - the accepted split design already said basin budgets should carry transfer
  - the code path for basin-node transfer already existed; the missing part was only the split-mode gate and the corresponding operator/test surface
  - this is therefore a bounded repair, not a new flow regime
- expected effect on coherence:
  - remove the current design/implementation contradiction
  - let split-mode descendants show real child-basin commitment in the parent ledger
  - preserve the basin-budget / artifact-weight separation
- expected effect on returnability:
  - replay or comparison descendants no longer need coordinator explanation for why a live split-mode child shows zero child-basin budget in the parent ledger
  - `show-budget` now makes subtree commitment and local artifact emphasis visible in the same split-mode surface without merging them

## Validation state

- positive validation links:
  - `validation-split-mode-descendant-transfer-implementation-engineering-engineer.md`
  - `validation-split-mode-descendant-transfer-implementation-conservation-mathematician.md`
  - `validation-split-mode-descendant-transfer-implementation-currency-mechanism-design-critic.md`
  - `validation-split-mode-descendant-transfer-implementation-legibility-ux-engineer.md`
- contradictory validation links:
- current acceptance state: supported-local
