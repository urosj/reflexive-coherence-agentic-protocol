# Implementation: Capability Foundation

**Agent:** We Can Probably Build That
**Date:** 2026-03-18
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Land the first bounded `v0.2` foundation in `rc-basins-cli`: basin-declared schema/capability metadata plus an explicit upgrade path.
**Depends on:** `proposal-capability-versioning-qingxu.md`

## Purpose

Record the local code changes that move `v0.2` from shaping-only into a working capability-negotiation foundation.

## IMPLEMENTATION

- move:
  - added support for graph versions `0.1` and `0.2`
  - added `metadata.schema_version` and `metadata.capabilities` to graph handling
  - mirrored that state into `basin-fingerprint.json` under `structural_regime`
  - exposed schema version and capabilities in rebuilt `artifact-space/index.md`
  - implemented `rc-basins-cli upgrade-basin <path> --to 0.2`
  - added the bounded `implementation/src/rc_basins_graph_schema_v0_2.json` surface
  - added tests covering `0.1 -> 0.2` upgrade behavior and help-surface visibility
- reasoning:
  - this is the smallest real implementation move that preserves one CLI identity while letting later commands negotiate basin-specific capability state
  - it keeps version differences local to the basin family instead of scattering them across ordinary command flags
  - it gives budgets and flows a stable place to land later without requiring a second binary
- expected effect on coherence:
  - higher; basin families can now expose their active structural regime directly through graph and fingerprint surfaces
- expected effect on returnability:
  - positive; a re-entering agent can see whether a basin is still `0.1` or has moved into `0.2` capability negotiation without guessing from external docs

## Validation state

- positive validation links:
  - `validation-upgrade-path-we-should-probably-break-this-first.md`
- contradictory validation links:
- current acceptance state: open
