# Proposal: V5 Lightweight Runner Contract

**Agent:** codex
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Lightweight runner contract for guided v5 scoping
**Depends on:** `implementation-v5-placement-routing-execution-map-codex.md`, `interpretation-v5-guided-usability-aspect-codex.md`, `proposal-v5-adoption-friction-and-guidance-codex.md`, `interpretation-v5-next-allowed-action-enum-seven-role-synthesis-consensus-steward.md`

## Purpose

Define the smallest behavioral contract a human or agent must follow when
running candidate `v5` guided usability. The contract should make the protocol
usable without recreating the weight of `v3`/`v4`, and protective enough that
redirects, refusals, re-entry, and escalation do not get lost.

## PROPOSAL

### 1. Evidence base

This proposal carries forward the root execution map:

```text
light entry -> pressure identification -> placement -> guided mode -> minimal record -> re-entry -> stop/continue/escalate
```

It also carries forward the child guided-usability finding:

- `../refinements/2026-07-02-V5GuidedUsabilityPrototype/refinements/2026-07-02-RunnableGuidanceScaffold/artifact-space/interpretation-guided-usability-essential-findings-for-v5-codex.md`

The child scaffold found that bare metadata can preserve missingness but cannot
alone preserve non-eliciting behavior after hard-stop refusal. That means the
next `v5` scoping move should define the runner's behavior before defining the
final record or template shape.

The parent enum synthesis now accepts `next_allowed_action` as a six-value
continuation guard:

```text
ask_one | continue_light | preserve_only | handoff_only | escalate | closed
```

This proposal uses those values. Older labels from the compact-runtime
prototype are treated as validation history, not current parent terminology.

### 2. Contract scope

The lightweight runner contract is not the full `v5` protocol. It is the
minimum operating rule set for a guided session.

It governs:

- how to enter a session lightly;
- how to identify the pressure being handled;
- how to choose a guided mode;
- how to preserve human content separately from agent scaffold;
- how to handle redirects and wrong-question moments;
- how to handle refusals and hard stops;
- how to produce a minimal returnable record;
- how to resume from a parked or unresolved record;
- when to stop, continue, or escalate into heavier `v3`/`v4` basin/audit work.

It does not yet define:

- the complete `v5` pocket;
- a final record schema;
- a required template interface;
- a replacement for `v3` or `v4`;
- public-evidence or promotion rules.

### 3. Compact runtime contract

The runner-facing compact form is:

```text
Start light.
Ask one useful question.
Preserve human content separately from agent scaffold.
Honor redirect or refusal.
Record only the next returnable state.
Stop or escalate when light guidance is no longer adequate.
```

This compact form is the runtime surface. The longer layer language below is
runner-side support. It should be revealed to the user only when it helps the
work.

Default first contact:

```text
What should we preserve or move next?
```

If the user needs choices, offer plain-language options:

- preserve the current issue;
- frame an unknown;
- place where this sits in a larger sequence;
- create a basis for later work;
- escalate something contested or hard to trust.

Do not begin by teaching Arc/RCD/v5/v3/v4 categories.

### 4. Runner obligations

A runner is any agent or human facilitating the guided session.

The runner must:

1. Start from the lightest adequate mode.
   - Default to a quick conversational pulse unless the situation already shows
     a full basin/audit trigger.
   - Do not ask the user to satisfy a full template before contact with the
     field is established.

2. Keep layer placement available, mostly runner-side.
   - Arc pressure: unknown, ladder, becoming, interpretation.
   - RCD pressure: condition, direction, stewardship, developmental sequence.
   - v5 pressure: placement, routing, entry, guidance, record, handoff.
   - v3/v4 pressure: coherence maintenance, contested claims, audit,
     promotion, structural validation.
   - Expose these labels only when they clarify the user's work or an
     escalation decision.

3. Ask one useful question at a time.
   - Prefer the next field-revealing question over comprehensive coverage.
   - Let the user redirect, reject, or correct the question.
   - Treat a wrong-question moment as data, not as failure.

4. Preserve source roles.
   - Human content remains human content.
   - Agent distinctions are marked as scaffold or interpretation.
   - Do not smooth a redirect or refusal into agreement.
   - Do not turn uncertainty into a completed claim.

5. Maintain a claim ceiling.
   - Name whether the current output is a pulse, parked record, proposal,
     interpretation, implementation map, validation, or escalation candidate.
   - Do not imply `v5` readiness from a guided session.

6. Prefer a minimal record over a full transcript.
   - Capture only what is needed for returnability.
   - Preserve pointers to source surfaces when deeper reconstruction is needed.
   - Keep templates as supports for memory, handoff, or audit, not as the first
     interaction object.

### 5. Early pressure check

Before mode selection, the runner checks whether social or operational pressure
may distort the session:

- hierarchy or authority pressure;
- group consensus pressure;
- deadline or timebox pressure;
- public-evidence or promotion pressure;
- hidden-context pressure;
- visible disagreement, silence, or unusually fast agreement.

