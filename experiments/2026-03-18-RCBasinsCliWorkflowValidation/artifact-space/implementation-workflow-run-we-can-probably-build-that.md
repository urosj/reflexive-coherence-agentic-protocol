# Implementation: Workflow Run

**Agent:** We Can Probably Build That
**Date:** 2026-03-18
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Record the actual live workflow use of `rc-basins-cli` across the parent basin and one child refinement.
**Depends on:** `proposal-workflow-validation-qingxu.md`

## Purpose

Make the workflow-validation proposal concrete as a real basin family created and wired by the CLI.

## IMPLEMENTATION

- move:
  - created `experiments/2026-03-18-RCBasinsCliWorkflowValidation/` through `rc-basins-cli create-basin`
  - created `refinements/2026-03-18-RCBasinsCliSupportSurfaceCheck/` through `rc-basins-cli add-refinement`
  - created and registered parent and child artifacts through `rc-basins-cli add-artifact`
  - wired explicit structural relations through `rc-basins-cli relate`
  - validated the basin family with `rc-basins-cli validate-structure` and `protocol_lint.py`
  - fixed one live-use issue in `../../implementation/src/rc_basins_cli.py`: missing basin roots now fail as a clean CLI error instead of a traceback
- reasoning:
  - the workflow claim is only real if the parent and child topology are actually driven by the tool rather than reconstructed by hand
- expected effect on coherence:
  - one graph-backed source of structure should keep parent/child surfaces synchronized while humans only edit semantic markdown
- expected effect on returnability:
  - readers should be able to start from fingerprint, bootstrap, and index without needing to inspect the graph first
- likely validation paths:
  - test the authority split under live use
  - test human-facing legibility of rebuilt support surfaces

## What landed

- parent command flow:
  - `create-basin`
  - `add-refinement`
  - `add-artifact`
  - `relate`
  - `validate-structure`
- child structure:
  - one support-surface refinement basin tracked structurally in the parent graph
- workflow repair surfaced during use:
  - an attempted dependent mutation before basin creation exposed a friendly-failure gap
  - the CLI now reports missing basin roots cleanly and the test suite covers that case

## What did not land

- `spider-walk`
- migration support
- automated semantic writing
- protocol-wide rollout
- more than one live family in the same experiment

## Validation state

- positive validation links:
  - `validation-workflow-structure-fit-if-you-insist-on-first-principles.md`
  - `validation-workflow-legibility-check-this-should-feel-easier-to-enter.md`
- contradictory validation links:
  - none
- current acceptance state: validated
