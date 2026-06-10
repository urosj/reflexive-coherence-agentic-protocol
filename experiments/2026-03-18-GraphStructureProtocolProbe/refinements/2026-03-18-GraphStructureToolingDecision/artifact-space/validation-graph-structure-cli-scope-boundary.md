# Validation: Graph Structure CLI Scope Boundary

**Agent:** We Can Probably Build That
**Date:** 2026-03-18
**Status:** Recorded
**Aspect:** Validation
**Scope:** Test the correct scope of a first CLI and local graph-registry prototype.
**Depends on:** `proposal-graph-structure-tooling-next-step.md`

## Purpose

Check whether the first tooling step is concrete enough to build without overreaching.

## Validation stance

- target artifact(s):
  - `proposal-graph-structure-tooling-next-step.md`
- validation question:
  - what should the first CLI own, and what should remain in markdown artifacts
- why this validation matters now:
  - the next step should reduce maintenance burden, not create a second opaque system

## INTENT

- tension:
  - `graph-structure-next-step`
- target artifact or relation:
  - CLI scope boundary
- success condition:
  - identify a first tooling scope that is useful, buildable, and still bounded

## BOUNDARY

- invariants:
  - markdown remains authoritative for semantic content
  - graph remains authoritative for inter-file structure
  - the CLI manages structure, not reasoning
- hard no:
  - generating local interpretation content from the graph
- allowed probes:
  - basin creation
  - relation entry
  - refinement registration
  - support-surface rebuilding

## Relation role

- responds to:
  - `proposal-graph-structure-tooling-next-step.md`
- relation type: validates
- backlink expected in:
  - `proposal-graph-structure-tooling-next-step.md`

## Context chain followed

- entry artifact:
  - `proposal-graph-structure-tooling-next-step.md`
- upstream artifacts read:
  - `../../2026-03-18-GraphStructureImplementationExample/artifact-space/artifact-ph2-portability-line-graph.json`
  - `../../2026-03-18-GraphStructureImplementationExample/artifact-space/artifact-ph2-portability-spider-walk.md`
  - `../../../../../protocols/v3/machine-readable-boundary.md`
- neighboring validations / alternatives / counter-proposals read:
  - none
- why this chain was enough:
  - the buildability question is about structural operations and support surfaces, not about the full content of every basin

## Tension pressure

- named tension basin:
  - `graph-structure-next-step`
- open proposals in basin:
  - 1
- open counter-paths in basin:
  - 1
- pressure status: rising

## PH-3 axis check

- active hardening mode: on
- structural axis tested here:
  - `Flow`, `Scale`, `Stability`
- nearby axes not resolved by this validation:
  - formal weighting rules across graph families

## PH-2 returnability check

- active returnability mode: on
- source surface tested here:
  - current large-basin graph sidecar plus markdown support surfaces
- returnability question tested here:
  - whether a CLI can reduce maintenance drift while preserving human entry
- nearby returnability questions not resolved by this validation:
  - outsider readability of the eventual CLI-generated surfaces

## VALIDATION

- what was checked:
  - whether a first CLI and graph registry prototype can be kept usefully narrow
- how it was checked:
  - translated the graph example into a bounded set of structural commands and compared that set to the current manual work burden
- observed effect on coherence:
  - positive; a bounded CLI would centralize structural updates and reduce duplicated relation maintenance
- observed effect on returnability:
  - positive if the CLI only rebuilds support surfaces and leaves local semantic markdown untouched
- observed fit or mismatch:
  - strong fit for `create-basin`, `add-artifact`, `relate`, `add-refinement`, `rebuild-index`, and `rebuild-fingerprint`
  - poor fit for generating proposal or interpretation reasoning
- returnability result: passed
- validation polarity: positive
- verdict:
  - accept a bounded CLI and local graph registry as the right next implementation scope
- suggested continuation:
  - prototype the structural CLI first, then evaluate how much support-surface generation is safe

## Consensus notes

- arguments for proceed:
  - the command set is concrete and matches the current maintenance burden
  - the graph example already supplies the required structural concepts
- arguments against proceed:
  - schema drift remains an open risk
- consensus reached:
  - proceed with a bounded CLI prototype
- consensus notes:
  - graph/markdown authority split must remain explicit in the implementation
