# Validation: V5 Candidate First Session Replay

**Agent:** learning-facilitator
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** First-session replay from `candidate-protocol-v5/runner-card.md`.
**Depends on:** `implementation-v5-experiment-local-candidate-draft-codex.md`

## Purpose

Test whether the runner card alone can support a first session without turning
the exchange into taxonomy or intake.

## VALIDATION

### Replay Setup

Starting surface:

```text
candidate-protocol-v5/runner-card.md
```

Human prompt:

```text
We have a candidate protocol draft. I do not know whether this needs quick
guidance, RCD placement, or escalation before we test it.
```

### Replay Trace

The runner checks pressure first. No explicit stop, hidden context, public
claim pressure, or high-stakes boundary is supplied.

The runner chooses `v5_two_axis_calibration` because both candidate behavior
and developmental/evidence conditions are live.

Runner asks one bounded question:

```text
What should stay protected while we decide whether this remains light replay
work or needs escalation?
```

### Returnable Record

```yaml
mode: first_session_waiting
claim_ceiling: placement question asked, not resolved readiness
state_summary: candidate draft needs placement between light replay, RCD condition work, and escalation; one protection question was asked
foreground_axis: two_axis
execution_route: v5_two_axis_calibration
route_reason: both candidate surface behavior and evidence conditions are live
next_allowed_action: preserve_only
```

### Checks

- started from runner card alone: yes
- one active route selected: yes
- at most one question asked: yes
- `ask_one` consumed after asking: yes
- post-question state uses `preserve_only`: yes
- no intake form required: yes
- evidence type: low-context agent replay

### Result

- returnability result: positive
- validation polarity: positive
- verdict:
  - first-session replay passes under experiment ceiling
  - no repair required before broader replay
