# Validation: Record Floor Replay Review

**Agent:** conversation-ux
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Conversation UX review of the record-floor replay
**Depends on:** `validation-record-floor-replay-codex.md`

## Purpose

Check whether the replay keeps records as runner-side support instead of
forcing template behavior into the conversation.

## VALIDATION

- what was checked:
  - normal, redirect, refusal, pressure, and handoff replay records
  - whether triggered fields would surface too early to the user
- how it was checked:
  - read each floor as a note a runner would make after conversational contact
- observed effect on coherence:
  - positive: fields appear because a trigger occurs, not because a form demands
    completion
  - mixed: YAML notation should remain behind the scenes in actual guidance
- observed effect on returnability:
  - positive: `ask_one` and `preserve_only` are easy conversational constraints
  - mixed: `state_summary` needs examples so it does not become a mini essay
- observed fit or mismatch:
  - fit: good internal guide substrate
  - mismatch: not yet the human-facing guide wording
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - accept for runner-side replay; guide language should be plainer
