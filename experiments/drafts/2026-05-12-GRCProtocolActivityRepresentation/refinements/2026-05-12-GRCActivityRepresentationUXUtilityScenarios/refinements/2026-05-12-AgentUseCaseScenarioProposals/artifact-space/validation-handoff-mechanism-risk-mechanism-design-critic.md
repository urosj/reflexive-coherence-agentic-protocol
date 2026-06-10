# Validation: Handoff Mechanism Risk

**Agent:** Mechanism Design Critic
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Mechanism-risk validation of the handoff-coordination-cost use case.
**Depends on:** `proposal:proposal-handoff-coordination-cost-business-organizational-value-reviewer`

## Purpose

Check whether the handoff-coordination-cost use case can become an accepted BDD scenario without turning the LGRC-style sidecar into a productivity metric, ranking surface, dashboard, or automatic routing mechanism.

This matters because handoff is a real returnability gap, but it is also the scenario most likely to be misread organizationally: "fewer files read" and "minimum reading set" can easily become performance pressure unless the scenario explicitly keeps verification authority in existing v0.3 surfaces.

## VALIDATION

- what was checked:
  - whether the proposed sidecar use case reduces second-actor handoff cost while preserving v0.3 authority boundaries;
  - whether its observable output can remain a source-backed replay rather than a dashboard;
  - whether "handoff minimum reading set" is framed as a verification aid rather than an optimization target;
  - whether inactive, null, rejected, or paused branches remain visible when relevant.
- how it was checked:
  - read the proposal against the mechanism-risk constraints established in the parent UX scenario validation;
  - tested the proposed pass/fail criteria for ranking drift, productivity drift, automatic-routing drift, and activity-as-merit drift;
  - checked whether the proposal includes explicit source backlinks and authority notes sufficient to keep the sidecar subordinate to `graph.json`, `show-budget`, artifact weights, and interpretation artifacts.
- observed effect on coherence:
  - positive if bounded: the scenario targets a real coherence gap by making the accepted activity path easier to reconstruct during handoff;
  - the proposal correctly states that the sidecar adds no new semantic conclusion and no graph authority;
  - coherence would degrade if the handoff trace were treated as "the official next path" rather than as replay evidence requiring verification.
- observed effect on returnability:
  - positive: this is one of the strongest practical returnability scenarios because a second actor often needs to recover not only current state but the decision path that made the state current;
  - the "minimum source-backed artifact set" is useful if it remains a starting set for responsible verification;
  - the scenario should include an explicit failure case where the sidecar does not reduce file-hopping compared with current v0.3 surfaces.
- observed fit or mismatch:
  - strong fit with the UX utility gate: handoff compression is a distinct use case and should not be collapsed entirely into long-gap re-entry;
  - mechanism risk is manageable because the proposal rejects ranking, dashboarding, automatic routing, direct runtime integration, and activity-as-merit;
  - remaining risk: organizations may reinterpret "handoff cost reduction" as a productivity score for agents or teams unless the BDD scenario explicitly says the sidecar cannot be used to compare agent performance, basin value, or artifact merit.
- returnability result: accepted as a primary positive scenario, with guardrails
- validation polarity: positive-with-constraints
- verdict:
  - mechanism-safe enough to accept as a primary BDD scenario;
  - do not merge it fully into long-gap re-entry, because handoff coordination cost is a different problem: another actor must resume responsibly with lower coordination overhead, not merely recover after time has passed;
  - include it in the final concrete scenario set with explicit anti-dashboard, anti-ranking, anti-routing, and anti-productivity-metric constraints.

## Consensus Recommendation

Accept `handoff-coordination-cost` as a primary BDD scenario.

It may share infrastructure with long-gap re-entry, but it should remain a named scenario because it tests organizational handoff and delegation pressure directly. The final scenario should pass only if the sidecar helps a second actor identify the accepted state, decisive path, constraints, and minimum verification links without replacing existing v0.3 authority surfaces.

Required constraints:

- the handoff trace is read-only replay evidence, not authority;
- the minimum reading set is a verification starting point, not a performance target;
- no event count, activity path length, budget, or weight may be treated as agent productivity or merit;
- inactive, rejected, paused, or low-activity branches must remain visible when they affect responsible handoff;
- if the same handoff can be done as well with `show-budget`, README, and interpretation artifacts alone, the scenario must record that the sidecar loses.
