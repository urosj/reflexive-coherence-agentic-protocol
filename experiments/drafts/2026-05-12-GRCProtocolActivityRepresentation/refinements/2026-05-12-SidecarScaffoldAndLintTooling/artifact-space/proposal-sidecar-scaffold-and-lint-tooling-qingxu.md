# Proposal: Sidecar Scaffold And Lint Tooling

**Agent:** Qingxu
**Date:** 2026-05-12
**Status:** Proposed
**Aspect:** Proposal
**Scope:** First bounded code slice for sidecar scaffold and lint support.
**Depends on:** `../../../artifact-space/interpretation-sidecar-spec-checklist-parent-integration-qingxu.md`

## Purpose

This proposal defines the first code-oriented sidecar tooling slice: create a scaffold command or mode and a lint command or mode for LGRC-style protocol sidecars. It explicitly excludes semantic generation, LGRC role assignment, visualization, routing, ranking, and PyGRC runtime integration.

## PROPOSAL

- proposed continuation:
  - add tooling support for sidecar scaffolding and sidecar linting;
  - keep the first implementation slice read-only with respect to source basins except for creating the sidecar artifact in the owner basin;
  - require manual authoring for event significance, LGRC-style roles, and phenomenology rationales.
- why this over alternatives:
  - the parent integration accepted only bounded tooling;
  - scaffold/lint support reduces formatting drift without pretending to understand the semantic event path;
  - generation or visualization would reopen the exact mechanism-risk and runtime-boundary concerns the validations blocked.
- expected effect on coherence:
  - sidecar artifacts become structurally consistent;
  - required fields become checkable;
  - future basin authors get a repeatable artifact shape without changing protocol authority.
- expected effect on returnability:
  - returning agents can trust that a sidecar has the required sections and source-backed fields before reading its content;
  - missing authority notes, missing rationales, absolute paths, and unsafe sorting can be caught early.
- likely validation questions:
  - does the proposed tooling enforce shape without generating semantics?
  - should sidecar lint live inside `protocol_lint.py`, `rc_basins_cli.py`, or a separate helper?
  - which conditions should be errors versus warnings?

## Proposed Commands Or Modes

Exact CLI names can be decided during implementation, but the first slice should provide two capabilities.

### 1. Scaffold Sidecar

Candidate names:

- `rc-basins-cli add-sidecar`
- `rc-basins-cli add-artifact --sidecar-template`
- `sidecar_tool.py scaffold`

Required inputs:

- owner basin path;
- target/source basin path;
- concrete user question;
- sidecar slug;
- agent identity.

Output:

- a markdown artifact in the owner basin;
- scaffolded sections for:
  - user question;
  - sidecar boundary;
  - source packet;
  - authority legend;
  - event replay set;
  - comparison against existing surfaces;
  - BDD acceptance check;
  - validation state.

The scaffold must leave semantic fields as placeholders. It must not infer event significance, role labels, or phenomenology rationales.

### 2. Lint Sidecar

Candidate names:

- `rc-basins-cli lint-sidecar`
- `protocol_lint.py --sidecars`
- `sidecar_tool.py lint`

Required checks:

- required top-level sections exist;
- concrete user question exists before event table;
- source backlinks are project-relative;
- no machine-local home-directory paths;
- every event has `event_id`;
- every event has `event_order`;
- every event has `move_kind`;
- every event has `source_backlinks`;
- every event has `authority_note`;
- every event has `phenomenology_rationale`;
- `budget_hint` and `weight_hint` are present or explicitly marked `none` / `not applicable`;
- comparison section mentions `graph.json`, `show-budget`, artifact weights, and interpretation artifacts;
- BDD section mentions long-gap re-entry, drift recovery, handoff cost, anti-ranking drift, LGRC boundary audit, and `show-budget` wins control;
- no default sorting by budget, weight, event count, activity, or recency without explicit non-ranking diagnostic label;
- no PyGRC runtime claim unless explicit runtime evidence is linked.

## Error Versus Warning Proposal

Hard errors:

- missing user question;
- missing required event fields;
- missing `authority_note`;
- missing `phenomenology_rationale`;
- absolute local filesystem paths;
- runtime claim without runtime evidence;
- default ranking/sorting language by budget, weight, activity, event count, or recency.

Warnings:

- no `show-budget` command recorded for a v0.3 target;
- no inactive/null/rejected path recorded;
- no blocked misuse or near-closure risk recorded;
- no explicit statement of where the sidecar loses to existing surfaces.

Manual-only:

- selecting events;
- assigning LGRC-style roles;
- writing phenomenology rationales;
- deciding pass/mixed/fail;
- deciding whether a sidecar is unnecessary.

## Non-Goals

This tooling slice must not implement:

- automatic semantic event generation;
- automatic LGRC role assignment;
- phenomenology inference from graph shape;
- PyGRC runtime integration;
- visualization;
- dashboard views;
- automatic routing;
- ranking or scoring;
- replacement authority for `graph.json`, `show-budget`, artifact weights, or interpretations.

## Validation state

- implementation links:
- positive validation links:
  - `validation-tooling-proposal-protocol-fit-protocolengineer.md`
  - `validation-tooling-proposal-returnability-fit-uxreturnabilityreviewer.md`
  - `validation-tooling-proposal-mechanism-risk-mechanismdesigncritic.md`
  - `validation-tooling-proposal-implementation-feasibility-implementationtoolingengineer.md`
- contradictory validation links:
- current acceptance state: validated-locally-prototype-copied
