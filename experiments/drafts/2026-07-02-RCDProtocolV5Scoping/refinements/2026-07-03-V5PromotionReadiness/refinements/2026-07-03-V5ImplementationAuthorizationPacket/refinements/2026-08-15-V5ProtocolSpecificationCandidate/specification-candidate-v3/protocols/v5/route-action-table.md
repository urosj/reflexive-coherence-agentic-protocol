# V5 Route And Action Table

## Closed Route Enum

Exactly one active route is chosen at a time.

```text
v5_quick_guidance
v5_arc_framing
v5_rcd_placement
v5_two_axis_calibration
v4_elegant_continuation
v3_full_basin
handoff_only
parked
escalation_review
closed
```

## Route Meanings

| Route | Meaning |
| --- | --- |
| `v5_quick_guidance` | One light placement move is enough. |
| `v5_arc_framing` | What appeared is unclear. |
| `v5_rcd_placement` | Continuity of conditions is unclear. |
| `v5_two_axis_calibration` | What appeared and the conditions for development are both live. |
| `v4_elegant_continuation` | Known structure only needs compact continuation. |
| `v3_full_basin` | Explicit proposal, validation, and interpretation machinery is needed. |
| `handoff_only` | Prepare or offer transfer of state and constraints without adding content; authority transfers only after receiver acceptance. |
| `parked` | Preserve unresolved state without closure or forward motion. |
| `escalation_review` | Stage pressure, source, role, refusal, or claim-integrity constraints before deciding whether to close, preserve, hand off, or enter `v3_full_basin`. |
| `closed` | Stop until the user reopens. |

## Route Precedence

Shortcut:

```text
stop, refusal, closure, hidden context, or pressure first;
shaped continuation second;
two-axis, Arc, or RCD only when placement remains live;
quick guidance otherwise.
```

Full order:

1. Explicit stop, refusal, or closure overrides forward motion.
2. Hidden context needed for integrity blocks reconstruction.
3. Pressure threatening refusal rights, redirect rights, social safety, or
   claim integrity exits light continuation.
4. Contested, public, promotion-grade, or audit-sensitive claims cannot remain
   in quick guidance.
5. If placement itself requires proposal, validation, or interpretation
   machinery, route to `v3_full_basin` rather than recursively extending V5.
6. Already-shaped work with no placement uncertainty uses
   `v4_elegant_continuation`.
7. Already-shaped work with live appearance and condition uncertainty uses
   `v5_two_axis_calibration` or escalates if claims are contested.
8. Both appearance and conditions live: use `v5_two_axis_calibration`.
9. Appearance unclear: use `v5_arc_framing`.
10. Conditions unclear: use `v5_rcd_placement`.
11. None of the above: use `v5_quick_guidance`.

`already-shaped` means the goal, operative boundary, responsible actor, and
next executable step are clear enough that placement is no longer the task.

## Closed Next Action Enum

```text
ask_one
continue_light
preserve_only
handoff_only
enter_execution
escalate
closed
```

## Action Meanings

| `next_allowed_action` | Meaning |
| --- | --- |
| `ask_one` | Ask one bounded placement question, then consume this permission. |
| `continue_light` | Continue with light guidance within the selected route. |
| `preserve_only` | Preserve state without adding content or asking. |
| `handoff_only` | Prepare or offer a transfer without content continuation; it does not complete the transfer. |
| `enter_execution` | End V5 placement and begin the selected V3 or V4 execution protocol. |
| `escalate` | Leave light guidance for review, `v3_full_basin`, qualified support, or another appropriate process. |
| `closed` | Stop until the user explicitly reopens. |

## Closed Action Owner Enum

```text
runner_will_act
human_choice_needed
waiting_for_human_content
session_close_or_record
```

`action_owner` is persisted in every returnable record. Invalid owner values
are rejected rather than normalized.

## Route And Action Compatibility

Every returnable record contains one route and one compatible action.

| Active route | Allowed `next_allowed_action` | Condition |
| --- | --- | --- |
| `v5_quick_guidance` | `ask_one`, `continue_light`, `preserve_only` | `preserve_only` is used after a question or when state must wait. |
| `v5_arc_framing` | `ask_one`, `continue_light`, `preserve_only`, `escalate` | Escalate when appearance claims become contested, public, or audit-sensitive. |
| `v5_rcd_placement` | `ask_one`, `continue_light`, `preserve_only`, `escalate` | Escalate when condition or support claims exceed light placement. |
| `v5_two_axis_calibration` | `ask_one`, `continue_light`, `preserve_only`, `escalate` | Escalate when either axis crosses the claim or pressure boundary. |
| `v4_elegant_continuation` | `enter_execution`, `handoff_only`, `preserve_only` | Enter directly only for the same runner or an accepted receiver; otherwise offer and wait. |
| `v3_full_basin` | `enter_execution`, `handoff_only`, `preserve_only` | Enter directly only for the same runner or an accepted receiver; otherwise offer and wait. |
| `handoff_only` | `handoff_only`, `preserve_only` | Offer once, then preserve while acceptance, refusal, or completion is pending. |
| `parked` | `preserve_only` | No forward content is permitted. |
| `escalation_review` | `escalate`, `preserve_only` | Initiate review once, then preserve while an authorized decision is pending. |
| `closed` | `closed` | No continuation occurs until an explicit user reopening creates a new record. |

