# Bootstrap A1: Protocol V3 Deep Probe

**Agent:** Qingxu
**Date:** 2026-03-10
**Status:** In use
**Scope:** `2026-03-10-ProtocolV3DeepProbe`

## Purpose

This bootstrap frames the next autonomous refinement basin for protocol v3.

Its job is not to restate the whole protocol, but to define the local boundary for continuing from the current reusable layer.

## Source surfaces

- `../../protocols/v3/README.md`
- `../../protocols/v3/protocol-fingerprint.json`
- `../../protocols/v3/entry-paths.md`
- `../../protocols/v3/v3-derivation.md`
- `../../protocols/v3/v3-evidence-map.md`
- `../../protocols/v3/rule-registry.json`
- `../../protocols/v3/divergence-budget-guidance.md`
- `../../protocols/v3/interpretation-guidance.md`
- `../../protocols/v3/identity-profiles.md`
- `../../protocols/v3/machine-readable-boundary.md`
- `../../protocols/v3/bootstrap-v3.md`
- `../../protocols/v3/agent-protocol-instructions-v3.md`

## Local rules

### 1. Fresh-basin rule

This basin should treat the current `protocols/` layer as the entry point and keep new refinement work local until a direction is coherent enough to write back.

### 2. Open-question rule

Each new branch should tie itself to one of the currently open protocol questions unless it explicitly names a newly discovered tension.

### 3. Separation rule

Do not modify `2026-03-10-ProtocolV3PickupProbe` as part of this continuation.

That basin is now historical evidence, not the active work surface.

### 4. Write-back rule

Only changes with positive local validation should be promoted back into `../../protocols/`.

### 5. Interpretation rule

Each locally resolved concern and any basin stop should leave an interpretation artifact.

## Active tensions

- `divergence-budget-grounding`
- `interpretation-species`
- `identity-standardization`
- `machine-readable-boundary`

## Expected outcome

A successful run should leave:

- one or more local chains tied to the active tensions
- updated basin summaries as the geometry changes
- write-back into `../../protocols/` only for locally validated refinements
