# Bootstrap A1: Graph Structure Implementation Example

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** In use
**Scope:** `2026-03-18-GraphStructureImplementationExample`

## Purpose

Implement a concrete graph structure over the PH-2 portability line and evaluate whether it improves traversal and maintenance for a real large basin family.

## Source surfaces

- `../../../../protocols/README.md`
- `../../../../protocols/v3/README.md`
- `../../../../protocols/v3/protocol-fingerprint.json`
- `../../../../protocols/v3/bootstrap-v3.md`
- `../../../../protocols/v3/machine-readable-boundary.md`
- `../../../../protocols/hardening/2026-03-12-PH-2-returnability-infrastructure.md`
- `../../../../protocols/hardening/2026-03-12-PH-3-orthogonal-structural-pressure.md`
- `../../basin-fingerprint.json`
- `../../artifact-space/proposal-graph-structure-protocol-extension-qingxu.md`
- `../../../2026-03-18-PH2StructuralPortabilityProbe/basin-fingerprint.json`
- `../../../2026-03-18-PH2StructuralPortabilityProbe/refinements/2026-03-18-PH2StructuralPortabilityRerun/basin-fingerprint.json`
- `../../../2026-03-18-PH2StructuralPortabilityProbe/refinements/2026-03-18-PH2UrbanPlanningPortabilityProbe/basin-fingerprint.json`

## Local rules

### 1. Graph is authoritative only for global structure

The graph may encode:

- basin and artifact nodes
- response and refinement edges
- weighted traversal hints
- polarity and support metadata

It may not replace local markdown meaning.

### 2. Evaluate on a real large basin family

The implementation example must use the PH-2 portability line, not a toy basin.

### 3. No protocol write-back from this child

This child only provides implementation evidence for the parent design basin.

## Active tensions

- `graph-structure-implementation-example`

## Expected outcome

A successful run should leave:

- one graph sidecar over the PH-2 portability line
- one example spider walk using the graph
- one evaluation of whether the graph layer helps enough to justify further testing