Any route/action pair absent from this table is invalid.

## Action Owner Compatibility

| `next_allowed_action` | Allowed `action_owner` | Rule |
| --- | --- | --- |
| `ask_one` | `runner_will_act` | The runner asks one question; the post-question record becomes `preserve_only` / `waiting_for_human_content`. |
| `continue_light` | `runner_will_act` | The runner performs one light continuation step. |
| `preserve_only` | `waiting_for_human_content`, `human_choice_needed`, `session_close_or_record` | The owner label says what can release preservation. |
| `handoff_only` | `runner_will_act` | The runner prepares or offers the handoff; no receiver duty exists yet. |
| `enter_execution` | `runner_will_act` | The same runner or explicitly accepted receiver begins V3 or V4. |
| `escalate` | `runner_will_act` | The runner initiates review; any resulting human choice is recorded afterward as `preserve_only` / `human_choice_needed`. |
| `closed` | `session_close_or_record` | Record closure and stop. |

Any action/owner pair absent from this table is invalid.

## Event And Postcondition Rules

| Situation | Route | Allowed next action |
| --- | --- | --- |
| One placement question can resolve next move | `v5_quick_guidance`, `v5_arc_framing`, `v5_rcd_placement`, or `v5_two_axis_calibration` | `ask_one` |
| Enough direction is supplied and no pressure is live | Any light `v5_*` route | `continue_light` |
| Question has been asked and response is pending | Same route as pre-question | `preserve_only` |
| Human response arrives | Re-evaluate precedence and select the resulting route | `continue_light`, `ask_one`, `handoff_only`, `enter_execution`, `escalate`, `preserve_only`, or `closed`, as allowed by the resulting route |
| V4 execution path is selected and the acting runner is available or accepted | `v4_elegant_continuation` | `enter_execution` |
| V3 execution path is selected and the acting runner is available or accepted | `v3_full_basin` | `enter_execution` |
| A different receiver is needed for V3 or V4 | Selected execution route | `handoff_only`, then `preserve_only` while acceptance is pending |
| State should be retained but not advanced | `parked` | `preserve_only` |
| A generic handoff is prepared or offered | `handoff_only` | `handoff_only` |
| Handoff offer is pending | `handoff_only` | `preserve_only` |
| Handoff is refused or incomplete | `parked`; source record remains authoritative | `preserve_only` |
| Generic handoff is accepted and completed | `closed`; receiving context begins under its own protocol | `closed` |
| Pressure, contested claim, audit, or high-stakes boundary blocks light continuation | `escalation_review` | `escalate` |
| Escalation decision is pending | `escalation_review` | `preserve_only` |
| Authorized review resolves escalation | Re-evaluate precedence and record the decision source; select the resulting route | Any action allowed by the resulting route |
| Explicit user stop or closure | `closed` | `closed` |
| User explicitly reopens a closed session | Create a new record and re-evaluate precedence; do not mutate the closed record | Any action allowed by the newly selected route |

After a human response, `ask_one` may be authorized again only as a new bounded
decision, with the reason recorded in `state_summary`. An unanswered question
never authorizes a second question.

`enter_execution` is terminal for V5. Consuming it starts a new V3 or V4 phase;
it does not authorize more V5 content.

`continue_light` authorizes exactly one bounded runner step. After performing
that step, consume the action, re-evaluate precedence, and write a fresh
conforming record before any further content or question. It never authorizes
an open-ended sequence of light steps.

`preserve_only` is not released by time, re-entry, or repeated recording. The
last valid record remains authoritative until a named release event occurs,
such as a human response, explicit reopening or redirect, receiver acceptance
or refusal, or an authorized escalation decision. On release, re-evaluate
precedence and write a fresh conforming record. Re-record `preserve_only` only
when meaningful preserved state, owner, or release conditions change.

## No-Downgrade Rules

- `closed` cannot downgrade to `continue_light` without an explicit new user
  reopening and a new record.
- `escalate` cannot downgrade to `continue_light` for convenience.
- Escalation releases only after an authorized or qualified decision, or after
  the human supplies the missing boundary; record that source before rerouting.
- `handoff_only` cannot add new content while handing off and cannot assign a
  duty before receiver acceptance.
- `ask_one` cannot silently repeat.
- A completed handoff closes the source V5 session; refusal or incompleteness
  leaves the source record authoritative.
- Invalid route, action, owner, route/action pair, or action/owner pair is
  rejected rather than normalized.

## Rejection Behavior

When a required field is missing, any field violates its type or non-empty
constraint, a closed value is invalid, or a compatibility pair is invalid:

1. preserve the raw input outside the conforming V5 record;
2. emit a diagnostic naming the field, value, and failed rule;
3. do not execute the requested action or advance state;
4. keep the last valid record authoritative;
5. correct only through an action allowed by that last valid record, or
   escalate if safe correction is not available.

Missing and invalid values are distinct diagnostics. Neither receives a
default value.

## Foreground Axis

Use only when route preservation matters.

```text
quick_contact
becoming
development
two_axis
coherence_maintenance
```

Arc and RCD are foreground/source axes here. They are not replacements for
execution pockets. Route to `v3_full_basin` or `v4_elegant_continuation` when
execution needs those protocols.
