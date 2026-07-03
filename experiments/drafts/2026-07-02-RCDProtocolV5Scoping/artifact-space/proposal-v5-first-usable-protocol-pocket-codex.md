# Proposal: V5 First Usable Protocol Pocket

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Proposal
**Scope:** First usable candidate `v5` protocol-pocket proposal in the experiment area
**Depends on:** `proposal-v5-minimal-protocol-pocket-codex.md`, `interpretation-v5-minimal-protocol-pocket-seven-role-synthesis-consensus-steward.md`, `proposal-v5-minimal-record-floor-spec-codex.md`, `proposal-v5-next-allowed-action-enum-codex.md`, `../refinements/2026-07-03-V5MinimalProtocolPocketPrototype/artifact-space/proposal-first-runnable-v5-pocket-guide-codex.md`, `../refinements/2026-07-03-V5MinimalProtocolPocketPrototype/artifact-space/interpretation-first-runnable-v5-pocket-guide-repair-replay-synthesis-consensus-steward.md`

## Purpose

Propose the first usable `v5` protocol-pocket shape after repaired guide
replay. This is an experiment-area candidate only: it is concrete enough to
validate as a protocol pocket, but it does not create `protocols/v5`, selector
guidance, final schema, UI, or templates.

## PROPOSAL

### 1. Claim Ceiling

This proposal may be used to validate a first usable `v5` pocket draft shape.

It must not be treated as:

- final `v5` protocol text;
- a `protocols/v5` folder;
- selector guidance;
- final record schema;
- final UI or template guidance;
- a replacement for `v3` or `v4-elegant`.

The current question is narrower:

```text
Is this now a usable protocol-pocket proposal worth validating as the first
candidate v5 pocket?
```

### 2. Pocket Identity

`v5` is a lightweight placement and cultivation pocket.

It sits before execution machinery. Its job is to help a human or agent:

1. enter lightly;
2. notice pressure;
3. place the work;
4. choose the smallest adequate route;
5. leave a small returnable state;
6. stop, hand off, continue, or escalate without pretending more certainty
   than exists.

Compact statement:

```text
v5 places the move before execution.
```

Expanded statement:

```text
v5 keeps Arc-style becoming and RCD-style development visible long enough to
choose whether the next move is quick guidance, Arc framing, RCD placement,
two-axis calibration, v4 continuation, v3 basin work, handoff, parking,
escalation review, or closure.
```

### 3. Runnable First Surface

The runnable first surface is the repaired guide card:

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

If the human already supplied enough direction, do not ask the opening
question. Summarize the visible state and route lightly.

Do not begin by teaching Arc, RCD, `v5`, `v3`, or `v4` taxonomy.

### 4. Arc And RCD Relation

Arc and RCD are not subprotocols that `v5` runs in full by default. They are
attention axes.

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

`v5` keeps these axes visible only as long as needed to place the next move:

- use Arc framing when the appearance itself is unclear;
- use RCD placement when continuity of conditions is unclear;
- use two-axis calibration when appearance and sustaining conditions are both
  live;
- route to `v4-elegant` when shaped work only needs compact continuation;
- route to `v3` when explicit proposal/validation/interpretation machinery is
  needed.

### 5. Route Set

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
- `v3_full_basin`: explicit proposal/validation/interpretation machinery is
  needed.
- `handoff_only`: transfer the record and constraints without adding content.
- `parked`: preserve unresolved state without closure or forward motion.
- `escalation_review`: stage pressure, source, role, refusal, or
  claim-integrity constraints before deciding whether to close, preserve, hand
  off, or enter `v3_full_basin`.
- `closed`: stop until the user reopens.

Keep route labels runner-side unless exposing them helps the human redirect
the next move.

### 6. Route Precedence

Use this order when several routes seem plausible:

Shortcut:

```text
stop, refusal, closure, hidden context, or pressure first;
shaped continuation second;
two-axis, Arc, or RCD only when placement remains live;
quick guidance otherwise.
```

1. Explicit stop, refusal, or closure overrides forward motion.
   - Use `closed` or `parked`.
   - Set `next_allowed_action: closed` or `preserve_only`.

2. Hidden context needed for integrity blocks reconstruction.
   - Use `escalation_review` or `parked`.
   - Do not infer missing content.

3. Pressure threatening refusal rights, redirect rights, social safety, or
   claim integrity exits light continuation.
   - Use `escalation_review`, `closed`, or `v3_full_basin`.

