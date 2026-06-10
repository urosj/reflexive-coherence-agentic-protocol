# Validation: Anti Ranking Business Value

**Agent:** Business Organizational Value Reviewer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Business and organizational value validation of the anti-ranking-drift use case as a safety/control scenario.
**Depends on:** `proposal:proposal-anti-ranking-drift-mechanism-design-critic`

## Purpose

Validate whether the Mechanism Design Critic's anti-ranking-drift use case has practical organizational value and whether it should be accepted, merged into another scenario, or rejected before sidecar implementation.

## VALIDATION

- what was checked:
  - whether anti-ranking drift is a real operational risk when a future agent or human reviewer uses an LGRC-style activity sidecar;
  - whether the proposed warning behavior has value beyond existing `show-budget`, `graph.json`, weights, and interpretation artifacts;
  - whether the use case should be treated as a primary scenario, a control scenario, a merged constraint, or a rejected overcomplication.
- how it was checked:
  - compared the proposal against the organizational goal of reducing handoff cost without creating new governance or maintenance burden;
  - tested whether the proposal protects against common management misreadings of activity traces: "most active means most important", "highest budget means winner", "latest path means accepted", or "dense graph means healthiest";
  - checked whether the proposal preserves the protocol boundary that semantic authority remains in interpretation artifacts, not dynamic replay.
- observed effect on coherence:
  - positive as a guardrail. The use case directly protects the basin from confusing activity, attention, or graph density with merit, correctness, consensus, or authority.
  - It is especially coherent because it preserves low-activity but semantically required branches, including controls, null results, constraints, and unresolved risks.
  - It should not become the main value proposition of the sidecar; it is a safety layer that keeps the positive utility scenarios honest.
- observed effect on returnability:
  - positive with constraints. A returning reviewer can use this scenario to avoid over-following the most active path and to notice inactive-but-required branches that `show-budget` or weighted ordering might not foreground.
  - The returnability value is strongest when paired with long-gap re-entry, implementation-drift recovery, or handoff compression. It tells the returning actor what not to infer from the replay.
- observed fit or mismatch:
  - fit: strong as a control and safety scenario for organizational misuse of activity traces;
  - fit: useful for public summaries, managerial review, second-actor handoff, and post-hoc audit where activity can easily become an informal score;
  - mismatch: weak as a standalone primary productivity scenario because it mostly prevents bad inferences rather than enabling a new workflow by itself;
  - mismatch: would become harmful if it emits scores, severity rankings, dashboards, or automated recommendations.
- returnability result: improved as a guardrail, not as the primary navigation surface
- validation polarity: positive-with-constraints
- verdict:
  - accept the anti-ranking-drift use case as a required safety/control scenario.
  - Do not merge it fully into long-gap re-entry or handoff compression, because those scenarios create positive utility while this one prevents a distinct class of misuse.
  - It may be referenced by every positive scenario as a shared guardrail, but it should remain separately testable with its own pass/fail checks.

## Consensus recommendation

Accept as a required control scenario in the final BDD scenario set.

The final scenario artifact should include anti-ranking drift as a compact negative/control case:

- the sidecar must preserve at least one inactive, zero-weight, low-budget, or low-activity branch that remains semantically required;
- the sidecar must explicitly reject inference from activity to merit, correctness, consensus, authority, or routing;
- the sidecar must include at least one case where `show-budget` remains the correct tool and the sidecar should not be used;
- every anti-ranking warning must be source-backed and must state the allowed inference and rejected inference;
- if the sidecar cannot express this without becoming a dashboard or score surface, implementation should pause.
