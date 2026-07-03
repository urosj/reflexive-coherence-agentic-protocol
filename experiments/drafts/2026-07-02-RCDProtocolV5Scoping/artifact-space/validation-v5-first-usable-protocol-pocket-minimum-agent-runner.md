# Validation: V5 First Usable Protocol Pocket

**Agent:** minimum-agent-runner
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Low-context runner validation of the first usable `v5` protocol-pocket proposal
**Depends on:** `proposal-v5-first-usable-protocol-pocket-codex.md`

## Purpose

Check whether a low-context runner can execute the first usable loop, route
choice, record floor, timing rule, and `next_allowed_action` without question
loops, mandatory intake, or taxonomy-first behavior.

## VALIDATION

- what was checked:
  - first usable loop
  - route set and route meanings
  - route precedence
  - four-field record floor
  - timing rule
  - triggered fields
  - taxonomy exposure
- how it was checked:
  - low-context runner replay of the proposal as the only instruction surface
- observed effect on coherence:
  - positive: taxonomy-first behavior is well avoided
  - positive: route labels stay runner-side
  - positive: default opening is human-readable
  - positive: route set and route meanings are clear enough
  - positive: four-field record floor is small and executable
  - positive: timing rule fixes the earlier `ask_one` loop problem
  - positive: triggered fields are framed as not-a-checklist
  - mixed: first usable loop conflicts with precedence because it tells the
    runner to ask a placement-revealing question before route choice and before
    obeying `next_allowed_action`
- observed effect on returnability:
  - mixed: route and record surfaces are returnable, but weak runners may ask
    when they should preserve, close, or escalate
- observed fit or mismatch:
  - fit: underlying route design and record floor are close
  - blocking mismatch for stable low-context runnable guidance: loop-order
    wording places the question before the stop/pressure/action gate
- returnability result: mixed
- validation polarity: mixed
- verdict:
  - not stable as low-context runnable guidance until loop-order wording is
    repaired
  - acceptable as a proposal ready for synthesis because the required repair is
    narrow and does not require route, enum, or record-floor redesign

## Required Repair Before Stable Low-Context Guidance

- Change loop step 3 to: `Ask at most one placement-revealing question when
  precedence and next_allowed_action permit.`
- Add: if the human already provided enough direction, do not ask; summarize
  and route lightly.
- Add a post-question mini-example where `ask_one` is consumed and the
  returnable record uses `preserve_only` while waiting for the human.
- Add a shortcut before precedence: stop/hidden/pressure first; shaped
  continuation second; Arc/RCD/two-axis only if placement remains live; quick
  guidance otherwise.
