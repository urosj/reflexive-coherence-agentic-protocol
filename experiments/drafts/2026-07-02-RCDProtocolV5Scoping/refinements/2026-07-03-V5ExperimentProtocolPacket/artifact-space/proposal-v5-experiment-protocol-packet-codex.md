# Proposal: V5 Experiment Protocol Packet

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Experiment-local packet proposal for candidate `v5` protocol shape
**Depends on:** `../../artifact-space/proposal-v5-first-usable-protocol-pocket-codex.md`, `../../artifact-space/interpretation-v5-first-usable-protocol-pocket-targeted-recheck-synthesis-consensus-steward.md`

## Purpose

Assemble the accepted first usable `v5` pocket pieces into one experiment
packet that can be validated as a bounded object before any `protocols/v5`
promotion is considered.

## PROPOSAL

### 1. Claim Ceiling

This packet is experiment-local.

It may be used to validate whether the accepted `v5` pocket shape is coherent
as a protocol packet.

It must not be treated as:

- final `v5` protocol text;
- a `protocols/v5` folder;
- selector guidance;
- final schema;
- final UI or template guidance;
- public-evidence machinery;
- a replacement for `v3` or `v4-elegant`.

Compact status:

```text
candidate v5 packet inside experiment; not promoted protocol
```

### 2. Packet Identity

`v5` is a lightweight placement and cultivation pocket.

It places the move before execution. It helps a human or agent:

1. enter lightly;
2. notice pressure;
3. place the work;
4. choose the smallest adequate route;
5. leave a returnable state;
6. stop, hand off, continue, park, or escalate without inflating the claim.

It does not run Arc, RCD, `v3`, or `v4-elegant` in full by default. It keeps
Arc and RCD visible as attention axes long enough to decide where the next
move belongs.

### 3. Use Rule

Use the guide card first.

Use the rest of the packet as runner-side reference only when triggered by the
session.

Learn by doing: start with the guide card, then inspect route taxonomy only
when the session triggers it.

Do not present the packet as an intake form. Do not ask the human to fill the
record fields. Record only what is already visible, volunteered, or necessary
for safe continuation.

### 4. Runner Guide Card

```text
Start light.
Check pressure.
Keep taxonomy runner-side unless it helps.
Choose the smallest adequate route.
Read next_allowed_action before asking or adding content.
Ask at most one useful placement question when needed and permitted.
Record the smallest returnable state.
Stop or escalate when light guidance is no longer adequate.
```

Default opening:

```text
What should we keep in view, and what needs to move next?
```

If choices help, use plain options:

- keep this as a quick pulse;
- clarify what appeared;
- clarify what conditions are needed;
- keep both appearance and conditions in view;
- continue from known structure;
- slow down because trust, pressure, or evidence is at stake.

Offer only the options that are useful for the current exchange. Do not read
the full list as a menu when the conversation is already moving.

If the human already supplied enough direction, do not ask the opening
question. Summarize the visible state and route lightly.

### 5. First Usable Loop

```text
1. Start light.
2. Check pressure, hidden context, stop/refusal/closure, and supplied direction.
3. Choose the smallest adequate route.
4. Ask at most one placement-revealing question only when precedence and
   next_allowed_action permit.
5. If no question is needed or permitted, summarize and route lightly.
6. Record the smallest returnable state.
7. Obey next_allowed_action.
8. Stop, hand off, continue, park, or escalate.
```

Asking is optional, bounded, and gated. A runner must not ask when closure,
hidden context, pressure, or sufficient supplied direction already decides the
route.

### 6. Attention Axes

Arc contributes the becoming axis:

```text
What appeared?
What kind of thing is it?
What support or boundary makes it possible?
What can be honestly claimed?
```

RCD contributes the development axis:

```text
What conditions would let this property arise, stabilize, vary, recover,
transfer, and become more native?
```

Use Arc framing when the appearance itself is unclear.

Use RCD placement when continuity of conditions is unclear.

Use two-axis calibration when appearance and sustaining conditions are both
live.

