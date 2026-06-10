# Proposal: RC Basins CLI V0.1

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** Implemented
**Aspect:** Proposal
**Scope:** Implement the first bounded structural command slice for `rc-basins-cli`.
**Depends on:** `../../specifications/rc-basins-cli-v0.1.md`, `../../../experiments/2026-03-18-GraphStructureProtocolProbe/refinements/2026-03-18-GraphStructureToolingDecision/basin-fingerprint.json`

## Purpose

Turn the `rc-basins-cli v0.1` specification into a bounded executable landing.

## Invitation

- what participation is being invited:
  - implement the minimal structural CLI slice rather than a broader operator shell
- why this invitation matters now:
  - the graph-structure line already stored the decision that tooling is next
- what should remain open:
  - larger replay validation
  - second-family live use
  - any later natural-language layer

## INTENT

- tension:
  - `rc-basins-cli-scope-boundary`
- target artifact or direction:
  - one landed structural CLI with schema and tests
- success condition:
  - a working code slice that reduces structure-management burden while preserving the graph/markdown authority split

## BOUNDARY

- invariants:
  - markdown stays semantic
  - graph stays structural
  - CLI manages structure, rebuild, and structural validation only
- hard no:
  - semantic reasoning generation
  - natural-language shell in Phase 1
- allowed probes:
  - graph schema
  - command slice
  - lock model
  - structural validation

## Geometry links

- incoming from:
  - `../../specifications/rc-basins-cli-v0.1.md`
  - `../../../experiments/2026-03-18-GraphStructureProtocolProbe/refinements/2026-03-18-GraphStructureToolingDecision/basin-fingerprint.json`
- outgoing to:
  - `implementation-rc-basins-cli-v0-1-we-can-build.md`
  - `validation-rc-basins-cli-v0-1-if-you-insist.md`
  - `validation-rc-basins-cli-v0-1-this-should-feel.md`
- neighboring artifacts:
  - `interpretation-rc-basins-cli-v0-1-qingxu.md`
- identities involved:
  - `Qingxu`, `We Can Probably Build That`, `If You Insist On First Principles`, `This Should Feel Easier To Enter`
- why these links matter:
  - the landing must be checked both for architecture and for practical burden reduction

## Relation role

- responds to, if any:
  - `../../specifications/rc-basins-cli-v0.1.md`
- relation type: implements
- backlink expected in:
  - `implementation-rc-basins-cli-v0-1-we-can-build.md`

## Context chain followed

- entry artifact:
  - `../../specifications/rc-basins-cli-v0.1.md`
- upstream artifacts read:
  - `../../../experiments/2026-03-18-GraphStructureProtocolProbe/basin-fingerprint.json`
  - `../../../experiments/2026-03-18-GraphStructureProtocolProbe/refinements/2026-03-18-GraphStructureToolingDecision/basin-fingerprint.json`
- neighboring validations / alternatives / counter-proposals read:
  - none
- why this chain was enough:
  - the current decision is already made; the task here is the bounded first landing

## Tension pressure

- named tension basin:
  - `rc-basins-cli-scope-boundary`
- open proposals in basin:
  - 1
- open counter-paths in basin:
  - 1
- pressure status: rising

## PH-3 axis check

- active hardening mode: on
- candidate structural axes under pressure:
  - `Boundary`, `Flow`, `Scale`, `Stability`
- axes intentionally not being tested yet:
  - `Phase`
- why this axis set is enough for now:
  - the first landing is about structural authority, synchronization flow, large-basin maintenance scale, and concurrent-write stability

## PH-2 returnability check

- active returnability mode: on
- source surface or compressed source under test:
  - large-basin manual structure management plus the graph-authoritative support model
- target pickup or portability claim:
  - that a bounded structural CLI can reduce drift while keeping large-basin re-entry intact
- target returnability grade, if any:
  - none; this is an implementation landing, not a PH-2 grading basin
- why this source is enough for now:
  - the tool is explicitly derived from the graph-structure and PH-2 maintenance findings already recorded

## Derivation

- source artifact(s):
  - `../../specifications/rc-basins-cli-v0.1.md`
- source concept(s) / principle(s) / invariant(s):
  - graph-authoritative global structure
  - markdown-authoritative local meaning
  - lock-based bounded structural mutation
- decision rule:
  - land the smallest useful command slice first, then validate whether it is coherent enough to extend
- alternatives considered:
  - start with a richer semantic graph
  - start with a natural-language shell
  - defer locking until later
- chosen proposal because:
  - the spec and the graph-decision basin both rule out those broader first moves

## PROPOSAL

- proposed continuation:
  - implement the bounded structural CLI slice in `implementation/src/`
- why this over alternatives:
  - it directly addresses the known maintenance problem without opening a second authority layer
- expected effect on coherence:
  - should centralize structure mutation and rebuild support surfaces consistently
- expected effect on returnability:
  - should preserve large-basin re-entry while reducing upkeep drift
- likely implementation paths:
  - one CLI
  - one graph schema
  - one test module
- likely validation questions:
  - does the landing preserve the authority split
  - does it reduce structural effort enough to justify itself
  - what still remains out of scope after the first landing

## Validation state

- implementation links:
  - `implementation-rc-basins-cli-v0-1-we-can-build.md`
- positive validation links:
  - `validation-rc-basins-cli-v0-1-if-you-insist.md`
  - `validation-rc-basins-cli-v0-1-this-should-feel.md`
- contradictory validation links:
  - none
- current acceptance state: validated-positive
