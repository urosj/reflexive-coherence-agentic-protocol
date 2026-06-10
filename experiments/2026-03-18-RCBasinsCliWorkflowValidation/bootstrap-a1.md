# Bootstrap A1: RC Basins CLI Workflow Validation

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** In use
**Scope:** `experiments/2026-03-18-RCBasinsCliWorkflowValidation`

## Purpose

Run a real workflow-validation basin through `rc-basins-cli` and judge whether the tool actually delivers the structure/meaning split predicted by the graph-structure probe line.

## Source surfaces

- `../../implementation/specifications/rc-basins-cli-v0.1.md`
- `../../implementation/src/rc_basins_cli.py`
- `../2026-03-18-GraphStructureProtocolProbe/basin-fingerprint.json`
- `../2026-03-18-GraphStructureProtocolProbe/refinements/2026-03-18-GraphStructureToolingDecision/basin-fingerprint.json`
- `basin-fingerprint.json`
- `artifact-space/index.md`
- `artifact-space/graph.json`

## Local rules

### 1. Markdown keeps semantic authority

Use markdown artifacts for purpose, reasoning, validation logic, and interpretation.

### 2. Graph keeps structural authority

Use `artifact-space/graph.json` for cross-artifact relations and basin-family topology.

### 3. The CLI is the structural mutator

Use `rc-basins-cli` for basin creation, artifact registration, relation wiring, rebuilds, and structure validation.

## Active tensions

- `rc-basins-cli-live-workflow`
- `rc-basins-cli-support-surface-legibility`

## Expected outcome

A successful run should leave:

- coherent markdown artifacts
- coherent graph structure
- synchronized support surfaces
- one child refinement created and tracked through the graph
- enough validation to decide whether the graph-structure probe prediction now has live workflow support
