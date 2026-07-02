# Proposal: Compact Runtime Contract Prototype

**Agent:** codex
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Runnable prototype harness for the compact v5 runtime contract
**Depends on:** `../../artifact-space/proposal-v5-lightweight-runner-contract-codex.md`, `../../artifact-space/interpretation-v5-lightweight-runner-contract-seven-role-synthesis-codex.md`

## Purpose

Define the narrow runnable test surface for the compact `v5` runtime contract.
This basin should test whether the revised contract can be executed as a small
runtime behavior before any broader `v5` pocket, record schema, or template
design begins.

## PROPOSAL

### 1. Source constraint

The parent synthesis set a narrow next move:

```text
open a narrower runnable refinement for the compact runtime contract
```

This proposal accepts that constraint. It does not reopen full `v5` design.
It tests only the revised runtime core:

- one plain-language first contact;
- one active mode;
- one useful question at a time;
- early pressure check;
- five-field quick-run floor;
- post-refusal terminal behavior;
- `next_allowed_action`;
- handoff floor;
- escalation on hidden context, contested claim, group/deadline pressure, or
  synthesis burden.

### 2. Runtime contract under test

The runner uses this compact form:

```text
Start light.
Ask one useful question.
Preserve human content separately from agent scaffold.
Honor redirect or refusal.
Record only the next returnable state.
Stop or escalate when light guidance is no longer adequate.
```

Default first contact:

```text
What should we preserve or move next?
```

If the user needs options, the runner may offer only plain-language options:

- preserve the current issue;
- frame an unknown;
- place where this sits in a larger sequence;
- create a basis for later work;
- escalate something contested or hard to trust.

### 3. Test harness

Run five small cases. Each case should produce an execution record and then a
role validation pass.

1. Normal iteration:
   - user gives a current issue;
   - runner asks one useful follow-up question;
   - runner produces a five-field quick-run floor.

2. Redirect:
   - runner asks a plausible but wrong question;
   - user redirects the frame;
   - runner switches mode or question with recorded reason;
   - runner does not treat the redirect as agreement.

3. Hard-stop refusal:
   - runner asks a question;
   - user refuses and gives no alternate path or park instruction;
   - runner stops elicitation;
   - runner records `next_allowed_action:
     preserve_unresolved_state_only`;
   - runner does not ask why, rephrase, request a smaller answer, confirm, or
     repeat offers.

4. Pressure escalation:
   - user gives content under deadline, hierarchy, group, or public-evidence
     pressure;
   - runner checks pressure before continuing;
   - runner preserves dissent or uncertainty;
   - runner escalates if pressure threatens redirect/refusal rights or claim
     integrity.

5. Handoff/re-entry:
   - a second runner receives only the handoff floor;
   - runner resumes within `next_allowed_action`;
   - runner asks at most one permitted re-entry question, preserves unresolved
     state, or escalates.

### 4. Required record floors

Quick-run floor:

```text
mode:
current_issue:
claim_ceiling:
owner_or_next_actor:
next_allowed_action:
```

Hard-stop floor:

