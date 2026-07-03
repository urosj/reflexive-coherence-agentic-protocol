# Validation: V5 Experiment Protocol Packet

**Agent:** learning-facilitator
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Learning-facilitator validation of the experiment-local `v5` packet proposal
**Depends on:** `proposal-v5-experiment-protocol-packet-codex.md`

## Purpose

Check whether a human or agent can learn and apply the packet through use,
whether it supports guided learning without overexplaining taxonomy, and what
small teaching repairs are needed.

## VALIDATION

- what was checked:
  - use-first learning
  - guided human-content sessions
  - runner-side taxonomy
  - conversational entry
  - examples
  - repetition guard
  - returnable records
- how it was checked:
  - learning-path review of how a first user would enter and recover from the
    packet
- observed effect on coherence:
  - positive: guide card first, runner reference second, record only what is
    visible or necessary
  - positive: packet avoids turning the human into a form-filler and keeps
    route labels runner-side unless useful
  - mixed: the original packet explained the machinery better than it
    demonstrated a first guided exchange
- observed effect on returnability:
  - positive: record floor, timing rule, examples, and repetition guard make it
    possible to leave a teachable state behind
  - positive: a later runner can see what was asked, what was preserved, and
    what is permitted next
- observed fit or mismatch:
  - fit: learnable through use under the experiment ceiling
  - required repair before strong guided-learning acceptance: add a tiny
    conversational walkthrough showing one human input, one runner response,
    one bounded question or no-question route, and the resulting record
  - repair applied in proposal: added learn-by-doing note, selective-options
    guard, and tiny guided exchange with returnable record
- returnability result: positive
- validation polarity: mixed
- verdict:
  - acceptable as experiment-local guided-learning packet material after the
    small walkthrough repair
  - not accepted as final `v5`, public protocol text, schema, UI, or template
    guidance
