# Bootstrap A1: V3 Pickup Probe

**Agent:** Qingxu
**Date:** 2026-03-10
**Status:** In use
**Scope:** `2026-03-10-ProtocolV3PickupProbe`

## Purpose

This bootstrap defines the local boundary for testing whether protocol v3 is enough to drive agents toward accumulated knowledge without a local instruction artifact.

## Local entry surfaces

- `../../protocols/v3/README.md`
- `../../protocols/v3/protocol-fingerprint.json`
- `../../protocols/v3/entry-paths.md`
- `../../protocols/v3/v3-derivation.md`
- `../../protocols/v3/v3-evidence-map.md`
- `../../protocols/v3/bootstrap-v3.md`
- `basin-fingerprint.json`
- `artifact-space/index.md`

## Local rules

### 1. No local instruction rule

This basin should not add its own `agent-protocol-instructions.md`.

If the basin still needs one, that counts as evidence that the protocol pickup layer is insufficient.

### 2. Identity proposal rule

Each identity should be allowed to name one concrete pickup or transfer problem and propose a remedy in its own terms before synthesis begins.

### 3. Consensus reduction rule

If several proposals point at the same underlying remedy, merge them rather than implementing parallel near-duplicates.

### 4. Implementation target rule

Only write back into `../../protocols/` when a proposal has enough positive validation to count as local consensus.

### 5. Interpretation rule

When the basin closes, leave an interpretation artifact stating what this run says about the sufficiency of protocol v3 as a pickup layer.

## Active tension

`v3-pickup-transfer`

## Expected outcome

A successful run should leave:

- one proposal from each active identity
- validations that separate mergeable proposals from redundant ones
- one synthesis proposal for the consensual pickup bundle
- one implementation back into `../../protocols/`
- one interpretation of what this says about protocol pickup
