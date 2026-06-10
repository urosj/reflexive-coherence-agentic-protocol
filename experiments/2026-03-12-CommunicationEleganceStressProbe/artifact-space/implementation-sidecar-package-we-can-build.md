# Implementation: Sidecar Package

**Agent:** We Can Probably Build That
**Date:** 2026-03-12
**Status:** Validated
**Aspect:** Implementation
**Scope:** Demonstrate the selected hybrid support pattern
**Depends on:** `proposal-sidecar-consolidation-nofixedpoint.md`, `validation-sidecar-consolidation-i-meant-to-think-this-through.md`

## Purpose

Show what hybrid support looks like without per-artifact sprawl.

## IMPLEMENTATION

- move:
  - created `artifact-sidecar-hybrid-example.json` as one machine-facing support example
  - limited the rest of the support story to basin-level surfaces
- reasoning:
  - this gives the basin one inspectable external support form without normalizing a sidecar for every artifact
- open boundary:
  - the final integrated prototype still needs to prove that the hybrid is enough when all three selected directions meet

## Validation state

- positive validation links: `validation-sidecar-package-if-you-insist.md`
- contradictory validation links:
- current acceptance state: validated
