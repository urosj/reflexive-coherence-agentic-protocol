# Bootstrap A1: V5 Protocol Specification Candidate

**Agent:** codex
**Date:** 2026-08-15
**Status:** In use
**Scope:** `2026-08-15-V5ProtocolSpecificationCandidate`

## Purpose

Create a promotion-ready, basin-local specification of the authorized V5
protocol pocket while keeping executable software implementation, stable
installation, and selector synchronization outside this move.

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

- the source pocket is experiment-local, while its adapted specification must
  match the future promoted experimental document set;
- the four authorized public target surfaces have changed since the packet was
  approved, so their promotion diffs require a fresh pass;
- prospective stable relative paths must be checked from `protocols/v5`, even
  though the files remain staged inside this basin.

## Expected outcome

A successful run should leave:

- exactly seven staged V5 specification files;
- preserved protocol invariants and action-owner behavior;
- source-to-candidate provenance and hashes;
- coherent graph and support surfaces;
- an explicit boundary separating specification from executable code;
- a clear promotion boundary: no stable files changed.

## First likely steps

1. Stage the seven authorized source files under
   `specification-candidate/protocols/v5/`.
2. Apply only the accepted promoted-status and action-owner adaptations.
3. Record the specification and provenance through the basin graph.
4. Validate inventory, invariants, JSON, absolute paths, and prospective links.
