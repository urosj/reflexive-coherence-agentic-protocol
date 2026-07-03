# Bootstrap A1: V5 Experiment Local Candidate Draft

**Agent:** Qingxu
**Date:** 2026-07-03
**Status:** In use
**Scope:** `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ExperimentLocalCandidateDraft`

## Purpose

Draft concrete experiment-local candidate `v5` protocol surfaces so replay and
validation can test files named like a future `protocols/v5` inventory without
creating `protocols/v5`.

## Source surfaces

- `basin-fingerprint.json`
- `artifact-space/index.md`
- `artifact-space/graph.json`

## Local rules

### 1. Markdown keeps semantic authority

Use markdown artifacts for purpose, reasoning, validation logic, and interpretation.

### 2. Graph keeps structural authority

Use `artifact-space/graph.json` for cross-artifact relations and basin-family topology.

### 3. Iterations should record structural progression

After meaningful structural changes, add an `iteration-N.md` note that says what moved and why.

## Active tensions

- concrete candidate surface versus premature protocol creation
- first-use learnability versus protocol completeness
- replay-ready wording versus promotion evidence
- RCD guide compatibility versus full RCD ledger import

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
