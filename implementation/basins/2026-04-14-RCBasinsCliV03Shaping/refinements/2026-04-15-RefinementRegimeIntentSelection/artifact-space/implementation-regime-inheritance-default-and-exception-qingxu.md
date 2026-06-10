# Implementation: Regime Inheritance Default And Exception

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Land the bounded CLI and lint change that makes `v0.3` a subtree commitment by default while still allowing narrow explicit `0.1` sidecars.
**Depends on:** `interpretation:interpretation-regime-inheritance-validation-synthesis-qingxu`

## Purpose

Implement the validated inheritance rule so the experimental replay branch can later be repaired against real tooling rather than against a basin-local convention.

## IMPLEMENTATION

- move:
  - `add-refinement` now accepts `--regime {inherit,0.1,0.3}`
  - child basins inherit the parent regime by default
  - explicit `0.1` under a `0.3` parent now requires `--regime-exception-reason`
  - valid exception reasons are now fixed:
    - `semantic-narrowing-only`
    - `temporary-design-scratchpad`
    - `historical-record-only`
    - `non-ledger-sidecar`
  - child graph metadata now records `refinement_regime_trace`
  - child fingerprint now records `regime_trace`
  - nested-basin lint now errors on `v0.3` parent -> `0.1` child without a valid recorded exception
  - unit coverage was extended for inherited `0.3` children, explicit `0.1` exceptions, and nested-basin mismatch detection
- reasoning:
  - this fixes the concrete drift case without inventing a broader regime-planning layer
  - it preserves lightweight semantic sidecars, but makes them explicit exceptions instead of silent defaults
- expected effect on coherence:
  - replay and returnability claims under `v0.3` should match actual child-basin structure more often
  - silent `0.1` descendants under a live `v0.3` tree are no longer the normal path
- expected effect on returnability:
  - later readers can tell whether a child inherited the live subtree regime or stayed lightweight for a named reason
  - the decision is now visible in child surfaces and recoverable by lint

## Validation state

- positive validation links:
- contradictory validation links:
- current acceptance state: implemented-local-awaiting-focused-validation
