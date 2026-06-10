# Proposal: Basin Budget Artifact Weight Separation

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Refine the `v0.3` semantics so basin existence and transfer are carried by conserved basin budgets, while artifact-level local attention is carried by normalized weights rather than artifact budgets.
**Depends on:** `../../artifact-space/proposal-budget-reserve-flow-geometry-qingxu-qingxu.md`, `../../artifact-space/implementation-first-slice-local-conservation-qingxu.md`, `../../refinements/2026-04-14-V03SupportAndExpressiveness/artifact-space/implementation-support-and-expressiveness-next-slice-qingxu.md`, `../../../../experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-MultiAuthorCrossDisciplineTheory/artifact-space/implementation-theory-domain-first-comparison-pass-qingxu.md`

## Purpose

Use the first real `v0.3` domain run as evidence that the current budget model is carrying too much semantic burden. This refinement asks whether a cleaner split would work better: basin budgets for existence and transfer, artifact weights for local relative attention.

## PROPOSAL

- proposed continuation:
  - reopen the `v0.3` design line around a sharper two-layer model:
    - basins carry budget
    - artifacts carry weight
  - treat basin budget as the conserved quantity that gives a basin structural existence and supports parent-child transfer
  - remove the need for artifact-local budget as a separate stored quantity
  - instead, treat artifact weight as a basin-local normalized share in `[0,1]`
  - make artifact weight descriptive of local relative attention inside the basin rather than a conserved quantity
  - treat artifact weight `0` as structurally ignored or inactive for comparative purposes
  - keep the current anti-currency boundary:
    - weight is not merit
    - weight is not reward
    - weight is not author status
  - evaluate whether parent-child edges still need an explicit weight field once basin budget already captures transfer and existence pressure
- why this over alternatives:
  - the first theory-domain run exposed that artifact budget is doing two jobs at once:
    - carrying local attention
    - pretending to behave like conserved energy
  - that is heavier than needed
  - if only basins carry conserved budget, then:
    - existence remains tied to energy
    - transfer remains auditable
    - artifact-local comparison can become simpler and more legible
  - normalized artifact weights also avoid unnecessary rebalance pressure when basin budgets change but local relative attention does not
- expected effect on coherence:
  - reduce semantic overload in the current `v0.3` design
  - separate conserved geometry from local descriptive weighting more cleanly
  - make it easier to explain why basins need energy to exist while artifacts need only local share inside an already energized basin
- expected effect on returnability:
  - later readers should be able to recover two distinct questions more clearly:
    - where does conserved basin commitment exist?
    - how is local artifact attention distributed within that basin?
  - this should reduce the risk that artifact-local numbers are misread as pseudo-currency
- likely validation questions:
  - does the basin-budget / artifact-weight split actually simplify the model, or does it only rename the same complexity?
  - is artifact weight `0` a coherent inactive state, or does it create confusing “present but absent” artifacts?
  - does normalized artifact weight improve local comparison without reintroducing ranking drift?
  - does removing artifact budget weaken any important conservation or audit property from the current first slice?

## Validation state

- implementation links:
  - `implementation-basin-budget-artifact-weight-split-qingxu.md`
- positive validation links:
  - `validation-basin-budget-artifact-weight-separation-engineering-engineer.md`
  - `validation-basin-budget-artifact-weight-separation-conservation-mathematician.md`
  - `validation-basin-budget-artifact-weight-separation-currency-mechanism-design-critic.md`
  - `validation-basin-budget-artifact-weight-separation-legibility-ux-engineer.md`
- contradictory validation links:
- current acceptance state: supported-local