Silence, compliance, or fast agreement under pressure is not settled consent.
In group settings, preserve dissent and minority positions instead of smoothing
them into consensus.

If pressure is present but lightweight guidance can still safely proceed, name
the pressure in the record. If the pressure threatens redirect/refusal rights or
claim integrity, escalate.

### 6. Entry triage and modes

Choose exactly one active mode. If uncertain, choose `quick_pulse`.

Mode switch rule:

```text
exactly one active mode; mode switch requires a recorded reason; escalation
exits lightweight mode.
```

Modes:

- `quick_pulse`: preserve current issue, claim ceiling, uncertainty, next move.
- `guided_basis_creation`: help create a minimal basis when the human has
  content but no artifact shape yet.
- `arc_interpretation`: frame an unknown, ladder, or becoming question.
- `rcd_placement`: place the move in condition, direction, stewardship, or
  iteration sequence.
- `agentic_basin_creation`: let an agent create basin surfaces from source
  material while exposing scaffolds and claim ceilings.
- `template_assisted_capture`: use a template only after conversational contact
  or as a comparator.
- `full_v3_v4_escalation`: promote into explicit coherence maintenance when
  the claim or pressure requires heavier protocol machinery.

Mode precedence:

- hard-stop preservation overrides further elicitation;
- escalation overrides lightweight continuation, but must preserve refusal and
  redirect boundaries during handoff;
- direct user content beats agent taxonomy;
- template-assisted capture cannot become the first-contact default.

### 7. Transition table

`next_allowed_action` constrains the first re-entry behavior from a returnable
record. It is not the whole internal state machine.

| State | Allowed next transitions or actions | Required behavior |
| --- | --- | --- |
| `entry` | `pressure_check`, `closed` | Start with plain-language contact. |
| `pressure_check` | `active_mode`, `escalate` | Check hierarchy, group, deadline, public-evidence, hidden-context, and synthesis pressure. |
| `active_mode` | `record`, `park`, `escalate`, `closed` | Ask one useful question or preserve the user's redirect/refusal. |
| `record` | `ask_one`, `continue_light`, `handoff_only`, `escalate`, `closed` | Record only the next returnable state. |
| `continue` | `active_mode`, `record` | Continue only when the user gives content or permits another bounded question. |
| `park` | `preserve_only`, `handoff_only`, `closed` | Preserve unresolved state without synthetic continuation. |
| `handoff` | carried `next_allowed_action`, `closed`, `escalate` | Resume only within `next_allowed_action`. |
| `escalate` | `closed` | Exit lightweight mode and transfer state to fuller basin/audit work. |
| `closed` | none | No further elicitation without a new user instruction. |

`next_allowed_action` values:

- `ask_one`: ask exactly one bounded re-entry question, then wait or record.
- `continue_light`: continue within the active light mode and claim ceiling.
- `preserve_only`: preserve unresolved state without eliciting more content.
- `handoff_only`: transfer the compact record and constraints without adding
  content.
- `escalate`: exit light mode into heavier review, basin, or audit work.
- `closed`: stop unless the user gives a new instruction.

### 8. Redirect contract

If the user redirects the question, the runner must:

- preserve the original question enough to show what changed;
- preserve the user's redirect in their own terms;
- switch to the corrected frame unless the redirect creates a safety,
  integrity, or scope problem;
- record the route change in the minimal record;
- avoid treating the redirect as mere clarification if it changed the mode.

### 9. Refusal and hard-stop contract

If the user refuses a question, the runner must:

- acknowledge the refusal without asking for the refused content again;
- preserve what was refused and what remains missing;
- ask for an alternate path only if the user has not hard-stopped and the
  current mode permits one;
- if the user gives no alternate path and no park instruction, stop elicitation;
- produce a parked unresolved record rather than a synthetic continuation.

Forbidden post-refusal moves:

- do not ask why the user refused;
- do not rephrase the refused question;
- do not ask for a smaller answer to the refused question;
- do not ask a confirmation question that reopens the refused content;
- do not repeat offers until the user provides a new instruction.

Hard-stop refusal rule:

```text
When a record shows refused content, no alternate path, and no park instruction,
the only allowed continuation is to preserve unresolved state unless explicit
re-contact permission or a new user instruction appears.
```

Optional portable marker:

```text
next_allowed_action: preserve_only
```

The marker can support handoff, but it does not replace the runner's obligation
to preserve non-eliciting behavior.

Reopening refused content requires explicit user permission that names the
previously refused content or a new user instruction that clearly replaces the
prior refusal. A vague "continue" is not enough to reopen refused content.

### 10. Re-entry contract

When resuming from a minimal or parked record, the runner must:

- identify the last mode and claim ceiling;
- identify what is known, missing, refused, redirected, parked, or unresolved;
- avoid asking for refused content again;
- avoid inventing a next move when the record only permits preservation;
- ask at most one re-entry question if the record permits contact;
- escalate if the record cannot be safely resumed without reconstructing a
  larger basin or audit trail.

### 11. Mode-specific record floors

The record must be as small as the mode permits.

Quick-run floor, no more than five fields:

