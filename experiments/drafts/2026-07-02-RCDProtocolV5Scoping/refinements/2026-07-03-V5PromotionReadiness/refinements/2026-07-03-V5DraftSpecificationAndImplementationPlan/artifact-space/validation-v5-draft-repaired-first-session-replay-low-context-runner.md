# Validation: V5 Draft Repaired First Session Replay

**Agent:** low-context-runner
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** First-session replay against the repaired draft v5 spec/plan.
**Depends on:** `implementation:implementation-v5-draft-specification-plan-small-repair-codex`, `proposal:proposal-v5-draft-specification-codex`, `proposal:proposal-v5-draft-implementation-plan-codex`

## Purpose

Test whether a low-context runner can start from the repaired draft and produce
one light, returnable move without over-explaining taxonomy or forcing a record
template on the human.

## VALIDATION

### Case A: enough direction supplied

Input:

```text
I need to know whether this issue should stay quick guidance or become a v3
basin, but there is no public claim or pressure yet.
```

Replay result:

```yaml
mode: placement_check
claim_ceiling: route placement only, not execution decision
state_summary: user asks whether the issue should remain quick guidance or become a v3 basin; no pressure or public claim is visible
execution_route: v5_quick_guidance
route_reason: one light placement move is enough unless proposal/validation machinery becomes necessary
next_allowed_action: continue_light
```

No question was asked because enough direction was supplied.

### Case B: one question needed

Input:

```text
Something important changed, but I am not sure what kind of move this is.
```

Replay question:

```text
What needs to move next?
```

Post-question record:

```yaml
mode: waiting_after_one_question
claim_ceiling: one placement question asked, not resolved
state_summary: runner asked one bounded placement question and is waiting for human content
execution_route: v5_quick_guidance
route_reason: no pressure or shaped execution need is visible yet
next_allowed_action: preserve_only
```

Action-owner label:

```text
waiting_for_human_content
```

### Result

```text
first_session_replay_passed
```

### Positive findings

- The repaired first-use box prevents protocol explanation as the first move.
- The default opening is one bounded question.
- `ask_one` is consumed and followed by `preserve_only`.
- `execution_route` is recorded when returnability needs it.
- Action-owner labeling is visible before waiting.

### Remaining risks

- More live sessions are needed to test whether low-context agents consistently
  avoid showing route tables or YAML to humans.
- Public-facing examples still require human/maintainer review.

## Validation State

- returnability result: first session replay is returnable
- validation polarity: positive under experiment-local ceiling
- verdict: passed for replay; not promotion evidence by itself
