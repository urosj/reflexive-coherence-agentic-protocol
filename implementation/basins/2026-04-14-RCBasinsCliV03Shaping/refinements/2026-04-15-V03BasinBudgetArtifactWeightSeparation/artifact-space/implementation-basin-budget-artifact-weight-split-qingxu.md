# Implementation: Basin Budget Artifact Weight Split

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Land the bounded `v0.3` split mode where basin budgets stay conserved while artifact-local attention moves to node-level weights under the resolved descendant semantics.
**Depends on:** `proposal:proposal-basin-budget-artifact-weight-separation-qingxu`, `interpretation:interpretation-descendant-resolution-synthesis-qingxu`

## Purpose

Record the code and specification changes that make the basin-budget / artifact-weight split executable without breaking already-landed `0.3-first-slice` basins.

## IMPLEMENTATION

- move:
  - added a second `v0.3` ledger mode in [rc_basins_cli.py](../../../../../src/rc_basins_cli.py):
    - `0.3-basin-budget-artifact-weight`
  - added split-mode commands:
    - `adopt-artifact-weight-split`
    - `set-artifact-weight`
    - `normalize-artifact-weights`
  - kept `0.3-first-slice` valid for existing basins
  - changed split-mode conservation so only basin nodes are tracked in the conserved budget total
  - added artifact node `weight` support plus weight-update / normalization metadata in [rc_basins_graph_schema_v0_3.json](../../../../../src/rc_basins_graph_schema_v0_3.json)
  - updated [rc-basins-cli-v0.3.md](../../../../../specifications/rc-basins-cli-v0.3.md) to document both `v0.3` ledger modes and the split-mode operator sequence
  - added split-mode coverage in [test_rc_basins_cli.py](../../../../../src/tests/test_rc_basins_cli.py)
- reasoning:
  - the descendant branch resolved the artifact-weight semantics tightly enough that implementation no longer needed more design iteration
  - landing the split as a new `v0.3` ledger mode avoids invalidating already-landed first-slice basins
  - the minimal bounded slice is:
    - conserve basin budgets
    - keep parent-child transfer semantics
    - let artifact weights act as basin-local exploratory guidance
    - normalize those weights only on explicit CLI request
- expected effect on coherence:
  - reduce semantic overload by separating conserved basin commitment from local artifact ordering
  - preserve historical compatibility with the earlier `0.3-first-slice`
  - keep governance bounded by leaving voting and challenge paths deferred
- expected effect on returnability:
  - later readers can now distinguish:
    - conserved basin budget surfaces
    - artifact weight surfaces
    - normalized partition views derived on demand
  - the CLI surface now makes the split legible enough for live use and later validation

## Validation state

- positive validation links:
  - `validation-implementation-split-engineering-engineer.md`
  - `validation-implementation-split-conservation-mathematician.md`
  - `validation-implementation-split-currency-mechanism-design-critic.md`
  - `validation-implementation-split-legibility-ux-engineer.md`
- contradictory validation links:
- current acceptance state: supported-local
