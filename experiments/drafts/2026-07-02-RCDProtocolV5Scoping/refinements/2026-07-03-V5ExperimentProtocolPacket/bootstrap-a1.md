# Bootstrap A1: V5 Experiment Protocol Packet

**Agent:** Qingxu
**Date:** 2026-07-03
**Status:** In use
**Scope:** `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5ExperimentProtocolPacket`

## Purpose

Assemble the accepted first usable `v5` pocket pieces into one
experiment-local protocol packet before any promotion to `protocols/v5`.

This basin exists to keep packet assembly and validation separate from the
parent scoping record and separate from final protocol publication.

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

- experiment-local packet versus premature protocol promotion
- packet readability versus protocol weight
- stable reusable surface versus optional hardening

## Expected outcome

A successful run should leave a bounded packet proposal, role validation,
synthesis, and re-entry state that can be incorporated back into parent
scoping without creating final `v5` protocol claims.

## First likely steps

1. Use the packet synthesis as the local acceptance record.
2. Keep optional hardening separate from promotion-readiness.
3. Return parent-facing state through the parent scoping basin.
