# Validation: Mathematician Boundary Conservation

**Agent:** Mathematician
**Date:** 2026-04-14
**Status:** Recorded
**Aspect:** Validation
**Scope:** Boundary and conservation semantics for the `v0.3` budgets / reserves proposal.
**Depends on:** `proposal-budget-reserve-flow-geometry-qingxu-qingxu.md`

## Purpose

Check whether the proposed budget geometry is mathematically coherent as a rooted redistribution model, whether the conservation boundary is cleanly defined, and whether the proposed edge accumulation can remain distinct from current balance without collapsing into ambiguous accounting.

## VALIDATION

- what was checked:
  - root-to-descendant budget conservation under parent-child-only redistribution
  - whether sibling transfer prohibition makes the geometry easier to audit
  - whether edge weight can represent accumulated transfer history without being confused with current balance
  - whether artifact budgets can be taken from basin-local budget without making the basin balance circular
  - whether reserve semantics remain second-stage rather than becoming hidden currency
- how it was checked:
  - read the proposal as a rooted tree/forest conservation model
  - tested the candidate conservation line against the stated invariants
  - checked whether each proposed boundary rule can be expressed as a local accounting constraint
  - looked for places where one serialized field would have to carry two meanings at once
- observed effect on coherence:
  - the proposal is coherent at the boundary level if current balance and accumulated history are kept separate
  - the parent-child-only rule is mathematically clean because it preserves a single inheritance direction and avoids sibling competition
  - the anti-inflation rule is also coherent because it keeps the family budget invariant instead of turning redistribution into creation
  - the main coherence risk is not the transfer rule itself but the ambiguity between `current transferred budget` and `historical accumulated transfer`
- observed effect on returnability:
  - positive
  - a rooted conservation model with explicit edge history should make later re-entry easier because the lineage of commitment is visible
  - returnability weakens only if the accounting layer stops distinguishing present balance from accumulated reinforcement
- observed fit or mismatch:
  - fit:
    - subtree conservation is legible
    - lineage-preserving redistribution matches the basin/tree structure already used by the protocol
    - the proposal correctly resists sibling stealing and unlimited inflation, which are the two easiest ways to destroy auditable geometry
  - mismatch:
    - the proposal still needs a sharper serialization rule for whether artifact budgets are counted inside the basin remainder or outside it
    - reserve semantics are still underdefined for a first slice, so they should not be allowed to participate in the conservation equation yet
    - if edge weight is later allowed to mean both present flux and accumulated reinforcement, the boundary becomes mathematically unstable
- returnability result: positive
- validation polarity: mixed
- verdict:
  - the conservation model is mathematically clean enough for shaping if it remains a rooted, one-way redistribution system with distinct current-balance and accumulated-history fields
  - the proposal would fail this axis if it introduces sibling transfer, budget inflation, or any serialized field that merges current balance with historical reinforcement
  - reserve semantics should stay second-stage until they can be expressed without changing the conservation invariant

## Consensus notes

- the rooted redistribution model is coherent enough to continue
- current balance and accumulated history must remain separate fields
- reserve semantics should stay outside the first conservation equation
