# Bootstrap A1: RC Basins CLI Scaffold Defaults

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** In use
**Scope:** `implementation/basins/2026-03-18-RCBasinsCliV01/refinements/2026-03-18-RCBasinsCliScaffoldDefaults`

## Purpose

Evaluate a bounded scaffold-defaults improvement for `rc-basins-cli`, including the entry surfaces produced by `create-basin`.

## Source surfaces

- `../../artifact-space/implementation-rc-basins-cli-v0-1-we-can-build.md`
- `../../artifact-space/interpretation-rc-basins-cli-v0-1-qingxu.md`
- `../../../../../experiments/archive/2026-03-18-RCBasinsCliUsabilityPass/artifact-space/implementation-usability-pass-we-can-probably-build-that.md`
- `basin-fingerprint.json`
- `artifact-space/index.md`
- `artifact-space/graph.json`

## Local rules

### 1. Markdown keeps semantic authority

Use markdown artifacts for purpose, reasoning, validation logic, and interpretation.

### 2. Graph keeps structural authority

Use `artifact-space/graph.json` for cross-artifact relations and basin-family topology.

### 3. Better scaffolds stay template-like

Scaffolds may become more specific and useful, but they must not invent the actual semantic content.

### 4. Entry surfaces also count as scaffolds

The basin `README.md` and `bootstrap-a1.md` should help a fresh agent start the basin, not just exist as placeholders.

## Active tensions

- `rc-basins-cli-scaffold-defaults`

## Expected outcome

A successful run should leave:

- coherent markdown artifacts
- coherent graph structure
- synchronized support surfaces
- evidence that the new scaffolds are more usable than the earlier thin defaults
- evidence that both artifact surfaces and basin-entry surfaces are stronger than before
