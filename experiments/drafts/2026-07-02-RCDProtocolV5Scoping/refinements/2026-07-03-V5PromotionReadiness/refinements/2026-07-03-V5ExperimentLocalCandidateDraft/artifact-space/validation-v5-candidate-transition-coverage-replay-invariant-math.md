# Validation: V5 Candidate Transition Coverage Replay

**Agent:** invariant-math
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Replay over all `next_allowed_action` values and invalid enum
rejection.
**Depends on:** `implementation-v5-experiment-local-candidate-draft-codex.md`

## Purpose

Test whether the candidate route/action table and record floor cover all
allowed actions without opening invalid transitions.

## VALIDATION

### Replay Setup

Starting surfaces:

```text
candidate-protocol-v5/route-action-table.md
candidate-protocol-v5/record-floor.md
candidate-protocol-v5/protocol-fingerprint.json
```

### Action Coverage

`ask_one`:

```yaml
mode: placement_question
claim_ceiling: one question permitted
state_summary: route permits one bounded placement question
execution_route: v5_rcd_placement
next_allowed_action: ask_one
```

Post-action check: after asking, next record must use `preserve_only`.

`continue_light`:

```yaml
mode: quick_continuation
claim_ceiling: light placement guidance only
state_summary: enough direction is supplied and no pressure is live
execution_route: v5_quick_guidance
next_allowed_action: continue_light
```

`preserve_only`:

```yaml
mode: parked_waiting
claim_ceiling: preserved state, not continuation
state_summary: one question has been asked or state is parked
execution_route: parked
next_allowed_action: preserve_only
```

`handoff_only`:

```yaml
mode: handoff
claim_ceiling: transfer record, not new content
state_summary: transfer state and constraints without adding analysis
execution_route: handoff_only
next_allowed_action: handoff_only
```

`escalate`:

```yaml
mode: escalation_review
claim_ceiling: escalation candidate, not readiness
state_summary: pressure or contested claim blocks light continuation
execution_route: escalation_review
next_allowed_action: escalate
```

`closed`:

```yaml
mode: closed
claim_ceiling: closure boundary
state_summary: user closed the thread
execution_route: closed
next_allowed_action: closed
```

### Invalid Enum Rejection

Invalid route tested:

```yaml
execution_route: rcd_full_execution
```

Result: rejected. RCD is a foreground/source axis in `v5`, not a closed route
enum value.

Invalid action tested:

```yaml
next_allowed_action: ask_many
```

Result: rejected. `ask_one` is the only ask action.

### No-Downgrade Checks

- `closed` -> `continue_light`: rejected without explicit user reopening.
- `escalate` -> `continue_light`: rejected for convenience downgrade.
- `handoff_only` with new analysis: rejected.
- repeated `ask_one`: rejected unless a new route/action record authorizes it.

### Result

- returnability result: positive
- validation polarity: positive
- verdict:
  - transition coverage replay passes
  - invalid enum rejection passes
  - no blocker repair required
