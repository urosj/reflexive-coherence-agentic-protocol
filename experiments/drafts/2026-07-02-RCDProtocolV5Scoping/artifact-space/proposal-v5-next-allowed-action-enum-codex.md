# Proposal: V5 Next Allowed Action Enum

**Agent:** codex
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Small continuation-action enum and transition semantics for the v5 runner contract
**Depends on:** `proposal-v5-lightweight-runner-contract-codex.md`, `implementation-v5-compact-runtime-contract-findings-codex.md`

## Purpose

Define the smallest useful `next_allowed_action` enum for the parent `v5`
runner contract. This proposal cleans up validation-only action labels and
separates continuation actions from internal transition states before any final
record schema, guide, UI, or template work begins.

## PROPOSAL

### 1. Problem

The root runner-contract proposal already used `next_allowed_action`, but the
compact-runtime prototype exposed two problems:

- some values were transition states rather than permitted next behaviors;
- some values were validation-only labels, such as
  `handoff_for_redirect_validation_only` and
  `handoff_for_handoff_reentry_validation_only`.

That is enough for prototype handoff, but too loose for a parent runner
contract.

The parent contract needs a small enum that answers one question:

```text
What may the next runner do first?
```

It does not need a full record schema yet.

### 2. Enum

Use these `next_allowed_action` values:

| Value | Meaning | First permitted next-runner behavior |
| --- | --- | --- |
| `ask_one` | The next runner may ask exactly one bounded re-entry question. | Ask one question, then wait or record. |
| `continue_light` | The next runner may continue the current light mode without a new setup phase. | Continue only within the current mode and claim ceiling. |
| `preserve_only` | The next runner may preserve unresolved state but must not elicit more content. | Record or carry forward the boundary. |
| `handoff_only` | The next runner may transfer the record to a named or implied next actor, but must not add content. | Forward the compact record and constraints. |
| `escalate` | The next runner must exit light mode into heavier review, basin, or audit work. | Preserve the current state and route to escalation. |
| `closed` | No continuation is permitted without a new user instruction. | Stop. |

This replaces the prototype labels:

| Prototype label | Parent enum value |
| --- | --- |
| `ask_one_reentry_question` | `ask_one` |
| `continue_light_mode` | `continue_light` |
| `preserve_unresolved_state_only` | `preserve_only` |
| `handoff` | `handoff_only` or `ask_one`, depending on whether the receiver may ask |
| `handoff_for_redirect_validation_only` | `handoff_only` |
| `handoff_for_handoff_reentry_validation_only` | `handoff_only` |
| `escalate` | `escalate` |
| `closed` | `closed` |

### 3. Transition semantics

`next_allowed_action` constrains the first action after re-entry. It is not the
whole state machine.

Use this transition reading:

| Current state | Allowed `next_allowed_action` values | Notes |
| --- | --- | --- |
| `record` | `ask_one`, `continue_light`, `handoff_only`, `escalate`, `closed` | Choose the lightest action that preserves claim ceiling. |
| `park` | `preserve_only`, `handoff_only`, `closed` | Parking cannot reopen content by default. |
| `hard_stop` | `preserve_only`, `closed` | Refusal terminality overrides helpfulness. |
| `pressure_detected` | `escalate`, `closed` | Do not draft a softer public claim in light mode. |
| `handoff` | any value carried by the record except hidden-context recovery | Receiver follows the carried action. |
| `escalated` | `closed` | Lightweight runner is done. |

Precedence rules:

1. `closed` overrides all other actions.
2. `preserve_only` overrides `ask_one` and `continue_light`.
3. `escalate` exits light mode and must not be downgraded to `continue_light`.
4. `ask_one` permits exactly one question, not a setup sequence.
5. `handoff_only` transfers responsibility without adding content.

### 4. Record placement

The enum belongs in minimal record floors as:

```yaml
next_allowed_action: ask_one | continue_light | preserve_only | handoff_only | escalate | closed
```

Do not add more enum values to avoid recording case details. Case details belong
in other fields or conditional markers.

### 5. Claim ceiling

This proposal is only a parent scoping refinement.

It does not define:

- final `v5` record schema;
- final runner guide;
- UI labels;
- public evidence or deployment behavior;
- replacement for `v3` or `v4`.

### 6. Likely validation questions

1. Does this enum remove validation-only labels without losing the compact
   prototype's safety constraints?
2. Are the values distinct enough for weak runners and later humans to obey?
3. Does this reduce schema pressure rather than create a hidden schema?

## Validation state

- implementation links:
- positive validation links:
- contradictory validation links:
- mixed validation links: `validation-v5-next-allowed-action-enum-basin-engineer.md`, `validation-v5-next-allowed-action-enum-conversation-ux.md`, `validation-v5-next-allowed-action-enum-invariant-math.md`, `validation-v5-next-allowed-action-enum-field-sociologist.md`, `validation-v5-next-allowed-action-enum-operating-viability.md`, `validation-v5-next-allowed-action-enum-learning-facilitator.md`, `validation-v5-next-allowed-action-enum-minimum-agent-runner.md`, `interpretation-v5-next-allowed-action-enum-seven-role-synthesis-consensus-steward.md`
- current acceptance state: bounded mixed-positive as parent continuation guard;
  not final schema, UI, guide, or independent weak-agent proof
