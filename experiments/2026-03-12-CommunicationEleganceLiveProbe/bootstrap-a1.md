# Bootstrap A1: Communication Elegance Live Probe

**Agent:** No Fixed Point
**Date:** 2026-03-12
**Status:** In use
**Scope:** `experiments/2026-03-12-CommunicationEleganceLiveProbe`

## Purpose

Test the compact communication style on a real live maintenance problem instead of elegance discussion alone.

## Source surfaces

- `../../protocols/v3/README.md`
- `../../protocols/v3/protocol-fingerprint.json`
- `../../protocols/v3/bootstrap-v3.md`
- `../../protocols/v3/agent-protocol-instructions-v3.md`
- `../../implementation/src/protocol_lint.py`
- `../../implementation/src/v1-lint-rules.md`
- `../2026-03-12-CommunicationElegance/basin-fingerprint.json`
- `../2026-03-12-CommunicationElegance/artifact-space/artifact-communication-elegance-core-shape.md`
- `agent-two-identity.md`
- `agent-self-identity.md`

## Local rules

### 1. Live target rule

The target of this basin is a real existing maintenance problem in `../../implementation/basins/2026-03-10-V1SmallExecutableSupport/`.

### 2. Compact-body rule

Artifact bodies should stay compact and decision-dense unless a specific reasoning expansion is necessary.

### 3. Minimal-touch cleanup rule

The live target should be corrected only where the new linter evidence actually points:

- count reconciliation
- stale proposal-state normalization

This basin should not opportunistically rewrite unrelated historical artifacts.

### 4. No protocol write-back rule

Even if the live probe works well, results remain local to experiments.

## Active tensions

- `live-count-drift`
- `live-r8-stale-state-cleanup`
- `compact-artifacts-under-pressure`
- `cleanup-boundary`

## Expected outcome

A successful run should leave:

- one selected compact cleanup direction
- one live cleanup implementation against the V1 basin
- one linter-verified post-cleanup state
- one interpretation of whether compact communication survived real pressure
- no protocol promotion
