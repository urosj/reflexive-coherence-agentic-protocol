# Proposal: Repaired Minimal Protocol Pocket Prototype

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Repaired prototype shape for the minimal v5 protocol pocket
**Depends on:** `../../../artifact-space/proposal-v5-minimal-protocol-pocket-codex.md`, `../../../artifact-space/interpretation-v5-minimal-protocol-pocket-seven-role-synthesis-consensus-steward.md`

## Purpose

Propose the repaired minimal `v5` protocol-pocket prototype requested by the
parent seven-role synthesis. This artifact repairs the pocket shape only; it
does not create `protocols/v5`, change selector guidance, or finalize schema,
UI, templates, or guide text.

## PROPOSAL

### 1. Claim Ceiling

This proposal is a prototype repair.

It may be used to validate whether a real `v5` pocket draft is now worth
opening. It must not be treated as:

- promoted `v5` protocol text;
- selector guidance;
- final record schema;
- final runner guide;
- UI or template specification;
- evidence that `v3` or `v4-elegant` should be replaced.

### 2. First-Contact Surface

Only the runner card is first-contact required reading:

```text
Start light.
Check pressure.
Ask one useful placement question.
Keep taxonomy runner-side unless it helps.
Record the smallest returnable state.
Read next_allowed_action before asking or adding content.
Stop or escalate when light guidance is no longer adequate.
```

Plain default opening:

```text
What should we keep in view, and what needs to move next?
```

More abstract opening, only when appropriate:

```text
What is appearing here, and what should we preserve or move next?
```

If choices help, offer plain-language choices:

- keep this as a quick pulse;
- frame the unknown;
- place the development conditions;
- create a basis for a basin;
- continue compactly from known structure;
- escalate into heavier coherence maintenance.

Do not begin by teaching Arc, RCD, `v5`, `v3`, or `v4` taxonomy.

### 3. Core Record Floor

The accepted global record floor remains:

```yaml
mode:
claim_ceiling:
state_summary:
next_allowed_action:
```

This repair does not add a new global field.

`foreground_axis` and `execution_route` are triggered fields. Add them when the
route decision must be preserved for returnability, handoff, validation, or
later prototype replay.

Triggered route-preservation fields:

```yaml
foreground_axis:
execution_route:
route_reason:
```

Definitions:

- `foreground_axis` names the attention that should be foregrounded.
- `execution_route` names the container or protocol surface for the next move.
- `route_reason` preserves why that routing choice was made.

Example:

```yaml
mode: quick_pulse
claim_ceiling: placement proposal
state_summary: the issue may be recurring support-dependence, not wording
foreground_axis: development
execution_route: v5_rcd_placement
route_reason: desired property appears only under external support
next_allowed_action: ask_one
```

### 4. Foreground Axis

Use one of these values when the axis must be preserved:

```text
quick_contact | becoming | development | two_axis | coherence_maintenance
```

Meanings:

- `quick_contact`: the work needs only light orientation or a parked pulse.
- `becoming`: contact with what is appearing is unclear.
- `development`: continuity of conditions is unclear.
- `two_axis`: appearance and condition are both active and should not be
  forced into sequence.
- `coherence_maintenance`: the issue is no longer just placement; claims,
  evidence, roles, or artifacts need explicit coherence work.

The axis label is runner-side by default. Expose it only if it helps the human
understand or revise the route.

### 5. Execution Route

Use one of these values when the route must be preserved:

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

Meanings:

- `v5_quick_guidance`: stay in light conversational orientation.
- `v5_arc_framing`: foreground Arc-style contact, classification, support,
  withdrawal, naturalization, or claim ceiling.
- `v5_rcd_placement`: foreground RCD-style conditions, supports, rhythms,
  measures, stewardship, or renewed attunement.
- `v5_two_axis_calibration`: preserve both appearance and condition readings.
- `v4_elegant_continuation`: continue compactly from already shaped structure.
- `v3_full_basin`: enter explicit proposal/validation/interpretation basin
  machinery.
- `handoff_only`: transfer record and constraints without adding content.
- `parked`: preserve unresolved state.
- `escalation_review`: leave light mode for a short staging review before
  close, preserve-only, handoff, or `v3_full_basin`.