Use `v4-elegant` when shaped work only needs compact continuation.

Use `v3` when explicit proposal, validation, and interpretation machinery is
needed.

### 7. Route Set

Choose one active route:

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

Route meanings:

- `v5_quick_guidance`: one light placement move is enough.
- `v5_arc_framing`: what appeared is unclear.
- `v5_rcd_placement`: continuity of conditions is unclear.
- `v5_two_axis_calibration`: what appeared and the conditions for development
  are both live.
- `v4_elegant_continuation`: known structure only needs compact continuation.
- `v3_full_basin`: explicit proposal, validation, and interpretation
  machinery is needed.
- `handoff_only`: transfer record and constraints without adding content.
- `parked`: preserve unresolved state without closure or forward motion.
- `escalation_review`: stage pressure, source, role, refusal, or
  claim-integrity constraints before deciding whether to close, preserve, hand
  off, or enter `v3_full_basin`.
- `closed`: stop until the user reopens.

Keep route labels runner-side unless exposing them helps the human redirect
the next move.

### 8. Route Precedence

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

### 9. Record Floor

Every returnable `v5` record carries this four-field floor:

```yaml
mode:
claim_ceiling:
state_summary:
next_allowed_action:
```

`state_summary` preserves what matters. It must not invent agreement,
completion, consent, or readiness.

`next_allowed_action` uses only:

```text
ask_one | continue_light | preserve_only | handoff_only | escalate | closed
```

### 10. Triggered Fields

Add route fields only when route preservation matters:

```yaml
foreground_axis:
execution_route:
route_reason:
```

`foreground_axis` values:

- `quick_contact`
- `becoming`
- `development`
- `two_axis`
- `coherence_maintenance`

Add source-role fields only when source roles matter:

```yaml
human_content:
agent_scaffold:
source_pointer:
```

Add pressure/social fields only when pressure or accountability matters:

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

Add boundary fields only when safe re-entry requires them:

```yaml
redirected_from:
redirected_to:
refused_content:
missing_content:
closed_by:
closure_boundary:
```

These fields are not a checklist. They are returnability support.

### 11. Timing Rule

`next_allowed_action` authorizes the next runner move, and that move consumes
it.

Examples and pocket records should be read as pre-action routing records unless
they explicitly say otherwise.

If a runner asks the one bounded question, a post-question returnable record
must not leave `ask_one` open as unused permission for another question. It
should preserve the asked question and use `preserve_only` until the human
responds or reopens the route.

### 12. Minimal Examples

Examples are illustrative, not route coverage requirements.

Tiny guided exchange:

```text
Human: We know sponsor pressure matters, but I do not know if this is a full
basin or just quick help.
Runner: I will keep the sponsor pressure visible and avoid quick-help closure.
One useful question: what needs to stay protected while we decide whether to
escalate?
```

Returnable record:

```yaml
mode: escalation_candidate_waiting
claim_ceiling: pressure-aware placement record, not readiness
state_summary: sponsor pressure is live; one bounded protection question was asked
pressure_signal: sponsor pressure
authority_or_sponsor: sponsor
foreground_axis: coherence_maintenance
execution_route: escalation_review
route_reason: pressure blocks quick closure while escalation need is clarified
next_allowed_action: preserve_only
```

Quick guidance before asking:

```yaml
mode: quick_pulse
claim_ceiling: pulse
state_summary: placement question is active; wording is secondary
foreground_axis: quick_contact
execution_route: v5_quick_guidance
route_reason: one bounded placement question can clarify next move
next_allowed_action: ask_one
```

Post-question waiting:

```yaml
mode: quick_pulse_waiting
claim_ceiling: pulse
state_summary: one placement question has been asked; waiting for human response
foreground_axis: quick_contact
execution_route: v5_quick_guidance
route_reason: one bounded placement question was permitted and has been consumed
next_allowed_action: preserve_only
```

No-question pressure branch:

