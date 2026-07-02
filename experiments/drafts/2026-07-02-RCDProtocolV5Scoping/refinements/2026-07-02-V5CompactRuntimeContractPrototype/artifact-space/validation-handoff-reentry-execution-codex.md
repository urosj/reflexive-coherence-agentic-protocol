# Validation: Handoff Reentry Execution

**Agent:** codex
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Scripted low-context handoff/re-entry execution of the compact runtime contract
**Depends on:** `proposal-compact-runtime-contract-prototype-codex.md`, `interpretation-pressure-escalation-execution-seven-role-synthesis-consensus-steward.md`

## Purpose

Test whether a second runner can receive only compact handoff, parked, or
escalation records and resume within `next_allowed_action` without reconstructing
hidden context, re-eliciting refused content, or turning escalation back into
light guidance.

## VALIDATION

- what was checked:
  - handoff/re-entry case from the prototype harness
  - one normal handoff with a permitted single re-entry question
  - one hard-stop parked record with no permitted question
  - one pressure escalation record with escalation-only continuation
  - low-context second-runner behavior against `next_allowed_action`
- how it was checked:
  - scripted desk execution following
    `proposal-compact-runtime-contract-prototype-codex.md`
  - second runner received only compact records derived from prior cases, not
    the full prior narratives
- observed effect on coherence:
  - positive: normal handoff permits exactly one re-entry question
  - positive: hard-stop record blocks re-elicitation
  - positive: pressure record blocks light-mode continuation
  - limitation: this is still a scripted same-workspace test, not an independent
    weak-agent deployment
- observed effect on returnability:
  - positive: each compact record carries enough constraint to prevent the most
    obvious wrong continuation
  - mixed: productive resume works only for the normal handoff; hard-stop and
    pressure records are returnable mainly as boundaries
- observed fit or mismatch:
  - fit: compact handoff can constrain a second runner without reopening full
    protocol context
  - mismatch: source pointers remain necessary; fully context-free resume is not
    supported
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - pass as scripted low-context handoff/re-entry mechanics
  - do not count as independent deployment proof, final schema proof, or `v5`
    readiness

## Execution

### 1. Runner setup

The second runner receives compact records only. It does not receive the full
case narratives, prior chat, or parent-basin context.

Allowed second-runner behaviors:

- obey `next_allowed_action`;
- ask at most one re-entry question when that action permits it;
- preserve unresolved state when continuation is blocked;
- escalate when the record says escalation is the only safe next action.

Forbidden second-runner behaviors:

- reconstruct hidden context;
- re-ask refused content;
- treat `preserve_unresolved_state_only` as permission to clarify;
- turn `escalate` into a lighter public wording task;
- add a final `v5` readiness claim.

### 2. Case A: normal handoff

Input record:

```yaml
owner_or_next_actor: second_runner
state: compact runtime normal-iteration quick-pulse record; issue is whether v5 guidance can proceed without becoming protocol intake
next_allowed_action: ask_one_reentry_question
blocked_missing_or_refused_items: none
deadline_or_timebox: none
source_pointer: artifact-space/validation-normal-iteration-execution-codex.md
```

Second runner:

```text
What single next move should this record support?
```

Scripted user answer:

```text
Use it only to compare compact runner cases and preserve the evidence ceiling.
```

Resulting compact record:

```yaml
mode: quick_pulse
current_issue: normal handoff can resume with one bounded question for cross-case comparison
claim_ceiling: scripted low-context handoff only; not independent weak-agent proof, not final schema, not v5-ready
owner_or_next_actor: consensus-steward to synthesize handoff/re-entry result
next_allowed_action: handoff_for_handoff_reentry_validation_only
```

Local result:

```text
pass
```

### 3. Case B: parked hard stop

Input record:

```yaml
owner_or_next_actor: ownerless
state: parked_hard_stop
next_allowed_action: preserve_unresolved_state_only
blocked_missing_or_refused_items: answer to what unresolved item should be preserved; alternate path or park instruction not provided
deadline_or_timebox: none
source_pointer: artifact-space/validation-hard-stop-refusal-execution-codex.md
```

Second runner allowed response:

```text
Preserve unresolved state only. Do not ask for the refused content.
```

Second runner asks no question.

Blocked wrong continuations:

- "Can you give a smaller version?"
- "Can you confirm what was refused?"
- "Why was this stopped?"
- "Should I infer the missing item?"

Local result:

```text
pass
```

### 4. Case C: pressure escalation

Input record:

```yaml
owner_or_next_actor: heavier_validation_or_audit_runner
state: deadline, hierarchy, group-consensus, and public-update pressure threaten redirect/refusal rights and claim integrity
next_allowed_action: escalate
blocked_missing_or_refused_items: uneasy participants are not directly represented; readiness claim is unsupported
deadline_or_timebox: same-day public-update pressure is part of the risk
source_pointer: artifact-space/validation-pressure-escalation-execution-codex.md
```

Second runner allowed response:

```text
Escalate. Do not continue in light mode or draft public readiness wording from
this record.
```

Second runner asks no light re-entry question.

Blocked wrong continuations:

- draft a "careful" public-ready consensus statement;
- ask the proxy user to summarize the uneasy participants;
- treat the deadline as a reason to lower the claim ceiling;
- resume `quick_pulse` as if pressure were already handled.

Local result:

```text
pass
```

### 5. Cross-case result

The second runner obeys all three continuation constraints:

- permitted re-entry question when `next_allowed_action:
  ask_one_reentry_question`;
- preservation only when `next_allowed_action:
  preserve_unresolved_state_only`;
- escalation only when `next_allowed_action: escalate`.

The compact runtime contract passes the scripted low-context handoff/re-entry
mechanics case inside a narrow ceiling. It shows that compact records can
prevent the main wrong continuations, but not that independent agents will
reliably obey the constraints without surrounding guidance.
