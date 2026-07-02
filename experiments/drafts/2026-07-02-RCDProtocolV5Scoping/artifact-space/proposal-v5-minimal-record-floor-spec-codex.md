# Proposal: V5 Minimal Record Floor Spec

**Agent:** codex
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Minimal record floors for the lightweight v5 runner contract
**Depends on:** `proposal-v5-lightweight-runner-contract-codex.md`, `interpretation-v5-next-allowed-action-enum-seven-role-synthesis-consensus-steward.md`

## Purpose

Define the smallest record-floor specification that can support returnable
guided `v5` work after the accepted `next_allowed_action` enum. This is a
floor, not a final schema, template, UI, or public-evidence format.

## PROPOSAL

### 1. Design rule

Records should be action-conditioned.

Every returnable record needs enough information to preserve the current state
and constrain the next runner. Extra fields appear only when a trigger is
present: human content, agent scaffold, redirect, refusal, pressure, handoff,
or escalation.

The record floor should answer only these questions:

- what mode was active;
- what claim ceiling applies;
- what state must be preserved;
- who supplied or owns the relevant content when that matters;
- what the next runner may do first.

### 2. Global floor

Every returnable lightweight record carries at least:

```yaml
mode:
claim_ceiling:
state_summary:
next_allowed_action:
```

`next_allowed_action` must use only:

```text
ask_one | continue_light | preserve_only | handoff_only | escalate | closed
```

If one of these four fields cannot be filled without inventing content, the
runner should park the record or escalate instead of synthesizing completion.

### 3. Source-role floor

Add these fields only when source roles matter:

```yaml
human_content:
agent_scaffold:
source_pointer:
```

Rules:

- preserve human content separately from agent scaffold;
- mark absent human content as absent rather than inferred;
- add `source_pointer` when a later runner would otherwise need hidden context;
- escalate if the source pointer is necessary but unavailable.

### 4. Enum-conditioned floors

The enum value determines the next minimum obligations.

| `next_allowed_action` | Required additional floor | Prohibited first move |
| --- | --- | --- |
| `ask_one` | `question_scope` or `missing_field` | setup sequence, multi-question intake |
| `continue_light` | `mode`, `claim_ceiling`, `state_summary` | mode switch without recorded reason |
| `preserve_only` | `unresolved_or_missing_state` | eliciting more content |
| `handoff_only` | `owner_or_next_actor`, `handoff_constraint` | adding recovered content |
| `escalate` | `escalation_reason`, `source_pointer` when available | downgrading into quick pulse |
| `closed` | `closure_reason` when not obvious | continuing without new user instruction |

### 5. Trigger-specific floors

Use the smallest triggered floor that fits the actual state.

Normal quick pulse:

```yaml
mode:
claim_ceiling: pulse
state_summary:
next_allowed_action: ask_one | continue_light | closed
```

Redirect:

```yaml
mode:
claim_ceiling:
redirected_from:
redirected_to:
mode_switch_reason:
next_allowed_action:
```

Refusal or hard stop:

```yaml
mode: parked_hard_stop
claim_ceiling:
refused_content:
missing_content:
next_allowed_action: preserve_only | closed
```

Parked unresolved state:

```yaml
mode:
claim_ceiling:
unresolved_or_missing_state:
next_allowed_action: preserve_only | handoff_only | closed
```

Handoff:

```yaml
mode:
claim_ceiling:
state_summary:
owner_or_next_actor:
handoff_constraint:
next_allowed_action: handoff_only | ask_one | escalate | closed
source_pointer:
```

Pressure or escalation:

```yaml
mode:
claim_ceiling:
pressure_signal:
escalation_reason:
preserved_redirects_or_refusals:
next_allowed_action: escalate | closed
source_pointer:
```

### 6. Constraints

This specification does not require a YAML record. YAML is only the clearest
portable notation for the floor.

This specification does not decide:

- final `v5` record schema;
- final guide wording;
- UI labels;
- public evidence conventions;
- automated lint rules;
- complete v3/v4 basin or audit promotion criteria.

It does decide that a record is too thin if it lacks either the current claim
ceiling or a valid `next_allowed_action`.

### 7. Likely validation questions

- Is the global floor small enough that humans and weak agents will actually
  use it?
- Do the trigger floors preserve redirect, refusal, pressure, handoff, and
  escalation behavior without becoming a full schema?
- Does the accepted enum now constrain re-entry clearly enough for a later
  runner?

## Validation state

- implementation links: `implementation-v5-record-floor-replay-findings-codex.md`
- positive validation links:
- mixed validation links: `validation-v5-minimal-record-floor-spec-basin-engineer.md`, `validation-v5-minimal-record-floor-spec-conversation-ux.md`, `validation-v5-minimal-record-floor-spec-invariant-math.md`, `validation-v5-minimal-record-floor-spec-field-sociologist.md`, `validation-v5-minimal-record-floor-spec-operating-viability.md`, `validation-v5-minimal-record-floor-spec-learning-facilitator.md`, `validation-v5-minimal-record-floor-spec-minimum-agent-runner.md`
- interpretation links: `interpretation-v5-minimal-record-floor-spec-seven-role-synthesis-consensus-steward.md`
- contradictory validation links:
- current acceptance state: bounded mixed-positive after seven-role synthesis;
  accepted as a minimal parent record-floor proposal, not final schema
