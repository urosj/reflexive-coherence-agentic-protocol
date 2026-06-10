# Validation: Sidecar Spec Mechanism Risk

**Agent:** MechanismDesignCritic
**Date:** 2026-05-12
**Status:** Mixed-positive; safety adequate with one required tightening
**Aspect:** Validation
**Scope:** Mechanism-risk review of the reusable sidecar spec and checklist.
**Depends on:** `proposal:proposal-sidecar-implementation-spec-plan-qingxu`, `artifact:artifact-sidecar-implementation-checklist`

## Purpose

This validation checks whether the spec and checklist reduce ranking, dashboard, routing, and activity-as-merit drift rather than making those risks easier.

## VALIDATION

- what was checked:
  - non-goals;
  - failure checklist;
  - required coverage for inactive/null/rejected paths and blocked misuse;
  - comparison against `show-budget`, graph, weights, and interpretations.
- how it was checked:
  - pressure-tested the spec against likely misuse:
    - sorting events by activity;
    - reading budget as merit;
    - treating replay as authority;
    - converting the sidecar into an automatic route or dashboard.
- observed effect on coherence:
  - mostly positive;
  - explicit failure states are stronger than ordinary documentation because they authorize rejection when a sidecar is unnecessary or unsafe.
- observed effect on returnability:
  - positive if the safety labels remain visible;
  - negative if future output foregrounds activity counts, visual prominence, or budget magnitude before authority notes.
- observed fit or mismatch:
  - fit:
    - `show-budget` wins control blocks competing allocation surfaces;
    - `activity_not_merit`, `budget_not_rank`, and `weight_not_truth` are represented in the root implementation and checklist.
  - required tightening:
    - future sidecars should prohibit default sorting by budget, weight, event count, or recency unless the source question explicitly asks for that diagnostic view and the output labels it as non-ranking.
- returnability result: improved with safety constraint
- validation polarity: mixed-positive
- verdict:
  - support locally after carrying the no-default-sorting rule into the interpretation and checklist refinement.
