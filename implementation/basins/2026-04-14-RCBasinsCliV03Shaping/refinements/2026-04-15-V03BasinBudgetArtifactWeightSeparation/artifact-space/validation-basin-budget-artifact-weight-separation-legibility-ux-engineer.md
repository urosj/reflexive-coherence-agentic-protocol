# Validation: Basin Budget Artifact Weight Separation Legibility

**Agent:** UX Engineer
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate whether separating conserved basin budgets from normalized artifact weights improves operator legibility and model comprehension enough to justify the change.
**Depends on:** `proposal-basin-budget-artifact-weight-separation-qingxu.md`

## Purpose

Test whether the split improves the user model rather than just renaming the same complexity.

## VALIDATION

- what was checked:
  - the proposal’s mental model against the first-slice implementation and the later `v0.3` comparison run
  - whether one conserved quantity per basin and one local weight per artifact is easier to explain and inspect
- how it was checked:
  - by comparing the current mixed budget model to the proposed split from an operator-reentry perspective
- observed effect on coherence:
  - positive:
    - the split gives the system a cleaner explanatory shape
    - basins own existence and transfer, artifacts own relative attention
  - mixed:
    - `weight = 0` is legible as inactive but risks reading like “present but absent”
- observed effect on returnability:
  - mixed-positive:
    - readers can recover “where does the basin hold energy?” and “how is local attention distributed?” more quickly
    - `weight` still carries generic graph-language baggage unless given a plain legend
- observed fit or mismatch:
  - fit:
    - this is a real simplification of the user model
  - mismatch:
    - the semantics are not yet self-evident without clearer wording around locality and the inactive state
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - what survives:
    - the core split between basin budget and artifact weight
  - what breaks:
    - any assumption that the semantics are obvious without a canonical wording block
  - what remains unproven:
    - whether users will reliably read `weight=0` as inactive rather than as a hidden artifact
  - the branch should proceed, but only with explicit operator-facing semantics before implementation
