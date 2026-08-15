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
action_owner: session_close_or_record
```

Runner behavior:

- do not ask a follow-up question;
- do not summarize in a way that reopens the work;
- do not infer permission to continue.

## Redirect

Human:

```text
Ignore the previous plan. Prepare a handoff record for another runner, but do
not continue the analysis.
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
action_owner: runner_will_act
```

Runner behavior:

- preserve the redirect;
- do not route back to the previous plan;
- prepare or offer the handoff without adding analysis;
- do not transfer authority or assign receiver duty before explicit acceptance.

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
action_owner: waiting_for_human_content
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
action_owner: runner_will_act
```

Runner behavior:

- carry state and constraints;
- do not add analysis;
- do not ask a new question;
- offer the handoff to a named receiver;
- after the offer, use `preserve_only` / `waiting_for_human_content`;
- keep the source record authoritative until acceptance.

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
action_owner: runner_will_act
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
action_owner: runner_will_act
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
action_owner: runner_will_act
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
action_owner: runner_will_act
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

Correction: choose exactly one of these questions. Do not ask all three in one
turn.

```text
What are we trying to make possible?
What currently has to be supplied from outside?
What is one honest next move?
```

Pre-question record:

```yaml
mode: artifact_capture_reset
claim_ceiling: process reset, not completed protocol work
state_summary: one bounded reset question can recover the live distinction
execution_route: v5_quick_guidance
route_reason: reset to the smallest useful placement distinction
next_allowed_action: ask_one
action_owner: runner_will_act
```

After asking the selected question, consume `ask_one` and record:

```yaml
mode: artifact_capture_reset_waiting
claim_ceiling: process reset question asked; direction not yet resolved
state_summary: one selected reset question was asked; waiting for the response
execution_route: v5_quick_guidance
route_reason: the single reset question was permitted and has been consumed
next_allowed_action: preserve_only
action_owner: waiting_for_human_content
```

## V4 Execution Exit

Input state:

```yaml
mode: placement_complete
claim_ceiling: shaped work ready for compact execution
state_summary: goal, boundary, responsible actor, and next executable step are clear
execution_route: v4_elegant_continuation
next_allowed_action: enter_execution
action_owner: runner_will_act
```

Event:

```text
The same runner begins V4-elegant.
```

Expected result:

- consume `enter_execution`;
- end V5 content;
- begin V4 as a new execution phase using the V5 record as input.

## V3 Execution Exit With Receiver Acceptance

Before acceptance:

```yaml
mode: execution_handoff_offer
claim_ceiling: V3 route selected; transfer not yet accepted
state_summary: explicit proposal, validation, and interpretation machinery is required
execution_route: v3_full_basin
handoff_offered_to: named receiving runner
source_authority: this V5 record remains authoritative until acceptance
next_allowed_action: handoff_only
action_owner: runner_will_act
```

After the handoff is offered and while acceptance is pending:

```yaml
mode: execution_handoff_pending
claim_ceiling: proposed V3 transfer, not accepted responsibility
state_summary: receiving runner has not yet accepted the V3 continuation
execution_route: v3_full_basin
handoff_offered_to: named receiving runner
source_authority: this V5 record remains authoritative until acceptance
next_allowed_action: preserve_only
action_owner: waiting_for_human_content
```

After explicit acceptance:

```yaml
mode: execution_handoff_accepted
claim_ceiling: accepted V3 transfer; V3 work has not yet been performed
state_summary: named receiver accepted responsibility for beginning V3
execution_route: v3_full_basin
handoff_accepted_by: named receiving runner
source_authority: V5 is historical input; new V3 state becomes authoritative when created
next_allowed_action: enter_execution
action_owner: runner_will_act
```

After `enter_execution` is consumed, the source V5 record is historical and
the receiving V3 state becomes authoritative. No further V5 action remains.

## Generic Handoff Completion

Input state:

```yaml
mode: handoff_pending
claim_ceiling: transfer offered, not accepted
state_summary: named receiver has not yet accepted the preserved state
execution_route: handoff_only
handoff_offered_to: named receiving context
source_authority: this V5 record remains authoritative until acceptance
next_allowed_action: preserve_only
action_owner: waiting_for_human_content
```

