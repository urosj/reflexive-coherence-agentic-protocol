# V5 Record Floor

## Global Floor

Every returnable V5 record carries these six globally required fields:

```yaml
mode:
claim_ceiling:
state_summary:
execution_route:
next_allowed_action:
action_owner:
```

Do not ask the human to fill these fields. Record what is visible, volunteered,
or necessary for safe continuation.

The global floor is a minimum, not an exact object shape. Additional fields are
allowed only under the named triggers below. Unknown top-level fields make a
record nonconforming; preserve the raw input outside the record and apply the
rejection behavior in `route-action-table.md`.

## Field Rules

`mode` is a non-empty string naming the current posture. It is open descriptive
vocabulary; example values do not form an enum.

`claim_ceiling` is a non-empty string stating the strongest honest claim
currently supported.

`state_summary` is a non-empty string preserving what matters without inventing
agreement, completion, consent, readiness, or hidden context.

`execution_route` must be one of the ten closed route values in
`route-action-table.md`. It is globally required because route/action
compatibility must survive re-entry.

`next_allowed_action` must be one of:

```text
ask_one | continue_light | preserve_only | handoff_only | enter_execution | escalate | closed
```

`action_owner` must be one of:

```text
runner_will_act | human_choice_needed | waiting_for_human_content | session_close_or_record
```

Route/action and action/owner pairs must appear in the compatibility tables in
`route-action-table.md`.

## Timing Rule

`next_allowed_action` authorizes the next runner move, and that move consumes
it.

If `ask_one` is used, the post-question record must not leave `ask_one` open.
Use `preserve_only` until the human responds or reopens the route.

When a response arrives, create a new record after re-evaluating precedence. A
new `ask_one` requires a new reason in `state_summary`; it is never inherited
from the pre-response record.

`enter_execution` is consumed when the selected V3 or V4 phase begins. The V5
record then becomes historical input to that phase and cannot authorize more
V5 content.

## Triggered Value Rule

Every triggered field below is optional, but when present its value must be a
non-empty string. Arrays, objects, numbers, booleans, nulls, and empty strings
are constraint-invalid. A future wire-format specification may reopen an
individual field type explicitly; examples here do not do so.

A wrong-type, empty, or otherwise constraint-invalid global or triggered field
invokes the rejection behavior in `route-action-table.md`. It is not coerced,
stringified, defaulted, or admitted into the last valid record.

## Triggered Route Fields

Use only when route reasoning or foreground-axis preservation matters:

```yaml
foreground_axis:
route_reason:
```

`foreground_axis` values:

```text
quick_contact
becoming
development
two_axis
coherence_maintenance
```

## Triggered Source Fields

Use only when source roles matter:

```yaml
human_content:
agent_scaffold:
source_pointer:
```

## Triggered Pressure And Social Fields

Use only when pressure or accountability matters:

```yaml
pressure_signal:
authority_or_sponsor:
participants_or_affected_parties:
owner_or_steward:
dissent_or_minority_position:
deadline_or_timebox:
cost_bearer:
stop_or_redirect_rights:
handoff_constraint:
handoff_offered_to:
handoff_accepted_by:
source_authority:
escalation_decision_source:
```

## Triggered Boundary Fields

Use only when safe re-entry requires them:

```yaml
redirected_from:
redirected_to:
refused_content:
missing_content:
closed_by:
closure_boundary:
```

## Triggered RCD Placement Fields

Use only when `v5_rcd_placement` or `v5_two_axis_calibration` needs condition
continuity:

```yaml
field:
user_position:
condition_aim:
current_support:
missing_condition:
support_debt:
naturalization_debt:
next_cultivation_move:
renewed_attunement_question:
```

These remain triggered support, not global intake.

## Examples

Pre-question quick guidance:

```yaml
mode: quick_pulse
claim_ceiling: placement pulse
state_summary: one bounded placement question can clarify next move
foreground_axis: quick_contact
execution_route: v5_quick_guidance
route_reason: no pressure or shaped execution need is visible
next_allowed_action: ask_one
action_owner: runner_will_act
```

Post-question waiting:

```yaml
mode: quick_pulse_waiting
claim_ceiling: placement pulse, not resolved direction
state_summary: one placement question has been asked; waiting for response
foreground_axis: quick_contact
execution_route: v5_quick_guidance
route_reason: ask_one was permitted and has been consumed
next_allowed_action: preserve_only
action_owner: waiting_for_human_content
```

RCD placement:

```yaml
mode: rcd_placement
claim_ceiling: condition-placement record, not full RCD ledger
state_summary: field, current support, missing condition, and next cultivation move are visible
foreground_axis: development
execution_route: v5_rcd_placement
route_reason: condition continuity is unclear
field: team coordination
current_support: lead supplies hidden boundary and integration
missing_condition: shared decision boundary
next_cultivation_move: test one explicit decision boundary without increasing control
next_allowed_action: continue_light
action_owner: runner_will_act
```

Supported appearance, not native capacity:

```yaml
mode: two_axis_calibration
claim_ceiling: property appeared under facilitator support; native capacity is not established
state_summary: behavior appears only when the facilitator supplies decomposition and checking
foreground_axis: two_axis
execution_route: v5_two_axis_calibration
agent_scaffold: facilitator supplies decomposition and checking
support_debt: decomposition and checking are still externally supplied
naturalization_debt: system has not yet shown it can generate the structure itself
next_allowed_action: ask_one
action_owner: runner_will_act
```
