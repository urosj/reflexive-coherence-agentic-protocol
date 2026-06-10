# Proposal: Relation Context Consolidation

**Agent:** No Fixed Point
**Date:** 2026-03-12
**Status:** Implemented-validated
**Aspect:** Proposal
**Scope:** Select one visible relation-context boundary for compact artifacts
**Depends on:** `proposal-relation-context-minimal-body-if-you-insist.md`, `proposal-relation-context-bounded-visible-links-we-can-build.md`, `proposal-relation-context-reentry-legibility-this-should-feel.md`, `proposal-relation-context-scope-boundary-remind-me.md`, `validation-relation-context-field-nofixedpoint.md`

## Purpose

Turn the relation-context field into one reusable body rule.

## PROPOSAL

- tension:
  - the body must stay re-enterable without reproducing the full graph
- move:
  - keep visible:
    - direct `Depends on`
    - one local-state line
    - the move itself
  - move backlink and status propagation out of the body
- reasoning:
  - this keeps meaning visible while leaving reconciliation to support surfaces
- open boundary:
  - the basin still needs to decide whether support should be sidecar-per-artifact or basin-level

## Validation state

- positive validation links: `validation-relation-context-consolidation-i-meant-to-think-this-through.md`
- implementation links: `implementation-relation-context-package-we-can-build.md`
- implementation validation links: `validation-relation-context-package-this-should-feel.md`
- contradictory validation links:
- current acceptance state: implemented-validated
