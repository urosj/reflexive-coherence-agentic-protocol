# Validation: V5 Next Allowed Action Enum

**Agent:** conversation-ux
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Conversation UX validation of the parent next_allowed_action enum proposal
**Depends on:** `proposal-v5-next-allowed-action-enum-codex.md`

## Purpose

Check whether the enum names help a runner decide what to do next without
exposing protocol weight to the user.

## VALIDATION

- what was checked:
  - readability of `ask_one`, `continue_light`, `preserve_only`,
    `handoff_only`, `escalate`, and `closed`
  - one-question limit
  - blocked-refusal and blocked-pressure cases
- how it was checked:
  - conversational review against redirect, hard-stop, pressure, and handoff
    cases
- observed effect on coherence:
  - positive: `ask_one` is clearer than `ask_one_reentry_question`
  - positive: `preserve_only` is easier to remember than
    `preserve_unresolved_state_only`
  - positive: values can stay runner-side and need not be shown to the user
- observed effect on returnability:
  - positive: later runners can see whether asking is allowed
  - mixed: `continue_light` may need examples so it does not become permission
    for a setup sequence
- observed fit or mismatch:
  - fit: lower conversational burden than validation-only labels
  - mismatch: final guide should translate enum values into plain-language
    runner instructions
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - accept as runner-facing enum
  - do not expose as user-facing vocabulary by default