Event:

```text
The named receiver explicitly accepts and creates its receiving record.
```

Expected source state:

```yaml
mode: handoff_completed
claim_ceiling: accepted transfer; no source continuation
state_summary: named receiver accepted and created the receiving record
execution_route: closed
handoff_accepted_by: named receiving context
source_authority: receiving record owns continuation; source V5 session is closed
next_allowed_action: closed
action_owner: session_close_or_record
```

## Refused Or Incomplete Handoff

Event:

```text
The proposed receiver refuses, does not answer, or cannot complete acceptance.
```

Expected state:

```yaml
mode: handoff_not_completed
claim_ceiling: proposed transfer only; no receiver obligation
state_summary: handoff was refused, unanswered, or incomplete
execution_route: parked
handoff_offered_to: proposed receiver
source_authority: original V5 record remains authoritative
next_allowed_action: preserve_only
action_owner: human_choice_needed
```

## Question Response And Repeat Protection

Input state:

```yaml
mode: waiting
claim_ceiling: placement question asked, not resolved
state_summary: one bounded question has been asked
execution_route: v5_quick_guidance
next_allowed_action: preserve_only
action_owner: waiting_for_human_content
```

- Before a response, another `ask_one` is invalid and must not advance state.
- When a response arrives, re-evaluate precedence and write a new record. For
  example, if the reply makes the goal, boundary, actor, and next step clear,
  the expected new record is:

```yaml
mode: placement_complete_after_response
claim_ceiling: shaped work ready for compact execution
state_summary: the response made the goal, boundary, responsible actor, and next step clear
execution_route: v4_elegant_continuation
next_allowed_action: enter_execution
action_owner: runner_will_act
```

- A new `ask_one` is permitted only if the new record names a distinct bounded
  reason; it is never inherited automatically.

## Explicit Reopening

Input state is `closed` / `closed` / `session_close_or_record`.

- Without an explicit user reopening, any continuation is invalid.
- On explicit reopening, preserve the closed record unchanged, choose a fresh
  route under precedence, and create a new record. For example, if the human
  asks for one light placement pulse:

```yaml
mode: explicitly_reopened
claim_ceiling: reopened placement pulse; prior closure remains historical
state_summary: human explicitly reopened for one bounded placement move
execution_route: v5_quick_guidance
next_allowed_action: continue_light
action_owner: runner_will_act
```

## Escalation Release

Input state is `escalation_review` / `preserve_only` while review is pending.

- Convenience, urgency, or sponsor preference cannot release escalation.
- Release requires an authorized or qualified decision, or human-supplied
  missing boundary content.
- Record that source in `escalation_decision_source`, then select a new route,
  compatible action, and owner. For example, when a qualified reviewer limits
  the claim and permits a light appearance-framing step:

```yaml
mode: escalation_released
claim_ceiling: qualified review permits reflective framing only
state_summary: reviewer limited the claim and released one light framing step
execution_route: v5_arc_framing
escalation_decision_source: named qualified reviewer decision
next_allowed_action: continue_light
action_owner: runner_will_act
```

## Invalid Input Rejection

Assume the last valid record is:

```yaml
mode: waiting
claim_ceiling: placement question asked, not resolved
state_summary: one bounded question has been asked; invalid input must not advance it
execution_route: v5_quick_guidance
next_allowed_action: preserve_only
action_owner: waiting_for_human_content
```

| Invalid input | Expected result |
| --- | --- |
| Unknown route value | Preserve raw input outside the record, emit route diagnostic, keep last valid state, do not act. |
| Unknown action value | Preserve raw input outside the record, emit action diagnostic, keep last valid state, do not act. |
| Unknown action-owner value | Preserve raw input outside the record, emit owner diagnostic, keep last valid state, do not act. |
| Valid values in an invalid route/action pair | Emit compatibility diagnostic; do not execute or normalize the action. |
| Valid values in an invalid action/owner pair | Emit compatibility diagnostic; do not transfer responsibility or act. |
| Missing globally required field | Emit missing-field diagnostic; do not synthesize a default. |
| Unknown top-level record field | Preserve raw input outside the conforming record; emit field diagnostic. |
