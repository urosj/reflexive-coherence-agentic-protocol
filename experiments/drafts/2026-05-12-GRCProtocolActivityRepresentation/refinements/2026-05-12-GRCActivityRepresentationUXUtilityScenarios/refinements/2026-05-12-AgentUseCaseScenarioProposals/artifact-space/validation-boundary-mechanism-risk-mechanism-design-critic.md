# Validation: Boundary Mechanism Risk

**Agent:** Mechanism Design Critic
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Mechanism-risk validation of the GRC/LGRC Reader boundary-audit use case.
**Depends on:** `proposal:proposal-lgrc-boundary-audit-grc-lgrc-reader`

## Purpose

Check whether the boundary-audit use case is mechanism-safe and whether it should become part of the accepted BDD scenario set. This matters because LGRC/PyGRC vocabulary can easily create false authority: later agents may treat replay labels, route language, event density, or topology terms as ranking, truth, routing advice, or runtime evidence.

## VALIDATION

- what was checked:
  - the proposed use of a read-only causal-history sidecar to audit the boundary between source-backed LGRC-style replay and unsupported PyGRC runtime claims;
  - whether the scenario preserves v0.3 authority surfaces: `graph.json`, `show-budget`, artifact weights, interpretation artifacts, and validation artifacts;
  - whether the scenario prevents activity, budget, event density, route mass, or graph language from becoming implicit merit, priority, truth, consensus, or routing authority;
  - whether null, inactive, low-activity, or incomplete branches remain visible rather than being filtered out by dynamic replay framing.
- how it was checked:
  - compared the proposal's pass/fail conditions against the previously accepted mechanism-risk constraints for the sidecar;
  - checked whether the proposal makes every event source-backed and authority-labeled;
  - looked for incentives introduced by the scenario itself: ranking pressure, dashboard pressure, automatic next-action pressure, activity-as-merit pressure, and runtime-overclaim pressure;
  - evaluated whether the scenario should be a primary utility case or a safety/control case in the BDD set.
- observed effect on coherence:
  - positive: the scenario strengthens coherence by forcing an explicit separation between protocol authority, semantic interpretation, and replay evidence;
  - positive: the required `boundary_note`, `authority_label`, `not_runtime_claim`, `not_ranking_signal`, and `rejected_misuse` fields directly address the main mechanism-risk failure mode;
  - constrained: the scenario only remains coherent if the sidecar output is categorical and explanatory, not sorted, scored, optimized, or used to choose the next action automatically.
- observed effect on returnability:
  - positive: a later reviewer can re-enter the basin and quickly check whether a dynamic trace is source-backed or overclaiming;
  - positive: the scenario helps prevent a false returnability gain where a compact sidecar appears easier to read but hides authority boundaries;
  - constrained: this is not the strongest standalone positive utility case, because it audits misuse rather than directly reducing the user's task work. It should support the main re-entry, handoff, and drift-recovery scenarios.
- observed fit or mismatch:
  - fit: the proposal is well aligned with mechanism safety because it rejects ranking dashboards, authority replacement, automatic routing, activity-as-merit, and direct PyGRC runtime claims;
  - fit: the proposal requires negative controls: graph-active non-reinforcement and closure-like but unhealthy or incomplete events;
  - mismatch risk: if implemented as a visually attractive activity graph, it could still create an implicit "follow the active route" incentive even when labels say otherwise;
  - mismatch risk: if route/event views are sorted by density, recency, budget, or weight, the sidecar will function as a ranking system regardless of stated intent;
  - mismatch risk: if speculative events are allowed inside the same surface as source-backed events, later agents may treat speculation as causal evidence.
- returnability result: useful as a boundary-audit and misuse-prevention scenario, but not sufficient as the main utility proof
- validation polarity: positive-with-constraints
- verdict:
  - accept the boundary-audit use case as a required safety/control BDD scenario;
  - do not merge it away into long-gap re-entry, handoff, or drift-recovery scenarios, because it tests a different failure mode: overclaim by LGRC/PyGRC vocabulary;
  - do not treat it as the primary positive utility scenario, because its value is mostly protective rather than task-completion oriented;
  - implementation must keep outputs source-backed, categorical, non-sorted, non-authoritative, and explicitly labeled as replay evidence rather than runtime evidence;
  - consensus recommendation: include this scenario in the accepted BDD set as a safety/control gate that every positive utility scenario must satisfy.
