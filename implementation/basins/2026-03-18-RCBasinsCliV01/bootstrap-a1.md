# Bootstrap A1: RC Basins CLI V0.1

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** In use
**Scope:** `implementation/basins/2026-03-18-RCBasinsCliV01`

## Purpose

This basin sets up the local implementation surface for the first bounded `rc-basins-cli` landing.

Its role is to keep the implementation effort returnable while building the structural CLI from the existing reusable protocol layer and the graph-structure decision line.

## Source surfaces

- `../../../protocols/README.md`
- `../../../protocols/v3/README.md`
- `../../../protocols/v3/protocol-fingerprint.json`
- `../../../protocols/v3/experiment-start-guide.md`
- `../../../protocols/v3/bootstrap-v3.md`
- `../../../protocols/v3/machine-readable-boundary.md`
- `../../../protocols/hardening/2026-03-12-PH-2-returnability-infrastructure.md`
- `../../../protocols/hardening/2026-03-12-PH-3-orthogonal-structural-pressure.md`
- `../../../experiments/2026-03-18-GraphStructureProtocolProbe/basin-fingerprint.json`
- `../../../experiments/2026-03-18-GraphStructureProtocolProbe/refinements/2026-03-18-GraphStructureToolingDecision/basin-fingerprint.json`
- `../../specifications/protocol-implementation-gap-and-plan.md`
- `../../specifications/implementation-iteration-checklist.md`
- `../../specifications/rc-basins-cli-v0.1.md`
- `agent-two-identity.md`
- `agent-three-identity.md`

## Local rules

### 1. Structural authority only

This basin implements the structural CLI only.

It does not implement:

- semantic reasoning generation
- natural-language command parsing
- automatic proposal or interpretation writing

### 2. Graph/markdown split must stay explicit

The code must preserve:

- markdown authority for local meaning
- graph authority for global structure
- CLI authority for mutation, rebuild, and structural validation

### 3. Bounded Phase 1 only

The first landing should implement only:

- graph schema v0.1
- `create-basin`
- `add-artifact`
- `relate`
- `add-refinement`
- `rebuild-index`
- `rebuild-fingerprint`
- `validate-structure`
- `unlock`

Any later operator/query layer stays out of scope here.

## Active tensions

- `rc-basins-cli-scope-boundary`
- `rc-basins-cli-structure-authority`
- `rc-basins-cli-concurrency-safety`

## Expected outcome

A successful run should leave:

- one local proposal selecting the bounded command slice
- one landed implementation under `../../src/`
- one graph schema v0.1
- one test surface validating the first code slice
- one interpretation stating what improved and what remains open before broader rollout