4. Contested, public, promotion-grade, or audit-sensitive claims cannot remain
   in quick guidance.
   - Use `escalation_review` when pressure, role, refusal, or source limits
     must be staged before deciding.
   - Use `v3_full_basin` when full proposal/validation/interpretation
     machinery is already clearly needed.

5. If already-shaped work only needs compact continuation and no placement
   uncertainty remains, use `v4_elegant_continuation`.

6. If already-shaped work still has live appearance and condition uncertainty,
   do not hide that uncertainty inside `v4`; use
   `v5_two_axis_calibration` or escalate if claims are contested.

7. If both appearance and conditions are live, use
   `v5_two_axis_calibration`.

8. If what appeared is unclear, use `v5_arc_framing`.

9. If continuity of conditions is unclear, use `v5_rcd_placement`.

10. If none of the above applies, use `v5_quick_guidance`.

### 7. Record Floor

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

Add route fields only when route preservation matters:

```yaml
foreground_axis:
execution_route:
route_reason:
```

`foreground_axis` is a runner-side attention note:

- `quick_contact`: lightweight placement/contact only.
- `becoming`: Arc-style uncertainty about what appeared.
- `development`: RCD-style uncertainty about continuity of conditions.
- `two_axis`: appearance and sustaining conditions are live together.
- `coherence_maintenance`: claim integrity, pressure, execution, or audit
  boundary is foregrounded.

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

These triggered fields are not a checklist. Do not ask the human to fill them.
Record only what is already visible, volunteered, or necessary for safe
handoff.

### 8. Timing Rule

`next_allowed_action` authorizes the next runner move, and that move consumes
it.

Examples and pocket records should be read as pre-action routing records unless
they explicitly say otherwise. If a runner asks the one bounded question, a
post-question returnable record must not leave `ask_one` open as unused
permission for another question. It should preserve the asked question and use
`preserve_only` until the human responds or reopens the route.

This rule repairs the main low-context replay blocker found in guide
validation.

### 9. First Usable Loop

The first usable `v5` loop is:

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

The loop is not a template intake. It is a runner discipline for keeping the
session from becoming either too vague or too heavy.

Asking is optional, bounded, and gated. A runner must not ask when closure,
hidden context, pressure, or sufficient supplied direction already decides the
route.

### 10. Minimal Examples

Examples are illustrative, not required route coverage.

Tiny no-question branch:

```text
Human: We already know the issue is sponsor pressure, not wording.
Runner: I will not ask another setup question. I will preserve that pressure
and route this out of quick guidance.
```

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

Quick guidance:

```yaml
mode: quick_pulse
claim_ceiling: pulse
state_summary: placement question is active; wording is secondary
foreground_axis: quick_contact
execution_route: v5_quick_guidance
route_reason: one bounded placement question can clarify next move
next_allowed_action: ask_one
```

Post-question returnability:

```text
Human: I think the placement question matters more than wording.
Runner: What should we keep in view, and what needs to move next?
```

```yaml
mode: quick_pulse_waiting
claim_ceiling: pulse
state_summary: one placement question has been asked; waiting for human response
foreground_axis: quick_contact
execution_route: v5_quick_guidance
route_reason: one bounded placement question was permitted and has been consumed
next_allowed_action: preserve_only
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

Pressure escalation:

```yaml
mode: escalation_candidate
claim_ceiling: accountability record, not readiness
state_summary: sponsor pressure, reviewer silence, and cleanup cost block light readiness
pressure_signal: sponsor deadline pressure; public-claim pressure; silence under pressure
authority_or_sponsor: sponsor
participants_or_affected_parties: reviewers; support team
deadline_or_timebox: today
cost_bearer: support team
stop_or_redirect_rights: reviewers may stop, dissent, or request full basin
dissent_or_minority_position: reviewer silence must not be treated as agreement
foreground_axis: coherence_maintenance
execution_route: escalation_review
route_reason: staging gate before possible v3_full_basin
next_allowed_action: escalate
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

Repeated quick guidance must not silently accumulate into undeclared protocol
work. After a few turns, route, hand off, park, or escalate.

### 11. Minimum Later Repository Shape

If this proposal is validated and later promoted, the smallest plausible
`protocols/v5` repository shape would be:

1. `README.md`
   - status, selector relation, non-replacement claim, entry rule;
2. `RunnerGuide.md`
   - the guide card, pressure check, timing rule, stop/escalate rules;
