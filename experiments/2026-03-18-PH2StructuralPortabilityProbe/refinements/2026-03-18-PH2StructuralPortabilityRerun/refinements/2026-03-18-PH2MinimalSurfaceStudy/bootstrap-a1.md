# Bootstrap A1: PH2 Minimal Surface Study

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** In use
**Scope:** `2026-03-18-PH2MinimalSurfaceStudy`

## Purpose

Find a tighter lower bound on the compressed PH-3 summary needed for a passed portability result by removing the rerun evidence-bridge artifact and reusing only one explicit five-axis definition surface.

## Source surfaces

- `../../../../../../protocols/README.md`
- `../../../../../../protocols/v3/protocol-fingerprint.json`
- `../../../../../../protocols/v3/entry-paths.md`
- `../../../../../../protocols/v3/bootstrap-v3.md`
- `../../../../../../protocols/v3/agent-protocol-instructions-v3.md`
- `../../../../../../protocols/hardening/2026-03-12-PH-2-returnability-infrastructure.md`
- `../../../../../../protocols/hardening/2026-03-12-PH-3-orthogonal-structural-pressure.md`
- `../../artifact-space/artifact-ph3-five-axis-minimal-surface-qingxu.md`
- `../../artifact-space/interpretation-ph2-structural-portability-rerun-qingxu.md`
- `../../../artifact-space/artifact-software-architecture-context-packet.md`

## Local rules

### 1. Remove only one component

This basin changes only one variable relative to the successful rerun:

- remove the evidence-bridge artifact from the allowed recovery source

Everything else stays fixed.

### 2. Single-surface recovery

The recovery agent may use:

- one local explicit five-axis definition surface
- the same software-architecture context packet

It may not use the evidence-bridge artifact or the original PH-3 basins.

### 3. Minimum-candidate boundary

Even if this basin passes, the result should be read as:

- a current best minimum candidate

not as:

- final proof that nothing thinner could work

## Active tensions

- `ph2-minimal-surface-requirements`

## Expected outcome

A successful run should leave:

- one thinner five-axis definition surface
- one proposal using only that surface plus the software context packet
- one transfer validation
- one adversarial validation
- one interpretation stating whether the evidence bridge is necessary
