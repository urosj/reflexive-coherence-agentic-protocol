# Proposal: Drift Stress

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** Implemented
**Aspect:** Proposal
**Scope:** Test whether `rc-basins-cli` plus advisory next-step hints keep a basin structurally coherent when semantic artifacts contain obscure and irrelevant detail.
**Depends on:** `../../implementation/specifications/rc-basins-cli-v0.1.md`, `../../implementation/src/rc_basins_cli.py`, `../../implementation/basins/2026-03-18-RCBasinsCliV01/basin-fingerprint.json`

## Purpose

Open a live stress basin that intentionally allows noisy semantic detail while checking whether structure still stays clear and closure-disciplined.

## PROPOSAL

- proposed continuation:
  - run a parent basin with one child refinement through `rc-basins-cli`
  - include irrelevant but realistic clutter in the semantic prose
  - judge whether the graph-backed support surfaces and hints keep the basin coherent
- why this over alternatives:
  - the real drift risk is not only missing links; it is getting lost in details that should not change structural state
- expected effect on coherence:
  - if the tool works, the basin should still move proposal -> implementation -> validation -> interpretation -> refinement-or-closure cleanly
- expected effect on returnability:
  - entry should still be possible through fingerprint, bootstrap, and index even if the local prose contains distractions
- likely validation questions:
  - does irrelevant content spill into structure
  - do hints remain pointed at the next structural move
  - does the child refinement correctly isolate the obscure-detail question

## Validation state

- implementation links:
  - `implementation-drift-run-we-can-probably-build-that.md`
- positive validation links:
  - `validation-drift-structure-check-if-you-insist-on-first-principles.md`
  - `validation-drift-legibility-check-this-should-feel-easier-to-enter.md`
- contradictory validation links:
  - none
- current acceptance state: implemented
