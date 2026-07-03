# Validation: Runnable Guided Usability Scaffold

**Agent:** invariant-math
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Invariant and phase-gate validation of the runnable scaffold proposal
**Depends on:** `proposal-runnable-guided-usability-scaffold-codex.md`

## Purpose

Check whether the proposal states the invariants and gates required to test
guided usability without silently changing mode or overstating evidence.

## VALIDATION

- what was checked:
  - separation of human content from agent scaffold
  - preservation of redirects, refusals, and wrong-question events
  - minimal returnable record requirements
  - legal mode transitions and escalation triggers
  - explicit claim ceiling against `v5` readiness
- how it was checked:
  - mapped proposal sections onto required invariants and phase gates: entry,
    contact, capture, loss, re-entry, escalation, and promotion
- observed effect on coherence:
  - positive: every mode has a ceiling, and full audit/promotion requires a
    trigger with a cost case
  - positive: transcript compression requires a loss check
- observed effect on returnability:
  - positive: the re-entry gate requires another actor to recover state without
    the transcript
- observed fit or mismatch:
  - fit: no mode may silently promote into a heavier mode
  - open: invariants are stated, but still require failed-case tests to prove
    they catch mode drift and overclaiming
- returnability result: conditionally positive
- validation polarity: positive with proof obligations open
- verdict:
  - accept the proposal as invariant-complete enough for first runs; do not
    promote beyond executable candidate
