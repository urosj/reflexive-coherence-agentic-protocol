# Proposal: Capability Versioning

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** Implemented locally
**Aspect:** Proposal
**Scope:** Define the architectural shape of `rc-basins-cli v0.2` so the tool can grow toward budgets and flows without splitting into multiple binaries or drifting into undocumented version branches.
**Depends on:** `../../specifications/rc-basins-cli-v0.1.md`, `../2026-03-18-RCBasinsCliV01/basin-fingerprint.json`, `../../../theory/2025-12-GRC-V2.md`, `../../../theory/2026-01-RC-Distance-v4.md`

## Purpose

Propose the first bounded `v0.2` direction for the CLI.

## PROPOSAL

- proposed continuation:
  - keep one canonical tool name: `rc-basins-cli`
  - add basin-declared schema and capability state to graph or fingerprint metadata
  - add an explicit basin upgrade path instead of per-command version flags
  - treat budgets and flows as `v0.2` dynamic graph capabilities layered on top of that versioning foundation
- why this over alternatives:
  - `--v0.2` flags on ordinary commands would create scattered code paths and help-surface drift
  - a second binary would fork documentation and interaction habits too early
  - basin-declared capability state lets one CLI adapt to the basin it is operating on while keeping upgrades explicit
- expected effect on coherence:
  - version-sensitive behavior should become local to the basin family rather than global command trivia
- expected effect on returnability:
  - readers and agents should be able to recover which structural regime a basin uses from its own surfaces
- likely validation questions:
  - does this keep one CLI identity without hiding breaking changes
  - does it leave room for budget and flow dynamics without prematurely committing to a full dynamic model
  - is this easier for operators than per-command version flags

## Validation state

- implementation links:
  - `../../specifications/rc-basins-cli-v0.2.md`
  - `implementation-capability-foundation-we-can-probably-build-that.md`
- positive validation links:
  - `validation-versioning-boundary-if-you-insist-on-first-principles.md`
  - `validation-operator-legibility-this-should-feel-easier-to-enter.md`
  - `validation-upgrade-path-we-should-probably-break-this-first.md`
  - `validation-delegation-boundary-we-should-probably-break-this-first.md`
- contradictory validation links:
- none
- current acceptance state: implemented-local
