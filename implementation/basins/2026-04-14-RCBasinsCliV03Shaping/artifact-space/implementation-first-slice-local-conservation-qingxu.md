# Implementation: First Slice Local Conservation

**Agent:** Qingxu
**Date:** 2026-04-14
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Land the first bounded `rc-basins-cli v0.3` candidate: schema `0.3`, dynamic-geometry capability, local budget initialization, artifact allocation, parent-child transfer, and local conservation validation.
**Depends on:** `proposal-budget-reserve-flow-geometry-qingxu-qingxu.md`

## Purpose

Record the first executable `v0.3` slice that matches the PH-3 boundary. The target is not a full dynamic economy or reserve system. The target is the smallest auditable ledger that makes budgets and accumulated edge history operational without introducing sibling transfer, inflation, or agent-owned value.

## IMPLEMENTATION

- move:
  - added graph schema `0.3` in `implementation/src/rc_basins_graph_schema_v0_3.json`
  - extended `rc_basins_cli.py` to support:
    - `upgrade-basin --to 0.3`
    - `init-budget`
    - `allocate-budget`
    - `transfer-budget`
  - added local dynamic-geometry metadata:
    - `ledger_version: 0.3-first-slice`
    - `reserves_enabled: false`
    - `artifact_allocation_mode: subtract-from-basin-balance`
  - added node-level `budget` support for basin and artifact nodes
  - added parent-child `refines` edge transfer fields:
    - `current_budget_transfer`
    - `accumulated_budget_transfer`
    - `transfer_count`
    - `weight` mirrored to accumulated transfer
  - extended `validate-structure` so `0.3` rejects invalid dynamic metadata, negative budgets, broken transfer fields, and local conservation failure
  - extended index and fingerprint rebuilds so `0.3` surfaces report the local budget ledger state
  - added CLI tests covering:
    - `0.3` upgrade
    - root budget initialization
    - artifact allocation
    - parent-child transfer
    - conservation failure detection
- reasoning:
  - this lands the exact conservative slice that survived the first PH-3 pass
  - it keeps the implementation local and auditable instead of attempting full cross-family synchronization too early
  - it defers reserves and generic reinforcement, which were the highest-complexity and highest-drift parts of the proposal
- expected effect on coherence:
  - later basins can now encode non-flat structural attention without collapsing into generic weighted scoring
  - the local conservation line is executable rather than only described in proposal prose
  - the anti-currency boundary is enforced partly through missing features, not only wording
- expected effect on returnability:
  - `index.md` and `basin-fingerprint.json` now expose the active `0.3` regime and local ledger summary directly
  - later validators can inspect budget placement and transfer history without reconstructing it from free-form narrative
  - the candidate is narrow enough that failures should be attributable to specific mechanics rather than diffuse conceptual overreach

## Boundary kept in implementation

- landed:
  - explicit local root budget
  - basin-local artifact allocation
  - local root `<->` child-basin transfer only
  - accumulated transfer history separated from present balance
  - local conservation validation
- deliberately deferred:
  - reserves
  - sibling transfer
  - inflationary budget creation
  - generic reinforcement commands
  - automatic cross-basin child graph synchronization

## Validation readiness

- immediate check surface:
  - `python3 -m unittest implementation.src.tests.test_rc_basins_cli implementation.src.tests.test_protocol_lint`
  - `python3 implementation/src/rc_basins_cli.py validate-structure <basin> --validate-all`
- expected next pressure:
  - focused agent review of whether the local-only boundary is the right first implementation compromise
  - challenge on whether the missing child-graph synchronization is acceptable in the first slice or already too weak
  - challenge on whether `weight = accumulated transfer` is expressive enough or too overloaded

## Validation state

- positive validation links:
  - `validation-first-slice-local-conservation-smith.md`
  - `validation-first-slice-boundary-flow-engineer.md`
  - `validation-first-slice-phase-auditability-ux-engineer.md`
  - `validation-first-slice-scale-stability-complex-systems-theorist.md`
- contradictory validation links:
- current acceptance state: supported-local
