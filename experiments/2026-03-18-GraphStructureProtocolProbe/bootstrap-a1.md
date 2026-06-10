# Bootstrap A1: Graph Structure Protocol Probe

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** In use
**Scope:** `2026-03-18-GraphStructureProtocolProbe`

## Purpose

Evaluate whether large-basin structure should be driven by a graph layer while markdown remains the human-readable semantic layer.

## Source surfaces

- `../../protocols/README.md`
- `../../protocols/ProtocolGuide.md`
- `../../protocols/v3/README.md`
- `../../protocols/v3/protocol-fingerprint.json`
- `../../protocols/v3/entry-paths.md`
- `../../protocols/v3/bootstrap-v3.md`
- `../../protocols/v3/machine-readable-boundary.md`
- `../../protocols/hardening/2026-03-12-PH-2-returnability-infrastructure.md`
- `../../protocols/hardening/2026-03-12-PH-3-orthogonal-structural-pressure.md`
- `../../theory/2025-12-GRC-V2.md`
- `../../theory/2026-01-RC-Distance-v4.md`

## Local rules

### 1. Markdown keeps local semantic authority

Markdown artifacts remain the authoritative carrier of:

- purpose
- proposal / implementation / validation / interpretation reasoning
- local boundaries
- what changed
- what is still unproven

### 2. Graph is evaluated as a global structure driver only

The graph layer is being evaluated for:

- cross-artifact relations
- weighted traversal
- refinement and response topology
- large-basin spider walks

It is not being used to replace local meaning in artifacts.

### 3. Large-basin boundary

This proposal is aimed only at:

- large basins
- many-entry basins
- nested basins
- maintenance-heavy basins

Simple basins remain out of scope.

## Active tensions

- `graph-structure-protocol-extension`

## Expected outcome

A successful run should leave:

- one design-level recommendation about graph-driven structure
- one implemented example graph over a real basin family
- one evaluation of whether the graph improves maintenance and returnability enough to justify further testing