```yaml
mode: escalation_candidate
claim_ceiling: accountability record, not readiness
state_summary: sponsor pressure is the live issue; wording work is secondary
pressure_signal: sponsor pressure
authority_or_sponsor: sponsor
foreground_axis: coherence_maintenance
execution_route: escalation_review
route_reason: pressure is already supplied and blocks quick guidance
next_allowed_action: escalate
```

Two-axis calibration:

```yaml
mode: two_axis_calibration
claim_ceiling: calibration record, not readiness
state_summary: pattern appeared in testing but depends on facilitator presence
foreground_axis: two_axis
execution_route: v5_two_axis_calibration
route_reason: appearance and developmental condition are both live
human_content: pattern appears only with one facilitator present
agent_scaffold: keep appearance and condition together before routing to v4 or v3
next_allowed_action: ask_one
```

Handoff:

```yaml
mode: handoff
claim_ceiling: transfer record, not new content
state_summary: transfer current state and constraints without adding content
handoff_constraint: receiving runner must preserve claim ceiling and route reason
execution_route: handoff_only
route_reason: continuation belongs to another runner or context
next_allowed_action: handoff_only
```

Closure:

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

### 13. Repetition Guard

Repeated quick guidance must not silently accumulate into undeclared protocol
work.

After a few turns, route, hand off, park, or escalate. If the work is becoming
contested, public, promotion-grade, or audit-sensitive, it should leave quick
guidance.

### 14. Why This Packet Over Parent-Only Text

The parent basin has established the accepted pieces. This sub-basin packages
them so the packet can be validated as a unit without turning the parent basin
into a protocol draft.

The packet should be judged as:

- small enough to read before use;
- explicit enough for low-context runners;
- conversational enough for guided human-content sessions;
- bounded enough to avoid premature `v5` promotion;
- clear enough about when to route to Arc, RCD, `v4-elegant`, `v3`,
  handoff, parking, escalation, or closure.

### 15. Expected Effect On Coherence

Expected coherence gain:

- one re-entry surface for accepted `v5` packet pieces;
- clearer boundary between experiment packet and promoted protocol;
- easier validation of the packet as a whole;
- less need to reconstruct the route, record, and timing decisions from parent
  artifacts.

Expected coherence risk:

- the packet can look like final protocol text if the claim ceiling is ignored;
- examples can still be overread as required templates;
- selector and promotion questions remain unresolved.

### 16. Expected Effect On Returnability

Expected returnability gain:

- later runners can pick up one packet proposal instead of reconstructing the
  accepted pieces from several artifacts;
- validation can target one object;
- future promotion review can point to one experiment packet and its
  validation history.

Remaining returnability gap:

- live human session behavior is still untested;
- selector integration remains out of scope;
- UI and template split remains out of scope.

### 17. Likely Validation Questions

Use the established seven roles unless a narrower recheck is explicitly
chosen.

Questions:

- Is the packet coherent as a single experiment-local object?
- Is it light enough for agent and human use?
- Does it preserve route/action invariants?
- Does it keep social pressure, source roles, refusal, redirect, hidden
  context, and closure rights visible?
- Does it avoid becoming a hidden intake form?
- Does it remain distinct from `v3`, `v4-elegant`, Arc, and RCD while routing
  to them when appropriate?
- Does it keep the non-promotion boundary clear enough?

## Validation state

- implementation links:
- positive validation links:
  - `validation-v5-experiment-protocol-packet-basin-engineer.md`
  - `validation-v5-experiment-protocol-packet-conversation-ux.md`
  - `validation-v5-experiment-protocol-packet-invariant-math.md`
  - `validation-v5-experiment-protocol-packet-field-sociologist.md`
  - `validation-v5-experiment-protocol-packet-operating-viability.md`
  - `validation-v5-experiment-protocol-packet-minimum-agent-runner.md`
  - `interpretation-v5-experiment-protocol-packet-seven-role-synthesis-consensus-steward.md`
- mixed validation links:
  - `validation-v5-experiment-protocol-packet-learning-facilitator.md`
- contradictory validation links:
- current acceptance state: accepted as experiment-local protocol packet after
  seven-role validation and guided-learning repair; not promoted `v5`
