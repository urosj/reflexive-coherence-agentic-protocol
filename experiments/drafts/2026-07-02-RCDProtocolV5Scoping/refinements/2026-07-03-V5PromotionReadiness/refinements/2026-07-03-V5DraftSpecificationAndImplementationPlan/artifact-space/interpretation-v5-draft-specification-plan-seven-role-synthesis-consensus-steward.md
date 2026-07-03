# Interpretation: V5 Draft Specification Plan Seven Role Synthesis

**Agent:** consensus-steward
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Seven-role synthesis of the draft v5 specification and implementation plan.
**Depends on:** `validation:validation-v5-draft-specification-plan-minimum-agent-runner`, `validation:validation-v5-draft-specification-plan-conversation-ux`, `validation:validation-v5-draft-specification-plan-invariant-math`, `validation:validation-v5-draft-specification-plan-field-sociologist`, `validation:validation-v5-draft-specification-plan-operating-viability`, `validation:validation-v5-draft-specification-plan-learning-facilitator`, `validation:validation-v5-draft-specification-plan-basin-engineer`

## Purpose

Consolidate the seven role validations and decide whether the draft v5
specification and implementation plan can move to replay, needs repair first,
or is not viable as a draft basis.

## Interpretation

### 1. What changed

Seven role validations now exist:

- minimum-agent-runner;
- conversation-ux;
- invariant-math;
- field-sociologist;
- operating-viability;
- learning-facilitator;
- basin-engineer.

All seven returned:

```text
accepted_after_small_repair
```

No role rejected the draft architecture. No role authorized `protocols/v5`
creation.

### 2. What is accepted

The draft is accepted as a viable specification basis after repair because it:

- states v5 as lightweight placement, routing, and cultivation;
- preserves Arc and RCD as attention axes;
- keeps `v3` and `v4-elegant` as execution surfaces;
- keeps the global record floor to four fields;
- keeps route/action enums closed;
- puts stop, refusal, redirect, hidden context, pressure, handoff, escalation,
  and closure before ordinary continuation;
- separates validation, repair, replay, review, promotion decision, and
  implementation;
- keeps `protocols/v5` uncreated.

### 3. Required repair bundle

The repair is bounded. It should not create new protocol files, selector diffs,
or a new refinement basin.

Required repairs:

1. First-use clarity
   - add an ordinary-language first-move box near the top of the spec;
   - make the default opening one bounded question or present alternatives;
   - state that the default opening consumes `ask_one`;
   - add plain-language glosses for Arc, RCD, basin, `v3_full_basin`, and
     `v4_elegant_continuation`.
2. Action-owner clarity
   - require visible ownership before every wait or handoff;
   - distinguish `human_choice_needed` from `waiting_for_human_content`.
3. Route and transition invariants
   - clarify selected-route recording;
   - require `execution_route` when handoff, replay, escalation, audit, or
     reconstructability needs it;
   - add a minimal transition table for `parked`, `closed`, `handoff_only`,
     post-`ask_one`, and escalation exit;
   - tighten no-downgrade rules.
4. Social and authority ceilings
   - state that sponsors, authorities, maintainers, or funders cannot stand in
     for affected-party consent, dissent, cost-bearing, or public legitimacy;
   - strengthen affected-party/cost-bearer triggers;
   - state that scaffolded/guided-session evidence cannot be generalized into
     institutional readiness, user capacity, public validity, or social
     acceptability without separate review.
5. Implementation-plan mechanics
   - add an experiment-local selector-entry replay path that does not edit
     stable selector surfaces;
   - add a repo-specific selector diff matrix;
   - clarify that lint/schema/tooling support is intentionally deferred unless
     later validation requires it;
   - align validation outcome vocabulary.
6. Human-facing guard
   - state that first-use humans should not see empty route/record YAML,
     triggered-field lists, or route taxonomy unless needed.

### 4. What this means

The draft is not ready for replay as-is.

The correct next move is:

```text
small_repair_pass_before_replay
```

After repair, run targeted replay over:

- selector entry;
- first session;
- guided human session/action-owner behavior;
- boundary behavior;
- pressure behavior;
- transition coverage and invalid enum rejection.

### 5. What this does not prove

This synthesis does not prove:

- the repaired draft will pass replay;
- human/maintainer review has occurred;
- public wording is approved;
- selector changes are authorized;
- independent observation exists;
- `protocols/v5` should be created.

The current status remains:

```text
draft_basis_accepted_after_small_repair; protocols/v5_uncreated
```

### 6. Next likely move

Repair the two proposal artifacts in place. Then add a repair interpretation or
implementation artifact that records exactly what changed before starting
replay.
