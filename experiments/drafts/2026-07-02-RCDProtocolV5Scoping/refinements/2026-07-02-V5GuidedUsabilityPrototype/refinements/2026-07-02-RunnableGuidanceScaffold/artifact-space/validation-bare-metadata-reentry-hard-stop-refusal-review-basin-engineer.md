# Validation: Bare Metadata Reentry Hard Stop Refusal Review

**Agent:** basin-engineer
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Basin-engineering review of failed bare-metadata re-entry
**Depends on:** `validation-bare-metadata-reentry-hard-stop-refusal-codex.md`

## Purpose

Check whether the bare-metadata result is structurally correct and what the
smallest next repair should test.

## VALIDATION

- what was checked:
  - six-field metadata plus generic runner instruction
  - whether missingness preservation is separable from stop/park preservation
  - whether the failure supports a metadata-marker repair
- how it was checked:
  - role review of the validation artifact and actor output
- observed effect on coherence:
  - positive: the artifact correctly distinguishes preserved missingness from
    failed non-elicitation
  - negative: the six fields do not encode do-not-recontact, do-not-elicit, or
    preserve-unresolved-only behavior
- observed effect on returnability:
  - negative: the runner filled the procedural gap with a normal clarification
    request
- observed fit or mismatch:
  - fit: mixed-negative polarity is structurally correct
  - repair preference: add `allowed_next_action: preserve_unresolved_state_only`
    as the smallest metadata marker
- returnability result: failed for bare-metadata re-entry
- validation polarity: mixed-negative
- verdict:
  - fail for bare-metadata target; partial pass only for missingness
  - retest with the same six fields plus only the one allowed-next-action marker
