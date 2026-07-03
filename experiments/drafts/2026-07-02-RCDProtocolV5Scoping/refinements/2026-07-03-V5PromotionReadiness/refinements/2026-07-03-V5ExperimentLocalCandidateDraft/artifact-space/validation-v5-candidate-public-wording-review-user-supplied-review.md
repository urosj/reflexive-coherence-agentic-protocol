# Validation: V5 Candidate Public Wording Review

**Agent:** user-supplied-review
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Public-facing clarity review of the candidate selector wording and README claim ceiling.
**Depends on:** `implementation:implementation-v5-experiment-local-candidate-draft-codex`, `interpretation:interpretation-v5-candidate-validation-replay-synthesis-consensus-steward`

## Purpose

Record the supplied public wording review for the candidate selector wording and
README claim ceiling. This review targets the remaining promotion-readiness
question of whether candidate wording makes `v5` look default, mature, or
replacement-like.

## VALIDATION

### What was checked

- candidate selector wording;
- candidate `README.md` claim ceiling;
- default-protocol risk;
- maturity/readiness implication;
- non-replacement of `v3` and `v4-elegant`;
- Gate F public-evidence/institutional-claim ceiling;
- Gate G selector-entry non-defaulting behavior.

### Selector wording result

Reviewed wording:

```text
Use v5 when the next task is not yet execution, but placement: start light,
notice pressure, decide the smallest adequate route, and leave a returnable
state without overclaiming.
```

Findings:

- clarity: high;
- default-protocol risk: low;
- maturity implication: low;
- non-replacement risk: low.

Verdict:

```text
accepted_for_public_selector_review
```

Small repair requested:

```text
decide -> pick
```

The reason is that `pick` better matches the lightweight `start light` posture.

### README claim ceiling result

Reviewed ceiling:

```text
Status: experiment-local candidate draft
Claim ceiling: draft surface for validation and replay only
Not: promoted protocol, selector guidance, default recommendation, final schema,
public-evidence machinery, or replacement for v3 or v4-elegant
```

Findings:

- default-protocol risk: none;
- maturity implication: none;
- clarity: precise but slightly dense for first public contact.

Verdict:

```text
accepted_after_small_public_facing_repair
```

Small repair requested:

```text
Add a plain-language warning line at the very top of the README before metadata.
```

### Gate cross-check

The review marks these as satisfied for public wording review:

- Gate F claim ceiling and non-maturity wording;
- Gate F non-replacement;
- Gate G selector non-defaulting.

### What this does not prove

This review does not:

- approve stable selector installation;
- authorize `protocols/v5` creation;
- assign maintenance/drift ownership;
- remove the need for a final implementation-authorization decision.

The review states that it does not itself satisfy the
`human_maintainer_review` gate. That gate is tracked separately in the draft
specification/implementation-plan line; this artifact only records public
wording review.

### Validation state

- returnability result: repaired wording is explicit and easy to carry forward
- validation polarity: mixed-positive
- verdict: accepted_after_small_public_facing_repair
