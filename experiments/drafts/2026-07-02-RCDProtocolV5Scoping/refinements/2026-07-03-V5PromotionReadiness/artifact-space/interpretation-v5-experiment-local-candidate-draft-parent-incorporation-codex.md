# Interpretation: V5 Experiment Local Candidate Draft Parent Incorporation

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Parent-facing incorporation of the experiment-local candidate `v5`
draft basin.
**Depends on:** `basin:2026-07-03-V5ExperimentLocalCandidateDraft`

## Purpose

Record that concrete candidate surfaces now exist under promotion readiness and
define the next validation/replay move without promoting `v5`.

## Interpretation

### 1. What changed

The `V5PromotionReadiness` basin now has a child refinement:

```text
refinements/2026-07-03-V5ExperimentLocalCandidateDraft
```

That refinement contains:

```text
candidate-protocol-v5/README.md
candidate-protocol-v5/runner-card.md
candidate-protocol-v5/route-action-table.md
candidate-protocol-v5/record-floor.md
candidate-protocol-v5/boundary-examples.md
candidate-protocol-v5/promotion-evidence.md
candidate-protocol-v5/protocol-fingerprint.json
```

### 2. What this means

The promotion-readiness line has moved from plan to concrete experiment-local
candidate draft.

This satisfies the planning need for exact candidate file surfaces. It does
not satisfy promotion gates requiring validation, replay, public wording
review, human/maintainer review, or live/external evidence.

Current state:

```text
candidate files drafted in experiment area; ready for validation and replay;
not ready for protocols/v5 creation
```

The candidate carries forward:

- accepted v5 packet identity and runtime contract;
- accepted promotion plan file inventory;
- scaffold-history lessons for redirect, refusal, hard stop, re-entry,
  bare-metadata failure, handoff, and pressure behavior;
- RCD guide-fit requirements for RCD placement, scaffolded-vs-native claims,
  support debt, high-stakes boundaries, facilitation dependency,
  artifact-capture correction, and ordinary-language entry;
- evidence separation and non-promotion boundary.

### 3. What this does not prove

This incorporation does not prove:

- candidate correctness;
- first-use learnability;
- selector entry clarity;
- boundary and pressure behavior;
- human or maintainer acceptance;
- public-evidence readiness;
- `protocols/v5` readiness.

### 4. Next likely move

Run targeted validation and replay against the candidate surfaces.

Suggested role subset:

- `minimum-agent-runner`: selector entry and first-session execution;
- `conversation-ux`: runner-card learnability and ordinary-language entry;
- `invariant-math`: route/action enum, transition, and record-floor invariants;
- `field-sociologist`: pressure, high-stakes, authority, affected-party, and
  cost-bearer behavior;
- `operating-viability`: evidence map, maintenance/drift, and rollout
  executability.

Do not create `protocols/v5` from this incorporation.
