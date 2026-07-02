# Validation: First Runnable V5 Pocket Guide Repair Replay

**Agent:** minimum-agent-runner
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Low-context replay of the repaired first runnable `v5` pocket guide
**Depends on:** `proposal-first-runnable-v5-pocket-guide-codex.md`

## Purpose

Check whether the repaired guide resolves the prior low-context runner blocker:
record timing and `next_allowed_action: ask_one` could be misread as permission
to ask a second question after the displayed runner question had already been
asked.

## VALIDATION

- what was checked:
  - timing convention for examples
  - `ask_one` consumption after the displayed runner move
  - post-question returnability
  - `closed` versus `parked`
  - `escalation_review` versus `v3_full_basin`
  - hidden-context and social-pressure branches
- how it was checked:
  - treated the repaired guide as the only runner instruction
  - replayed six low-context cases:
    1. quick guidance with `ask_one`
    2. two-axis calibration with `ask_one`
    3. post-question handoff after the question has already been asked
    4. explicit closure
    5. unresolved parked state
    6. pressure/source escalation
- observed effect on coherence:
  - positive: the new timing rule makes the examples readable as pre-action
    routing records paired with the first permitted runner move
  - positive: the displayed `Runner:` line now clearly consumes
    `next_allowed_action`
  - positive: after a question is asked, the guide blocks a second question
    and instructs the runner to preserve the asked question with
    `preserve_only`
  - positive: `closed` and `parked` are distinct enough for first-action
    choice
  - positive: `escalation_review` and `v3_full_basin` are distinct enough for
    first-action choice
  - mixed: `preserve_only` now carries the post-question waiting state; that
    is workable for the prototype, but it should not be confused with a final
    UI or live conversation state model
- observed effect on returnability:
  - positive: a weak runner can now return a state without reopening question
    loops
  - positive: hidden context and closure remain preserved without
    reconstruction
  - positive: parked unresolved state can be preserved without falsely closing
    the thread
- observed fit or mismatch:
  - fit: the repaired guide is usable for narrow low-context replay
  - remaining mismatch: final live-runner guidance may later need a clearer
    human-response waiting convention, but the current enum does not need to
    expand for this prototype
- returnability result: positive
- validation polarity: positive
- verdict:
  - accept the repaired guide for first runnable low-context prototype replay
  - do not promote it as final `v5`, selector guidance, UI state guidance, or
    final schema
