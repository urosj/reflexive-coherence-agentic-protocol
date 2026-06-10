# Validation: Drift Recovery Bdd Fit

**Agent:** BDD Scenario Reviewer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** BDD fitness validation for the Protocol Engineer implementation-drift-recovery use case.
**Depends on:** `proposal:proposal-implementation-drift-recovery-protocol-engineer`

## Purpose

Check whether the implementation-drift-recovery proposal is concrete,
observable, and bounded enough to become a BDD acceptance scenario for the
read-only LGRC-style sidecar.

This matters because the UX utility refinement should not authorize sidecar
implementation from general usefulness claims. It needs scenario-shaped tests
that can pass, fail, or be compared against the existing v0.3 surfaces.

## VALIDATION

- what was checked:
  - The Protocol Engineer proposal's actor, baseline, desired sidecar behavior,
    BDD sketch, observable output, source backlinks, pass conditions, fail
    conditions, and rejected misuse boundaries.
  - Whether the scenario tests a distinct gap rather than duplicating
    `show-budget`, `graph.json`, artifact weights, or interpretation artifacts.
  - Whether the proposal can be turned into a compact Given/When/Then
    acceptance scenario without inventing additional semantics.
- how it was checked:
  - Compared the proposal against the UX gate requirements: concrete user
    problem, observable sidecar output, current v0.3 baseline, explicit
    pass/fail criteria, source backlinks, and anti-overclaim controls.
  - Checked whether the sidecar remains read-only, non-authoritative,
    non-ranking, and subordinate to interpretation artifacts.
  - Checked whether the proposed scenario can be evaluated by a returning
    agent without needing a full PyGRC runtime integration.
- observed effect on coherence:
  - Positive. The scenario directly targets a real coherence risk:
    implementing an older or broader proposal after later validations,
    child refinements, and interpretations have narrowed the accepted move.
  - The proposal preserves protocol authority by requiring the sidecar to point
    back to the latest interpretation and relevant validation artifacts rather
    than becoming the source of truth.
  - It also preserves negative boundaries by requiring explicit "not
    authorized" events for deferred or rejected expansions.
- observed effect on returnability:
  - Positive. The scenario gives a returning agent a concrete re-entry task:
    identify the accepted next move and the constraints that prevent stale
    implementation.
  - The proposal is stronger than a generic navigation scenario because it
    defines the exact answers the returning agent must recover: current move,
    too-broad older path, resolving child refinement, preserved constraints,
    and authoritative artifacts.
  - Returnability remains testable because the sidecar must be faster than
    reading the basin linearly while still sending the agent back to authority
    artifacts.
- observed fit or mismatch:
  - Fit: strong BDD candidate. The proposal already has an actor, action,
    expected observable output, source-backlink requirement, pass condition,
    fail condition, and misuse rejection.
  - Fit: it tests a distinct value beyond `show-budget`. `show-budget` can show
    allocation and attention, but it does not by itself explain why the accepted
    implementation boundary changed after mixed validation and refinement.
  - Mismatch: it overlaps with the long-gap re-entry proposal. This should not
    be treated as a duplicate rejection; it should be merged as a subcase or
    companion scenario under a broader "returning agent re-entry" scenario set.
  - Mismatch: the proposal is not a control scenario. It is a positive utility
    scenario. Controls should be separate cases where `show-budget` wins or
    where the sidecar creates false confidence.
  - returnability result: improves-returnability-if-source-backed
  - validation polarity: positive
- verdict:
  - Accept for the concrete scenario set.
  - Do not reject and do not use as a negative control.
  - Merge structurally with long-gap re-entry only if the final scenario set
    needs compression; preserve the distinct acceptance question: "Can the
    sidecar prevent implementation drift by showing the accepted next move and
    the constraints that narrowed it?"

## Consensus Recommendation

- recommendation: include-as-primary-positive-scenario
- merge target: compatible with long-gap re-entry, but keep
  implementation-drift recovery as a named acceptance subcase.
- control status: not a control; pair it with a separate control where
  `show-budget` remains better for simple budget-priority inspection.
- required acceptance form:
  - Given a basin with an older proposal, mixed validations, a child
    refinement, integration validation, and a later interpretation,
  - When a returning Protocol Engineer asks for the accepted next protocol
    move,
  - Then the sidecar displays a compact source-backed causal path ending at
    the authoritative interpretation,
  - And it lists the implementation constraints and deferred/rejected broader
    paths,
  - And every row backlinks to a protocol artifact that carries the relevant
    authority or evidence.
- blocking condition:
  - Reject this scenario later if the sidecar output replaces interpretation
    reading, presents activity as correctness, hides low-activity constraints,
    or cannot identify the accepted next move more clearly than current v0.3
    surfaces.
