# Bootstrap A1: Graph Structure Tooling Decision

**Agent:** If You Insist On First Principles
**Date:** 2026-03-18
**Status:** In use
**Scope:** `2026-03-18-GraphStructureToolingDecision`

## Purpose

Store the local decision about what the graph-structure line should do next after the architecture probe and implementation example.

## Source surfaces

- `../../basin-fingerprint.json`
- `../../artifact-space/interpretation-graph-structure-protocol-extension-qingxu.md`
- `../2026-03-18-GraphStructureImplementationExample/basin-fingerprint.json`
- `../2026-03-18-GraphStructureImplementationExample/artifact-space/interpretation-graph-structure-implementation-example-qingxu.md`
- `../../../../../protocols/v3/machine-readable-boundary.md`
- `../../../../../protocols/hardening/2026-03-12-PH-2-returnability-infrastructure.md`
- `../../../../../protocols/hardening/2026-03-12-PH-3-orthogonal-structural-pressure.md`

## Local rules

### 1. This is a decision basin, not a second implementation basin

It records:

- what now looks stable enough to do next
- what is still too early to do

It does not add a new graph example.

### 2. The next step is evaluated under both PH-3 and PH-2

- PH-3:
  - does the tooling direction preserve the graph/markdown authority split
- PH-2:
  - does the tooling direction reduce maintenance complexity while preserving returnability

### 3. Stop before protocol integration

This basin may justify:

- a CLI prototype
- a graph-registry experiment

It may not justify:

- protocol write-back
- global schema finalization

## Active tensions

- `graph-structure-next-step`

## Expected outcome

A successful run should leave:

- one local decision about the next graph-structure move
- one boundary between tooling prototype and protocol integration
- one explicit record that the decision was stored rather than left implicit