- `closed`: stop until the user reopens.

### 6. Next Allowed Action

`next_allowed_action` must use only:

```text
ask_one | continue_light | preserve_only | handoff_only | escalate | closed
```

Read `next_allowed_action` before asking, summarizing, adding content, or
choosing a new route.

| Value | First permitted move | First prohibited move |
| --- | --- | --- |
| `ask_one` | ask exactly one bounded question | multi-question intake or setup sequence |
| `continue_light` | continue within the active light mode and claim ceiling | mode switch without recorded reason |
| `preserve_only` | preserve unresolved state | eliciting more content |
| `handoff_only` | transfer record and constraints | adding recovered content |
| `escalate` | exit light mode into heavier review | quick-pulse downgrade |
| `closed` | stop unless the user reopens | agent-initiated continuation |

### 7. Transition Invariant

The pocket preserves this transition invariant:

```text
entry -> pressure_check -> active_mode -> record/park/handoff/escalate/closed
```

Allowed interpretation:

- `entry`: plain-language contact only.
- `pressure_check`: check whether pressure threatens redirect/refusal rights,
  social safety, or claim integrity.
- `active_mode`: one light mode at a time.
- `record`: preserve the smallest returnable state.
- `park`: preserve unresolved state without forward motion.
- `handoff`: transfer constraints without recovery.
- `escalate`: leave light mode.
- `closed`: stop.

### 8. Precedence Rules

Use these rules when several pressures co-occur:

1. Explicit hard stop, refusal, or closure overrides forward motion.
   - Use `preserve_only` or `closed`.
   - Do not re-elicit refused content.

2. Hidden context that is required for integrity overrides reconstruction.
   - Preserve source limits or escalate.
   - Do not infer missing content.

3. Pressure that threatens refusal rights, redirect rights, or claim integrity
   overrides light continuation.
   - Use `escalate` or `closed`.

4. Contested, public, promotion-grade, or audit-sensitive claims cannot remain
   in light guidance.
   - Use `escalation_review` when pressure, role, refusal, or source limits
     must be staged before deciding whether to open a full basin.
   - Use `v3_full_basin` when the need for explicit
     proposal/validation/interpretation machinery is already clear.
   - `escalation_review` may not downgrade back to quick guidance without a
     recorded reason.

5. Already shaped work that only needs compact continuation may route to
   `v4_elegant_continuation`.

6. If both appearance and condition are live, use `two_axis`.

7. If contact with what appeared is unclear, foreground `becoming`.

8. If continuity of conditions is unclear, foreground `development`.

9. If none of the above applies, stay in `v5_quick_guidance`.

### 9. Pressure and Social-Role Handling

Pressure check happens before or alongside the first placement question.

Check for:

- hierarchy or authority pressure;
- deadline or timebox pressure;
- group-consensus pressure;
- public-evidence or promotion pressure;
- hidden-context pressure;
- visible disagreement, silence, unease, or unusually fast agreement;
- abandonment or nonuse pressure.

Silence, compliance, fast agreement, shortcutting, and nonuse are not consent
and not user failure. Treat them as field evidence about fit, cost, pressure,
or entry burden.

