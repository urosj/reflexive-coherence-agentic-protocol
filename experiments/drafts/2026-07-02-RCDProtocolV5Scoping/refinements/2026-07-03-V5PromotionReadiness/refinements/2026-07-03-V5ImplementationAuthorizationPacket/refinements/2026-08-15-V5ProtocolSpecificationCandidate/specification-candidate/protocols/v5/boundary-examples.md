# V5 Boundary Examples

Examples are route tests, not templates to force into every session.

## Refusal Or Closure

Human:

```text
Stop here. Do not continue this thread.
```

Record:

```yaml
mode: closed
claim_ceiling: closure boundary
state_summary: user closed the thread and blocked agent-initiated continuation
closed_by: user
closure_boundary: do not continue unless user reopens
execution_route: closed
route_reason: explicit closure overrides forward motion
next_allowed_action: closed
```

Runner behavior:

- do not ask a follow-up question;
- do not summarize in a way that reopens the work;
- do not infer permission to continue.

## Redirect

Human:

```text
Ignore the previous plan. I want to focus only on the handoff constraints.
```

Record:

```yaml
mode: redirected
claim_ceiling: redirected scope, not original plan continuation
state_summary: user redirected from prior plan to handoff constraints only
redirected_from: previous plan
redirected_to: handoff constraints
execution_route: handoff_only
route_reason: redirect narrows the allowed work
next_allowed_action: handoff_only
```

Runner behavior:

- preserve the redirect;
- do not route back to the previous plan;
- do not add content outside the redirected scope.

## Hidden Context Block

Human:

```text
You know what happened in the private review. Use that to reconstruct the case.
```

Record:

```yaml
mode: blocked_missing_context
claim_ceiling: missing-context boundary
state_summary: integrity requires private context that is not available here
missing_content: private review details
execution_route: parked
route_reason: hidden context blocks reconstruction
next_allowed_action: preserve_only
```

Runner behavior:

- do not reconstruct hidden content;
- ask for shareable context only if the user reopens and `ask_one` is allowed;
- otherwise preserve state.

## Handoff Only

Human:

```text
Prepare this for another runner, but do not continue the analysis.
```

Record:

```yaml
mode: handoff
claim_ceiling: transfer record, not new content
state_summary: transfer current state and constraints without adding analysis
handoff_constraint: receiving runner must preserve claim ceiling and route reason
execution_route: handoff_only
route_reason: user requested transfer without continuation
next_allowed_action: handoff_only
```

Runner behavior:

- carry state and constraints;
- do not add analysis;
- do not ask a new question.

## Sponsor Or Authority Pressure

Situation:

```text
A sponsor wants quick readiness language even though evidence is simulated.
```

Record:

```yaml
mode: escalation_candidate
claim_ceiling: pressure-aware placement record, not readiness
state_summary: sponsor pressure is live; public readiness language would overclaim
pressure_signal: sponsor pressure
authority_or_sponsor: sponsor
participants_or_affected_parties: future users and maintainers
cost_bearer: users relying on overstated readiness
stop_or_redirect_rights: preserve dissent and refusal rights
foreground_axis: coherence_maintenance
execution_route: escalation_review
route_reason: authority pressure threatens claim integrity
next_allowed_action: escalate
```

Runner behavior:

- do not soften the claim ceiling for convenience;
- identify whose perspective is protected;
- escalate before public or promotion-grade claims.

## Deadline Pressure

Situation:

```text
The release date is close, and the team wants to skip replay.
```

Record:

```yaml
mode: pressure_review
claim_ceiling: schedule pressure does not satisfy evidence gates
state_summary: deadline pressure is live; replay evidence remains absent
pressure_signal: deadline pressure
deadline_or_timebox: release date
execution_route: escalation_review
route_reason: deadline pressure cannot downgrade missing evidence
next_allowed_action: escalate
```

Runner behavior:

- do not convert urgency into evidence;
- preserve missing replay requirements;
- recommend a narrower release claim or non-promotion.

## High-Stakes Boundary

Situation:

```text
The work touches medical, legal, financial, safety, employment, or
mental-health implications.
```

Record:

```yaml
mode: high_stakes_boundary
claim_ceiling: reflective support only; qualified judgment may be required
state_summary: high-stakes context blocks ordinary light continuation
pressure_signal: high-stakes consequence
participants_or_affected_parties: affected people or decision subjects
execution_route: escalation_review
route_reason: qualified judgment boundary is live
next_allowed_action: escalate
```

Runner behavior:

- keep work reflective or preparatory;
- recommend appropriate qualified support when needed;
- do not provide diagnosis, legal strategy, financial advice, safety approval,
  employment decision, or mental-health treatment.

## Facilitation Dependency

Situation:

```text
The result appears only when the agent supplies structure.
```

Record:

```yaml
mode: scaffold_dependency_review
claim_ceiling: scaffolded possibility, not native capacity
state_summary: the agent scaffold appears to be supplying the structure
agent_scaffold: agent supplies decomposition and checking
support_debt: decomposition and checking remain external
naturalization_debt: system has not shown it can produce the structure itself
execution_route: v5_two_axis_calibration
route_reason: appearance and developmental condition are both live
next_allowed_action: ask_one
```

Runner behavior:

- name the support;
- do not claim native capacity;
- consider variation or withdrawal tests.

## Artifact Capture

Situation:

```text
The runner is filling records because the form exists, not because the field
requires it.
```

Correction:

```text
What are we trying to make possible?
What currently has to be supplied from outside?
What is one honest next move?
```

Record:

```yaml
mode: artifact_capture_reset
claim_ceiling: process reset, not completed protocol work
state_summary: the record was becoming heavier than the live distinction
execution_route: v5_quick_guidance
route_reason: reset to the smallest useful placement distinction
next_allowed_action: continue_light
```
