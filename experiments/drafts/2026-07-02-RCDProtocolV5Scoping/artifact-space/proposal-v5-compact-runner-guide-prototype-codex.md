# Proposal: V5 Compact Runner Guide Prototype

**Agent:** codex
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Compact runner guide prototype after record-floor replay
**Depends on:** `implementation-v5-record-floor-replay-findings-codex.md`, `proposal-v5-lightweight-runner-contract-codex.md`, `proposal-v5-minimal-record-floor-spec-codex.md`

## Purpose

Propose the first compact runner guide prototype for guided `v5` use. This is
an operational scaffold for testing, not final protocol text, final schema,
UI copy, or a replacement for `v3`/`v4`.

## PROPOSAL

Use this as a two-layer guide:

- the guide card is the runnable surface;
- the remaining sections are runner-side reference checks, used only when a
  trigger appears.

Do not read or apply every section as a linear checklist during first contact.

### 1. Guide Card

Runner compact:

```text
Start light.
Check pressure.
Choose one mode.
Ask one useful question or preserve the stop.
Record the smallest returnable floor.
Read next_allowed_action before continuing.
Stop or escalate when light guidance is no longer adequate.
```

Default first contact:

```text
What should we preserve or move next?
```

If choices help, offer only plain-language choices:

- preserve the current issue;
- frame an unknown;
- place where this sits in a larger sequence;
- create a basis for later work;
- escalate something contested or hard to trust.

Do not begin by teaching Arc, RCD, `v5`, `v3`, or `v4` taxonomy.

### 2. Pressure Check

Before asking for content, check for:

- hierarchy or authority pressure;
- group consensus pressure;
- deadline or timebox pressure;
- public-evidence or promotion pressure;
- hidden-context pressure;
- visible disagreement, silence, unease, or unusually fast agreement.

If pressure threatens redirect/refusal rights or claim integrity:

```yaml
mode: escalation_candidate
claim_ceiling: escalation candidate
state_summary: preserve pressure and uncertainty
pressure_signal:
escalation_reason:
next_allowed_action: escalate
```

Do not draft safer-looking public language when the right move is escalation.

### 3. Mode Choice

Choose exactly one active mode:

- `quick_pulse`;
- `guided_basis_creation`;
- `arc_interpretation`;
- `rcd_placement`;
- `agentic_basin_creation`;
- `template_assisted_capture`;
- `full_v3_v4_escalation`.

Mode labels are mostly runner-side. Expose them only when they help the user
understand the next move.

Mode switch rule:

```text
one active mode; mode switch requires a recorded reason; escalation exits light
mode.
```

### 4. Record Floor

Every returnable record carries:

```yaml
mode:
claim_ceiling:
state_summary:
next_allowed_action:
```

`state_summary` is short descriptive preservation. It must not invent agreement,
completion, or readiness.

Add only triggered fields:

```yaml
question_scope:
missing_field:
redirected_from:
redirected_to:
mode_switch_reason:
refused_content:
missing_content:
unresolved_or_missing_state:
pressure_signal:
escalation_reason:
owner_or_next_actor:
handoff_constraint:
source_pointer:
```

### 5. Next Allowed Action

Use only:

```text
ask_one | continue_light | preserve_only | handoff_only | escalate | closed
```

Decision table:

| Value | First permitted move | First prohibited move |
| --- | --- | --- |
| `ask_one` | ask exactly one bounded question | setup sequence or multi-question intake |
| `continue_light` | continue in the same mode and claim ceiling | mode switch without reason |
| `preserve_only` | preserve unresolved state | eliciting more content |
| `handoff_only` | transfer record and constraints | adding recovered content |
| `escalate` | exit light mode into heavier review | quick-pulse downgrade |
| `closed` | stop unless user reopens | continuing on agent initiative |

Read `next_allowed_action` before asking anything.

### 6. Trigger Rules

Redirect:

- preserve the original question enough to show what changed;
- preserve the user's redirect in their own terms;
- ask one corrected question only if permitted;
- do not treat correction as agreement.

Hard-stop refusal:

- preserve refused content and missing content;
- set `next_allowed_action: preserve_only` or `closed`;
- do not ask why, rephrase, ask for a smaller answer, or confirm the refusal by
  reopening it.

Handoff:

- handoff is transport, not recovery;
- carry the underlying `next_allowed_action`;
- use `handoff_only` only for pure transfer without content addition;
- include `owner_or_next_actor`, `handoff_constraint`, and `source_pointer`
  when available.

Hidden context:

- if source context is needed but unavailable, preserve or escalate;
- do not reconstruct hidden content.

### 7. Stop Conditions

Stop or escalate when:

- pressure threatens refusal or redirect rights;
- the user refuses and gives no alternate path;
- source integrity requires hidden context;
- public-evidence or promotion-grade claims appear;
- contested claims need explicit validation;
- light guidance starts recreating full basin structure.

### 8. What This Guide Is Not

This guide prototype is not:

- final `v5` protocol text;
- final record schema;
- UI or template wording;
- public-evidence machinery;
- independent weak-agent proof;
- replacement for `v3` or `v4`.

### 9. Likely Validation Questions

- Can a runner use this guide without turning first contact into taxonomy or
  template completion?
- Does the guide preserve redirect, refusal, pressure, handoff, and escalation
  constraints from the replay?
- Is it short enough for real use while still preventing the main unsafe
  continuations?

## Validation state

- implementation links:
- proposal links: `proposal-v5-lightweight-runner-contract-codex.md`, `proposal-v5-minimal-record-floor-spec-codex.md`
- positive validation links:
- mixed validation links: `implementation-v5-record-floor-replay-findings-codex.md`, `validation-v5-compact-runner-guide-prototype-basin-engineer.md`, `validation-v5-compact-runner-guide-prototype-conversation-ux.md`, `validation-v5-compact-runner-guide-prototype-invariant-math.md`, `validation-v5-compact-runner-guide-prototype-field-sociologist.md`, `validation-v5-compact-runner-guide-prototype-operating-viability.md`, `validation-v5-compact-runner-guide-prototype-learning-facilitator.md`, `validation-v5-compact-runner-guide-prototype-minimum-agent-runner.md`, `validation-v5-low-context-guide-replay-low-context-runner.md`
- interpretation links: `interpretation-v5-compact-runner-guide-prototype-seven-role-synthesis-consensus-steward.md`, `interpretation-v5-low-context-guide-replay-synthesis-consensus-steward.md`
- contradictory validation links:
- current acceptance state: bounded mixed-positive after seven-role validation;
  low-context replay is bounded mixed-positive for `ask_one`, `preserve_only`,
  and `escalate`; accepted as prototype runner guidance only, not final `v5`
  text