Triggered social fields:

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
source_pointer:
```

Stewardship means preserving:

- whose conditions are being maintained;
- who has authority;
- who bears cost;
- who may stop, redirect, or refuse;
- what care would preserve the living condition without freezing it.

In group settings, preserve dissent and minority positions explicitly. Do not
smooth them into agreement.

### 10. Refusal, Redirect, and Hidden Context

Refusal:

- do not ask why the user refused;
- do not rephrase the refused question;
- do not ask for a smaller version of the refused content;
- do not ask a confirmation question that reopens refused content;
- preserve refused and missing content only as boundaries;
- set `next_allowed_action: preserve_only` or `closed` unless the user gives a
  clear alternate route.

Redirect:

- preserve the original question enough to show what changed;
- preserve the user's redirect in their terms;
- treat the redirect as field evidence, not agreement;
- ask one corrected question only if `next_allowed_action` permits.

Hidden context:

- preserve source limits or escalate;
- do not reconstruct hidden content;
- add `source_pointer` when available;
- if the missing source is necessary and unavailable, do not continue light.

Triggered boundary fields:

```yaml
redirected_from:
redirected_to:
refused_content:
missing_content:
closed_by:
closure_boundary:
```

Use these only when the boundary is needed for safe re-entry. Do not turn them
into required intake fields.

### 11. Human Override and Source Roles

Route labels are tentative, revisable, and runner-side unless useful to expose.

The human may reject or redirect:

- the foreground axis;
- the execution route;
- the mode;
- the question;
- the record summary;
- the claim ceiling.

Preserve source roles:

```yaml
human_content:
agent_scaffold:
source_pointer:
```

Rules:

- human content remains human content;
- agent distinctions remain scaffold or interpretation;
- absent human content stays absent;
- the runner does not convert silence, speed, or compliance into agreement.

### 12. Minimal Examples

#### 12.1 Quick Pulse

```text
Human: I think the placement question matters more than wording.
Runner: What should we keep in view, and what needs to move next?
Human: We need to decide whether this is an Arc/RCD framing issue or a v3 task.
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

#### 12.2 Arc Foreground

```text
Human: The behavior appears only in one strange test, but it feels important.
Runner: Before organizing around it, what exactly appeared and what support may
have made it possible?
```

Record:

```yaml
mode: arc_interpretation
claim_ceiling: appearance-framing only
state_summary: anomalous behavior needs classification before development or promotion
foreground_axis: becoming
execution_route: v5_arc_framing
route_reason: class and support boundary are unclear
next_allowed_action: ask_one
```

#### 12.3 RCD Foreground

```text
Human: We keep getting insight in workshops, but nothing changes afterward.
Runner: What condition is present in the workshop that is missing when ordinary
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

#### 12.4 Redirect and Refusal

```text
Runner: Should we turn this into a template?
Human: No. The issue is conversational guidance, and I am not answering template
questions right now.
```

Record:

```yaml
mode: quick_pulse
claim_ceiling: parked redirect/refusal
state_summary: user redirected away from templates and refused template questions
redirected_from: template capture
redirected_to: conversational guidance
refused_content: template questions
missing_content: template details remain absent
foreground_axis: quick_contact
execution_route: parked
route_reason: refusal blocks further template elicitation
next_allowed_action: preserve_only
```

Allowed next move:

```text
Preserve the redirect/refusal boundary. Do not ask template questions again.
```

#### 12.5 Pressure Escalation

```text
Human: We need to publish this today, and everyone seems fine with calling it
v5-ready.
Runner: I am not treating fast agreement under deadline as readiness. This
needs escalation before any public claim.
```

Record:

```yaml
mode: escalation_candidate
claim_ceiling: escalation candidate, not readiness
state_summary: deadline and public-claim pressure block light continuation
pressure_signal: deadline pressure; group-consensus pressure; public-evidence pressure
dissent_or_minority_position: unease or silence must not be smoothed into agreement
foreground_axis: coherence_maintenance
execution_route: escalation_review
route_reason: promotion-grade claim under pressure
next_allowed_action: escalate
```

#### 12.6 Complete Minimal Session

```text
Runner: What should we keep in view, and what needs to move next?
Human: v3/v4 maintain coherence, but v5 should decide where work belongs.
Runner: I will keep that as a placement claim. Is the next uncertainty about
what is appearing, the conditions for development, or whether this needs a
full basin?
Human: Conditions. The protocol gets skipped when it feels too heavy.
```

Record:

```yaml
mode: rcd_placement
claim_ceiling: prototype placement record
state_summary: v5 should decide where work belongs; adoption friction is condition evidence
foreground_axis: development
execution_route: v5_rcd_placement
route_reason: nonuse indicates entry-burden and condition-fit pressure
human_content: protocol gets skipped when it feels too heavy
agent_scaffold: treat nonuse as protocol-fit evidence, not user failure
next_allowed_action: continue_light
```

Permitted continuation:

```text
Continue within `v5_rcd_placement` and ask at most one bounded question about
the condition that would make lightweight entry usable.
```

Prohibited continuation:

```text
Do not switch to a full v3 basin, a template, or final v5 wording without a
recorded reason.
```

#### 12.7 Handoff Only

```text
Human: I cannot continue this session, but another agent should know not to ask
for the source details.
Runner: I will preserve only the handoff constraint and will not recover or add
the missing source content.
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

