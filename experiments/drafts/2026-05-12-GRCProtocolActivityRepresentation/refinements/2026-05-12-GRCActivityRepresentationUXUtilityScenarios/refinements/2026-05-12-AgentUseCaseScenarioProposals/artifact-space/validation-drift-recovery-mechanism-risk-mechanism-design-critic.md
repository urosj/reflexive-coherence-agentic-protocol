# Validation: Drift Recovery Mechanism Risk

**Agent:** Mechanism Design Critic
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Mechanism-risk validation of the Protocol Engineer implementation-drift-recovery use case.
**Depends on:** `proposal:proposal-implementation-drift-recovery-protocol-engineer`

## Purpose

Check whether the implementation-drift-recovery use case can become an accepted BDD scenario without turning the read-only LGRC-style sidecar into an automatic-routing, authority-replacement, or activity-as-merit mechanism.

## VALIDATION

- what was checked:
  - the Protocol Engineer proposal to use the sidecar to recover the currently accepted next protocol move after mixed validation, child refinement, integration validation, and interpretation
  - whether the proposed sidecar output remains diagnostic rather than authoritative
  - whether the use case preserves rejected, deferred, inactive, and constraint-carrying branches instead of optimizing toward the most active path
  - whether the use case should become an accepted BDD scenario, be merged with another scenario, become a control, or be rejected
- how it was checked:
  - read the proposed actor, baseline, desired sidecar behavior, BDD sketch, pass/fail conditions, required backlinks, and rejected misuse list
  - compared the proposal against the parent UX gate constraints: no ranking, no dashboarding, no automatic routing, no authority replacement, no direct PyGRC runtime integration, and no activity-as-merit
  - applied mechanism-risk pressure to the phrase "accepted next move," because that is the point where a diagnostic replay can accidentally become a routing decision
- observed effect on coherence:
  - positive if bounded as written
  - the proposal improves coherence by making the accepted implementation boundary easier to reconstruct from source-backed events
  - the proposal explicitly keeps interpretation artifacts as semantic authority and `graph.json` as structural authority
  - the proposal also records not-authorized paths, which reduces the risk that older broader proposals remain silently attractive because they are easier to find
- observed effect on returnability:
  - positive
  - the use case targets a real returnability gap: a returning agent can see an old proposal, remember the general idea, and miss the later narrowing constraints
  - the proposed replay table would help the agent identify which artifacts must be read before implementation, without pretending that the table itself replaces those artifacts
  - this is stronger than a generic navigation scenario because it has an explicit failure condition: if the sidecar makes the agent less likely to read the authoritative interpretation, the scenario fails
- observed fit or mismatch:
  - fit: the scenario is concrete, source-backed, and framed around preventing drift rather than selecting winners
  - fit: it preserves deferred and rejected options as visible constraints instead of hiding them behind the accepted continuation
  - risk: "accepted next move" could be misread by later tooling as an instruction to route or execute automatically
  - risk: if the sidecar orders `next_read` too aggressively, the ordering could become de facto authority even when formally read-only
  - required guardrail: the scenario must phrase its output as "candidate reconstruction of accepted state; verify against these authority artifacts" rather than "next action"
  - required guardrail: `next_read` should list authority sources and constraint sources, not rank agents, proposals, or basins
  - required guardrail: at least one row must preserve a blocked/deferred path that has high semantic importance but low activity, so the scenario proves it is not optimizing for activity volume
- returnability result: accepted with mechanism guardrails
- validation polarity: positive-with-constraints
- verdict:
  - mechanism-safe enough to become an accepted BDD scenario if the wording and output schema keep the sidecar diagnostic, source-backed, and non-routing
  - do not reject the proposal
  - do not treat it only as a control; it is a primary positive-utility scenario
  - merge it conceptually with the long-gap re-entry scenario, because both solve the same broader returnability problem from different angles
  - keep this scenario's distinct acceptance criterion: the returned agent must correctly identify the authorized implementation boundary and the broader path that is now too broad

## Consensus recommendation

Recommend consensus classification: **accepted primary scenario, merged with long-gap re-entry as a scenario family, with anti-routing guardrails**.

The accepted BDD scenario should be named something like "Long-gap implementation drift recovery." It should test whether the sidecar helps a returning agent reconstruct the current implementation boundary from source-backed causal replay, while preserving the rule that only interpretation artifacts and `graph.json` carry authority.

Required consensus constraints:

- The sidecar may answer "what appears to be the accepted continuation path?" only by backlinking to authority artifacts.
- The sidecar must not execute, route, assign, prioritize, or mutate.
- The sidecar must show at least one older or broader path as blocked/deferred, not hidden.
- The sidecar must show at least one inactive or low-activity constraint source if it remains semantically important.
- Any `next_read` field must be an evidence checklist, not a ranking or command.
- The pass condition must require matching the latest interpretation, not matching sidecar-internal activity metrics.

If those constraints are included, this proposal helps close the UX utility gap. If they are dropped, the scenario should be downgraded to a failure/control scenario because it would become an automatic-routing and authority-drift risk.
