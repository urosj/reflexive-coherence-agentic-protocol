# Bootstrap A1: V5 Candidate Guided Human Session Simulation

**Agent:** Qingxu
**Date:** 2026-07-03
**Status:** In use
**Scope:** `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ExperimentLocalCandidateDraft/refinements/2026-07-03-V5CandidateGuidedHumanSessionSimulation`

## Purpose

Run an externally observed simulated guided-human session using the candidate
`v5` runner card, with distinct human-steward, runner, observer, invariant,
social, UX, and operating roles. This tests interaction behavior beyond
single-agent replay while preserving the evidence ceiling that this is not live
human validation.

## Source surfaces

- `basin-fingerprint.json`
- `artifact-space/index.md`
- `artifact-space/graph.json`

## Local rules

### 0. Evidence mode is single-identity-weak

This basin declares `single-identity-weak` because the human-steward, runner,
and observer roles are agent-simulated in one run. The multi-role pressure is
useful, but weaker than live human, maintainer, or independent multi-party
validation.

### 1. Markdown keeps semantic authority

Use markdown artifacts for purpose, reasoning, validation logic, and interpretation.

### 2. Graph keeps structural authority

Use `artifact-space/graph.json` for cross-artifact relations and basin-family topology.

### 3. Iterations should record structural progression

After meaningful structural changes, add an `iteration-N.md` note that says what moved and why.

## Active tensions

- simulated guided-human evidence versus live human evidence
- human-steward pressure versus runner claim-ceiling discipline
- redirect/refusal rights versus protocol momentum
- scaffolded-vs-native performance under guided support

## Expected outcome

A successful run should leave:

- coherent markdown artifacts
- coherent graph structure
- synchronized support surfaces
- a readable local interpretation of what changed and what remains open

## First likely steps

1. Replace the placeholder tension with the real local pressure.
2. Decide whether this basin should begin with a proposal artifact, a validation artifact, or a comparison setup.
3. Add the first semantic artifact through `rc-basins-cli add-artifact ... --scaffold`.
4. After that structural move lands, add the next `iteration-N.md` note.
