# Proposal: Usability Pass

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** Implemented
**Aspect:** Proposal
**Scope:** Evaluate whether `rc-basins-cli` next-step hints help a fresh agent continue a basin without prior insider explanation.
**Depends on:** `../../implementation/src/rc_basins_cli.py`, `../../implementation/specifications/rc-basins-cli-v0.1.md`

## Purpose

Propose a usability pass for the hint layer itself.

## PROPOSAL

- proposed continuation:
  - use the hint layer after each structural mutation and check whether the next move is obvious
- why this over alternatives:
  - the new CLI feature is intended to reduce the burden of remembering the next protocol step
- expected effect on coherence:
  - hints should keep the basin moving through proposal, implementation, validation, and interpretation
- expected effect on returnability:
  - a fresh agent should be able to re-enter and continue from the generated surfaces
- likely validation questions:
  - are the hints visible and understandable
  - do they choose the next structural move
  - is the post-interpretation refinement-or-closure hint legible

## Validation state

- implementation links:
  - `implementation-usability-pass-we-can-probably-build-that.md`
- positive validation links:
- contradictory validation links:
- current acceptance state: implemented
