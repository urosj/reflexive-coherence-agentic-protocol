# Validation: V5 Experiment Protocol Packet

**Agent:** invariant-math
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Invariant-math validation of the experiment-local `v5` packet proposal
**Depends on:** `proposal-v5-experiment-protocol-packet-codex.md`

## Purpose

Check whether the packet preserves route/action invariants, the closed
`next_allowed_action` enum, route precedence, timing rule, and four-field
record floor without internal inconsistency.

## VALIDATION

- what was checked:
  - guide card order
  - first usable loop
  - route set and route precedence
  - record floor and triggered fields
  - timing rule
  - repetition guard
  - minimal examples
- how it was checked:
  - invariant review of route/action order and example records
- observed effect on coherence:
  - positive: route choice precedes questioning
  - positive: `next_allowed_action` is read before action
  - positive: stop/refusal/closure, hidden-context, and pressure precede light
    continuation
  - positive: examples stay within declared route and action vocabularies
- observed effect on returnability:
  - positive: every example preserves the four-field floor
  - positive: post-question waiting correctly consumes `ask_one` into
    `preserve_only`
  - positive: the timing rule prevents repeated-question drift
- observed fit or mismatch:
  - fit: no enum, route, timing, or record-floor mismatch found
  - no required repair from this lens
- returnability result: positive
- validation polarity: positive
- verdict:
  - acceptable as experiment-local packet for validating candidate `v5` shape
  - not accepted as final `v5`, selector guidance, or `protocols/v5` promotion
