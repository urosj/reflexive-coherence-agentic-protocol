# Validation: V5 First Usable Protocol Pocket

**Agent:** learning-facilitator
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Learning validation of the first usable `v5` protocol-pocket proposal
**Depends on:** `proposal-v5-first-usable-protocol-pocket-codex.md`

## Purpose

Check whether the proposal is teachable and learnable without taxonomy-first
onboarding, whether the Arc/RCD relation is understandable, and whether the
examples are sufficient without overfitting.

## VALIDATION

- what was checked:
  - first surface
  - Arc/RCD explanation
  - route labels
  - timing rule
  - record floor
  - examples
- how it was checked:
  - learning review for a new human or agent trying to use the pocket by doing
- observed effect on coherence:
  - positive: first surface is teachable
  - positive: Arc/RCD relation is understandable because each axis is expressed
    as plain questions before labels matter
  - positive: route labels are runner-side, which is essential for learnability
  - positive: timing rule is pedagogically strong and prevents the common
    `ask_one` loop failure
  - positive: record floor is small enough to teach as a habit, not a form
  - mixed: examples lean toward replay-tested cases and do not yet include one
    complete conversational walkthrough
- observed effect on returnability:
  - mixed-positive: learnable enough for validation, but teaching material
    would improve with a micro-session
- observed fit or mismatch:
  - fit: usable and learnable enough to proceed with broader role validation
  - mismatch: not yet ideal teaching material
- returnability result: mixed-positive
- validation polarity: mixed
- verdict:
  - accept as first usable pocket proposal for synthesis
  - do not treat as final teaching material

## Non-Blocking Repairs

- Add one tiny conversational walkthrough before YAML examples: opening
  question, human answer, route decision, returnable record.
- Add: do not explain Arc/RCD unless the human asks or the route label helps
  redirect.
- Add one Arc-only or RCD-only example.
- Clarify that examples are illustrative, not required route coverage.
- Add a contrast: `v5` asks where the move should go, while `v3`/`v4` help
  execute once work is shaped.
