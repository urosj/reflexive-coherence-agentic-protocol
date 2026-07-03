# Validation: V5 First Usable Protocol Pocket

**Agent:** conversation-ux
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Conversation-UX validation of the first usable `v5` protocol-pocket proposal
**Depends on:** `proposal-v5-first-usable-protocol-pocket-codex.md`

## Purpose

Check whether the proposal remains conversational, avoids hidden intake, keeps
taxonomy runner-side, and is usable in a human-guided session.

## VALIDATION

- what was checked:
  - default opening
  - guide card
  - exposed options
  - route-label visibility
  - triggered fields
  - timing rule
  - first usable loop
- how it was checked:
  - conversation review of the proposal as if used in a guided human-content
    session
- observed effect on coherence:
  - positive: entry point remains plain and usable
  - positive: proposal explicitly says not to teach Arc, RCD, `v5`, `v3`, or
    `v4` taxonomy up front
  - positive: route labels and triggered fields are kept runner-side unless
    exposing them helps the human redirect
  - positive: "not a checklist" guard is strong
  - positive: timing rule repairs the prior `ask_one` loop risk
  - mixed: "Ask one placement-revealing question" in the first usable loop can
    read as mandatory intake
- observed effect on returnability:
  - mixed-positive: returnability improves without forcing a form, but direct
    human-facing use needs one wording repair
- observed fit or mismatch:
  - fit: acceptable as first usable protocol-pocket proposal for validation
  - mismatch: not yet stable as direct human-facing guide text
- returnability result: mixed-positive
- validation polarity: mixed
- verdict:
  - accept for first usable pocket validation under experiment ceiling
  - repair loop wording before treating it as stable human-facing guidance

## Required Repair Before Stable Guidance

- Change the loop from mandatory questioning to "ask at most one
  placement-revealing question when needed."
- Add that if the human already supplied enough direction, the runner should
  summarize and route lightly rather than ask the default question.

## Non-Blocking Repairs

- Make route precedence and record fields explicitly runner discipline, not
  text to show the human.
- Add one short human-guided example where the agent asks naturally and records
  route/fields invisibly.
- Soften exposed options such as "clarify what appeared" if they become direct
  UI or script text.
