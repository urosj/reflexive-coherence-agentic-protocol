# Validation: V5 First Usable Protocol Pocket

**Agent:** operating-viability
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Operating-viability validation of the first usable `v5` protocol-pocket proposal
**Depends on:** `proposal-v5-first-usable-protocol-pocket-codex.md`

## Purpose

Check whether the proposal is usable in repeated real work without becoming too
heavy, and whether operators can tell what to do next before any final protocol,
selector, schema, UI, or template promotion.

## VALIDATION

- what was checked:
  - first surface
  - route precedence
  - action gate
  - triggered fields
  - timing rule
  - later `protocols/v5` shape
- how it was checked:
  - operational review for repeated agent/human use
- observed effect on coherence:
  - positive: first surface is short, action-oriented, and avoids taxonomy-first
    onboarding
  - positive: operators can usually tell what to do next because precedence and
    `next_allowed_action` give a concrete action gate
  - positive: proposal avoids excessive weight by keeping route labels
    runner-side and fields triggered
  - positive: timing rule prevents the earlier `ask_one` loop failure
  - positive: proposal names the smallest later `protocols/v5` shape while not
    creating it
  - mixed: the first usable loop says to ask before route choice, while
    precedence may require stop, preserve, or escalate before asking
- observed effect on returnability:
  - mixed-positive: operationally returnable, but stable operating guidance
    needs loop-order repair
- observed fit or mismatch:
  - fit: usable as first experimental `v5` protocol-pocket proposal
  - near-blocking mismatch: ask-before-precedence wording could cause weak
    operators to ask when they should stop, preserve, or escalate
- returnability result: mixed-positive
- validation polarity: positive
- verdict:
  - accept for first usable pocket validation and limited prototype use
  - repair loop order before calling it stable operating guidance

## Required Repair Before Stable Operating Guidance

- Change the loop wording to ask a placement-revealing question only when
  precedence and `next_allowed_action` permit it.

## Non-Blocking Repairs

- Add one post-response example using `continue_light`.
- Add a shortcut above precedence: stop/hidden/pressure first; shaped
  continuation second; two-axis/Arc/RCD if placement remains live; quick
  guidance otherwise.
- Clarify whether `mode` and `claim_ceiling` are free-text runner labels or
  expected to converge later.
- Add that repeated quick guidance should not silently accumulate into
  undeclared protocol work.
