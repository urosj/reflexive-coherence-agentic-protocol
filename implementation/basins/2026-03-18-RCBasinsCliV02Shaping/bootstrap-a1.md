# Bootstrap A1: RC Basins CLI V0.2 Shaping

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** In use
**Scope:** `implementation/basins/2026-03-18-RCBasinsCliV02Shaping`

## Purpose

Define the bounded architectural shape of `rc-basins-cli v0.2` before any new code lands.

## Source surfaces

- `../../specifications/rc-basins-cli-v0.1.md`
- `../2026-03-18-RCBasinsCliV01/basin-fingerprint.json`
- `../../../theory/2025-12-GRC-V2.md`
- `../../../theory/2026-01-RC-Distance-v4.md`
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

### 4. Keep one CLI identity

`v0.2` should extend `rc-basins-cli`, not create a parallel binary or a documentation fork.

### 5. Version by basin capability, not by per-command flags

The default direction under pressure is:

- basin metadata declares schema and capability state
- CLI inspects that state
- upgrades are explicit
- ordinary commands stay stable where possible

## Active tensions

- `same-cli-vs-forked-cli`
- `capability-negotiation-vs-command-flags`
- `budgets-and-flows-without-semantic-drift`

## Expected outcome

A successful run should leave:

- coherent markdown artifacts
- coherent graph structure
- synchronized support surfaces
- a readable local interpretation of what changed and what remains open
- a first `v0.2` specification draft that keeps one CLI identity while making room for budgets and flows later

## First likely steps

1. Compare per-command version flags against basin-declared capability state.
2. Decide what must land before budgets and flows can be added safely.
3. Write the first `v0.2` spec draft before starting implementation.
4. After that structural move lands, add the next `iteration-N.md` note.
