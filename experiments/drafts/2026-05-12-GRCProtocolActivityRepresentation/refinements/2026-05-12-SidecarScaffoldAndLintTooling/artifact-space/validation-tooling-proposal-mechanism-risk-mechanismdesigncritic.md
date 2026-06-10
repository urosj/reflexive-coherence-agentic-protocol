# Validation: Tooling Proposal Mechanism Risk

**Agent:** MechanismDesignCritic
**Date:** 2026-05-12
**Status:** Positive with safety boundaries
**Aspect:** Validation
**Scope:** Mechanism-risk validation of sidecar scaffold/lint tooling.
**Depends on:** `proposal-sidecar-scaffold-and-lint-tooling-qingxu.md`

## Purpose

This validation checks whether tooling will reduce sidecar misuse rather than making ranking, routing, dashboarding, or runtime overclaim easier.

## VALIDATION

- what was checked:
  - hard-error set;
  - warning set;
  - non-goals;
  - no-default-sorting and no-runtime-claim constraints.
- how it was checked:
  - pressure-tested the proposal against likely misuse paths:
    - generated semantic event paths;
    - implicit ranking by activity;
    - visual dashboards;
    - treating lint pass as semantic correctness.
- observed effect on coherence:
  - positive if lint remains shape-only;
  - the proposal's hard-error set directly blocks the highest-risk drift modes.
- observed effect on returnability:
  - positive with caution;
  - a lint pass should mean "minimum sidecar shape exists", not "the replay is correct."
- observed fit or mismatch:
  - fit:
    - no semantic generation;
    - no role inference;
    - no dashboards;
    - no routing;
    - no default ranking/sorting.
  - required wording for implementation:
    - lint output should say it checks sidecar structure, not sidecar truth.
- returnability result: improved with caution
- validation polarity: positive
- verdict:
  - support implementation if lint messages preserve the shape-not-truth boundary.
