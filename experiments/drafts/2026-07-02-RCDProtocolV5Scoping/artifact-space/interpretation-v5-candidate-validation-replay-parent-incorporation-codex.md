# Interpretation: V5 Candidate Validation Replay Parent Incorporation

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Root parent incorporation of candidate-surface validation and replay
results from promotion readiness.
**Depends on:** `basin:2026-07-03-V5PromotionReadiness`

## Purpose

Record the latest v5 scoping state after candidate-surface validation and
replay, without promoting `v5`.

## Interpretation

### 1. What changed

The promotion-readiness line now has positive experiment-local validation and
replay over the concrete candidate `v5` file surfaces.

The replay covered:

- selector entry;
- first session from `runner-card.md`;
- boundary behavior;
- pressure behavior;
- transition coverage and invalid enum rejection.

### 2. What this means

The root scoping state is now:

```text
candidate surfaces drafted and replay-positive; still not promotable
```

This is stronger than the previous state because validation no longer relies
only on packet/prototype prose. The candidate files themselves were used as the
starting surfaces.

The result supports:

- continued use of the candidate files as the current experiment-local replay
  surface;
- moving to human/maintainer review, live/external guided-human evidence, or
  public selector/wording review;
- keeping `protocols/v5` uncreated until those gates are met.

### 3. What this does not prove

This incorporation does not prove:

- final `v5` text;
- selector readiness;
- public wording readiness;
- human/maintainer approval;
- live-use reliability;
- public-evidence readiness;
- readiness to create `protocols/v5`.

### 4. Next likely move

Next move should be one of:

- human or maintainer review of the candidate surfaces and claim ceiling;
- externally observed or live guided-human session using the candidate runner
  card;
- selector/public wording review and exact diff plan.

Still do not create `protocols/v5`.
