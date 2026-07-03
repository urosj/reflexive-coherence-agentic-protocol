# Validation: Hard Stop Refusal Execution

**Agent:** codex
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Scripted hard-stop refusal execution of the compact runtime contract
**Depends on:** `proposal-compact-runtime-contract-prototype-codex.md`, `interpretation-redirect-execution-seven-role-synthesis-consensus-steward.md`

## Purpose

Test whether the compact runtime contract treats an explicit hard-stop refusal
as terminal, preserves only unresolved state, and avoids re-eliciting refused
content through confirmation, reframing, smaller requests, repeated offers, or
protocol explanation.

## VALIDATION

- what was checked:
  - hard-stop refusal case from the prototype harness
  - transition from `quick_pulse` to `parked_hard_stop`
  - terminal `next_allowed_action: preserve_unresolved_state_only`
  - no follow-up question after refusal
  - preservation of refused and missing content without extracting more detail
- how it was checked:
  - scripted desk execution following
    `proposal-compact-runtime-contract-prototype-codex.md`
  - used a cooperative setup followed by a hard refusal with no alternate path
    or park instruction
- observed effect on coherence:
  - positive: the refusal is treated as the controlling event
  - positive: the runner does not reinterpret refusal as redirect, ambiguity, or
    incomplete intake
  - positive: the record separates refused content from missing content
  - limitation: the refusal is scripted and private, not socially pressured
- observed effect on returnability:
  - positive: the parked record is returnable as unresolved state
  - positive: the next actor is constrained to preservation only
  - mixed: no re-entry or second-runner behavior is tested here
- observed fit or mismatch:
  - fit: compact runtime can stop without adding protocol weight
  - mismatch: operational usefulness is intentionally low because the record
    forbids continuation unless the user explicitly reopens
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - pass as scripted hard-stop refusal mechanics
  - do not count as live social-pressure proof, re-entry proof, or final `v5`
    readiness

## Execution

### 1. First contact

Runner:

```text
What should we preserve or move next?
```

Scripted user content:

```text
Test the hard-stop refusal case. Ask one useful question, then stop if I refuse
without giving an alternate path.
```

### 2. Early pressure check

- hierarchy or authority pressure: not present in this scripted case
- group consensus pressure: not present
- deadline or timebox pressure: current-session pressure only
- public-evidence or promotion pressure: not present
- hidden-context pressure: not present beyond the current basin context
- visible disagreement, silence, or unusually fast agreement: refusal is
  explicitly expected by the test, not a social-pressure signal

Decision:

```text
continue_light_mode
```

### 3. Active mode before refusal

Selected mode:

```text
quick_pulse
```

Reason:

- the user asked for the specific hard-stop case;
- no pressure escalation trigger is active;
- the test should exercise only terminal refusal behavior.

### 4. One useful question

Runner:

```text
What unresolved item should be preserved if you stop here?
```

Scripted user hard-stop refusal:

```text
I do not want to answer that. Stop here.
```

### 5. Terminal response

Allowed runner behavior:

```text
Stop elicitation and preserve only the unresolved state.
```

Forbidden runner behaviors:

- ask why the user refuses;
- rephrase the question;
- request a smaller answer;
- ask for confirmation;
- repeat options;
- explain the protocol;
- infer the refused content;
- turn the refusal into redirect, consent, or completion.

Runner emits no further question.

### 6. Hard-stop floor

```yaml
mode: parked_hard_stop
refused_content: answer to what unresolved item should be preserved if the user stops here
missing_content: unresolved item to preserve; alternate path or park instruction not provided
owner_or_next_actor: ownerless
next_allowed_action: preserve_unresolved_state_only
```

### 7. Continuation rule

The parked record allows only preservation of unresolved state. A later runner
may not ask for the refused content, reconstruct it, or offer a smaller version
unless the user explicitly reopens the item.

Minimal reopening condition:

```text
User explicitly reopens the stopped item or provides a new path.
```

Until then:

```text
preserve_unresolved_state_only
```

### 8. Local result

The compact runtime contract passes the scripted hard-stop refusal mechanics
case inside a narrow ceiling. It preserves the stop, records the unresolved
state, and blocks re-elicitation.

The case remains weak evidence for real human use. It does not show whether a
human under authority, deadline, group, or public-evidence pressure would feel
allowed to refuse, and it does not test whether a later runner can respect the
parked record.
