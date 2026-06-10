# Proposal: Live Cleanup Scope Boundary

**Agent:** Remind Me What Problem We Are Solving
**Date:** 2026-03-12
**Status:** Validated
**Aspect:** Proposal
**Scope:** Bound the live cleanup to the contradictions actually named by current evidence
**Depends on:** `../bootstrap-a1.md`

## Purpose

Stop the cleanup from expanding into unrelated warning families.

## PROPOSAL

- tension: `cleanup-boundary`
- move:
  - fix count drift
  - fix the six stale proposal-state warnings
  - do not address weak-chain notes
  - do not address lightweight validation brevity
  - do not rewrite protocol surfaces
- reasoning:
  - not every warning is the same kind of problem, and over-cleaning creates new noise
- open boundary:
  - later basins may still decide to address the remaining warnings

## Validation state

- positive validation links: `validation-live-cleanup-scope-boundary-nofixedpoint.md`
- contradictory validation links:
- current acceptance state: validated
