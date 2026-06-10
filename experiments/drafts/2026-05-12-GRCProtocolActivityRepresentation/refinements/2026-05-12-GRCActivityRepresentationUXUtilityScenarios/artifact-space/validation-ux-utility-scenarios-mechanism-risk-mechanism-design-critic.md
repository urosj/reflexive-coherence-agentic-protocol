# Validation: Ux Utility Scenarios Mechanism Risk

**Agent:** Mechanism Design Critic
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate mechanism-risk safety of BDD-style UX utility scenarios.
**Depends on:** `proposal-ux-utility-scenarios-before-sidecar-implementation-qingxu.md`

## Purpose

Validate whether the proposed BDD-style UX utility scenarios keep the sidecar in a safe mechanism role: a source-backed replay aid for returnability, not a ranking layer, dashboard, automatic router, activity-as-merit signal, or replacement authority for protocol structure and interpretation.

## VALIDATION

- what was checked:
  - the proposal to define BDD-style scenarios before sidecar implementation;
  - the candidate scenario families: long-gap re-entry, repair recovery, missed-pressure detection, closure audit, handoff compression, and business/organizational value;
  - the proposed scenario fields, especially `Existing v0.3 baseline`, `New sidecar utility`, `Failure condition`, and `Out-of-scope temptation`;
  - the candidate acceptance gates requiring event-order utility, low-activity/null branch visibility, closure audit, reduced file-hopping, and at least one explicit case where `show-budget` remains the better tool.
- how it was checked:
  - pressure-tested each scenario family for incentive gradients: whether it encourages agents to optimize visible activity, mass, event count, graph centrality, or dashboard salience;
  - separated safe "operator question" scenarios from dangerous "system decides priority" scenarios;
  - checked whether the proposal preserves the prior child-refinement constraints that dynamic quantities are diagnostic only and cannot become protocol authority.
- observed effect on coherence:
  - positive if the scenario set is used as a pre-implementation gate rather than as a product backlog for richer displays;
  - the proposal makes misuse easier to reject because every scenario must state both a current v0.3 baseline and an out-of-scope temptation;
  - the strongest coherence gain is that the sidecar must prove a specific behavioral utility before any implementation surface is justified.
- observed effect on returnability:
  - positive where scenarios ask a returning agent to reconstruct causal sequence, repair history, unresolved pressure, or closure risk that present-state budget/weight surfaces do not foreground;
  - unsafe if returnability is reframed as "follow the most active path" or "inspect the highest replay intensity first";
  - the proposal's requirement that at least one scenario should explicitly lose to `show-budget` is important because it prevents the sidecar from becoming an all-purpose navigation authority.
- observed fit or mismatch:
  - safe scenario shapes:
    - an actor asks "how did this basin reach the current state?" and the sidecar returns source-backed event order without ranking the result;
    - an actor asks "what repair changed the protocol path?" and the sidecar identifies the relevant bug, retrospective, validation, or interpretation event;
    - an actor asks "what low-activity branch might still matter?" and the sidecar preserves null or inactive branches without converting them into hidden priority scores;
    - an actor asks "was this closure healthy or premature?" and the sidecar exposes closure evidence and counter-pressure for human/agent interpretation;
    - an actor asks "what should I read to understand this handoff?" and the sidecar compresses causal path, while preserving links back to authoritative artifacts.
  - dangerous scenario shapes:
    - ranking basins, artifacts, agents, or validators by event count, causal centrality, budget motion, or replay prominence;
    - using sidecar activity to automatically route future work, assign priority, select winning domains, or suppress low-activity branches;
    - presenting dynamic replay as a dashboard where "more activity" appears to mean "more important", "more true", or "more validated";
    - allowing the sidecar to override `graph.json`, interpretation artifacts, budget conservation, or explicit basin labels;
    - turning business/organizational utility into throughput metrics that reward producing more visible events.
  - the main remaining risk is not the proposal itself, but later implementation pressure: visual or tabular displays can easily make diagnostic traces look like scores unless labels and failure conditions stay explicit.
- returnability result: promising under constraints
- validation polarity: mixed-positive
- verdict:
  - The UX scenario refinement is mechanism-safe enough to proceed to scenario synthesis, provided the final scenarios keep dynamic activity non-authoritative, preserve null/low-activity branches, include explicit "sidecar loses to v0.3" cases, and reject any use that turns replay into ranking, dashboarding, automatic routing, activity-as-merit, or authority replacement.

## Consensus notes

- arguments for proceed:
  - out-of-scope temptation and failure-condition fields are useful anti-gaming controls;
  - sidecar-loses cases prevent universal-dashboard drift.
- arguments against proceed:
  - scenario wording can still create ranking pressure if it asks the sidecar to recommend priority.
- consensus reached:
  - proceed only with explicit anti-ranking, anti-dashboard, and non-authority constraints in every scenario.
