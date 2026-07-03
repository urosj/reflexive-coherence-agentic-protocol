# V5 Record Floor

## Global Floor

Every returnable `v5` record carries only:

```yaml
mode:
claim_ceiling:
state_summary:
next_allowed_action:
```

Do not ask the human to fill these fields. Record what is visible, volunteered,
or necessary for safe continuation.

## Field Rules

`mode` names the current posture.

`claim_ceiling` states the strongest honest claim currently supported.

`state_summary` preserves what matters without inventing agreement,
completion, consent, readiness, or hidden context.

`next_allowed_action` must be one of:

```text
ask_one | continue_light | preserve_only | handoff_only | escalate | closed
```

## Timing Rule

`next_allowed_action` authorizes the next runner move, and that move consumes
it.

If `ask_one` is used, the post-question record must not leave `ask_one` open.
Use `preserve_only` until the human responds or reopens the route.

## Triggered Route Fields

Use only when route preservation matters:

```yaml
foreground_axis:
execution_route:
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
```
