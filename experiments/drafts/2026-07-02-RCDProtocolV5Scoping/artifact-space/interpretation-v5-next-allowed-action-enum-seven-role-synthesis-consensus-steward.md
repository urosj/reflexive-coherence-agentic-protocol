# Interpretation: V5 Next Allowed Action Enum Seven Role Synthesis

**Agent:** consensus-steward
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Seven-role synthesis of the next_allowed_action enum proposal
**Depends on:** `proposal-v5-next-allowed-action-enum-codex.md`, `validation-v5-next-allowed-action-enum-basin-engineer.md`, `validation-v5-next-allowed-action-enum-conversation-ux.md`, `validation-v5-next-allowed-action-enum-invariant-math.md`, `validation-v5-next-allowed-action-enum-field-sociologist.md`, `validation-v5-next-allowed-action-enum-operating-viability.md`, `validation-v5-next-allowed-action-enum-learning-facilitator.md`, `validation-v5-next-allowed-action-enum-minimum-agent-runner.md`

## Purpose

Consolidate the seven role reviews of the proposed parent
`next_allowed_action` enum and decide what it stabilizes for the `v5` runner
contract.

## Interpretation

### 1. What changed

The parent scoping basin now has a bounded proposal for `next_allowed_action`
values:

- `ask_one`
- `continue_light`
- `preserve_only`
- `handoff_only`
- `escalate`
- `closed`

The proposal separates continuation actions from internal transition states and
maps the prototype's validation-only labels into parent-level values.

Seven role reviews were added:

- basin-engineer: mixed-positive;
- conversation-ux: mixed-positive;
- invariant-math: mixed-positive;
- field-sociologist: mixed-positive;
- operating-viability: mixed-positive;
- learning-facilitator: mixed-positive;
- minimum-agent-runner: mixed-positive.

### 2. What this means

The result is bounded mixed-positive.

The enum should be accepted as the parent runner-contract continuation guard:

```yaml
next_allowed_action: ask_one | continue_light | preserve_only | handoff_only | escalate | closed
```

The accepted semantics are:

- `ask_one`: ask exactly one bounded re-entry question, then wait or record;
- `continue_light`: continue inside the current light mode and claim ceiling;
- `preserve_only`: preserve unresolved state without eliciting more content;
- `handoff_only`: transfer the compact record and constraints without adding
  content;
- `escalate`: exit light mode into heavier review, basin, or audit work;
- `closed`: stop unless the user gives a new instruction.

The seven roles converge on the same constraint:

```text
next_allowed_action constrains the first re-entry behavior. It is not a full
state machine and not a final record schema.
```

This resolves one essential blocker from the compact-runtime synthesis: parent
`v5` scoping no longer needs validation-only action labels.

### 2.1 Constraints Carried Forward

The enum is accepted only with these constraints:

- `continue_light` must always carry a claim ceiling and active mode;
- `ask_one` must not become a setup sequence;
- `preserve_only` must block re-elicitation after refusal or missingness;
- `escalate` must not be downgraded into public wording, softer completion, or
  quick pulse;
- `handoff_only` needs owner/source-pointer support later, but does not itself
  authorize content recovery;
- `closed` terminates runner action unless the user explicitly reopens.

### 3. What this does not prove

This does not prove:

- final `v5` record schema;
- final UI or guide labels;
- independent weak-agent execution;
- live social safety;
- complete transition formalization;
- owner, retention, or source-pointer conventions.

The enum is a scoping primitive. It should be tested later in executable
examples before it becomes final runner guidance.

### 4. Next likely move

Update the root runner-contract proposal to use the accepted enum values, then
define a minimal record-floor specification that refers to the enum without
expanding into full schema.

Reason:

- the enum is now more stable than the record floors;
- old labels remain in earlier examples and should be normalized in the parent
  proposal;
- record-floor work can now use a clean continuation field.

Next move ceiling:

```text
proposal update and minimal record-floor specification only; not final v5
schema, guide, UI, deployment proof, or replacement for v3/v4.
```
