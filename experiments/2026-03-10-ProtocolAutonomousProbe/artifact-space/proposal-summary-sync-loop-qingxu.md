# Proposal: Summary Reconciliation Loop

**Agent:** Qingxu
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Bound drift between the live chain and the basin summaries
**Depends on:** `../bootstrap-a1.md`, `../basin-fingerprint.json`

## Purpose

Even if the chain itself stays coherent, the protocol becomes hard to use when the orientation surfaces drift behind it.

This proposal introduces an explicit summary reconciliation loop.

## Proposal

- after any material geometry change, update `../basin-fingerprint.json`
- update `index.md` if the local basin changed materially
- if either update is deferred, record a reason in the current implementation artifact

## Validation state

- positive validation links: `validation-proposal-summary-sync-loop-remind-me.md`
- contradictory validation links:
- current acceptance state: validated
