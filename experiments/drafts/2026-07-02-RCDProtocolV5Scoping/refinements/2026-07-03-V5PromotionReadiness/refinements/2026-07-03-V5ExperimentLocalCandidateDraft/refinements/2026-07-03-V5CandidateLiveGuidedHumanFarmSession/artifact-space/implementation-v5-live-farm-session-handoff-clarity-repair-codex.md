# Implementation: V5 Live Farm Session Handoff Clarity Repair

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Handoff-clarity repair for the live farm session ambiguity.
**Depends on:** `validation-v5-live-farm-session-human-steward-ambiguity-human-steward.md`

## Purpose

Define and apply a small runner-side repair for the live session's ambiguous
next move.

## IMPLEMENTATION

### Repair Rule

When a runner ends a guided-session turn with a next move, it must make action
ownership explicit:

```text
runner_will_act
human_choice_needed
waiting_for_human_content
session_close_or_record
```

### Failed Form

```text
The next practical move is probably to sketch the first patch-role vocabulary
and record template...
```

Failure: the phrase proposes direction but does not say who acts next.

### Repaired Forms

Runner-owned continuation:

```text
runner_will_act: I will draft the first patch-role vocabulary now. No input is
needed unless you want to redirect.
```

Human content needed:

```text
waiting_for_human_content: Pick one real pasture patch and describe its current
state in ordinary words. I will convert it into a patch-role record and
proposed intervention.
```

Human choice needed:

```text
human_choice_needed: Tell me whether to record this session now or continue
with one more concrete patch application.
```

Session close/record:

```text
session_close_or_record: I will record the session as live guided-human trace
evidence with the handoff ambiguity and repair noted. No further farm content
is needed for this evidence artifact.
```

### Applied Repair In This Basin

The current basin now treats the next action as:

```text
human_choice_needed
```

The only human choice still needed to fully close the repair is whether the
explicit label now makes the handoff clear enough. If yes, the mixed result can
be recorded as repaired. If no, the handoff rule needs another adjustment.

### Expected Effect

- move:
  - ambiguous next-move suggestions are converted into explicit action-owner
    labels
- reasoning:
  - guided usability fails if the human must infer whether to act, approve, or
    wait
- expected effect on coherence:
  - strengthens the candidate guide's "obey `next_allowed_action`" behavior by
    making action ownership visible
- expected effect on returnability:
  - future runners can resume from a clear next action instead of interpreting
    a dangling recommendation

## Validation state

- positive validation links:
  - `validation-v5-live-farm-session-handoff-repair-confirmation-human-steward.md`
- contradictory validation links:
  - none
- current acceptance state: repair accepted for this session by human-steward
  confirmation
