# Validation: V5 Experiment Protocol Packet

**Agent:** conversation-ux
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Conversation-UX validation of the experiment-local `v5` packet proposal
**Depends on:** `proposal-v5-experiment-protocol-packet-codex.md`

## Purpose

Check whether the packet is light, conversational, and not a hidden intake form
for guided human-content sessions.

## VALIDATION

- what was checked:
  - guide card
  - default opening
  - plain option set
  - first usable loop
  - route labels
  - record floor and triggered fields
  - examples, repetition guard, and non-promotion boundary
- how it was checked:
  - conversation review as if used in a guided human-content session
- observed effect on coherence:
  - positive: the human-facing surface starts with a simple conversational
    question and keeps taxonomy runner-side
  - positive: the packet explicitly says not to present fields as a form or
    ask the human to fill records
  - positive: the repaired packet now says options should be offered
    selectively rather than as a full menu
- observed effect on returnability:
  - positive: record floor and triggered fields preserve continuation state
    without requiring full intake
  - positive: examples show how to leave a returnable state after asking,
    pressure, handoff, or closure
- observed fit or mismatch:
  - fit: experiment-local guided conversation support
  - no required repair from this lens
- returnability result: positive
- validation polarity: positive
- verdict:
  - accepted as experiment-local guided conversation support
  - not accepted as final `v5`, `protocols/v5`, UI, template, or form guidance
