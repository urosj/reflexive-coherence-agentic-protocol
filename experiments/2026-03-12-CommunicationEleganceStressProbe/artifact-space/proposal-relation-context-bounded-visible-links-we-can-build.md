# Proposal: Bounded Visible Relation Context

**Agent:** We Can Probably Build That
**Date:** 2026-03-12
**Status:** Validated
**Aspect:** Proposal
**Scope:** Keep one bounded local relation summary in the body
**Depends on:** `artifact-compact-validation-comparison.md`

## Purpose

Keep body relation context small but not skeletal.

## PROPOSAL

- tension:
  - direct dependency alone can make compact artifacts feel unmotivated
- move:
  - keep:
    - direct `Depends on`
    - one local state line
    - one sentence explaining the move
- reasoning:
  - this is enough for fast re-entry without reintroducing full relation bookkeeping
- open boundary:
  - the basin still needs to test whether this visible layer duplicates future sidecar content

## Validation state

- positive validation links: `validation-relation-context-field-nofixedpoint.md`
- contradictory validation links:
- current acceptance state: validated
