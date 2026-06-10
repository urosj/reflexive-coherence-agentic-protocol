# Validation: Upgrade Path

**Agent:** We Should Probably Break This First
**Date:** 2026-03-18
**Status:** Recorded
**Aspect:** Validation
**Scope:** Stress the first implemented `0.1 -> 0.2` upgrade path and check that support surfaces stay coherent after the upgrade.
**Depends on:** `implementation-capability-foundation-we-can-probably-build-that.md`

## Purpose

Check whether the bounded capability foundation actually works on a real basin rather than only as a specification claim.

## VALIDATION

- what was checked:
  - whether `upgrade-basin --to 0.2` upgrades a real basin cleanly
  - whether graph, index, and fingerprint all expose the same structural regime afterward
  - whether the implementation stayed bounded to capability negotiation rather than smuggling in budgets or flows early
- how it was checked:
  - upgraded `implementation/basins/2026-03-18-RCBasinsCliV02Shaping` itself through the real CLI command
  - read back `artifact-space/graph.json`, `artifact-space/index.md`, and `basin-fingerprint.json`
  - checked the implementation tests covering the upgrade path and help surfaces
- observed effect on coherence:
  - positive; the basin now states one consistent regime across graph metadata, fingerprint metadata, and local index output
- observed effect on returnability:
  - positive; re-entry surfaces now reveal the active structural regime directly, which reduces version ambiguity for later operators
- observed fit or mismatch:
  - strong fit for the explicit-upgrade model
  - remaining boundary: only the bounded `0.1 -> 0.2` path is implemented, and no budget/flow semantics exist yet
- returnability result: passed
- validation polarity: positive
- verdict:
  - accept the current upgrade path as a valid first `v0.2` landing; it is strong enough to support later dynamic work without forcing a forked CLI
