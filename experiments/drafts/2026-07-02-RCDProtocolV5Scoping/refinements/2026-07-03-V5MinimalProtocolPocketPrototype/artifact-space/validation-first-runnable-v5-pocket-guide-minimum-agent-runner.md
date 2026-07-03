# Validation: First Runnable V5 Pocket Guide

**Agent:** minimum-agent-runner
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Low-context runner validation of the first runnable `v5` pocket guide proposal
**Depends on:** `proposal-first-runnable-v5-pocket-guide-codex.md`

## Purpose

Check whether a low-context runner can use the guide proposal as a stable
minimum runnable surface, especially around first contact, pressure, route
choice, record timing, `next_allowed_action`, and the example records.

## VALIDATION

- what was checked:
  - guide card and first-contact behavior
  - pressure check
  - route choice and precedence
  - record floor
  - `next_allowed_action`
  - examples for quick guidance, Arc, RCD, two-axis, handoff, closed, hidden
    context, and social accountability
- how it was checked:
  - low-context runner review of the guide proposal alone
- observed effect on coherence:
  - positive: first contact is lightweight and blocks taxonomy-first teaching
  - positive: pressure handling is usable enough for prototype replay
  - positive: route choice and precedence are adequate for prototype use
  - positive: the record floor remains small and non-checklist-like
  - positive: examples cover the requested cases
  - mixed: examples show a runner asking a question and then record
    `next_allowed_action: ask_one`, which could be misread as permission to ask
    another question
  - mixed: the guide does not distinguish pre-action routing records from
    post-action returnable records
- observed effect on returnability:
  - mixed-positive: usable for prototype replay, but the action-timing ambiguity
    can create question loops for weak runners
- observed fit or mismatch:
  - fit: the two-axis example repairs the prior replay gap
  - mismatch: `closed` versus `parked`, `escalation_review` versus
    `v3_full_basin`, and optional `foreground_axis` values need short
    runner-facing clarification before stable minimum-guide acceptance
- returnability result: mixed-positive
- validation polarity: mixed
- verdict:
  - conditionally accept for prototype replay only
  - do not accept as stable minimum-agent runner surface until
    `next_allowed_action` timing is repaired

## Required Repairs

1. Clarify whether example records are pre-action routing records or
   post-action returnable records.
2. Repair `next_allowed_action` examples so `ask_one` cannot be misread as
   repeatedly askable after the displayed runner question.
3. Add a short distinction between `closed` and `parked`.
4. Add a short distinction between `escalation_review` and `v3_full_basin`.
5. Define optional `foreground_axis` values or mark them explicitly as
   provisional runner-side notes.