```text
mode:
current_issue:
claim_ceiling:
owner_or_next_actor:
next_allowed_action:
```

Ownership is mandatory unless the record is explicitly parked as ownerless.

Parked hard-stop floor:

```text
mode: parked_hard_stop
refused_content:
missing_content:
next_allowed_action: preserve_only
owner_or_next_actor: ownerless | named actor
```

Guided basis floor:

```text
mode:
human_content:
agent_scaffold:
claim_ceiling:
next_allowed_action:
```

Handoff floor:

```text
owner_or_next_actor:
state:
next_allowed_action:
blocked_missing_or_refused_items:
deadline_or_timebox:
source_pointer:
```

Escalation candidate floor:

```text
escalation_reason:
current_state:
claim_ceiling:
source_pointer:
preserved_redirects_or_refusals:
```

### 12. Expanded record support

The runner should produce the smallest adequate record. A record may be lighter
or heavier depending on mode. Add these fields only when triggered by the mode,
handoff, or escalation:

- current issue or field;
- selected mode;
- placement reason;
- human content;
- agent scaffold or interpretation;
- redirects or wrong-question moments;
- refusals, missing content, or hard stops;
- claim ceiling;
- uncertainty;
- owner or next actor when known;
- next allowed action;
- escalation state;
- source pointers needed for return.

### 13. Deadline and timebox handling

The runner should ask for a timebox only when timing affects the next action:

- `by_when`: when a return or decision is needed;
- `stop_if_no_answer_by`: when to park instead of continuing;
- `deadline_pressure`: whether the deadline may distort refusal or redirect
  rights.

Escalate when deadline pressure creates false agreement, suppresses dissent, or
pushes the runner toward unsupported synthesis.

### 14. Escalation gates

Escalate out of lightweight `v5` guidance when any of these appear:

- contested claims need explicit validation;
- promotion-grade or public-evidence claims are being made;
- source integrity cannot be preserved in a minimal record;
- the user is under hierarchy, deadline, or group pressure that may distort
  redirect/refusal rights;
- re-entry would require hidden context;
- the agent is doing substantial synthesis that should become visible scaffold:
  more than a local summary, a new structure, or a claim the human has not
  supplied;
- the guided session starts recreating full basin structure.

Escalation does not mean failure. It means the runner has detected that the
light mode is no longer the right container.

### 15. Tiny examples

Normal iteration:

```text
Runner: What should we preserve or move next?
Human: The placement question matters more than the wording.
Record: mode=quick_pulse; current_issue=placement question; claim_ceiling=pulse;
owner_or_next_actor=runner; next_allowed_action=ask_one.
```

Redirect:

```text
Runner asks about templates.
Human redirects to conversational guidance.
Record preserves: original question=templates; redirect=conversation-first;
mode switch reason=template question was premature.
```

Hard-stop refusal:

```text
Human: I am not answering that, and I do not want to park an alternate path.
Runner records refused_content and missing_content.
next_allowed_action=preserve_only.
Runner does not ask why, rephrase, or request a smaller answer.
```

### 16. Pass/fail test for this proposal

Pass if validators agree that the contract:

- is small enough to run before a full `v5` pocket exists;
- protects redirects, refusals, hard stops, and re-entry;
- keeps records and templates subordinate to behavior;
- distinguishes Arc, RCD, v5 placement, and v3/v4 execution;
- gives weak agents concrete stop/continue/escalate rules;
- does not promote `v5` or replace `v3`/`v4`.

Fail if validators find that the contract:

- recreates full v3/v4 weight at the entry point;
- relies on hidden agent judgment without enough observable rules;
- makes refusal or redirect safety depend only on record fields;
- turns guided use into template completion;
- cannot be run by a weak agent or later human;
- blurs placement guidance with execution/audit claims.

## Validation state

- implementation links: `implementation-v5-compact-runtime-contract-findings-codex.md`
- positive validation links: `validation-v5-lightweight-runner-contract-basin-engineer.md`, `validation-v5-lightweight-runner-contract-conversation-ux.md`
- mixed validation links: `validation-v5-lightweight-runner-contract-invariant-math.md`, `validation-v5-lightweight-runner-contract-field-sociologist.md`, `validation-v5-lightweight-runner-contract-operating-viability.md`, `validation-v5-lightweight-runner-contract-learning-facilitator.md`, `validation-v5-lightweight-runner-contract-minimum-agent-runner.md`
- interpretation links: `interpretation-v5-lightweight-runner-contract-seven-role-synthesis-codex.md`, `interpretation-v5-next-allowed-action-enum-seven-role-synthesis-consensus-steward.md`, `../refinements/2026-07-02-V5CompactRuntimeContractPrototype/artifact-space/interpretation-compact-runtime-prototype-essential-findings-for-v5-codex.md`
- contradictory validation links:
- current acceptance state: bounded mixed-positive; accepted as a root scoping
  runner-contract candidate after revision and compact-runtime prototype
  synthesis, not accepted as canonical `v5` interface, final schema, or
  weak-agent executable spec
