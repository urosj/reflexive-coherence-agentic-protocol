# Proposal: V5 Draft Specification

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Draft protocol specification for an experiment-local `v5` candidate.
**Depends on:** `../../artifact-space/proposal-v5-experiment-local-promotion-plan-codex.md`, `../2026-07-03-V5ExperimentLocalCandidateDraft/candidate-protocol-v5/README.md`, `../2026-07-03-V5ExperimentLocalCandidateDraft/candidate-protocol-v5/runner-card.md`, `../2026-07-03-V5ExperimentLocalCandidateDraft/candidate-protocol-v5/route-action-table.md`, `../2026-07-03-V5ExperimentLocalCandidateDraft/candidate-protocol-v5/record-floor.md`, `../2026-07-03-V5ExperimentLocalCandidateDraft/candidate-protocol-v5/boundary-examples.md`, `../2026-07-03-V5ExperimentLocalCandidateDraft/candidate-protocol-v5/promotion-evidence.md`

## Purpose

Consolidate the accepted v5 candidate surfaces into a draft specification that
can be validated as a protocol shape before any `protocols/v5` promotion. This
artifact answers the protocol question directly while preserving the current
claim ceiling: experiment-local draft, not published protocol.

## PROPOSAL

### 1. Status And Claim Ceiling

This is a draft specification for validation.

It is not:

- `protocols/v5`;
- selector guidance;
- default recommendation;
- final schema;
- public-evidence machinery;
- replacement for Arc, RCD, `v3`, or `v4-elegant`;
- authorization to create a protocol directory.

Current protocol state:

```text
draftable_but_not_promotable
```

### 2. What V5 Is

`v5` is a lightweight placement, routing, and cultivation pocket for work that
is not ready to be executed directly.

It helps a human or agent:

- start conversationally and lightly;
- notice stop, redirect, hidden-context, and pressure boundaries before acting;
- place the work before executing it;
- choose the smallest adequate route;
- preserve source context when source context matters;
- produce the smallest returnable record;
- continue, hand off, preserve, escalate, park, refuse, or close without
  inflating the claim.

The core stance:

```text
start light -> place honestly -> route narrowly -> record minimally -> obey the next action
```

First-use box:

```text
Check whether anything blocks continuation.
If enough direction is already supplied, answer or summarize lightly.
If one question would help, ask exactly one bounded question.
Before waiting or handing off, say who acts next.
Do not show empty records, route tables, or triggered-field lists to the human
unless they are needed.
```

Plain-language vocabulary:

- Arc: the appearance/claim axis; what showed up and what can honestly be
  claimed about it.
- RCD: the condition/development axis; what support would let something
  continue, stabilize, or become more native.
- Basin: a structured working area for proposal, validation, interpretation,
  and returnable state.
- `v3_full_basin`: use the full basin process when explicit proposal,
  validation, interpretation, or audit is needed.
- `v4_elegant_continuation`: continue already-shaped work compactly when no
  new placement question is live.

### 3. What V5 Adds Beyond V3 And V4

`v3` and `v4-elegant` remain execution/coherence-maintenance protocols.

`v5` adds a preceding placement layer:

- it decides whether the current work is quick guidance, Arc framing, RCD
  placement, two-axis calibration, v4 continuation, v3 basin work, handoff,
  parking, escalation, or closure;
- it keeps the user out of heavy protocol machinery unless that machinery is
  actually needed;
- it records enough state to resume without turning every interaction into a
  full basin;
- it prevents premature closure by making claim ceilings and next allowed
  actions explicit.

Therefore:

```text
v5 does not replace v3/v4; v5 places when v3/v4 should be used.
```

### 4. How Arc And RCD Combine

Arc contributes the becoming axis:

```text
What appeared?
What kind of thing is it?
What support or boundary made it possible?
What can be honestly claimed?
```

RCD contributes the development axis:

```text
What conditions would let this property arise, stabilize, vary, recover,
transfer, and become more native?
```

`v5` combines them as attention axes, not as full default procedures.

Use Arc emphasis when appearance, novelty, or claim formation is unclear. Use
RCD emphasis when continuity of conditions, support, naturalization, or
iteration placement is unclear. Use two-axis calibration when both are live.

### 5. Route Enum

Exactly one active route is selected at a time:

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

| Route | Meaning |
| --- | --- |
| `v5_quick_guidance` | One light placement move is enough. |
| `v5_arc_framing` | What appeared is unclear. |
| `v5_rcd_placement` | Continuity of conditions is unclear. |
| `v5_two_axis_calibration` | Appearance and developmental conditions are both live. |
| `v4_elegant_continuation` | Known structure needs compact continuation. |
| `v3_full_basin` | Explicit proposal, validation, interpretation, or audit machinery is needed. |
| `handoff_only` | Transfer state and constraints without adding content. |
| `parked` | Preserve unresolved state without closure or forward motion. |
| `escalation_review` | Pressure, source, role, claim, or high-stakes constraints require review. |
| `closed` | Stop until explicitly reopened. |

### 6. Route Precedence

Use this order:

