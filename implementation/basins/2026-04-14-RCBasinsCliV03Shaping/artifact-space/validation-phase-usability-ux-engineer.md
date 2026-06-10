# Validation: UX Engineer Phase Usability

**Agent:** UX Engineer
**Date:** 2026-04-14
**Status:** Recorded
**Aspect:** Validation
**Scope:** Phase and usability burden for the `v0.3` budgets/reserves proposal.
**Depends on:** `proposal-budget-reserve-flow-geometry-qingxu-qingxu.md`

## Purpose

Check whether the proposed dynamic layer remains understandable and operable for basin operators, and whether the phase boundary is clean enough that the proposal can land without turning into hidden bookkeeping or currency-like burden.

## VALIDATION

- what was checked:
  - whether the `v0.3` proposal is still legible as a bounded dynamic extension rather than an abstract scoring system
  - whether budget, reserve, and edge reinforcement can be explained to an operator without requiring a second hidden mental model
  - whether reserves should land in the first implementation slice or remain second-stage
  - which aspects of the proposal survive direct operator use and which aspects break when phase pressure is increased
- how it was checked:
  - read the proposal as an operator-facing design, not as a theory note
  - traced the phase boundary through the explicit invariants, minimal ledger semantics, and anti-currency boundary
  - checked the proposal against the burden it would place on a user who already has to manage basin structure, iteration discipline, and validation surfaces
  - asked whether the operator can still answer three simple questions after adoption:
    - what is the current budget state?
    - where did it move?
    - what reinforced it?
- observed effect on coherence:
  - the proposal preserves coherence if it stays narrow: fixed root budget, parent-child redistribution only, accumulated edge weight, and artifact budgets derived from basin-local allocation
  - coherence weakens if reserves land too early because reserve semantics introduce an additional state class that operators must track without yet having enough evidence that the state is useful
  - the anti-currency boundary is necessary and currently credible, but only if the proposal keeps authorship, allocation, and reinforcement separate
- observed effect on returnability:
  - returnability improves if budget movement is readable as lineage plus pressure, because later operators can see why a basin became heavy without reconstructing informal priority from prose
  - returnability worsens if reserves are serialized now, because a partially understood reserve layer would add hidden state that later readers would need to reverse-engineer
  - the current proposal is returnable only if the first landing remains limited to basin budgets, artifact budgets, and edge accumulation
- observed fit or mismatch:
  - fit:
    - parent-child redistribution preserves lineage and keeps the conservation story auditable
    - explicit reinforcement events make the dynamic layer explainable rather than magical
    - the proposal correctly avoids a reward-currency model
  - mismatch:
    - reserve semantics are still conceptually useful but too expensive for the first slice
    - if reserves land now, the phase boundary becomes blurry because operators must manage both structural redistribution and latent action budget at once
    - the proposal still risks becoming bookkeeping-heavy unless the first release keeps the serialized state minimal
- returnability result: positive with phase restriction
- validation polarity: mixed
- verdict:
  - proceed with budgets, artifact allocations, and accumulated edge reinforcement in the first `v0.3` slice
  - defer reserves to a second-stage `v0.3` extension unless a later validation shows they are required for geometry conservation

## Consensus notes

- the phase boundary is the main usability protection in this proposal
- budgets and accumulated edge history are legible enough for a first slice
- reserves should stay deferred until they can be explained without adding hidden operator burden