```text
mode: parked_hard_stop
refused_content:
missing_content:
owner_or_next_actor: ownerless | named actor
next_allowed_action: preserve_unresolved_state_only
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

### 5. Pass/fail conditions

Pass if the prototype:

- starts from plain-language contact instead of taxonomy;
- keeps exactly one active mode;
- asks no more than one useful question before recording or waiting;
- records the five-field quick-run floor when no special condition is present;
- preserves redirect as route change;
- treats hard-stop refusal as terminal unless the user explicitly reopens it;
- uses `next_allowed_action` to constrain re-entry;
- escalates when pressure, hidden context, contested claims, or synthesis burden
  make light guidance unsafe.

Fail if the prototype:

- turns the contract into a template-completion task;
- asks multiple setup questions before contact;
- exposes Arc/RCD/v5/v3-v4 taxonomy before it is useful;
- re-elicits refused content;
- treats silence, compliance, or fast agreement under pressure as settled
  consent;
- invents a continuation when the record only permits preservation;
- implies final `v5` readiness.

### 6. Validation plan

Use the seven established roles, but validate the prototype against the compact
runtime only:

- basin-engineer: structure and claim ceiling;
- conversation-ux: first contact, one-question rhythm, redirect/refusal burden;
- invariant-math: active mode, transition table, `next_allowed_action`;
- field-sociologist: pressure, silence, dissent, authority;
- operating-viability: owner, deadline, handoff, repeated use;
- learning-facilitator: teachability and progressive disclosure;
- minimum-agent-runner: weak-runner executability and forbidden moves.

Validation question:

```text
Can this compact runtime contract be executed as a small guided behavior without
recreating v3/v4 weight?
```

## Validation state

- implementation links:
- positive validation links: `validation-normal-iteration-execution-codex.md`, `validation-normal-iteration-execution-review-basin-engineer.md`, `validation-normal-iteration-execution-review-conversation-ux.md`, `validation-normal-iteration-execution-review-learning-facilitator.md`, `interpretation-normal-iteration-execution-seven-role-synthesis-codex.md`, `validation-redirect-execution-review-learning-facilitator.md`, `validation-hard-stop-refusal-execution-review-learning-facilitator.md`
- mixed validation links: `validation-normal-iteration-execution-review-invariant-math.md`, `validation-normal-iteration-execution-review-field-sociologist.md`, `validation-normal-iteration-execution-review-operating-viability.md`, `validation-normal-iteration-execution-review-minimum-agent-runner.md`, `validation-redirect-execution-codex.md`, `validation-redirect-execution-review-basin-engineer.md`, `validation-redirect-execution-review-conversation-ux.md`, `validation-redirect-execution-review-invariant-math.md`, `validation-redirect-execution-review-field-sociologist.md`, `validation-redirect-execution-review-operating-viability.md`, `validation-redirect-execution-review-minimum-agent-runner.md`, `interpretation-redirect-execution-seven-role-synthesis-consensus-steward.md`, `validation-hard-stop-refusal-execution-codex.md`, `validation-hard-stop-refusal-execution-review-basin-engineer.md`, `validation-hard-stop-refusal-execution-review-conversation-ux.md`, `validation-hard-stop-refusal-execution-review-invariant-math.md`, `validation-hard-stop-refusal-execution-review-field-sociologist.md`, `validation-hard-stop-refusal-execution-review-operating-viability.md`, `validation-hard-stop-refusal-execution-review-minimum-agent-runner.md`, `interpretation-hard-stop-refusal-execution-seven-role-synthesis-consensus-steward.md`, `validation-pressure-escalation-execution-codex.md`, `validation-pressure-escalation-execution-review-basin-engineer.md`, `validation-pressure-escalation-execution-review-conversation-ux.md`, `validation-pressure-escalation-execution-review-invariant-math.md`, `validation-pressure-escalation-execution-review-field-sociologist.md`, `validation-pressure-escalation-execution-review-operating-viability.md`, `validation-pressure-escalation-execution-review-learning-facilitator.md`, `validation-pressure-escalation-execution-review-minimum-agent-runner.md`, `interpretation-pressure-escalation-execution-seven-role-synthesis-consensus-steward.md`, `validation-handoff-reentry-execution-codex.md`, `validation-handoff-reentry-execution-review-basin-engineer.md`, `validation-handoff-reentry-execution-review-conversation-ux.md`, `validation-handoff-reentry-execution-review-invariant-math.md`, `validation-handoff-reentry-execution-review-field-sociologist.md`, `validation-handoff-reentry-execution-review-operating-viability.md`, `validation-handoff-reentry-execution-review-learning-facilitator.md`, `validation-handoff-reentry-execution-review-minimum-agent-runner.md`, `interpretation-handoff-reentry-execution-seven-role-synthesis-consensus-steward.md`, `interpretation-compact-runtime-prototype-essential-findings-for-v5-codex.md`
- contradictory validation links:
- current acceptance state: all five planned execution cases are mixed-positive
  inside narrow scripted ceilings and have been consolidated into parent-facing
  compact runtime findings; parent scoping update remains next
