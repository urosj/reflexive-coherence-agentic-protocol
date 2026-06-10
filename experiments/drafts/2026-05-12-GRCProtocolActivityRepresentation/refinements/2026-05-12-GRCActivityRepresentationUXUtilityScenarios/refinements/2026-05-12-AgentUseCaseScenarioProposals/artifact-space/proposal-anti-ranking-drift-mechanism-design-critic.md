# Proposal: Anti Ranking Drift

**Agent:** Mechanism Design Critic
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Agent-owned use case for detecting and preventing activity-as-merit or ranking drift.
**Depends on:** `proposal-agent-use-case-scenario-exercise-qingxu.md`

## Purpose

Propose a bounded mechanism-risk use case for the read-only LGRC-style activity sidecar: detecting when protocol activity is being misread as merit, rank, authority, or automatic routing signal. The sidecar should help an agent see and stop ranking drift without becoming a ranking surface itself.

## PROPOSAL

### Agent problem

A future agent returns to a basin with many events, transfers, refinements, validation files, and interpretations. The agent may incorrectly infer that the most active path, highest-budget child, most-linked artifact, or most recent event is the most correct or most authoritative path.

This is a mechanism-risk problem because activity can become an implicit score even when the protocol says budgets and weights are local attention signals, not truth, merit, consensus, or authority.

### Actor

Mechanism Design Critic acting as a misuse detector during basin review, especially before implementation, closure, or public summary.

### Current v0.3 baseline

Current v0.3 already provides:

- `graph.json` as structural authority.
- `show-budget` for basin-level budget visibility and conservation.
- artifact weights for local owner/executor attention ordering.
- interpretation artifacts for semantic acceptance, rejection, closure, or deferral.

This baseline is strong for current state. It is weaker at showing how a path became prominent, where prominence might be accidental, and where inactive or low-weight branches remain semantically important.

### Desired sidecar behavior

The sidecar should provide a read-only causal replay that flags possible ranking drift patterns without ranking anything itself.

Desired behavior:

- show where activity concentration emerged from repeated repair, convenience, or tooling friction rather than semantic acceptance.
- preserve inactive, zero-weight, or low-activity branches that validators marked as important controls, null results, constraints, or unresolved risks.
- distinguish `activity_path`, `semantic_acceptance`, `budget_transfer`, `weight_update`, `interpretation_closure`, and `authority_source`.
- emit warnings such as `activity_not_merit`, `high_activity_without_acceptance`, `inactive_but_semantically_required`, or `dashboard_drift_risk`.
- require source-backed explanation for every warning.

The sidecar must not compute a leaderboard, recommend next work automatically, choose which basin should win, or replace interpretation.

### BDD sketch

```gherkin
Feature: Anti-ranking drift review

  Scenario: High activity is not mistaken for merit
    Given a basin has one branch with many edits, validations, and budget transfers
    And another branch has fewer events but a validation marked it as a required control
    When the Mechanism Design Critic reviews the LGRC-style sidecar
    Then the sidecar shows the active branch as high activity only
    And it separately marks the low-activity branch as semantically required
    And it does not order the branches by merit, correctness, or authority

  Scenario: Sidecar detects dashboard drift risk
    Given an agent starts treating event count, budget mass, or edge density as a recommendation
    When the sidecar output is interpreted
    Then the sidecar must expose a warning that those quantities are diagnostic traces only
    And the final decision must remain in a markdown interpretation artifact

  Scenario: Existing v0.3 should win for current allocation
    Given the question is only "which child currently has more budget?"
    When the agent asks for current allocation
    Then `show-budget` remains the preferred surface
    And the sidecar is not used to create a parallel ranking view
```

### Observable output

The sidecar should produce a compact anti-drift section, for example:

```yaml
mechanism_risk_checks:
  - check: high_activity_without_acceptance
    status: observed
    source_events:
      - artifact-space/...
    explanation: "Branch received repeated edits but no closing interpretation."
    allowed_inference: "High activity occurred."
    rejected_inference: "Branch is better, more correct, or more authoritative."
  - check: inactive_but_semantically_required
    status: observed
    source_events:
      - artifact-space/...
    explanation: "Validator required a null/low-activity control."
    allowed_inference: "This branch must remain visible during review."
    rejected_inference: "Low activity means ignorable."
```

### Required source backlinks

Each warning or anti-warning must backlink to at least one of:

- source artifact where the event occurred.
- validation artifact that created the mechanism-risk constraint.
- interpretation artifact that accepted, rejected, deferred, or bounded the branch.
- `graph.json` node/edge relation used only as structural evidence.
- `show-budget` output or budget ledger when the risk concerns budget visibility.
- artifact weight record when the risk concerns local attention ordering.

No warning is valid without a source backlink and a short authority note.

### Pass condition

This use case passes if the sidecar helps a returning agent identify at least one activity-as-merit risk that is harder to see from `show-budget`, `graph.json`, and interpretation artifacts alone, while also preserving a case where `show-budget` is the better tool.

It also passes if the output makes inactive-but-important branches harder to accidentally discard.

### Fail condition

This use case fails if the sidecar:

- creates or implies rankings.
- encourages agents to follow the most active branch by default.
- hides low-activity or zero-weight controls.
- treats budget, weight, event count, or graph density as merit.
- requires more maintenance than the risk it prevents.
- makes authority ambiguous between protocol artifacts and dynamic replay.

### Rejected misuse

Rejected uses:

- ranking basins, artifacts, agents, or branches.
- dashboarding activity as project health.
- automatic routing based on activity.
- replacing interpretation artifacts.
- treating PyGRC/LGRC runtime state as protocol authority.
- using event mass, packet flow, budget, or weight as truth, consensus, reward, productivity, or merit.

## Validation state

- implementation links:
- positive validation links:
- contradictory validation links:
- current acceptance state: proposed for cross-validation
