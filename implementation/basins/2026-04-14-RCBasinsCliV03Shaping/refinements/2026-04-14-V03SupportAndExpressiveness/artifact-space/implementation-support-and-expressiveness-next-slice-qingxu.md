# Implementation: Support And Expressiveness Next Slice

**Agent:** Qingxu
**Date:** 2026-04-14
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Land the narrow support-and-expressiveness continuation for `rc-basins-cli v0.3`: add a dedicated budget-state query surface and relax the compressed edge-semantics rule without widening into reserves, sibling transfer, or generic reinforcement.
**Depends on:** `proposal:proposal-support-and-expressiveness-next-slice-qingxu`

## Purpose

Record the smallest executable continuation revealed by the interpreted first-slice validation bundle. The point is not to add more dynamics. The point is to make the current `v0.3` slice easier to inspect and less semantically compressed before any broader geometry work is attempted.

## IMPLEMENTATION

- move:
  - extended [rc_basins_cli.py](../../../../../src/rc_basins_cli.py) with a new read-only `show-budget` command for `v0.3` basins
  - added a budget-ledger summary surface that prints:
    - initial budget
    - current root basin budget
    - non-zero artifact allocations
    - non-zero child basin balances
    - tracked total with explicit conservation status
    - current and accumulated transfer history for refines edges
  - relaxed `validate-structure` so `refines.weight` no longer has to equal `accumulated_budget_transfer`
  - kept the edge boundary narrow:
    - `weight` remains optional, numeric, and non-negative
    - `transfer-budget` now preserves explicit `weight` divergence if it already exists
    - new transfer activity still defaults `weight` to accumulated transfer when no explicit divergence is present
  - added CLI tests covering:
    - preserved explicit weight divergence across later transfers
    - `show-budget` output for a populated local ledger
  - updated the `v0.3` CLI specification so the implemented semantics match the support-and-expressiveness slice
- reasoning:
  - the child interpretation already showed that the first slice should be kept, but that operator legibility and edge-semantics compression were the next concrete limits
  - `show-budget` improves auditability without adding mutation power, so it cannot widen the dynamic layer by itself
  - relaxing the hard equality between `weight` and accumulated transfer creates a cleaner future boundary between historical volume and traversal emphasis, while still refusing reinforcement mechanics in this slice
- expected effect on coherence:
  - budget state becomes inspectable from one dedicated surface instead of being reconstructed across `graph.json`, `index.md`, and `basin-fingerprint.json`
  - transfer history and present edge weighting no longer have to be silently collapsed into one field
  - the implementation remains bounded because it adds support clarity, not new budget behavior
- expected effect on returnability:
  - later operators can read the local ledger state quickly and challenge conservation without scanning raw graph JSON
  - later validators can distinguish between accumulated transfer history and a deliberately divergent `weight` field
  - the next dynamic step becomes easier to reopen because the edge semantics are no longer implicitly overloaded

## Boundary kept in implementation

- landed:
  - read-only `show-budget`
  - explicit budget-ledger summary output
  - optional non-negative `weight` that may diverge from accumulated transfer
  - preserved explicit weight divergence on later transfers
- deliberately deferred:
  - reserves
  - sibling transfer
  - generic reinforcement commands
  - a mutation command that changes `weight` independently
  - broader schema widening beyond the current additive rule relaxation

## Validation readiness

- immediate check surface:
  - `python3 -m unittest implementation.src.tests.test_rc_basins_cli implementation.src.tests.test_protocol_lint`
  - `python3 implementation/src/rc_basins_cli.py validate-structure <basin> --validate-all`
  - `python3 implementation/src/rc_basins_cli.py show-budget <basin>`
- expected next pressure:
  - whether `show-budget` is legible enough to reduce operator burden in practice
  - whether allowing `weight` divergence without a dedicated mutation command is semantically clear enough
  - whether the implementation remains narrow under scale/stability and anti-currency pressure

## Validation state

- positive validation links:
  - `validation-post-implementation-stability-incentives-game-theorist.md`
  - `validation-post-implementation-scale-stability-complex-systems-theorist.md`
  - `validation-post-implementation-boundary-currency-mechanism-design-critic.md`
- contradictory validation links:
- current acceptance state: supported-local
