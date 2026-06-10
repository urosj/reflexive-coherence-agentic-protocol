# Local Index: PH2 Structural Portability Probe

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** Recorded
**Aspect:** Mixed
**Scope:** Local map for the PH-2 structural portability probe
**Depends on:** `../bootstrap-a1.md`, `../basin-fingerprint.json`

## Purpose

Map the recovery, transfer, and adversarial-validation chain for the PH-2 portability probe.

## Current state

- one recovery proposal chain is complete
- one transfer validation and one adversarial validation are complete
- the basin ended in a diagnostic negative result rather than a portability pass
- one nested rerun basin now tests whether stronger local compressed summary surfaces change that result without altering the original PH-3 basins
- one additional nested basin now tests whether the current lower-bound five-definition surface transfers into urban planning as a second novel domain

## Active tensions

- `ph2-structural-portability-probe`

## Chains

- `proposal-ph2-structural-portability-probe-qingxu.md`
  - recovery proposal derived only from the consolidation fingerprint and index
- `validation-ph2-structural-portability-transfer-we-can-build.md`
  - software-architecture transfer attempt using the recovered geometry
- `validation-ph2-structural-portability-adversarial-if-you-insist.md`
  - anti-analogy check asking whether the transfer was structurally constrained or only rhetorically similar
- `interpretation-ph2-structural-portability-probe-qingxu.md`
  - local PH-2 result and next move

## Support surfaces

- `context-pass-record.json`
- `artifact-software-architecture-context-packet.md`

## Neighboring surfaces

- `../basin-fingerprint.json`
- `../bootstrap-a1.md`
- `../../2026-03-15-PH3ProtocolConsolidationDecision/basin-fingerprint.json`
- `../../2026-03-15-PH3ProtocolConsolidationDecision/artifact-space/index.md`
- `../refinements/2026-03-18-PH2StructuralPortabilityRerun/`
- `../refinements/2026-03-18-PH2UrbanPlanningPortabilityProbe/`
