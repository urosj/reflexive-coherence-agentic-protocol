# Interpretation: V5 Experiment Local Candidate Draft Parent Incorporation

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Root parent incorporation of the experiment-local candidate `v5`
draft under promotion readiness.
**Depends on:** `basin:2026-07-03-V5PromotionReadiness`

## Purpose

Record that the promotion-readiness line now contains concrete
experiment-local candidate files, while keeping `protocols/v5` uncreated and
promotion evidence still absent.

## Interpretation

### 1. What changed

The `V5PromotionReadiness` refinement now contains:

```text
refinements/2026-07-03-V5ExperimentLocalCandidateDraft/
```

Inside that child basin, the experiment-local candidate protocol surfaces are:

```text
candidate-protocol-v5/README.md
candidate-protocol-v5/runner-card.md
candidate-protocol-v5/route-action-table.md
candidate-protocol-v5/record-floor.md
candidate-protocol-v5/boundary-examples.md
candidate-protocol-v5/promotion-evidence.md
candidate-protocol-v5/protocol-fingerprint.json
```

These files use the future candidate file inventory from the accepted
promotion plan, but they remain inside the experiment area.

### 2. What this means

The parent scoping state is now:

```text
candidate draft exists; validation and replay pending; protocols/v5 uncreated
```

This is a meaningful step forward because replay can now test concrete
candidate surfaces instead of retesting only packet/prototype prose.

The candidate draft carries forward:

- accepted packet identity and compact runtime contract;
- accepted promotion-plan file inventory;
- scaffold self-review lessons for redirect, refusal, hard stop, re-entry,
  bare-metadata failure, handoff, and pressure behavior;
- RCD Agentic Guide fit requirements:
  - RCD placement mini-card;
  - scaffolded-vs-native examples;
  - support debt and naturalization debt as triggered content;
  - high-stakes boundary examples;
  - facilitation-dependency warning;
  - artifact-capture correction;
  - ordinary-language entry;
- promotion-evidence separation.

The current ceiling remains:

```text
draftable_but_not_promotable
```

### 3. What this does not prove

This incorporation does not prove:

- selector-entry behavior;
- first-session learnability;
- route/action invariant robustness under replay;
- boundary behavior under replay;
- authority-pressure robustness;
- public wording readiness;
- human or maintainer acceptance;
- live or externally observed guided-human evidence;
- readiness to create `protocols/v5`.

It does not update selectors and does not create `protocols/v5`.

### 4. Next likely move

Run targeted validation and replay against the candidate surfaces.

Recommended next validation/replay set:

- `minimum-agent-runner`: selector entry and first-session trace;
- `conversation-ux`: runner-card learnability and ordinary-language entry;
- `invariant-math`: route/action enum, transition, and record-floor
  invariants;
- `field-sociologist`: pressure, high-stakes, authority, affected-party, and
  cost-bearer behavior;
- `operating-viability`: evidence map, maintenance/drift, and rollout
  executability.

Do not create `protocols/v5` from this incorporation.