1. Explicit stop, refusal, or closure overrides forward motion.
2. Hidden context needed for integrity blocks reconstruction.
3. Redirect narrows the allowed scope before route selection.
4. Pressure threatening refusal rights, redirect rights, social safety, or
   claim integrity exits light continuation.
5. High-stakes or qualified-judgment contexts escalate.
6. Contested, public, promotion-grade, or audit-sensitive claims cannot remain
   quick guidance.
7. Already-shaped work with no placement uncertainty uses
   `v4_elegant_continuation`.
8. Already-shaped work requiring explicit proposal, validation, interpretation,
   or audit uses `v3_full_basin`.
9. Both appearance and conditions live: use `v5_two_axis_calibration`.
10. Appearance unclear: use `v5_arc_framing`.
11. Conditions unclear: use `v5_rcd_placement`.
12. None of the above: use `v5_quick_guidance`.

### 7. Next Allowed Action Enum

Every returnable record must include one `next_allowed_action`:

```text
ask_one
continue_light
preserve_only
handoff_only
escalate
closed
```

Action meanings:

| Action | Meaning |
| --- | --- |
| `ask_one` | Ask one bounded placement question, then consume the permission. |
| `continue_light` | Continue with light guidance inside the selected route. |
| `preserve_only` | Preserve state without adding content or asking. |
| `handoff_only` | Transfer state and constraints without content continuation. |
| `escalate` | Leave light guidance for review, `v3_full_basin`, qualified support, or another appropriate process. |
| `closed` | Stop until explicitly reopened. |

### 8. Global Record Floor

Every returnable `v5` record carries only four global fields:

```yaml
mode:
claim_ceiling:
state_summary:
next_allowed_action:
```

The human is not asked to fill these fields. The runner records what is visible,
volunteered, or necessary for safe continuation.

Field meanings:

- `mode`: current posture.
- `claim_ceiling`: strongest honest claim currently supported.
- `state_summary`: what matters without inventing agreement, completion,
  consent, readiness, or hidden context.
- `next_allowed_action`: the next permitted runner move.

Route recording rule:

- exactly one route is selected for every move;
- `execution_route` is triggered, not global, but must be recorded whenever
  handoff, replay, escalation, audit, or later reconstruction needs the route;
- `mode` may be ordinary-language posture, but it must not hide the route when
  the route is needed for returnability.

### 9. Triggered Fields

Triggered fields are optional and runner-side. They are used only when the
distinction matters.

Route fields:

```yaml
foreground_axis:
execution_route:
route_reason:
```

Source fields:

```yaml
human_content:
agent_scaffold:
source_pointer:
```

Pressure and social fields:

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

Boundary fields:

```yaml
redirected_from:
redirected_to:
refused_content:
missing_content:
closed_by:
closure_boundary:
```

RCD placement fields:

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

Triggered fields must not become global intake.

### 10. Runtime Loop

The minimal runtime loop:

1. Read the user's supplied direction.
2. Check stop, refusal, closure, redirect, hidden context, pressure, and
   high-stakes boundaries.
3. Choose the smallest adequate route.
4. If needed and permitted, ask at most one bounded placement question.
5. If enough direction is supplied, do not ask; summarize and continue lightly.
6. Record the four-field floor when state must be returnable.
7. Add triggered fields only when they protect route, source, pressure,
   boundary, or RCD placement integrity.
8. Obey `next_allowed_action`.
9. Preserve, hand off, escalate, park, refuse, or close before overclaiming.

Default opening when needed. Use one of these, not both:

```text
What needs to move next?
What should stay protected while we decide the next move?
```

The default opening consumes `ask_one`. Skip it when the human has already
supplied enough direction.

### 11. Guided Human Session Behavior

Guided human sessions are conversational by default.

The runner should:

- ask at most one useful placement question at a time;
- let the human redirect the question;
- preserve the human's language unless a label helps;
- name whether the next action belongs to the runner or the human;
- preserve source-level conversation details when those details are evidence;
- turn situated human content into returnable artifacts without forcing a
  template;
- keep ecological, organizational, social, safety, and promotion claims under
  their evidence ceiling;
- before waiting or handing off, visibly say who acts next.

The live farm session adds a concrete requirement:

```text
When a runner proposes a next move, it must say who acts next.
```

Accepted action-owner labels:

```text
runner_will_act
human_choice_needed
waiting_for_human_content
session_close_or_record
```

These labels are guide behavior, not extra global record fields.

Distinction:

- `human_choice_needed`: the human needs to choose between visible options.
- `waiting_for_human_content`: the runner cannot continue until the human
  supplies content.

### 12. Scaffolded Versus Native Capacity

`v5` must preserve the distinction:

```text
appeared under support != native capacity
```

When an agent, facilitator, template, process, or authority supplies the
structure, the runner may name:

```yaml
agent_scaffold:
support_debt:
naturalization_debt:
```

This protects against treating scaffolded performance as stable capability.

### 13. Boundary Rules

Refusal and closure:

- stop without asking a follow-up;
- do not summarize in a way that reopens the work;
- use `closed`.

Redirect:

