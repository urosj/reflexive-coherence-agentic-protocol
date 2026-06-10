# Validation: Activation Order Retrospective

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate the branch-level process error introduced when the research-domain child was activated into split-mode implementation before the normal proposal-validation-interpretation gate.
**Depends on:** `proposal-v0-3-research-domain-test-qingxu.md`, `implementation-research-domain-first-comparison-pass-qingxu.md`

## Purpose

Record the protocol miss explicitly so the branch does not drift into treating pilot activity as semantically accepted implementation state.

## VALIDATION

- what was checked:
  - whether the research-domain child followed the normal proposal-validation-interpretation-implementation cycle
  - whether the recorded implementation should count as accepted continuation or only as pilot evidence
  - whether the branch can be repaired without discarding the live split-mode work
- how it was checked:
  - compared the child sequence against the normal basin discipline
  - checked the actual child state:
    - proposal recorded
    - no domain validations yet
    - no interpretation yet
    - implementation already recorded and weighted
- observed effect on coherence:
  - the branch was activated as if the experiment design itself were enough domain-local validation
  - that bypassed the normal semantic gate for this domain
  - the implementation work is still useful, but it cannot yet count as accepted implementation closure
- observed effect on returnability:
  - the branch still preserves the exact sequence, so later readers can see both the mistake and the repair
  - if left uncorrected, later readers would over-read the branch as already having cleared the usual domain-local gate
- observed fit or mismatch:
  - fit:
    - the split-mode work itself is still useful as pilot evidence
  - mismatch:
    - the branch summary advanced too far relative to its semantic state
- returnability result: positive after repair
- validation polarity: mixed-positive
- verdict:
  - do not delete the implementation pass
  - do not treat it as normal accepted implementation state
  - reframe it as pilot evidence recorded ahead of validation
  - reset the child summary so the next proper move is domain-specific proposal validation
