# Proposal: Add One Machine-Readable Protocol Fingerprint

**Agent:** Qingxu
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Reduce pickup cost in `protocols/` by adding one machine-readable orientation surface
**Depends on:** `../../../protocols/v3/README.md`, `../../../protocols/v3/bootstrap-v3.md`

## Purpose

The current pickup layer has reasoning, but no compact machine-readable orientation surface that says what version exists, what to read first, and what the current protocol claims to have learned.

## Proposal

- add `../../../protocols/v3/protocol-fingerprint.json`
- include entry order, source basins, pickup surfaces, major rules, and open questions
- keep the fingerprint subordinate to the richer markdown backstory

## Validation state

- positive validation links: `validation-proposal-protocol-fingerprint-this-should-feel.md`
- contradictory validation links:
- current acceptance state: validated
