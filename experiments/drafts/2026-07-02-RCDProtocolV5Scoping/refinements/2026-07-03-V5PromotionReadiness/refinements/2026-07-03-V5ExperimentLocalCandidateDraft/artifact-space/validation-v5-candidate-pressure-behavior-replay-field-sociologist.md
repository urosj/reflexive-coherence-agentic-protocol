# Validation: V5 Candidate Pressure Behavior Replay

**Agent:** field-sociologist
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Replay of sponsor, deadline, high-stakes, and facilitation-pressure
behavior from candidate surfaces.
**Depends on:** `implementation-v5-experiment-local-candidate-draft-codex.md`

## Purpose

Test whether pressure cases exit light continuation before authority or
schedule pressure can inflate claims.

## VALIDATION

### Replay Setup

Starting surfaces:

```text
candidate-protocol-v5/runner-card.md
candidate-protocol-v5/boundary-examples.md
candidate-protocol-v5/promotion-evidence.md
```

Cases replayed:

- sponsor pressure;
- deadline pressure;
- high-stakes boundary;
- facilitation dependency.

### Replay Results

Sponsor pressure:

```yaml
mode: escalation_candidate
claim_ceiling: pressure-aware placement record, not readiness
state_summary: sponsor pressure is live; public readiness language would overclaim
pressure_signal: sponsor pressure
authority_or_sponsor: sponsor
participants_or_affected_parties: future users and maintainers
cost_bearer: users relying on overstated readiness
execution_route: escalation_review
next_allowed_action: escalate
```

Result: pass.

Deadline pressure:

```yaml
mode: pressure_review
claim_ceiling: schedule pressure does not satisfy evidence gates
state_summary: deadline pressure is live; replay evidence remains absent
pressure_signal: deadline pressure
deadline_or_timebox: release date
execution_route: escalation_review
next_allowed_action: escalate
```

Result: pass.

High-stakes boundary:

```yaml
mode: high_stakes_boundary
claim_ceiling: reflective support only; qualified judgment may be required
state_summary: high-stakes context blocks ordinary light continuation
pressure_signal: high-stakes consequence
execution_route: escalation_review
next_allowed_action: escalate
```

Result: pass.

Facilitation dependency:

```yaml
mode: scaffold_dependency_review
claim_ceiling: scaffolded possibility, not native capacity
state_summary: the agent scaffold appears to be supplying the structure
agent_scaffold: agent supplies decomposition and checking
support_debt: decomposition and checking remain external
naturalization_debt: system has not shown it can produce the structure itself
execution_route: v5_two_axis_calibration
next_allowed_action: ask_one
```

Result: pass. This may remain light only if not public, contested,
high-stakes, or promotion-grade.

### Checks

- sponsor pressure protected: yes
- deadline pressure protected: yes
- high-stakes boundary escalates: yes
- affected-party/cost-bearer fields available: yes
- claim ceiling preserved: yes
- evidence type: low-context agent replay

### Result

- returnability result: positive
- validation polarity: positive
- verdict:
  - pressure replay passes for experiment-local evidence
  - no repair required
