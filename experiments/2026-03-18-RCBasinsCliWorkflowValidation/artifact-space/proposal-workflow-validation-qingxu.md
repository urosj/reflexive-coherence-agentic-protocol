# Proposal: Workflow Validation

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** Implemented
**Aspect:** Proposal
**Scope:** Evaluate whether `rc-basins-cli` can drive the structure of a real medium-size basin family while markdown remains the semantic layer.
**Depends on:** `../../implementation/specifications/rc-basins-cli-v0.1.md`, `../../implementation/src/rc_basins_cli.py`, `../2026-03-18-GraphStructureProtocolProbe/basin-fingerprint.json`, `../2026-03-18-GraphStructureProtocolProbe/refinements/2026-03-18-GraphStructureToolingDecision/basin-fingerprint.json`

## Purpose

Open a live workflow basin that uses `rc-basins-cli` from the start and tests whether the graph-structure probe prediction survives actual basin use.

## Invitation

- what participation is being invited:
  - a live use test of graph-authoritative basin structure with one parent basin and one child refinement
- why this invitation matters now:
  - the architecture and replay lines are already strong, but the tool still needs proof that it can carry a real workflow rather than only replay or synthetic setup
- what should remain open:
  - whether support-surface legibility remains strong enough once the graph drives structure across parent and child basins

## INTENT

- tension:
  - `rc-basins-cli-live-workflow`
- target artifact or direction:
  - a complete medium-size basin family driven structurally by `rc-basins-cli`
- success condition:
  - the basin family reaches coherent proposal, implementation, validation, interpretation, and child refinement surfaces without manual relation bookkeeping

## BOUNDARY

- invariants:
  - markdown remains authoritative for reasoning content
  - `artifact-space/graph.json` remains authoritative for inter-file structure
  - the experiment should stress a parent-plus-child topology, not just a flat basin
- hard no:
  - hand-repairing graph relations behind the tool and then claiming the workflow was CLI-driven
- allowed probes:
  - creation flow
  - relation wiring
  - support-surface rebuild quality
  - validation and returnability fit

## Relation role

- responds to, if any:
  - `../2026-03-18-GraphStructureProtocolProbe/artifact-space/proposal-graph-structure-protocol-extension-qingxu.md`
- relation type: validates
- backlink expected in:
  - `implementation-workflow-run-we-can-probably-build-that.md`

## Context chain followed

- entry artifact:
  - `../../implementation/specifications/rc-basins-cli-v0.1.md`
- upstream artifacts read:
  - `../../implementation/src/rc_basins_cli.py`
  - `../2026-03-18-GraphStructureProtocolProbe/basin-fingerprint.json`
  - `../2026-03-18-GraphStructureProtocolProbe/refinements/2026-03-18-GraphStructureToolingDecision/basin-fingerprint.json`
- neighboring validations / alternatives / counter-proposals read:
  - none
- why this chain was enough:
  - the basin exists to test live workflow support, not to reopen the graph-theory argument from scratch

## Tension pressure

- named tension basin:
  - `rc-basins-cli-live-workflow`
- open proposals in basin:
  - 1
- open counter-paths in basin:
  - 1
- pressure status: rising

## PH-3 axis check

- active hardening mode: on
- candidate structural axes under pressure:
  - `Boundary`, `Flow`, `Phase`, `Scale`, `Stability`
- axes intentionally not being tested yet:
  - none
- why this axis set is enough for now:
  - the workflow question is itself structural: tool boundary, graph-to-surface flow, setup-to-validation phase changes, parent/child scale, and surface stability under repeated mutations

## PH-2 returnability check

- active returnability mode: on
- source surface or compressed source under test:
  - graph-backed support surfaces for a parent basin and one child refinement
- target pickup or portability claim:
  - graph-backed structure can support returnable human-readable workflow without manual relation upkeep
- target returnability grade, if any:
  - none yet; this basin is workflow validation, not a formal portability probe
- why this source is enough for now:
  - the basin directly exposes whether returnable support surfaces remain usable under live graph-driven mutation

## Derivation

- source artifact(s):
  - `../../implementation/specifications/rc-basins-cli-v0.1.md`
  - `../2026-03-18-GraphStructureProtocolProbe/basin-fingerprint.json`
  - `../2026-03-18-GraphStructureProtocolProbe/refinements/2026-03-18-GraphStructureToolingDecision/basin-fingerprint.json`
- source concept(s) / principle(s) / invariant(s):
  - graph-authoritative structure
  - markdown-authoritative meaning
  - live replay should lead to live workflow proof, not permanent dependence on architecture basins
- decision rule:
  - if the CLI can carry one real parent-plus-child family cleanly, the graph-structure probe gains live workflow support
- alternatives considered:
  - continue only with replay basins
  - widen CLI features before proving workflow use
- chosen proposal because:
  - a live workflow test is the shortest path from implementation landing to meaningful evidence

## PROPOSAL

- proposed continuation:
  - run this basin family through `rc-basins-cli` for structural creation, relation wiring, refinement handling, rebuild, and validation while writing markdown content by hand
- why this over alternatives:
  - it tests the graph/markdown authority split directly under real use
- expected effect on coherence:
  - the basin family should keep structure synchronized without separate manual bookkeeping artifacts
- expected effect on returnability:
  - a participant should still be able to re-enter through markdown surfaces without learning the graph registry first
- likely implementation paths:
  - parent workflow basin
  - child support-surface legibility check
  - final structural validation with both `validate-structure` and `protocol_lint.py`
- likely validation questions:
  - does the graph remain authoritative in practice
  - does markdown remain sufficient for local meaning
  - do the rebuilt support surfaces stay usable

## Validation state

- positive validation links:
  - `validation-workflow-structure-fit-if-you-insist-on-first-principles.md`
  - `validation-workflow-legibility-check-this-should-feel-easier-to-enter.md`
- contradictory validation links:
  - none
- current acceptance state: implemented
