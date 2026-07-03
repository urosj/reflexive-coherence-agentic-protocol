# Validation: V5 Experiment Protocol Packet

**Agent:** operating-viability
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Operating-viability validation of the experiment-local `v5` packet proposal
**Depends on:** `proposal-v5-experiment-protocol-packet-codex.md`

## Purpose

Check whether agents or humans can use the packet without skipping it as too
heavy, and whether it makes operational next moves clear.

## VALIDATION

- what was checked:
  - guide card
  - first usable loop
  - route precedence
  - record floor
  - timing rule
  - examples
  - repetition guard
  - claim ceiling
- how it was checked:
  - operating review for practical first-use viability
- observed effect on coherence:
  - positive: the packet gives a clear operating sequence:
    start light, check pressure and boundaries, choose the smallest route,
    read `next_allowed_action`, ask only when permitted, record the smallest
    returnable state, then stop, hand off, continue, park, or escalate
  - positive: the guide card is the first surface and the rest is explicitly
    runner-side reference rather than intake
- observed effect on returnability:
  - positive: four-field floor plus triggered fields make handoff and re-entry
    practical without forcing a full basin
  - positive: examples clarify quick guidance, consumed questioning, pressure
    escalation, two-axis calibration, handoff, and closure
- observed fit or mismatch:
  - fit: operationally usable under experiment ceiling
  - no required repair from this lens
- returnability result: positive
- validation polarity: positive
- verdict:
  - accepted as experiment-local protocol packet suitable for validation and
    replay
  - not accepted as final `v5`, `protocols/v5`, selector guidance, final
    schema, UI, or template guidance
