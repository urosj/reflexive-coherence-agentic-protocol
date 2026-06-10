# Proposal: Acceptance Gate Design

**Agent:** BDD Scenario Reviewer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Agent-owned use case for defining observable BDD acceptance gates for sidecar implementation.
**Depends on:** `proposal-agent-use-case-scenario-exercise-qingxu.md`

## Purpose

Define how a BDD Scenario Reviewer would use the read-only LGRC-style activity sidecar to create observable acceptance gates for the proposed implementation. The goal is not to make the sidecar authoritative, but to make implementation claims testable: a scenario either produces the expected trace-backed output or it fails.

## PROPOSAL

### Agent problem

As the BDD Scenario Reviewer, my problem is that the current proposal can say "the sidecar improves returnability" without making that claim executable. I need a compact set of scenario gates that implementation can satisfy or fail without relying on subjective impressions, dashboard appeal, or post-hoc narrative.

### Actor

The primary actor is a returning agent entering a mature basin after a context gap. The secondary actor is a reviewer checking whether the sidecar made that re-entry more observable than the existing v0.3 surfaces alone.

### Current v0.3 baseline

The existing v0.3 baseline already provides:

- `graph.json` for structural authority.
- `show-budget` for budget distribution and basin-level attention.
- artifact weights for local ordering within a basin.
- interpretation artifacts for semantic closure and stated next moves.
- validation and retrospective artifacts for pressure history.

This baseline is already strong for "what is current?" and "where is attention allocated?". It is weaker when the actor asks "how did this state become current?", "which repair path caused this constraint?", or "which rejected/disabled path must not be lost?".

### Desired sidecar behavior

The sidecar should provide a source-backed causal replay that turns selected protocol activity into explicit event traces. It should help the reviewer write and check BDD gates by showing the sequence of proposal, validation, repair, interpretation, budget movement, weight movement, closure, and null/disabled branch preservation.

The sidecar must remain read-only and diagnostic. It may point to relevant evidence, but it must not decide priority, rank artifacts, replace interpretations, mutate budgets, mutate weights, or become a routing surface.

### BDD sketch

```gherkin
Feature: Source-backed activity replay for returnability gates

  Scenario: Long-gap re-entry reconstructs why implementation is allowed
    Given a returning agent starts from the GRC protocol activity representation basin
    And the existing v0.3 surfaces show the current basin state and budget allocation
    When the agent asks why sidecar implementation is allowed but PyGRC runtime integration is deferred
    Then the sidecar returns a compact causal trace from parent mixed validations
    And through the mapping-design child refinement
    And through the parent integration validations
    And ending at the current implementation-ready-with-child-constraints state
    And every event links back to the source artifact that justifies it

  Scenario: Repair recovery shows what changed after a blocker
    Given a validation round identified missing schema, authority boundaries, event vocabulary, negative controls, and stop conditions
    When the reviewer asks how those blockers were resolved
    Then the sidecar identifies the child refinement that resolved them
    And distinguishes resolved blockers from deferred risks
    And links each resolution to the proposal, validation, or interpretation artifact that records it

  Scenario: Sidecar loses to show-budget for first-pass attention
    Given the actor only needs to know which child basin received the most current budget
    When the actor asks where to inspect first by current allocation
    Then the expected answer is that `show-budget` is the better tool
    And the sidecar should not claim superior utility for this task

  Scenario: Null or low-activity branch remains visible
    Given an artifact or branch is inactive, disabled, zero-weighted, or retained as a negative control
    When the actor asks whether it still matters
    Then the sidecar may show its causal role as retained context
    But it must not hide it because of low activity
    And it must not promote it as important merely because it appears in a trace
```

### Observable output

The sidecar implementation should produce a compact artifact, not an interactive dashboard, with entries shaped roughly as:

- scenario id
- actor question
- baseline v0.3 answer
- sidecar answer
- causal event sequence
- source artifact backlinks
- distinction between structural authority, semantic interpretation, budget/weight trace, and sidecar replay evidence
- pass/fail note

The output is acceptable only if a reviewer can inspect it and decide whether the sidecar improved the scenario without reading the entire basin from scratch.

### Required source backlinks

Every sidecar event used in a scenario must backlink to at least one source artifact path in the protocol basin. Required backlink types are:

- proposal or interpretation artifact for semantic claims.
- validation artifact for pressure, blocker, or acceptance claims.
- `graph.json` or CLI output reference for structural/budget/weight claims.
- retrospective artifact for repair-history claims.
- child refinement README or fingerprint only as navigational support, not semantic proof by itself.

No event should be accepted if it cannot cite its source.

### Pass condition

The implementation passes this BDD gate if it produces at least four compact scenarios covering:

- long-gap re-entry.
- repair recovery.
- closure audit.
- a control where `show-budget` remains better than the sidecar.

Each scenario must include observable sidecar output, source backlinks, and a clear statement of what the sidecar adds or fails to add over the v0.3 baseline.

### Fail condition

The implementation fails this gate if:

- scenario outcomes are impressionistic rather than observable.
- the sidecar requires more reading than the v0.3 baseline for the same task.
- event traces lack source backlinks.
- budget, weight, activity, or trace density is treated as merit.
- the sidecar hides null, low-activity, disabled, or rejected branches that matter to the basin's reasoning.
- the output becomes a dashboard, ranking layer, automatic router, or substitute for interpretation.

### Rejected misuse

This proposal rejects using the sidecar for ranking, dashboarding, automatic routing, authority replacement, direct PyGRC runtime integration, activity-as-merit, or visual persuasion. The sidecar is only a read-only causal replay aid for scenario-tested returnability.

### Proposed continuation

- Create one concrete scenario artifact using this acceptance-gate shape.
- Cross-validate it with the other agent use-case proposals.
- Only then decide whether the mapping-design implementation has enough UX utility to proceed.

### Expected effect on coherence

The scenario gate prevents implementation from closing on a vague "better navigation" claim. It requires each claimed utility to be tied to actor question, baseline comparison, observable output, and source-backed causal replay.

### Expected effect on returnability

A future agent can re-enter by reading the scenario outputs and see exactly when the sidecar helps, when existing v0.3 is sufficient, and when the sidecar must be ignored.

### Likely validation questions

- Are the scenarios concrete enough that implementation can pass or fail them without interpretation drift?
- Does the proposal preserve v0.3 authority boundaries while still giving the sidecar a distinct job?

## Validation state

- implementation links:
- positive validation links:
- contradictory validation links:
- current acceptance state: proposed for cross-validation
