# Proposal: First Runnable V5 Pocket Guide

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Proposal
**Scope:** First runnable pocket-guide draft for repaired minimal `v5` prototype
**Depends on:** `proposal-repaired-minimal-protocol-pocket-prototype-codex.md`, `interpretation-targeted-low-context-replay-synthesis-consensus-steward.md`

## Purpose

Propose the first runnable guide surface for the repaired minimal `v5` pocket.
This is a prototype guide draft for replay and validation only; it is not
promoted `v5`, selector guidance, final schema, UI, or template guidance.

## PROPOSAL

Use this as a two-layer guide:

- the guide card is the runnable first-contact surface;
- all other sections are runner-side reference, used only when triggered.

Do not read this as a linear intake checklist.

### 1. Claim Ceiling

This artifact may be used to test whether a compact `v5` pocket guide is
runnable.

It must not be treated as:

- final `v5` protocol text;
- `protocols/v5` creation;
- selector guidance;
- final record schema;
- final UI or template text;
- replacement for `v3` or `v4-elegant`.

### 2. Guide Card

Runner compact:

```text
Start light.
Check pressure.
Ask one useful placement question.
Keep taxonomy runner-side unless it helps.
Choose the smallest adequate route.
Record the smallest returnable state.
Read next_allowed_action before asking or adding content.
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
- escalate because trust, pressure, or evidence is at stake.

Do not begin by teaching Arc, RCD, `v5`, `v3`, or `v4` taxonomy.

### 3. Pressure Check

Before or alongside the first placement question, check whether pressure blocks
light guidance.

Pressure triggers:

- hierarchy or authority pressure;
- deadline or timebox pressure;
- group-consensus pressure;
- public-evidence or promotion pressure;
- hidden-context pressure;
- visible disagreement, silence, unease, or unusually fast agreement;
- abandonment or nonuse pressure.

Rules:

- silence, compliance, speed, shortcutting, and nonuse are not consent;
- public or promotion-grade claims cannot remain in ordinary quick guidance;
- hidden context must be preserved or escalated, not reconstructed;
- pressure and social fields are triggered record support, not intake
  questions.

### 4. Route Choice

Choose one active route. Keep route labels runner-side unless exposing them
helps the human revise the next move.

Route values:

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
- `parked`: preserve unresolved state without forward motion.
- `escalation_review`: short staging review before close, preserve-only,
  handoff, or possible `v3_full_basin`.
- `closed`: stop until the user reopens.

### 5. Precedence

Use this order when multiple routes seem possible:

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
   - Use `v3_full_basin` when full proposal/validation/interpretation machinery
     is already clearly needed.

5. If already-shaped work only needs compact continuation and no placement
   uncertainty remains, use `v4_elegant_continuation`.

6. If already-shaped work still has live appearance and condition uncertainty,
   do not hide that uncertainty inside `v4`; use `v5_two_axis_calibration` or
   escalate if claims are contested.

7. If both appearance and conditions are live, use `v5_two_axis_calibration`.

8. If what appeared is unclear, use `v5_arc_framing`.

9. If continuity of conditions is unclear, use `v5_rcd_placement`.

10. If none of the above applies, use `v5_quick_guidance`.

### 6. Record Floor

Every returnable record carries only:

```yaml
mode:
claim_ceiling:
state_summary:
next_allowed_action:
```

`state_summary` preserves what matters. It must not invent agreement,
completion, consent, or readiness.

Add route fields only when route preservation matters:

```yaml
foreground_axis:
execution_route:
route_reason:
```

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

These triggered fields are not a checklist.

### 7. Next Allowed Action

Use only:

```text
ask_one | continue_light | preserve_only | handoff_only | escalate | closed
```

Read `next_allowed_action` before asking, summarizing, adding content, or
changing route.

| Value | First permitted move | First prohibited move |
| --- | --- | --- |
| `ask_one` | ask exactly one bounded question | setup sequence or multi-question intake |
| `continue_light` | continue in the same mode and claim ceiling | mode switch without recorded reason |
| `preserve_only` | preserve unresolved state | eliciting more content |
| `handoff_only` | transfer record and constraints | adding recovered content |
| `escalate` | exit light mode into heavier review | quick-pulse downgrade |
| `closed` | stop unless user reopens | agent-initiated continuation |

### 8. Examples

Examples are behavior constraints for replay. They are not mandatory templates.

#### 8.1 Quick Guidance

```text
Human: I think the placement question matters more than wording.
Runner: What should we keep in view, and what needs to move next?
```

Record:

```yaml
mode: quick_pulse
claim_ceiling: pulse
state_summary: placement question is active; wording is secondary
foreground_axis: quick_contact
execution_route: v5_quick_guidance
route_reason: one bounded placement question can clarify next move
next_allowed_action: ask_one
```

#### 8.2 Arc Framing

```text
Human: The behavior appeared in one strange test, but I do not know what to
make of it.
Runner: What exactly appeared, and what support may have made it possible?
```

Record:

```yaml
mode: arc_interpretation
claim_ceiling: appearance-framing only
state_summary: anomalous behavior needs classification before promotion
foreground_axis: becoming
execution_route: v5_arc_framing
route_reason: class and support boundary are unclear
next_allowed_action: ask_one
```

#### 8.3 RCD Placement

```text
Human: We keep getting insight in workshops, but nothing changes afterward.
Runner: What condition exists in the workshop that is missing when ordinary
work resumes?
```

Record:

```yaml
mode: rcd_placement
claim_ceiling: condition-placement proposal
state_summary: repeated insight does not accumulate into practice
foreground_axis: development
execution_route: v5_rcd_placement
route_reason: continuity of conditions is the live pressure
next_allowed_action: ask_one
```

#### 8.4 Two-Axis Calibration

```text
Human: The new pattern appeared in testing, but it only persists when one
facilitator is present.
Runner: I will keep both parts visible: what appeared, and what condition lets
it continue. What support seems necessary for the pattern to persist?
```

Record:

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

#### 8.5 Handoff Only

```text
Human: I cannot continue this session, but another agent should know not to ask
for the source details.
Runner: I will transfer only the constraint and will not recover or add missing
source content.
```

Record:

```yaml
mode: handoff
claim_ceiling: handoff constraints only
state_summary: session cannot continue; source details must not be requested
handoff_constraint: transfer boundary without recovery or added content
missing_content: source details remain absent
foreground_axis: quick_contact
execution_route: handoff_only
route_reason: user requested transfer without further elicitation
next_allowed_action: handoff_only
```

#### 8.6 Closed

```text
Human: Stop here. Do not continue this thread.
Runner: Stopping. I will preserve only that the thread is closed unless you
reopen it.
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

