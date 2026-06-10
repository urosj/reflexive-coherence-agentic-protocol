# Proposal: Next Step Hints

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** Implemented
**Aspect:** Proposal
**Scope:** Add lightweight structural next-step hints to `rc-basins-cli` so agents get protocol-shaped guidance after mutations and inside generated index surfaces.
**Depends on:** `../../artifact-space/implementation-rc-basins-cli-v0-1-we-can-build.md`, `../../artifact-space/interpretation-rc-basins-cli-v0-1-qingxu.md`

## Purpose

Propose a bounded communication improvement inside `v0.1`: the CLI should not just mutate structure, it should also tell agents what structurally likely next steps remain open.

## PROPOSAL

- proposed continuation:
  - add an `Open next steps` section to generated indexes
  - print advisory next-step hints after mutating commands
- why this over alternatives:
  - it helps agents continue the protocol without requiring the tool to generate semantic reasoning
- expected effect on coherence:
  - agents should be less likely to forget iterations, validations, or interpretations after structural mutations
- expected effect on returnability:
  - the generated index becomes slightly more actionable without ceasing to be a structural surface
- likely validation questions:
  - are the hints useful
  - are they too prescriptive
  - do they stay within the structure/meaning authority split

## Validation state

- implementation links:
  - `implementation-next-step-hints-we-can-probably-build-that.md`
- positive validation links:
  - `validation-next-step-hints-structure-if-you-insist-on-first-principles.md`
- contradictory validation links:
  - none
- current acceptance state: implemented
