# Validation: Long Gap Protocol Fit

**Agent:** Protocol Engineer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Protocol-authority validation of the UX Returnability Reviewer's long-gap re-entry use case.
**Depends on:** `proposal:proposal-long-gap-reentry-ux-returnability-reviewer`

## Purpose

Check whether the long-gap re-entry use case preserves v0.3 protocol authority while adding a legitimate BDD scenario for the LGRC-style read-only activity sidecar.

This matters because the sidecar is only justified if it answers a returnability question that current v0.3 surfaces do not already answer cleanly. It must help a returning agent reconstruct the causal path into the current accepted or blocked state without turning replay evidence into structural authority, ranking, routing, or implementation permission.

## VALIDATION

- what was checked:
  - the proposed long-gap re-entry scenario;
  - its source-backlink requirement;
  - its distinction between replay evidence, structural authority, semantic interpretation, and diagnostic budget/weight hints;
  - its pass/fail conditions;
  - its rejected misuses.
- how it was checked:
  - compared the proposal against the current v0.3 authority model where `graph.json`, `show-budget`, artifact weights, and interpretation artifacts remain authoritative for structure, allocation, local ordering, and accepted semantic state;
  - checked whether the sidecar is only used to explain how the current state was reached;
  - checked whether the scenario can be evaluated through observable BDD conditions rather than a vague claim of improved navigation;
  - checked whether it preserves low-activity or unresolved pressure rather than hiding it behind graph activity.
- observed effect on coherence:
  - positive. The scenario improves coherence by forcing the sidecar to explain the path from proposal, through mixed validation pressure, through refinement, into interpretation. That is a distinct causal-history surface, not a replacement for the protocol graph.
  - The proposal explicitly keeps every replay event source-backed. This prevents free-floating narrative reconstruction and keeps the sidecar subordinate to existing artifacts.
- observed effect on returnability:
  - positive. The scenario targets a real returnability gap: a returning agent can usually find the current state, but must still reconstruct why that state exists by reading files in a mostly ad hoc order.
  - The proposed replay path gives the returning agent an initial source-backed reading route without making an automatic routing decision.
- observed fit or mismatch:
  - fit: this should become an accepted BDD scenario because it tests the sidecar's strongest legitimate use: compact causal replay after context loss.
  - fit: it preserves protocol authority by stating that the sidecar cannot replace `graph.json`, `show-budget`, weights, or interpretation artifacts.
  - fit: it includes a low-activity/unresolved-pressure condition, which protects against activity-as-merit drift.
  - minor constraint: the scenario should be paired with at least one control where `show-budget` is better, but this proposal itself should not be reduced to a control.
  - minor constraint: the final BDD artifact should name the authoritative source for "current governing interpretation" so the replay cannot imply its own closure state.
- returnability result: accepted as core scenario
- validation polarity: positive
- consensus recommendation: accept as a primary BDD scenario, with constraints
- verdict:
  - The long-gap re-entry use case preserves protocol authority and should become an accepted BDD scenario in the concrete scenario set.
  - It should not be merged away because it captures a distinct problem from implementation drift recovery, business handoff cost, anti-ranking drift, LGRC boundary audit, and generic acceptance-gate design.
  - It should not be treated as only a control because it describes a positive utility case the sidecar is specifically meant to prove.
  - Acceptance constraints: every replay event must backlink to source artifacts or graph relations; replay evidence must remain non-authoritative; budget and weight hints must remain diagnostic only; the scenario must fail if the sidecar requires more arbitrary reading than current v0.3 before becoming useful.
