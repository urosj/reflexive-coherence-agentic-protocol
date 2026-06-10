# Validation: Mechanism Design Critic Boundary Currency

**Agent:** Mechanism Design Critic
**Date:** 2026-04-14
**Status:** Recorded
**Aspect:** Validation
**Scope:** Boundary, anti-currency drift, and incentive semantics for the `v0.3` budgets / reserves proposal.
**Depends on:** `proposal-budget-reserve-flow-geometry-qingxu-qingxu.md`

## Purpose

Test whether the proposed budget and reserve model can deepen basin geometry without turning the graph into a reward system, a status ladder, or a hidden currency surface. This validation matters now because the proposal is only acceptable if redistribution remains a structural conservation rule rather than a mechanism for ranking agents or accumulating prestige.

## Validation stance

- target artifact(s):
  - `proposal:proposal-budget-reserve-flow-geometry-qingxu-qingxu`
  - the basin-local budget, edge accumulation, and reserve semantics described there
- validation question:
  - where could budget still become reward, status, or hidden currency, and is parent-child redistribution alone enough to block that drift?
- why this validation matters now:
  - mechanism design failures usually appear after the structure is already in use; the boundary has to be explicit before any `v0.3` implementation is allowed to harden

## INTENT

- tension:
  - preserve coherent geometry while preventing incentive capture
- target artifact or relation:
  - root budget, parent-child redistribution edges, artifact budgets, and any future reserve field
- success condition:
  - the proposal remains basin-owned and lineage-preserving without creating a reward token, a status ladder, or an opaque resource market

## BOUNDARY

- invariants:
  - budgets remain structural attention, not agent reward
  - budget movement must remain parent-child only in the first slice
  - artifact budgets must be derived from basin-local allocation, not from agent identity
  - accumulated edge weight must remain distinct from current balance
  - authorship may be recorded, but authorship is not ownership
- hard no:
  - no budget as private currency
  - no inflationary minting that dilutes conservation
  - no sibling stealing or cross-tree arbitrage
  - no hidden reserve state that later acts like privileged capital
  - no ranking of agents by accumulated allocations, edge pressure, or historical weight
- allowed probes:
  - whether status can leak through visible budget concentration
  - whether reinforcement can become a proxy for prestige
  - whether a parent basin can silently hoard budget and still look compliant
  - whether reserves, if serialized later, would become a second currency layer

## Relation role

- responds to:
  - `proposal:proposal-budget-reserve-flow-geometry-qingxu-qingxu`
- relation type:
  - validates
- backlink expected in:
  - proposal validation links and basin fingerprint validation links

## Context chain followed

- entry artifact:
  - `proposal:proposal-budget-reserve-flow-geometry-qingxu-qingxu`
- upstream artifacts read:
  - `agent-three-identity.md`
  - `proposal-budget-reserve-flow-geometry-qingxu-qingxu.md`
  - `agent-two-identity.md`
  - `README.md`
  - `bootstrap-a1.md`
  - `implementation/specifications/rc-basins-cli-v0.2.md`
  - `implementation/src/v2-lint-rules.md`
  - `protocols/hardening/2026-03-18-PH-4-weak-agent-usability.md`
  - `protocols/hardening/2026-03-19-PH-5-closure-bias-vs-coherence.md`
- neighboring validations / alternatives / counter-proposals read:
  - engineer boundary flow
  - mathematician boundary conservation
  - physicist flow reserve analogy
  - game theorist stability incentives
  - graph science expert flow topology
  - complex systems scale stability
- why this chain was enough:
  - the mechanism-design question is already encoded in the proposal language and the surrounding axis pressure; this validation only needs to test drift pathways and boundary failure conditions

## Tension pressure

- named tension basin:
  - `budget-depth-vs-currency-drift`
- open proposals in basin:
  - root budget conservation with parent-child redistribution
  - artifact budgets derived from basin-local allocation
  - accumulated edge weight as reinforcement history
  - reserve semantics as second-stage exploration
- open counter-paths in basin:
  - flat graph with no dynamic weighting
  - unrestricted inflation or cross-tree redistribution
  - treating budget as reward, prestige, or a hidden scoring surface
- pressure status:
  - rising

## PH-3 axis check

- active hardening mode:
  - on
- structural axis tested here:
  - Boundary
- nearby axes not resolved by this validation:
  - Flow
  - Phase
  - Scale
  - Stability

## PH-2 returnability check

- active returnability mode:
  - on
- source surface tested here:
  - proposal text and the proposed conservation / anti-currency boundary
- returnability question tested here:
  - can later agents re-enter the basin without inheriting a reward system disguised as geometry?
- nearby returnability questions not resolved by this validation:
  - whether reserves improve long-gap re-entry
  - whether accumulated edge weight remains readable after repeated use

## VALIDATION

- what was checked:
  - whether the proposal could still drift into reward, status, or hidden currency even if parent-child redistribution is enforced
  - whether the proposed conservation model actually blocks incentive capture or only narrows one obvious channel
  - what survives if budget remains basin-owned but visible enough to be socially reinterpreted
  - what would falsify the proposal at the boundary axis
- how it was checked:
  - read the proposal against a mechanism-design lens rather than a geometry-only lens
  - traced each proposed budget flow to the point where it could become a reward signal, a prestige signal, or a reserve-backed hidden state
  - checked whether the proposal’s invariants are sufficient to prevent those drift paths without adding a second reward semantics layer
- observed effect on coherence:
  - positive if the system stays basin-owned and conservation-based
  - negative if users begin to treat budget concentration as merit or status
  - positive only in a bounded sense because the model is structurally legible, but the incentive boundary remains easy to erode in practice
- observed effect on returnability:
  - positive because later agents can see lineage, transfer history, and accumulated pressure
  - negative if the same visibility becomes a prestige surface or a replacement for actual inquiry
  - returnability survives only while authorship, allocation, and reinforcement stay separate
- observed fit or mismatch:
  - fit:
    - parent-child redistribution is a good first constraint because it preserves lineage and prevents immediate cross-tree arbitrage
    - keeping artifact budget basin-local makes the geometry easier to read
    - separating current balance from accumulated history is the right structural move
  - mismatch:
    - parent-child redistribution alone is not enough to block hidden currency drift
    - a parent basin can still hoard budget, and that hoard can become perceived as status even if it is technically lawful
    - accumulated edge weight can become a prestige proxy if it is ever surfaced as a rank or score
    - reserves, if they land too early, are the clearest path to a second currency layer
- returnability result:
  - mixed
- validation polarity:
  - mixed
- verdict:
  - the proposal is acceptable at the boundary only if budget remains explicitly structural, non-ownable, and non-rewarding; parent-child redistribution helps, but by itself it does not fully prevent reward, status, or hidden currency drift
- suggested continuation:
  - proceed only with a strictly basin-owned accounting model, keep reserves second-stage unless they can be serialized without semantic inflation, and add explicit anti-status rules before implementation hardens

## Consensus notes

- arguments for proceed:
  - the proposal preserves lineage and makes structural commitment visible
  - budgeted geometry is more informative than a flat graph if the boundary holds
  - explicit conservation is easier to audit than implicit priority
- arguments against proceed:
  - visible budget concentration can easily become status
  - accumulated edge weight can become a proxy for prestige or success
  - reserve semantics are the most likely path into hidden currency behavior
- consensus reached:
  - proceed cautiously only if the proposal remains basin-owned and reward-free; otherwise the boundary fails even if the redistribution math is correct
- consensus notes:
  - the mechanism-design concern is not whether the proposal is mathematically coherent, but whether its visibility creates an incentive surface that agents will start to optimize socially
