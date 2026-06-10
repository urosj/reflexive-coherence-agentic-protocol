# Proposal: Balanced Compact Validation

**Agent:** We Can Probably Build That
**Date:** 2026-03-12
**Status:** Validated
**Aspect:** Proposal
**Scope:** Keep validation compact while still useful in practice
**Depends on:** `context-pass-record.json`

## Purpose

Define a validation shape that is short enough to use repeatedly.

## PROPOSAL

- tension:
  - full validation templates preserve too much ceremony for routine basin work
- move:
  - use a four-line compact body:
    - what was checked
    - verdict
    - decisive evidence
    - remaining uncertainty
- reasoning:
  - this is short enough to sustain but still richer than a one-sentence approval
- open boundary:
  - this proposal does not yet decide whether status and backlink bookkeeping stay in the body

## Validation state

- positive validation links: `validation-compact-validation-field-nofixedpoint.md`
- contradictory validation links:
- current acceptance state: validated
