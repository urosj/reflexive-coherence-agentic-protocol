# Validation: Basin Budget Artifact Weight Separation Currency

**Agent:** Mechanism Design Critic
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate whether splitting conserved basin budget from normalized artifact weight reduces pseudo-currency drift without quietly reintroducing ranking pressure.
**Depends on:** `proposal-basin-budget-artifact-weight-separation-qingxu.md`

## Purpose

Check whether the proposed split genuinely reduces pseudo-currency semantics or merely relocates them into a new visible ordering surface.

## VALIDATION

- what was checked:
  - the basin/artifact split
  - the `weight in [0,1]` rule
  - the `weight = 0` inactive state
  - the removal of artifact-local budget
- how it was checked:
  - by reading the proposal as an incentive surface and testing whether the ranking pressure truly decreases
- observed effect on coherence:
  - positive:
    - basin-level budget remains the conserved quantity
    - artifact-local attention no longer pretends to be personal currency
  - mixed:
    - normalized artifact weight still creates an obvious importance gradient
    - `0` as ignored makes presence itself part of the signal
- observed effect on returnability:
  - mixed-positive:
    - later readers can recover where conserved basin commitment exists and how local attention is distributed
    - that only holds if normalization stays explicit and local
- observed fit or mismatch:
  - fit:
    - the split reduces direct pseudo-currency pressure by removing artifact budgets
  - mismatch:
    - it does not eliminate ranking pressure; it relocates it into normalized weight
- returnability result: mixed
- validation polarity: mixed
- verdict:
  - what survives:
    - basin-only conservation and the cleaner separation between committed basin energy and local artifact attention
  - what breaks:
    - any claim that normalized artifact weight is neutral
  - what remains unproven:
    - whether `weight in [0,1]` can stay descriptive under repeated use without becoming a prestige scale
  - the branch should refine before implementation
