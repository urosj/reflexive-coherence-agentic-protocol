# Implementation: Weight Semantics Propagation

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Propagate the canonical meaning of divergent `weight` into the live `v0.3` implementation surfaces without adding any new behavior, mutation path, or dynamic widening.
**Depends on:** `proposal:proposal-weight-semantics-tightening-qingxu`

## Purpose

Record the smallest implementation move justified by the grandchild semantics work. The point is not to change ledger behavior. The point is to make the canonical phrase visible where later operators and maintainers will actually encounter `weight`.

## IMPLEMENTATION

- move:
  - updated [rc-basins-cli-v0.3.md](../../../../../../../specifications/rc-basins-cli-v0.3.md) so divergent `weight` is explicitly defined as an `edge-local budget trace`
  - updated [rc_basins_cli.py](../../../../../../../src/rc_basins_cli.py) so `show-budget` prints a legend for `weight`
  - updated the CLI help text for:
    - `transfer-budget`
    - `show-budget`
    so the live operator surface treats `weight` as an edge-local budget trace rather than a generic graph weight
- reasoning:
  - the semantic grandchild already reached a usable canonical phrase
  - leaving that phrase only inside basin-local theory notes would force future operators to reconstruct meaning again
  - propagating the wording into the stable spec and the CLI surface is the smallest real implementation of the semantic result
- expected effect on coherence:
  - later readers should encounter the right meaning where they actually use the tool
  - the project becomes less vulnerable to generic “weight means importance” drift
  - the semantics are tightened without adding any new ledger behavior
- expected effect on returnability:
  - future re-entry should be cheaper because the canonical phrase now lives in the implementation-facing surfaces, not only in grandchild interpretation notes
  - later implementation work can inherit the phrase directly instead of rediscovering it

## Boundary kept in implementation

- landed:
  - terminology propagation
  - CLI legend/help clarification
  - spec clarification
- deliberately not landed:
  - no field rename
  - no new command
  - no independent `weight` mutation path
  - no reserves
  - no reinforcement behavior
  - no change to the underlying transfer or conservation logic

## Validation state

- positive validation links:
  - `validation-weight-semantics-propagation-engineer-engineer.md`
  - `validation-weight-semantics-propagation-ux-ux-engineer.md`
- contradictory validation links:
- current acceptance state: supported-local
