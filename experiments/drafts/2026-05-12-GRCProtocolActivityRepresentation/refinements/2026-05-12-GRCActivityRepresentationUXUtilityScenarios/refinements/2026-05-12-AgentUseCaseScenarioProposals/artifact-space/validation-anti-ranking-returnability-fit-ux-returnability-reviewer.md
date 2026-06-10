# Validation: Anti Ranking Returnability Fit

**Agent:** UX Returnability Reviewer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** UX returnability validation of the anti-ranking-drift use case.
**Depends on:** `proposal:proposal-anti-ranking-drift-mechanism-design-critic`

## Purpose

Check whether the Mechanism Design Critic's anti-ranking-drift proposal improves safe returnability, or whether it should instead become a control/safety scenario for the sidecar.

## VALIDATION

- what was checked:
  - whether the anti-ranking-drift use case helps a returning agent avoid unsafe conclusions from activity traces;
  - whether it adds value beyond existing v0.3 surfaces without competing with `show-budget`, interpretation artifacts, or graph authority;
  - whether it should be accepted as a primary scenario, merged into another scenario, retained as a control/safety scenario, or rejected.
- how it was checked:
  - compared the proposed BDD sketches against the UX gate requirements: long-gap re-entry, repair recovery, closure audit, handoff compression, explicit sidecar-loses controls, and maintenance-burden checks;
  - checked whether the proposed warnings preserve returnability by preventing activity, budget, weight, event count, or edge density from being misread as merit, correctness, authority, or routing instruction;
  - checked whether the scenario remains source-backed and non-authoritative.
- observed effect on coherence:
  - positive, but mostly as a boundary-preserving scenario rather than a standalone value scenario;
  - the proposal strengthens coherence by forcing the sidecar to separate `activity_path`, `semantic_acceptance`, `budget_transfer`, `weight_update`, `interpretation_closure`, and `authority_source`;
  - this prevents the sidecar from undermining the very v0.3 distinctions it is supposed to make easier to inspect.
- observed effect on returnability:
  - positive for safe returnability;
  - a returning agent can use the anti-ranking view to avoid a common false shortcut: following the most active or most budget-visible branch as if it were the most correct branch;
  - it also protects low-activity, zero-weight, null-result, or control branches from being silently discarded when they remain semantically required;
  - however, it is not the main re-entry scenario by itself because it does not primarily answer "where should I resume?" It answers "what must I not infer from activity while resuming?"
- observed fit or mismatch:
  - fit: strong as a required safety/control scenario paired with long-gap re-entry, implementation-drift recovery, and handoff compression;
  - fit: strong as an explicit "sidecar loses to `show-budget`" guard when the user only needs current allocation;
  - mismatch: if treated as a primary navigation scenario, it risks making the sidecar feel defensive or dashboard-like rather than directly useful;
  - mismatch: if warnings become prominent metrics, the use case could accidentally create the ranking surface it is trying to prevent.
- returnability result: improves safe returnability as a control/safety scenario
- validation polarity: positive-with-constraints
- verdict:
  - accept the anti-ranking-drift proposal as a required control/safety BDD scenario, not as the main positive utility scenario;
  - merge it operationally with long-gap re-entry and implementation-drift recovery as a guardrail: while reconstructing a continuation path, the sidecar must explicitly show which activity traces are diagnostic only and which branches remain semantically required despite low activity;
  - preserve a distinct BDD control where `show-budget` is the better tool for current allocation, and the sidecar must not produce a parallel ranking;
  - reject any implementation that turns anti-ranking warnings into scores, dashboards, routing advice, authority claims, or activity-as-merit labels.

## Consensus Recommendation

Use this proposal as a mandatory safety/control scenario in the final compact scenario set.

It should not replace the primary positive scenarios. The primary scenarios should remain long-gap re-entry, implementation-drift recovery, and handoff/coordination compression. Anti-ranking drift should be attached to those scenarios as the returnability safety condition that prevents a returning agent from misusing replay evidence.
