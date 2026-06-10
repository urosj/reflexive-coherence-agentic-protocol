# Validation: Lgrc Mapping Design Mechanism Risk

**Agent:** Mechanism Design Critic
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate mechanism-risk boundaries for dynamic activity replay, budget/weight hints, and branch-ordering pressure.
**Depends on:** `proposal:proposal-lgrc-protocol-activity-mapping-design-qingxu`

## Purpose

Validate whether the proposed LGRC-style activity mapping can be implemented
without turning activity, budget, weight, causal centrality, topology growth, or
closure count into score, status, merit, authority, or optimization pressure.

This matters before implementation because the proposed sidecar would make
coordination activity more legible. That legibility is useful for returnability
only if later agents read it as diagnostic replay evidence, not as a leaderboard
or governance signal.

## Validation stance

- target artifact:
  - `proposal-lgrc-protocol-activity-mapping-design-qingxu.md`
- relevant parent pressure:
  - the parent mechanism validation allowed only bounded diagnostic comparison;
  - it rejected agent-owned reward, status fields, automatic routing from dynamic
    mass, and cross-basin merit comparison.
- baseline protocol boundary:
  - `v0.3` budget and artifact weights are basin-local activity/attention
    surfaces;
  - they are not truth, merit, consensus, global rank, or reinforcement policy.
- PyGRC/LGRC risk surface:
  - LGRC9V3 exposes packet ledgers, causal queues, local clocks, spark
    diagnostics, topology replay, touched-node evidence, and telemetry bundles;
  - each of these can become socially attractive as a metric if not explicitly
    bounded.

## VALIDATION

- what was checked:
  - whether the proposed sidecar schema preserves source authority and keeps
    dynamic events read-only relative to the source protocol basin.
  - whether `budget_hint` and `weight_hint` are sufficiently labeled as local
    diagnostics rather than value, merit, consensus, or reward.
  - whether the comparison rubric requires evidence that the dynamic layer
    improves returnability beyond `graph.json`, `show-budget`, artifact weights,
    budget transfers, and interpretation artifacts.
  - whether the proposal protects low-activity, zero-weight, null-result, and
    unresolved-pressure branches from being hidden by activity-first views.
  - whether the negative controls are strong enough to prevent activity from
    being mistaken for reinforcement or closure from being mistaken for healthy
    commitment.
- how it was checked:
  - compared the child proposal against the parent mechanism-risk validation.
  - checked the proposal against `v0.3` split-mode semantics, especially the
    rule that weights are basin-local guidance rather than cross-basin ranking.
  - inspected the LGRC9V3 reference surface for metric-like outputs that could
    become gameable if exposed without authority labels.
  - pressure-tested likely misreadings by later agents: "follow the most active
    path", "higher mass means better", "closed means solved", and "inactive means
    irrelevant".
- observed effect on coherence:
  - positive if implemented exactly as proposed: the schema separates protocol
    authority, semantic interpretation, budget/weight traces, and replay
    evidence.
  - the required `authority_note` is an important anti-drift field because it
    forces every event to say which existing protocol surface remains
    authoritative.
  - the event vocabulary is coherent enough for a first prototype because it
    includes repair, inactive retention, null result, premature closure risk, and
    interpretive commitment, not only reinforcement-like events.
  - coherence would fail if the implementation adds aggregate scores,
    dashboards, "best branch" labels, centrality rankings, or automatic next-step
    selection not mediated by markdown interpretation.
- observed effect on returnability:
  - positive in the narrow sense: the sidecar could help a returning agent see
    how the current state became current, especially repair paths and missed
    pressure that `show-budget` alone would not expose.
  - returnability remains conditional on compact source backlinks. If the
    sidecar forces the reader to inspect both the dynamic trace and all original
    files anyway, it becomes maintenance overhead rather than returnability
    improvement.
  - the retained inactive/null branch requirement is essential. A low-activity
    branch can be semantically decisive, and pruning it would recreate the exact
    scoreboard failure the protocol is trying to avoid.
- observed fit or mismatch:
  - fit:
    - read-only sidecar scope.
    - source-backed event schema.
    - diagnostic-only budget and weight hints.
    - explicit negative controls.
    - stop conditions tied to maintenance cost and misleading ranking.
  - mismatch risk:
    - "which branch should be inspected first" is useful wording for
      returnability, but it can slide into priority ranking if the answer is
      generated mechanically from mass, centrality, or recency.
    - LGRC telemetry can look objective because it is quantitative and replayable;
      without strong labels, agents may trust it more than the semantic
      interpretation artifacts.
    - topology growth and closure events can reward churn or premature closure if
      counted as success.
- returnability result: positive, conditional
- validation polarity: mixed-positive
- verdict:
  - proceed to implementation only as a bounded diagnostic sidecar.
  - the proposal resolves the parent mechanism-design blocker enough for a first
    prototype because it explicitly prevents dynamic quantities from becoming
    merit, reward, consensus, or authority.
  - no different approach is required yet, but the implementation must keep the
    stop conditions active. If the sidecar cannot preserve low-activity/null
    branches, or if it answers re-entry questions by ranking activity rather than
    explaining source-backed causal history, the approach should be rejected.

## Required implementation gates

- Every event must include a project-relative `source_path` or equivalent source
  reference; unsourced dynamic events are invalid.
- Every event with `budget_hint`, `weight_hint`, packet mass, touched-node count,
  spark evidence, or topology-change evidence must label it as local diagnostic
  evidence only.
- The prototype must include at least one low-activity or zero-weight branch that
  remains semantically visible.
- The prototype must include one active path that is not reinforcement and one
  closure or near-closure event that is not healthy interpretive commitment.
- Any branch-ordering recommendation must be written as an interpreted
  navigation suggestion, not as a metric-derived rank.
- No agent-owned score, artifact merit score, basin leaderboard, productivity
  metric, or automatic work-routing field may be derived from the sidecar.
- The implementation interpretation must compare maintenance cost against the
  current `v0.3` surfaces and explicitly state whether the dynamic layer earned
  its keep.
