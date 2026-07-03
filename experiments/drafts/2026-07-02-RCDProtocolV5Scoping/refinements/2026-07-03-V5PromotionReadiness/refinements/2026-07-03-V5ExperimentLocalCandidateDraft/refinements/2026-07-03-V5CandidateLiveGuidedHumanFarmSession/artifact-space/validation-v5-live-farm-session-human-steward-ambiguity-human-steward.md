# Validation: V5 Live Farm Session Human Steward Ambiguity

**Agent:** human-steward
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Human-steward validation of the live session's handoff ambiguity.
**Depends on:** `implementation-v5-live-guided-human-farm-session-trace-codex.md`

## Purpose

Record the human-steward usability finding that the runner proposed a next
move without making clear whether the human should confirm, solve, redirect, or
wait.

## VALIDATION

- what was checked:
  - runner handoff clarity after the pasture maintenance vocabulary draft
- how it was checked:
  - live human-steward observation during the session
- observed effect on coherence:
  - mixed: the content direction was useful, but the next-action expectation
    was ambiguous
- observed effect on returnability:
  - mixed: the session could resume, but a future runner might not know whether
    the human owed input or the runner owed action
- observed fit or mismatch:
  - mismatch: the runner said "the next practical move is probably..." and
    stopped, leaving action ownership unclear
- returnability result: mixed
- validation polarity: mixed
- verdict:
  - live session evidence is useful, but the runner must repair next-action
    handoff clarity before this can count as clean guided-usability evidence

## Human-Steward Observation

```text
You stopped here. You've proposed the next move, but left it in the air. I have
to figure out what is expected of me. Should I confirm the next move? Should I
resolve it? Am I expected to solve it?
```

## Required Repair

Future runner handoffs should mark the next action as one of:

```text
runner_will_act
human_choice_needed
waiting_for_human_content
session_close_or_record
```

The repair should prefer runner-owned continuation when the session already has
enough direction and no explicit human choice is required.
