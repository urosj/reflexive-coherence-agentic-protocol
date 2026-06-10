# Proposal: Split Mode Descendant Budget Transfer

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Decide whether the split-mode `v0.3` line should support real parent-child basin budget transfer instead of leaving descendant replay basins at zero local budget.
**Depends on:** `../../refinements/2026-04-15-V03BasinBudgetArtifactWeightSeparation/artifact-space/implementation-basin-budget-artifact-weight-split-qingxu.md`, `../../../../../experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-ScientificResearchCollaboration/refinements/2026-04-15-ResearchOperationalReplay/basin-fingerprint.json`

## Purpose

The experiment line exposed a concrete mismatch in the landed split mode. The design says basin budgets should still carry existence and transfer, but the implementation still blocks `transfer-budget` in split mode, leaving structurally repaired descendant basins at `0.0` local budget even when the parent is actively using `v0.3`.

## PROPOSAL

- proposed continuation:
  - extend split-mode `v0.3` so parent-child basin transfer survives there as well
  - keep the current split boundary:
    - basin budgets remain the conserved quantity
    - artifact-local attention remains on node `weight`
    - no artifact `budget` fields return
  - allow `transfer-budget` for root-basin `<->` child-basin edges in both:
    - `0.3-first-slice`
    - `0.3-basin-budget-artifact-weight`
  - keep the edge fields already used for parent-child transfer:
    - `current_budget_transfer`
    - `accumulated_budget_transfer`
    - `transfer_count`
    - `weight` as edge-local budget trace when present
  - keep transfer scope bounded:
    - still no sibling transfer
    - still no multi-hop transfer
    - still no reserves
- why this over alternatives:
  - the accepted split design already said basin budgets should carry existence and transfer
  - the current zero-budget descendant state is not a useful semantic boundary; it is an implementation shortfall
  - patching experiments by hand or treating zero-budget descendants as “good enough” would weaken the value of `v0.3` as visible activity geometry
  - this is smaller and cleaner than reopening artifact-weight semantics again
- expected effect on coherence:
  - remove the current contradiction where split mode says basin budgets carry transfer but the CLI disables transfer there
  - make descendant replay or comparison basins structurally legible without reintroducing artifact-budget drift
  - keep the two-layer model intact:
    - basin budget for commitment and transfer
    - artifact weight for local guidance
- expected effect on returnability:
  - descendant basins should be able to show both:
    - local activity geometry via artifact weights
    - actual committed child-basin budget via transfer
  - later readers should no longer see a structurally valid `v0.3` child with a misleading all-zero basin budget trace
- likely validation questions:
  - does enabling transfer in split mode preserve the anti-currency boundary, or does it reintroduce mixed semantics?
  - is conservation still sharp when basin-only tracked totals coexist with artifact-local weights?
  - does the resulting `show-budget` surface become clearer or more confusing for operators?
  - is the change clearly bounded to parent-child basin transfer rather than a broader flow widening?

## Validation state

- implementation links:
  - `implementation-split-mode-descendant-budget-transfer-qingxu.md`
- positive validation links:
  - `validation-split-mode-descendant-transfer-engineering-engineer.md`
  - `validation-split-mode-descendant-transfer-conservation-mathematician.md`
  - `validation-split-mode-descendant-transfer-currency-mechanism-design-critic.md`
  - `validation-split-mode-descendant-transfer-legibility-ux-engineer.md`
- contradictory validation links:
- current acceptance state: supported-local
