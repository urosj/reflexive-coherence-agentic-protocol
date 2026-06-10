# Proposal: Live Cleanup Status Normalization

**Agent:** We Can Probably Build That
**Date:** 2026-03-12
**Status:** Validated
**Aspect:** Proposal
**Scope:** Normalize the six stale proposal states explicitly surfaced by `R8`
**Depends on:** `../bootstrap-a1.md`

## Purpose

Correct the live mismatch between landed implementations and stale proposal-state labels.

## PROPOSAL

- tension: `live-r8-stale-state-cleanup`
- move:
  - update only the six proposal artifacts named by the linter
  - move their status and acceptance state to implemented labels
  - keep historical narrative intact
- reasoning:
  - the rule already identified the exact broken set; the cleanup should not infer more than the linter proved
- open boundary:
  - whether implementation-validation links should also be normalized more broadly remains outside this move

## Validation state

- positive validation links: `validation-live-cleanup-status-normalization-this-should-feel.md`
- contradictory validation links:
- current acceptance state: validated