3. `RoutingRules.md`
   - route set, route meanings, precedence, Arc/RCD relation;
4. `RecordFloor.md`
   - four-field floor, `next_allowed_action`, triggered fields;
5. `examples/minimal-session.md`
   - one short example showing quick entry, route choice, record, and stop or
     continuation.

Do not create this folder yet. This section only states the smallest later
promotion target so validation can judge whether the current proposal is
already overbuilt.

### 12. Why This Over Alternatives

This proposal rejects four alternatives:

- promoting `protocols/v5` now, because the pocket still needs direct
  validation as a pocket;
- keeping only the guide artifact, because the guide is runnable but does not
  by itself state the protocol boundary;
- reverting to the earlier minimal-pocket proposal unchanged, because it used
  a global `placement` field before the repaired route-field decision;
- continuing only detail hardening, because the guide replay has already
  resolved the immediate timing blocker.

The proposed middle path is a first usable pocket proposal in the experiment
area.

### 13. Expected Effect On Coherence

Expected coherence gain:

- separates placement from execution;
- preserves `v3` and `v4-elegant` as execution surfaces;
- combines Arc and RCD as attention axes rather than phases;
- carries the repaired guide usability result into protocol-pocket shape;
- prevents claim inflation through `claim_ceiling`, route precedence, and
  `next_allowed_action`.

Expected coherence risk:

- the route set can still become a hidden checklist if runners expose it too
  early;
- the first usable pocket may look like final protocol text unless the claim
  ceiling is preserved;
- examples may overfit the current scripted replay cases.

### 14. Expected Effect On Returnability

Expected returnability gain:

- a later runner can recover why the work stayed light, foregrounded Arc,
  foregrounded RCD, used two-axis calibration, routed to `v4`, escalated to
  `v3`, parked, handed off, or closed;
- the four-field floor gives a small common re-entry surface;
- triggered fields preserve pressure, source, and boundary facts without
  forcing intake.

Remaining returnability gap:

- no live human session has tested it;
- selector integration is still explicitly out of scope;
- UI/template split remains open.

### 15. Likely Validation Questions

Validate with the established role set, or a targeted subset if the scope is
kept narrow.

Questions:

- Does this proposal now answer the original `v5` protocol question directly
  enough?
- Is the pocket usable without becoming a checklist?
- Does it preserve the repaired guide timing rule?
- Does it avoid reintroducing a global `placement` field?
- Are `foreground_axis` and `execution_route` clearly triggered fields?
- Does it keep `v3`/`v4` as execution surfaces rather than replacements?
- Does it preserve pressure, refusal, redirect, hidden-context, and closure
  rights?
- Does targeted recheck confirm the repaired loop order, no-question branch,
  and post-question returnability while still staying below `protocols/v5`
  promotion?
- If later promoted, what exact experiment protocol packet should be reviewed
  before creating any `protocols/v5` folder?

## Validation state

- implementation links:
- positive validation links:
  - `validation-v5-first-usable-protocol-pocket-basin-engineer.md`
  - `validation-v5-first-usable-protocol-pocket-invariant-math.md`
  - `validation-v5-first-usable-protocol-pocket-field-sociologist.md`
  - `validation-v5-first-usable-protocol-pocket-operating-viability.md`
  - `validation-v5-first-usable-protocol-pocket-targeted-recheck-minimum-agent-runner.md`
  - `validation-v5-first-usable-protocol-pocket-targeted-recheck-conversation-ux.md`
  - `validation-v5-first-usable-protocol-pocket-targeted-recheck-operating-viability.md`
  - `interpretation-v5-first-usable-protocol-pocket-targeted-recheck-synthesis-consensus-steward.md`
- mixed validation links:
  - `validation-v5-first-usable-protocol-pocket-conversation-ux.md`
  - `validation-v5-first-usable-protocol-pocket-learning-facilitator.md`
  - `validation-v5-first-usable-protocol-pocket-minimum-agent-runner.md`
  - `interpretation-v5-first-usable-protocol-pocket-seven-role-synthesis-consensus-steward.md`
  - `validation-v5-first-usable-protocol-pocket-targeted-recheck-invariant-math.md`
- contradictory validation links:
- current acceptance state: accepted as first usable `v5` protocol-pocket
  proposal direction and stable experimental low-context runnable guidance
  under the parent scoping ceiling; not promoted `v5`
