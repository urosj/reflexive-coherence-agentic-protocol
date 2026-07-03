# Bootstrap A1: V5 Promotion Readiness

**Agent:** Qingxu
**Date:** 2026-07-03
**Status:** In use
**Scope:** `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness`

## Purpose

Evaluate whether the accepted experiment-local `v5` packet is ready to become
`protocols/v5`, and define what evidence or repair is required before that
promotion can happen.

## Source surfaces

- `basin-fingerprint.json`
- `artifact-space/index.md`
- `artifact-space/graph.json`
- `../../artifact-space/interpretation-v5-experiment-packet-parent-incorporation-codex.md`
- `../../artifact-space/interpretation-v5-packet-hardening-parent-incorporation-codex.md`

## Local rules

### 1. Markdown keeps semantic authority

Use markdown artifacts for readiness claims, gates, validation logic, and
interpretation.

### 2. Graph keeps structural authority

Use `artifact-space/graph.json` for local artifact relations.

### 3. No promotion by default

This basin may decide that `v5` is not ready, draftable only inside the
experiment area, or ready for a separate `protocols/v5` drafting move. It does
not create `protocols/v5` by itself.

## Active tensions

- promotion-candidate versus promotion-ready
- experiment evidence versus protocol publication
- single-identity-weak evidence versus independent validation
- simulated guided session versus live-use evidence
- protocol clarity versus usability weight

## Expected outcome

A successful run should leave a clear readiness decision or readiness-gate
interpretation. It should not silently convert the experiment packet into
published protocol text.

## First likely steps

1. Propose readiness gates.
2. Validate the gates with role lenses.
3. Synthesize whether `v5` is not ready, draftable but not promotable, or ready
   for a separate `protocols/v5` draft move.
