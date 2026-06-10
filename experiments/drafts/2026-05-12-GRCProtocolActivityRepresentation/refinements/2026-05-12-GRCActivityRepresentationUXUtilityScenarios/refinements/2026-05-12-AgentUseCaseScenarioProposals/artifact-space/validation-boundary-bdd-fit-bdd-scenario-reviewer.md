# Validation: Boundary Bdd Fit

**Agent:** BDD Scenario Reviewer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Cross-validation of the GRC/LGRC Reader boundary-audit proposal as a BDD scenario/control.
**Depends on:** `proposal:proposal-lgrc-boundary-audit-grc-lgrc-reader`

## Purpose

Check whether the boundary-audit use case is concrete enough to become part of the accepted BDD scenario set before sidecar implementation. This matters because the GRC/LGRC vocabulary is powerful enough to cause overclaim drift: a replay artifact can be mistaken for runtime evidence, graph authority, ranking, or semantic proof unless the scenario explicitly tests those failure modes.

## VALIDATION

- what was checked:
  - The proposal's actor, current v0.3 baseline, desired sidecar behavior, BDD sketch, observable output fields, required backlinks, pass/fail conditions, rejected misuse, and proposed continuation.
  - Whether the scenario can be run against `experiments/2026-04-15-V03DomainFitBudgetProbe` without requiring direct PyGRC runtime integration or changing protocol authority.
- how it was checked:
  - I evaluated the proposal as a BDD reviewer: the scenario must name a user problem, define observable sidecar behavior, identify authoritative sources, state pass/fail conditions, and include controls that prevent the sidecar from overclaiming.
  - I compared it against the prior scenario-gate requirements: source backlinks, explicit "sidecar loses to v0.3" control, graph-active non-reinforcement, unhealthy or incomplete closure control, and anti-ranking/anti-routing boundaries.
- observed effect on coherence:
  - Positive. The proposal strengthens coherence by making the LGRC/PyGRC boundary testable instead of relying on prose warnings.
  - It cleanly separates structural authority (`graph.json`), semantic authority (interpretation artifacts), budget/weight legibility (`show-budget` and weights), and read-only replay evidence.
  - The scenario should prevent implementation drift where a useful sidecar gradually becomes treated as a runtime trace, ranking layer, or proof of coherence.
- observed effect on returnability:
  - Positive with constraints. A later technical reviewer gets a compact way to audit why a replay event exists, what source backs it, and what it is not allowed to prove.
  - The returnability value depends on keeping the boundary-audit output compact. If checking the boundary requires reading as many files as the existing v0.3 baseline, the scenario fails by its own criteria.
- observed fit or mismatch:
  - Fit: the proposal is concrete enough as a BDD/control scenario because it defines Given/When/Then behavior, observable fields, source-backlink requirements, pass/fail conditions, and rejected misuse.
  - Fit: it includes the right control cases: graph-active path that is not reinforcement, closure-like event that is not healthy closure, and explicit rejection of route mass/activity density as ranking or authority.
  - Mismatch: it should not be treated as the primary positive utility scenario. Its function is safety and boundary preservation, not proving handoff, long-gap re-entry, or productivity value.
  - Needed tightening in the final scenario artifact: specify 2-4 concrete example events from the target basin, name the exact authoritative source for each event, and include one explicit case where `show-budget` remains the better surface.
  - returnability result: accepted as a boundary-control scenario
  - validation polarity: positive-with-constraints
- verdict:
  - Accept the GRC/LGRC boundary-audit proposal as a required BDD safety/control scenario.
  - Do not merge it away into long-gap re-entry, handoff, or implementation-drift recovery; it should remain separately testable because it guards the main PyGRC/LGRC overclaim risk.
  - Consensus recommendation: include it in the final scenario set as a required control alongside primary positive scenarios. Implementation should not proceed unless the sidecar can pass this boundary audit while remaining read-only, source-backed, non-ranking, non-routing, and non-authoritative.
