# Validation: Ux Utility Scenarios Bdd Fit

**Agent:** BDD Scenario Reviewer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate BDD scenario format and implementation-gate sufficiency.
**Depends on:** `proposal-ux-utility-scenarios-before-sidecar-implementation-qingxu.md`

## Purpose

This validation checks whether the proposed UX/utility scenario format is concrete enough to guide sidecar implementation.

It matters now because the mapping-design refinement has already authorized a bounded read-only sidecar in principle, but implementation should not start until the expected user behavior is testable. The BDD-style layer should prevent the implementation from satisfying a representational schema while failing to improve returnability, handoff, or coordination in practice.

## VALIDATION

- what was checked:
  - the proposed scenario format: `Scenario`, `Actor`, `Given`, `When`, `Then`, `Existing v0.3 baseline`, `New sidecar utility`, `Failure condition`, and `Out-of-scope temptation`;
  - the candidate scenario families: long-gap re-entry, repair recovery, missed-pressure detection, closure audit, handoff compression, and business/organizational value;
  - the candidate acceptance gates that require event-order utility, low-activity/null branch visibility, closure auditing, second-agent file-hopping reduction, and at least one case where the sidecar should lose to `show-budget`;
  - the prior mapping-design constraint that the sidecar must remain read-only, source-backed, non-authoritative, and diagnostic rather than ranking or automation infrastructure.
- how it was checked:
  - reviewed the proposal as a BDD pre-implementation gate rather than as a general UX note;
  - tested whether a later implementer could derive concrete sidecar events, source backlinks, expected outcomes, and rejection criteria from the format alone;
  - checked whether the format can distinguish new utility from capabilities already covered by `graph.json`, `show-budget`, artifact weights, and interpretation artifacts;
  - checked whether the gates are strong enough to stop implementation if the sidecar only adds a second surface to maintain.
- observed effect on coherence:
  - positive: the proposal correctly shifts the refinement from "can we represent activity?" to "what operator behavior must become easier?";
  - positive: the fields force every scenario to compare against the existing v0.3 baseline and name a failure condition, which is necessary for coherent implementation discipline;
  - incomplete: the proposal currently defines a scenario grammar and scenario families, but it does not yet contain actual scenarios with concrete actors, basin situations, source surfaces, expected sidecar outputs, and pass/fail checks;
  - incomplete: the `Then` field is too broad unless each scenario also names a directly observable output, such as an ordered event trace, a compact handoff note, a highlighted repair path, or an explicit "use show-budget instead" result.
- observed effect on returnability:
  - positive if completed as a scenario artifact: the format can become a returnability test suite for later agents;
  - not sufficient yet for implementation: without concrete scenarios, a later agent would still need to infer which examples count as proof of utility;
  - the strongest returnability value would come from scenarios that specify what a second agent can answer after reading the sidecar and exactly which files they no longer need to inspect first.
- observed fit or mismatch:
  - fit: the BDD frame is the right shape for this refinement because it turns abstract usability claims into testable behavior;
  - fit: requiring at least one case where the sidecar loses to `show-budget` is especially important because it prevents the sidecar from becoming a universal dashboard;
  - mismatch: the proposal is not itself the scenario set; it is a proposal for how to create the scenario set;
  - mismatch: the current gates say what categories must exist, but not how strict the pass/fail judgment should be for each scenario;
  - recommended improvement: each concrete scenario should add `Observable sidecar output`, `Pass condition`, `Fail condition`, `Required source backlinks`, and `Rejected misuse`;
  - recommended improvement: `Given` should name a specific basin/source surface state, not a generic "current basin state";
  - recommended improvement: `When` should be phrased as a single user or agent task, not a broad investigation goal;
  - recommended improvement: `Then` should be measurable as an answer the actor can produce, not just an improvement claim;
  - recommended improvement: the scenario artifact should include at least one negative/control scenario where implementation must choose the existing v0.3 surface instead of the sidecar.
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - The proposal passes as a design for the scenario format, but it does not yet authorize sidecar implementation.
  - A separate scenario artifact should be created before implementation. That artifact should instantiate the candidate families as concrete BDD-style scenarios and mark which scenarios are acceptance gates.
  - Implementation should proceed only after that scenario artifact is interpreted as sufficient by the refinement, because the current proposal validates the need and structure of the gate rather than satisfying the gate itself.

## Consensus notes

- arguments for proceed:
  - the BDD frame makes user behavior testable rather than implicit;
  - observable sidecar output and pass/fail fields can guide implementation.
- arguments against proceed:
  - the current proposal defines the grammar but does not yet contain concrete scenarios.
- consensus reached:
  - create a separate concrete scenario artifact before sidecar implementation.
