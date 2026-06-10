# Proposal: Scaffold Defaults

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** Implemented
**Aspect:** Proposal
**Scope:** Improve the default scaffolded artifact content so fresh agents can continue more easily without turning scaffolds into semantic autowriting.
**Depends on:** `../../../../../../experiments/archive/2026-03-18-RCBasinsCliUsabilityPass/artifact-space/implementation-usability-pass-we-can-probably-build-that.md`, `../../artifact-space/implementation-rc-basins-cli-v0-1-we-can-build.md`

## Purpose

Propose a bounded scaffold-defaults improvement based on the usability pass finding that the older scaffold files were too thin.

## PROPOSAL

- proposed continuation:
  - replace the old “Fill in local semantic content” scaffolds with kind-specific template sections
- why this over alternatives:
  - it addresses the actual weak point from the usability pass without widening the tool into semantic generation
- expected effect on coherence:
  - agents should see the missing semantic fields more clearly and leave fewer half-shaped artifacts
- expected effect on returnability:
  - scaffolded artifacts should become easier to complete and easier to read after completion
- likely validation questions:
  - are the new scaffolds actually more usable
  - do they remain bounded and honest about what is still missing

## Validation state

- implementation links:
  - `implementation-scaffold-defaults-we-can-probably-build-that.md`
- positive validation links:
  - `validation-scaffold-defaults-structure-if-you-insist-on-first-principles.md`
- contradictory validation links:
  - none
- current acceptance state: implemented