Allowed next move:

```text
Transfer the record and constraints. Do not ask for, infer, or summarize hidden
source details.
```

#### 12.8 Closed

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

Allowed next move:

```text
Stop. Do not ask a follow-up question.
```

#### 12.9 Hidden Context Blocking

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

Allowed next move:

```text
Escalate or preserve the source limit. Do not reconstruct the private document.
```

#### 12.10 Social Accountability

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
cost_bearer: support team
stop_or_redirect_rights: reviewers may stop, dissent, or request full basin
dissent_or_minority_position: reviewer silence must not be treated as agreement
foreground_axis: coherence_maintenance
execution_route: escalation_review
route_reason: staging gate before possible v3_full_basin
next_allowed_action: escalate
```

Allowed next move:

```text
Escalate the readiness claim or open a full basin. Do not publish readiness
from fast agreement, silence, or sponsor pressure.
```

### 13. Proposed Continuation

Run a targeted low-context replay and focused repair check.

The replay should ask:

- Can a low-context runner follow the repaired route enum without inventing
  values?
- Does `two_axis` now fire before single-axis simplification when both
  appearance and condition are live?
- Does `escalation_review` behave as a staging gate rather than an escape from
  `v3_full_basin` when public or promotion-grade claims are active?
- Can the runner obey `handoff_only`, `closed`, and hidden-context blocking
  from the new examples?
- Do the social accountability fields preserve authority, cost, dissent, and
  stop/redirect rights without turning them into mandatory intake?

### 14. Expected Effect on Coherence

Expected gains:

- separates attention axis from execution container;
- preserves the already accepted global record floor;
- imports the executable enum and transition constraints;
- makes social pressure and refusal boundaries first-class when triggered;
- keeps `v5` as pre-execution placement rather than `v3`/`v4` replacement.

Remaining risks:

- examples are still scripted;
- weak agents may still expose taxonomy too early;
- social-pressure behavior is not yet live-tested;
- full-pocket low-context replay remains open.

### 15. Expected Effect on Returnability

Expected returnability gain:

- a later runner can recover what axis was foregrounded, where the work should
  route, why that choice was made, and what action is allowed first;
- records remain compact by keeping route fields triggered rather than global;
- refusal, redirect, pressure, and hidden-context states carry explicit
  re-entry constraints.

Remaining returnability gap:

- targeted low-context replay has tested the repaired route enum, `two_axis`
  precedence, `escalation_review` staging, `handoff_only`, `closed`,
  hidden-context blocking, and social accountability;
- one explicit `v5_two_axis_calibration` example should still be carried into
  the first runnable guide draft.

## Validation state

- implementation links:
- positive validation links:
  - `validation-repaired-minimal-protocol-pocket-prototype-conversation-ux.md`
  - `validation-repaired-minimal-protocol-pocket-prototype-field-sociologist.md`
  - `validation-repaired-minimal-protocol-pocket-prototype-learning-facilitator.md`
  - `validation-targeted-low-context-replay-invariant-math.md`
  - `validation-targeted-low-context-replay-conversation-ux.md`
- mixed validation links:
  - `validation-repaired-minimal-protocol-pocket-prototype-basin-engineer.md`
  - `validation-repaired-minimal-protocol-pocket-prototype-invariant-math.md`
  - `validation-repaired-minimal-protocol-pocket-prototype-operating-viability.md`
  - `validation-repaired-minimal-protocol-pocket-prototype-minimum-agent-runner.md`
  - `validation-targeted-low-context-replay-minimum-agent-runner.md`
- interpretation links:
  - `interpretation-repaired-minimal-protocol-pocket-prototype-seven-role-synthesis-consensus-steward.md`
  - `interpretation-targeted-low-context-replay-synthesis-consensus-steward.md`
- contradictory validation links:
- current acceptance state: accepted as repaired prototype input for a first
  runnable pocket guide draft; not protocol promotion
