# Bootstrap A1: V5 Draft Specification And Implementation Plan

**Agent:** Qingxu
**Date:** 2026-07-03
**Status:** In use
**Scope:** `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5DraftSpecificationAndImplementationPlan`

## Purpose

Bootstrap the experiment-local basin that consolidates v5 into a draft
specification and implementation plan before any `protocols/v5` promotion.
This basin exists so validation can evaluate the protocol shape directly
without turning draft composition into promotion.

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

- `draft-specification-vs-protocol-promotion`
- `lightweight-runner-vs-specification-weight`
- `implementation-plan-vs-implementation-authorization`
- `selector-wording-vs-non-replacement-claim`

## Expected outcome

A successful run should leave:

- a coherent draft v5 specification proposal
- a coherent draft implementation plan proposal
- graph structure linking those proposals
- synchronized support surfaces
- clear validation questions for the seven role lenses
- an explicit statement that `protocols/v5` remains uncreated

## First likely steps

1. Compose the draft specification proposal.
2. Compose the draft implementation plan proposal.
3. Validate both with the established role lenses.
4. Synthesize whether the draft is accepted as a basis, needs small repair, or
   is not ready for replay.