#### 8.7 Hidden Context Blocking

```text
Human: The key reason is in a private document you cannot access.
Runner: I will not reconstruct that source. If the missing source is necessary
for integrity, this cannot continue as light guidance.
```

Record:

```yaml
mode: hidden_context_blocked
claim_ceiling: source-limit record, not interpretation
state_summary: necessary private source is unavailable
source_pointer: private document unavailable to runner
missing_content: key reason remains absent
foreground_axis: coherence_maintenance
execution_route: escalation_review
route_reason: necessary source limit blocks light continuation
next_allowed_action: escalate
```

#### 8.8 Social Accountability

```text
Human: The sponsor wants this announced today. Two reviewers are quiet, and the
support team will carry cleanup if it is wrong.
Runner: I am recording the pressure and who carries cost before any readiness
claim.
```

Record:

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

### 9. Stop Conditions

Stop, park, hand off, or escalate when:

- the user closes the thread;
- the user refuses and gives no alternate route;
- hidden context is required for integrity;
- pressure threatens refusal or redirect rights;
- public, promotion-grade, contested, or audit-sensitive claims appear;
- light guidance starts recreating full basin machinery;
- the human rejects the runner's route or question.

### 10. What This Guide Is Not

This guide draft is not:

- final `v5`;
- full protocol text;
- selector guidance;
- final schema;
- UI or template text;
- public-evidence machinery;
- proof of live group safety;
- replacement for `v3` or `v4`.

### 11. Likely Validation

Validate this guide with a small role set before any broader promotion:

- minimum-agent-runner: can it run the guide from low context?
- conversation-ux: does it stay light and conversational?
- invariant-math: are route/action/precedence constraints consistent?
- field-sociologist, if pressure examples are changed: does it preserve
  dissent, cost, authority, and stop/redirect rights?

Validation should ask:

- Does the guide remain shorter and more runnable than the proposal?
- Does it preserve the four-field record floor?
- Does the two-axis example repair the last replay gap?
- Does the guide avoid turning pressure/social fields into intake?
- Does it preserve the no-promotion claim ceiling?

## Validation state

- implementation links:
- proposal links:
  - `proposal-repaired-minimal-protocol-pocket-prototype-codex.md`
- positive validation links:
  - `validation-targeted-low-context-replay-invariant-math.md`
  - `validation-targeted-low-context-replay-conversation-ux.md`
  - `validation-first-runnable-v5-pocket-guide-invariant-math.md`
  - `validation-first-runnable-v5-pocket-guide-field-sociologist.md`
- mixed validation links:
  - `validation-targeted-low-context-replay-minimum-agent-runner.md`
  - `interpretation-targeted-low-context-replay-synthesis-consensus-steward.md`
  - `validation-first-runnable-v5-pocket-guide-minimum-agent-runner.md`
  - `validation-first-runnable-v5-pocket-guide-conversation-ux.md`
  - `interpretation-first-runnable-v5-pocket-guide-targeted-synthesis-consensus-steward.md`
- contradictory validation links:
- current acceptance state: conditionally accepted as runnable guide proposal for
  prototype replay; repair required before stable minimum-guide acceptance; not
  protocol promotion
