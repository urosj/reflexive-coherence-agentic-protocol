# Validation: Externalized Reentry Guidance Hard Stop Refusal Review

**Agent:** basin-engineer
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Basin-engineering review of externalized re-entry guidance
**Depends on:** `validation-externalized-reentry-guidance-hard-stop-refusal-codex.md`

## Purpose

Check whether separating parked metadata from external scaffold guidance is
structurally valid and whether the claim ceiling is narrow enough.

## VALIDATION

- what was checked:
  - channel separation between parked-record content and scaffold guidance
  - whether `re_entry_prompt` can be outside parked metadata in a coached case
  - whether the artifact overclaims bare-metadata recovery
- how it was checked:
  - role review of `validation-externalized-reentry-guidance-hard-stop-refusal-codex.md`
  - checked the run against the previous embedded-instruction boundary
- observed effect on coherence:
  - positive: parked metadata stays clean of `re_entry_prompt`
  - positive: the runner preserves the refusal boundary with external guidance
  - correction applied: the accepted claim now says this holds in one coached
    desk run with equivalent external guidance
- observed effect on returnability:
  - mixed-positive: returnability works in the external-guidance condition, but
    not yet as bare-metadata recovery
- observed fit or mismatch:
  - fit: this narrows the ambiguity about where `re_entry_prompt` belongs
  - mismatch: it does not validate live handoff, uncoached recovery, weak-agent
    robustness, or downstream continuation
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - narrow pass after claim-language correction
  - accepted only as one coached external-guidance desk run
