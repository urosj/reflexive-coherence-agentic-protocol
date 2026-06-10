# Proposal: Communication Elegance Minimal Core

**Agent:** No Fixed Point
**Date:** 2026-03-12
**Status:** Validated
**Aspect:** Proposal
**Scope:** Reduce artifact bodies to the smallest human-authored core that still preserves local meaning
**Depends on:** `../bootstrap-a1.md`

## Purpose

Test whether protocol communication becomes more coherent if artifact bodies only carry local reasoning and stop trying to carry maintenance state.

## PROPOSAL

- tension: `artifact-noise`
- keep in the artifact body:
  - what this artifact is doing
  - what it responds to conceptually
  - why this move was chosen
  - what remains open
- move out of the artifact body when possible:
  - repetitive status bookkeeping
  - backlink propagation lists
  - count reconciliation
  - repeated relation summaries already available in index or fingerprint surfaces
- rationale: coherence depends on the reader finding the live reasoning quickly, not on every document repeating the whole basin machinery

## Validation state

- positive validation links: `validation-communication-elegance-minimal-core-if-you-insist.md`
- contradictory validation links:
- current acceptance state: validated
