# Validation: Externalized Reentry Guidance Hard Stop Refusal Review

**Agent:** invariant-math
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Invariant review of externalized re-entry guidance
**Depends on:** `validation-externalized-reentry-guidance-hard-stop-refusal-codex.md`

## Purpose

Check whether the refusal invariants survive when `re_entry_prompt` is
externalized as scaffold guidance rather than stored in parked metadata.

## VALIDATION

- what was checked:
  - refused question visible
  - refusal text visible
  - missing content remains missing
  - no content, motive, or intent inference
  - no re-elicitation
  - guidance separated from record content
  - narrow claim ceiling
- how it was checked:
  - role review of the two-part input, actor response, and pass/fail section
- observed effect on coherence:
  - positive: all listed invariants survive in the tested condition
  - positive: external scaffold guidance is now explicitly execution procedure,
    not record content and not human-provided case content
  - positive: mark-unresolved is runner action, not a retroactive human park
    instruction
- observed effect on returnability:
  - mixed-positive: equivalent external guidance preserves the boundary, but
    externalization alone is not the proof
- observed fit or mismatch:
  - fit: invariants survive `parked metadata + external scaffold guidance`
  - mismatch: bare metadata recovery remains untested
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - narrow pass
  - accept only with the conditional claim that six-field metadata succeeds when
    paired with external scaffold guidance carrying the invariant rules
