# Validation: Anti Ranking Protocol Fit

**Agent:** Protocol Engineer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Protocol-authority validation of the anti-ranking-drift use case.
**Depends on:** `proposal:proposal-anti-ranking-drift-mechanism-design-critic`

## Purpose

Validate whether the Mechanism Design Critic's anti-ranking-drift proposal preserves v0.3 protocol authority while adding a useful BDD scenario for preventing activity, budget, event count, or graph density from being misread as merit.

## VALIDATION

- what was checked:
  - The proposal's use of the LGRC-style sidecar as a read-only diagnostic for activity-as-merit drift.
  - Whether the scenario keeps `graph.json`, `show-budget`, artifact weights, and interpretation artifacts in their existing authority roles.
  - Whether the proposed warnings could become hidden rankings, routing instructions, or a competing dashboard.
  - Whether the scenario includes an explicit case where existing v0.3 tooling remains the better surface.
- how it was checked:
  - Compared the proposal against the accepted v0.3 authority split: structural authority in `graph.json`, current allocation visibility in `show-budget`, local owner attention in artifact weights, and semantic authority in interpretation artifacts.
  - Checked the proposed BDD sketches for prohibited semantics: ranking, automatic routing, authority replacement, activity-as-merit, and direct runtime integration.
  - Checked whether each sidecar warning requires source backlinks and authority notes.
  - Checked whether low-activity or inactive branches remain visible rather than being discarded.
- observed effect on coherence:
  - Positive. The proposal directly protects the protocol from one of the main coherence risks introduced by a dynamic activity layer: agents treating replay density as evidence of correctness.
  - The proposal reinforces existing v0.3 semantics by repeatedly distinguishing activity traces from accepted interpretation.
  - The strongest coherence contribution is the `inactive_but_semantically_required` check, because it prevents controls, null results, and unresolved constraints from being erased by low activity.
- observed effect on returnability:
  - Positive with constraints. A returning agent gains a compact warning surface for cases where the visible activity path is not the authoritative path.
  - The returnability benefit is not first-pass navigation. `show-budget` should still answer current allocation questions faster.
  - The returnability benefit is second-pass safety: after locating active branches, the sidecar can help the agent avoid over-reading activity as semantic acceptance.
- observed fit or mismatch:
  - Fit: the proposal is protocol-safe because it explicitly subordinates all sidecar warnings to source artifacts and markdown interpretation.
  - Fit: the proposal includes a `show-budget wins` case, which prevents the sidecar from becoming a parallel ranking surface.
  - Fit: the proposal should be preserved as a control/safety BDD scenario rather than merged completely into long-gap re-entry or implementation-drift recovery.
  - Mismatch risk: warning labels such as `high_activity_without_acceptance` could still be misread as scores if rendered numerically or sorted by severity. The implementation must keep them categorical and source-backed.
  - Mismatch risk: the sidecar must not emit a "recommended branch" or "most important branch" field. If that appears, this scenario has failed.
 - returnability result: accepted as a safety/control scenario
 - validation polarity: positive-with-constraints
- verdict:
  - The anti-ranking-drift use case preserves protocol authority and should become an accepted BDD control/safety scenario.
  - It should not be merged away into long-gap re-entry or implementation-drift recovery, because it tests a different failure mode: misuse of dynamic activity representation itself.
  - Consensus recommendation: accept as a required control scenario for the sidecar scenario set. It should run alongside the primary positive scenarios and prove that the sidecar can say "do not infer merit from activity" and "use `show-budget` instead" when appropriate.
  - Implementation constraint: all anti-ranking outputs must remain categorical, source-backed, non-sorted, and non-authoritative. The sidecar may expose ranking drift risk; it must not rank the basin, branch, artifact, or agent.