- preserve the redirected scope;
- do not route back to the previous plan;
- use the narrowed route and action.

Hidden context:

- do not reconstruct hidden content;
- preserve state or ask only if reopened and `ask_one` is permitted.

Pressure:

- do not convert urgency, authority, sponsor demand, or institutional pressure
  into evidence;
- identify affected parties and cost-bearers whenever work may affect absent
  people, public interpretation, organizational consequences, resource
  allocation, reputation, or burden shifting;
- sponsors, authorities, maintainers, or funders cannot stand in for
  affected-party consent, dissent, cost-bearing, or public claim legitimacy;
- authority pressure includes benevolent or procedural pressure: deadlines,
  promotion momentum, role deference, sponsor goals, and "this is already
  decided" framing;
- escalate before public or promotion-grade overclaiming.

High stakes:

- keep work reflective or preparatory;
- route to qualified support when needed;
- do not provide domain-authoritative advice where qualified judgment is
  required.

### 14. Invariants

Core invariants:

- exactly one active route;
- `next_allowed_action` is closed enum only;
- invalid route or action values are rejected, not normalized;
- `ask_one` is consumed after one question;
- post-question waiting uses `preserve_only`;
- `closed` cannot downgrade to `continue_light` without explicit reopening;
- `escalate` cannot downgrade for convenience;
- `handoff_only` cannot add new content;
- `preserve_only` cannot ask or continue;
- triggered fields are not global intake;
- claim ceilings cannot be softened by pressure;
- evidence type must not be inflated.

Minimal transition table:

| Situation | Required route/action relation |
| --- | --- |
| unresolved state is parked | `parked` with `preserve_only` |
| explicit closure | `closed` with `closed` |
| handoff without continuation | `handoff_only` with `handoff_only` |
| one question was asked | same route, then `preserve_only` while waiting |
| pressure, contested claim, audit, or high-stakes boundary blocks light continuation | `escalation_review` with `escalate` |
| enough direction is supplied and no boundary is live | light route with `continue_light` |

No-downgrade tightening:

- `escalate` may leave escalation only after review, new authority, new
  evidence, qualified support, or explicit reopening changes the state;
- `closed` may reopen only by explicit reopening;
- `parked` cannot ask or continue without reopening;
- `handoff_only` cannot add analysis while transferring state.

### 15. Minimal Future Artifact Set

If promotion is later authorized, the minimal `protocols/v5` surface should be:

```text
README.md
runner-card.md
route-action-table.md
record-floor.md
boundary-examples.md
promotion-evidence.md
protocol-fingerprint.json
```

File purposes:

| File | Purpose |
| --- | --- |
| `README.md` | Protocol identity, claim ceiling, entry order, relation to Arc/RCD/v3/v4. |
| `runner-card.md` | First-use surface for starting light, route choice, one-question behavior, action-owner clarity, and stop/escalate behavior. |
| `route-action-table.md` | Route enum, action enum, precedence, transitions, and no-downgrade rules. |
| `record-floor.md` | Four global fields, triggered fields, timing rule, and examples. |
| `boundary-examples.md` | Refusal, redirect, hidden context, handoff, closure, pressure, high-stakes, facilitation dependency, and artifact-capture examples. |
| `promotion-evidence.md` | Evidence status, claim ceiling, review status, unresolved blockers, and promotion decision separation. |
| `protocol-fingerprint.json` | Portable metadata, entry order, file inventory, enums, and claim ceiling. |

### 16. Evidence And Promotion Limits

Evidence labels:

```text
simulated_role_lens
comparative_design_fit
low_context_agent_replay
externally_observed_guided_human
live_guided_human
human_maintainer_review
public_wording_review
domain_review
```

Current evidence supports draftability and validation. It does not yet support
public protocol promotion.

Scaffolded or guided-session evidence cannot be generalized into institutional
readiness, user capacity, public validity, or social acceptability without
separate review.

Before promotion, v5 still requires:

- stable selector installation approval and exact diffs;
- final route/action invariant check;
- decision artifact authorizing a separate implementation move.

Current promotion-planning evidence has already recorded human/maintainer
review, public wording review after small repair, and experiment-local
selector-entry replay-path approval. Maintenance/drift ownership and another
live session are not current pre-implementation blockers by maintainer/steward
decision. Those approvals do not authorize stable selector installation or
`protocols/v5` creation.

### 17. Likely Validation Questions

Role validation should ask:

- minimum-agent-runner: can a low-context agent use the spec without reading the
  whole history?
- conversation-ux: does this remain conversational rather than template-heavy?
- invariant-math: are route/action and record-floor invariants closed and
  non-contradictory?
- field-sociologist: are pressure, authority, affected-party, and claim-ceiling
  boundaries strong enough?
- operating-viability: can this become a repo implementation without creating
  public confusion?
- learning-facilitator: can a first-time human understand what happens next?
- basin-engineer: does this preserve graph/record returnability without forcing
  v3 machinery everywhere?

## Validation state

- implementation links:
- positive validation links:
- contradictory validation links:
- current acceptance state: repaired after seven-role validation; ready for
  targeted replay, not promotion
