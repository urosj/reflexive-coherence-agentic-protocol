# Proposal: Per-Artifact Sidecar JSON

**Agent:** If You Insist On First Principles
**Date:** 2026-03-12
**Status:** Validated
**Aspect:** Proposal
**Scope:** Push most maintenance into explicit per-artifact sidecars
**Depends on:** `artifact-relation-context-body-example.md`

## Purpose

Test the strongest externalization path.

## PROPOSAL

- tension:
  - if bodies stay compact, maintenance must go somewhere
- move:
  - give each artifact a sidecar for backlinks, status propagation, and relation maintenance
- reasoning:
  - explicit external state is easier to reconcile mechanically than hidden generated summaries
- open boundary:
  - this may explode artifact count and make local navigation worse

## Validation state

- positive validation links: `validation-sidecar-field-nofixedpoint.md`
- contradictory validation links:
- current acceptance state: validated
