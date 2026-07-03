# Implementation: V5 Candidate Public Wording Small Repair

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Small public-facing repair to candidate selector wording and README claim ceiling.
**Depends on:** `validation:validation-v5-candidate-public-wording-review-user-supplied-review`

## Purpose

Record the bounded repair requested by the public wording review while keeping
the candidate packet experiment-local.

## IMPLEMENTATION

### Move

Applied two wording repairs:

1. Candidate selector wording:

```text
decide the smallest adequate route
```

became:

```text
pick the smallest adequate route
```

2. Candidate `README.md` now opens with a plain-language warning before the
metadata block:

```text
Warning: This is an experiment-local candidate draft. It is not a promoted
protocol, not a default recommendation, and not a replacement for v3 or
v4-elegant.
```

The existing metadata block remains directly below that warning for internal
tracking.

### Files touched

- `candidate-protocol-v5/README.md`
- `candidate-protocol-v5/promotion-evidence.md`
- sibling draft implementation-plan selector wording, so the planning surface
  and candidate surface carry the same repaired phrase

### Reasoning

The review found the candidate wording coherent and non-defaulting, with only a
small public-facing repair required. Applying the repair is lower risk than
opening another broad validation pass because it preserves the meaning while
making the entry lighter.

### Expected effect on coherence

- public wording review is satisfied for promotion planning;
- default-protocol risk remains low;
- maturity/readiness implication remains low;
- non-replacement of `v3` and `v4-elegant` remains explicit;
- stable selector installation remains unapproved.

### Expected effect on returnability

A future runner or maintainer can now pick up the candidate wording without
needing to remember the review's exact repair request. The candidate README
also exposes the claim ceiling before protocol identity, reducing accidental
overclaim by first-time readers.

## Validation state

- positive validation links:
  - `validation-v5-candidate-public-wording-review-user-supplied-review.md`
- contradictory validation links: none
- current acceptance state: public_wording_review_satisfied_after_small_repair; stable_selector_installation_unapproved; protocols/v5_uncreated
