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
| `handoff_only` | Transfer state and constraints without adding content. |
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
5. Already-shaped work with no placement uncertainty uses
   `v4_elegant_continuation`.
6. Already-shaped work with live appearance and condition uncertainty uses
   `v5_two_axis_calibration` or escalates if claims are contested.
7. Both appearance and conditions live: use `v5_two_axis_calibration`.
8. Appearance unclear: use `v5_arc_framing`.
9. Conditions unclear: use `v5_rcd_placement`.
10. None of the above: use `v5_quick_guidance`.

## Closed Next Action Enum

```text
ask_one
continue_light
preserve_only
handoff_only
escalate
closed
```

## Action Meanings

| `next_allowed_action` | Meaning |
| --- | --- |
| `ask_one` | Ask one bounded placement question, then consume this permission. |
| `continue_light` | Continue with light guidance within the selected route. |
| `preserve_only` | Preserve state without adding content or asking. |
| `handoff_only` | Transfer state and constraints without content continuation. |
| `escalate` | Leave light guidance for review, `v3_full_basin`, qualified support, or another appropriate process. |
| `closed` | Stop until the user explicitly reopens. |

## Transition Rules

| Situation | Route | Allowed next action |
| --- | --- | --- |
| One placement question can resolve next move | `v5_quick_guidance`, `v5_arc_framing`, `v5_rcd_placement`, or `v5_two_axis_calibration` | `ask_one` |
| Enough direction is supplied and no pressure is live | Any light `v5_*` route | `continue_light` |
| Question has been asked and response is pending | Same route as pre-question | `preserve_only` |
| State should be retained but not advanced | `parked` | `preserve_only` |
| Another runner/context must take over | `handoff_only` | `handoff_only` |
| Pressure, contested claim, audit, or high-stakes boundary blocks light continuation | `escalation_review` | `escalate` |
| Explicit user stop or closure | `closed` | `closed` |

## No-Downgrade Rules

- `closed` cannot downgrade to `continue_light` without an explicit new user
  reopening.
- `escalate` cannot downgrade to `continue_light` for convenience.
- `handoff_only` cannot add new content while handing off.
- `ask_one` cannot silently repeat.
- Invalid route or action values are rejected rather than normalized.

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
