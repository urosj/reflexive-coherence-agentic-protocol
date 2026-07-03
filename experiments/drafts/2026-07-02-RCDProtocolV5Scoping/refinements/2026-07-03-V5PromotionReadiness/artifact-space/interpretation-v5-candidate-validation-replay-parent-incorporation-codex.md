# Interpretation: V5 Candidate Validation Replay Parent Incorporation

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Promotion-readiness incorporation of candidate-surface validation
and replay results.
**Depends on:** `basin:2026-07-03-V5ExperimentLocalCandidateDraft`

## Purpose

Record that the experiment-local candidate surfaces have targeted validation
and replay evidence, while keeping promotion blocked.

## Interpretation

### 1. What changed

The `V5ExperimentLocalCandidateDraft` child basin now contains:

- six targeted role validations;
- selector-entry replay;
- first-session replay from `runner-card.md`;
- boundary behavior replay;
- pressure behavior replay;
- transition coverage replay with invalid enum rejection;
- a synthesis interpretation.

The synthesis result is:

```text
candidate_surfaces_replay_positive; no_blocker_repair; not_promotable
```

### 2. What this means

The promotion-readiness basin can now treat the candidate surfaces as
experiment-local replay-tested draft surfaces.

This improves draftability evidence:

- Gate C has stronger first-action evidence from selector-entry and
  first-session replay;
- Gate D has stronger transition/record invariant evidence;
- Gate E has partial boundary and pressure replay evidence.

It does not satisfy promotion evidence requirements because the evidence is
still scripted, low-context, and not human/maintainer reviewed, live, or
externally observed.

### 3. What this does not prove

This incorporation does not prove:

- public selector wording readiness;
- public protocol wording readiness;
- human or maintainer approval;
- live or externally observed guided-human usability;
- maintenance ownership;
- public-evidence readiness;
- readiness to create `protocols/v5`.

### 4. Next likely move

The next bounded move is no longer candidate-surface validation/replay.

Next evidence options:

1. human or maintainer review of candidate surfaces and public claim ceiling;
2. externally observed or live guided-human session using the candidate runner
   card;
3. selector/public wording review and exact diff plan.

Do not create `protocols/v5` from this incorporation.
