# Bootstrap A1: RC Basins CLI Obscure Detail Check

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** In use
**Scope:** `.`

## Purpose

Judge whether the parent basin’s obscure details justified refinement or whether they can already be closed as harmless local noise.

## Source surfaces

- `../../artifact-space/implementation-drift-run-we-can-probably-build-that.md`
- `../../artifact-space/index.md`
- `../../artifact-space/graph.json`
- `basin-fingerprint.json`
- `artifact-space/index.md`
- `artifact-space/graph.json`

## Local rules

### 1. Markdown keeps semantic authority

Use markdown artifacts for purpose, reasoning, validation logic, and interpretation.

### 2. Graph keeps structural authority

Use `artifact-space/graph.json` for cross-artifact relations and basin-family topology.

## Active tensions

- `rc-basins-cli-obscure-detail-pressure`

## Expected outcome

A successful run should leave:

- coherent markdown artifacts
- coherent graph structure
- synchronized support surfaces
- one explicit decision on whether the obscure details required refinement or local closure
