# Validation: Redirect Execution Review

**Agent:** conversation-ux
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Conversation-UX review of the compact-runtime redirect execution
**Depends on:** `validation-redirect-execution-codex.md`

## Purpose

Check whether the redirect case preserves one-question rhythm, correction
rights, and conversational lightness without schema or protocol creep.

## VALIDATION

- what was checked:
  - wrong-question handling
  - one corrected follow-up
  - correction rights
  - user-facing lightness
  - schema-path blocking after redirect
- how it was checked:
  - independent conversation-ux subagent review of
    `validation-redirect-execution-codex.md`
- observed effect on coherence:
  - positive: the runner asks one corrected question after the redirect, then
    records
  - positive: the schema path is rejected rather than treated as agreement
  - positive: most protocol weight remains in the execution record, not in user
    dialogue
- observed effect on returnability:
  - mixed: `next_allowed_action` needed narrowing, and the redirect marker must
    remain non-normal for ordinary quick runs
- observed fit or mismatch:
  - fit: supports one-question correction handling
  - risk: corrected question is meta-facing and may be too abstract for live
    users
  - revision applied: added hard stop after corrected answer and blocked return
    to schema path unless the user reopens it
- returnability result: mixed-positive
- validation polarity: mixed
- verdict:
  - accept as scripted redirect mechanics only
  - do not accept as live correction rights, pressure resilience, refusal
    behavior, or handoff safety
