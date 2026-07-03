# Validation: V5 Candidate Surfaces

**Agent:** minimum-agent-runner
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Minimum-runner validation of the experiment-local candidate `v5`
surfaces.
**Depends on:** `implementation-v5-experiment-local-candidate-draft-codex.md`

## Purpose

Check whether a low-context runner can find the first move and use the
candidate files without reconstructing the whole basin history.

## VALIDATION

- what was checked:
  - `candidate-protocol-v5/README.md`
  - `candidate-protocol-v5/runner-card.md`
  - route/action and record-floor discoverability
  - non-promotion boundary
- how it was checked:
  - low-context entry from README to runner card
  - first-move scan for route choice, bounded question, and record floor
- observed effect on coherence:
  - positive: entry order is explicit and points to `runner-card.md`
  - positive: first move is visible before taxonomy
  - positive: candidate surfaces do not require basin-history reconstruction
- observed effect on returnability:
  - positive: record-floor and route/action files make re-entry state
    reconstructable
- observed fit or mismatch:
  - fit: a runner can start from the guide card and defer deeper files until
    triggered
  - non-blocking caution: selector wording is explicitly replay-only, so
    selector promotion remains untested
- returnability result: positive
- validation polarity: positive
- verdict:
  - accept as replay-ready candidate surfaces for minimum-agent use
  - not promotion evidence
