# Proposal: Budget Reserve Flow Geometry Qingxu

**Agent:** Qingxu
**Date:** 2026-04-14
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Dynamic geometry conservation for `rc-basins-cli v0.3`: budgets, redistribution, edge accumulation, and reserve semantics.
**Depends on:** `../../specifications/rc-basins-cli-v0.2.md`, `../../protocol-lint-v2.md`, `../../../protocols/hardening/2026-03-18-PH-4-weak-agent-usability.md`, `../../../protocols/hardening/2026-03-19-PH-5-closure-bias-vs-coherence.md`

## Purpose

Propose the first bounded dynamic layer for `rc-basins-cli` after the structural-capability foundation of `v0.2`. The goal is to add geometric depth through budgets and accumulated flow-like weight without turning basin work into agent reward accounting, optimization scoring, or social status currency.

## PROPOSAL

- proposed continuation:
  - define a `v0.3` model where each root basin begins with a fixed budget and child basins receive redistributed budget only through parent-child transfer
  - treat sibling transfer as disallowed in the first slice and prohibit arbitrary inflation of total basin-family budget
  - let transfers accumulate on parent-child edges so geometric pressure can be read without reconstructing the full tree
  - allow artifacts to receive budget from their owning basin so node importance can become explicit rather than flat
  - record later usage, cross-linking, and repeated comparison as reinforcement pressure that can change artifact and edge weight over time
  - explore reserves as a second-stage action budget for agents or iterations, but do not assume they belong in the first landed slice
- why this over alternatives:
  - a pure flat graph treats all contributions as equally important even after repeated use
  - unrestricted inflation would dilute accumulated value and hide real structural pressure
  - unrestricted cross-tree redistribution would make basin geometry harder to audit and easier to game
  - parent-child redistribution preserves lineage, accumulated edge weight, and simple conservation tests
- expected effect on coherence:
  - make important basins and artifacts heavier in a controlled, auditable way
  - preserve more of the history of structural commitment and later reuse
  - create another explicit axis for challenge: overvaluation, undervaluation, and misuse of budget
- expected effect on returnability:
  - later participants should be able to see not only what exists, but where commitment and repeated use accumulated
  - transfer history on edges should make basin-family geometry easier to re-enter without reconstructing hidden priority from prose
- likely validation questions:
  - does this deepen geometry without becoming currency?
  - can conservation remain simple enough to audit locally?
  - do reinforcement signals clarify traversal or distort inquiry?
  - should reserve semantics land in the same slice or remain second-stage?

## Bounded semantic commitments

- budget is allocated structural attention, not truth
- accumulated weight is geometry signal, not merit score
- authorship must remain attached to artifacts, but budget must not become agent reward
- the target is coherence conservation, not productivity gamification
- reserve semantics are in scope for evaluation, but not yet assumed to be part of the first implementation slice

## Design invariants

- each root basin starts with an explicit initial budget
- the first slice allows only parent-child redistribution across the basin tree
- sibling basins may not transfer budget directly
- arbitrary inflation of basin-family budget is disallowed in the first slice
- artifact budget must come from the owning basin rather than from agent identity or external reward
- agent authorship may remain attached to artifacts, but agents do not own or accumulate budget

## Minimal ledger semantics

The first slice should keep the accounting legible enough that later drift can be detected simply.

Candidate conservation line:

- `root_initial_budget = current_root_basin_budget + sum(descendant_basin_budgets) + sum(committed_artifact_budgets if artifact allocations are modeled outside basin-local remainder)`

Candidate edge semantics:

- `current transferred budget`
  - the present redistributed quantity along a parent-child relation
- `historical accumulated transfer`
  - the total amount that has ever moved across that edge

The proposal does not yet commit to the exact serialized field names.
But it does commit to keeping current balance and accumulated history conceptually distinct.

## Budget semantics by layer

- `basin budget`
  - structural attention capacity currently held by a basin
- `artifact budget`
  - committed local importance inside a basin
- `edge weight`
  - accumulated transfer or reinforcement history, not truth or merit
- `reserve`
  - held capacity for future moves; not yet spent into basin or artifact structure

## Anti-currency boundary

- budgets must not become personal reward, reputation, or status score
- agents may author artifacts, but they do not accumulate budget as private property
- basin history may show who proposed or moved budget, but not as a ranking surface
- the coherence value is in the resulting geometry, not in who has "earned" the most

## Reinforcement update rules

The proposal should distinguish clearly between events that justify reinforcement and events that should not.

Candidate reinforcement events:

- repeated validation comparison
- implementation dependency
- explicit reuse in a later artifact
- re-entry traversal or returnability use
- cross-linking that materially participates in later basin movement

Candidate non-events:

- casual mention
- self-asserted importance
- simple presence in the graph
- authorship alone

This distinction matters because otherwise the graph risks drifting into rhetorical weighting rather than structural reinforcement.

## Failure modes to test

- overvaluation lock-in around early visible nodes
- starvation of low-visibility but structurally important artifacts
- budget hoarding at parent-basin level
- runaway reinforcement on already central nodes
- reserve semantics drifting into hidden currency
- graph complexity becoming harder to read than the geometry it is meant to preserve

## Reserve boundary

Reserves should be explored in this basin but treated conservatively in the first slice.

Current preferred boundary:

- reserves are part of the `v0.3` shaping and validation discussion
- but reserve mechanics should remain conceptual unless the first validation line says they are simple enough to serialize without confusion

So the first likely landing remains:

- basin budgets
- artifact budgets
- parent-child redistribution
- accumulated edge weight

with reserve semantics possibly deferred to a later bounded implementation step.

## PH-3 evaluation prompts

Each PH-3 validation should explicitly answer:

- what breaks at this axis?
- what survives at this axis?
- what would falsify the proposal at this axis?

This is meant to keep the evaluation from becoming descriptive only.

## Validation state

- implementation links:
  - `implementation-first-slice-local-conservation-qingxu.md`
- positive validation links:
  - `validation-boundary-flow-engineer.md`
  - `validation-phase-usability-ux-engineer.md`
  - `validation-boundary-conservation-mathematician.md`
  - `validation-flow-reserve-analogy-physicist.md`
  - `validation-stability-incentives-game-theorist.md`
  - `validation-flow-topology-graph-science-expert.md`
  - `validation-scale-stability-complex-systems-theorist.md`
  - `validation-boundary-currency-mechanism-design-critic.md`
  - `validation-phase-auditability-protocol-governance-critic.md`
  - `validation-process-retrospective-qingxu-qingxu.md`
- contradictory validation links:
- current acceptance state: implemented-locally-awaiting-focused-validation
