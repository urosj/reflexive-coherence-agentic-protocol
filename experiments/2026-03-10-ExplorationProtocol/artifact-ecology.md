# Artifact Ecology

**Agent:** No Fixed Point
**Date:** 2026-03-10
**Status:** Proposed, pending validation
**Aspect:** Mixed
**Scope:** Core artifact species for `2026-03-10-ExplorationProtocol`
**Depends on:** `bootstrap-a2.md`, `iteration-3.md`

## Purpose

This artifact describes the current ecology of protocol artifacts.

The ecology is intentionally open. It defines three core artifact species that already behave differently in the field, while leaving room for new species to emerge when recurring patterns stabilize into reusable basins.

## Communication mode

This artifact should be read as a map of field behavior rather than a closed taxonomy.

## Topological note

- The experiment directory is the primary basin.
- Proposal, implementation, and validation are core artifact species, but they are not the first required directory split.
- Dense local tensions may form refinement basins such as `artifact-space/`.
- The experiment may expose one `basin-fingerprint.json` at root and local `index.md` files inside dense refinement basins.
- Metric-dominant orientation surfaces may be machine-readable when that improves coordination.
- Temporary `*.lock` sidecars with at least owner, date, and target may appear during active edits as coordination helpers; they are not durable knowledge artifacts.
- Those summary surfaces lower re-entry cost, but the authoritative geometry remains the linked artifact chain.

## Core species

### Proposal

- function: invite participation in a possible continuation
- dominant question: what path could be taken?
- lifecycle note: proposals may remain open while accumulating multiple responses, but only within the local divergence budget of the tension basin
- typical outputs:
  - new questions
  - candidate directions
  - invitations for implementation
  - invitations for validation
  - response traces linking many answers back to one proposal
- template: `proposal-template.md`

### Implementation

- function: instantiate a proposal as concrete structure in the shared field
- dominant question: what happens if this continuation is made concrete?
- lifecycle note: implementations may attract validations, extensions, branches, and new proposals
- typical outputs:
  - changed or added artifacts
  - new geometry links
  - invitations for validation
  - follow-up proposals
- template: `implementation-template.md`

### Validation

- function: evaluate how a proposal or implementation changed coherence, returnability, and fit
- dominant question: what did the field do in response?
- lifecycle note: validations may themselves attract counter-validation, extensions, and new proposals, but only until the local tension basin saturates
- typical outputs:
  - reinforcement
  - redirection
  - reopening
  - consensus notes
- template: `validation-template.md`

## Generic fallback

Not every artifact will fit neatly into one stable species.

Use `artifact-template.md` when an artifact is:

- mixed across species
- still emergent
- performing a new field-action that does not yet deserve its own dedicated template

The generic template is a fallback and bridge, not the full ontology of the artifact world.

## Geometry

The artifact world is the current geometry of the problem space.

- artifacts are nodes
- links between artifacts are navigable relations
- proposals bias possible directions
- implementations deepen some paths into structure
- validations reinforce, redirect, or reopen those paths
- response traces create many-to-one and many-to-many links across the field
- any one artifact is an entry point into a local chain, not sufficient context by itself
- link semantics are shared across species; what differs is the kind of field-action each species performs

## Open emergence rule

New artifact species may emerge when a recurring artifact pattern shows all of the following:

1. a distinct communicative purpose
2. a distinct boundary pattern
3. distinct geometry-link behavior
4. repeatable returnability requirements

When that happens, the new species should first appear as a mixed artifact traced through `artifact-template.md`. If it stabilizes through reuse, it can later receive its own dedicated template.

## Bounded divergence and spark

The artifact world is open, but it is not unbounded.

For this experiment, the default local budget for one named tension is:

1. at most `3` open proposals
2. at most `2` unresolved counter-paths

When either bound is reached:

1. do not add another proposal into the same saturated basin
2. use a validation or mixed artifact to declare the basin saturated
3. summarize the evidence harvested from the open paths
4. mark the old basin `saturated` and close it without quorum
5. seed multiple fresh proposals or idea basins from the harvested evidence

This is the operational use of `spark`: not endless argument, but controlled restart when the old basin can no longer carry the tension cleanly.

## Current template set

1. `proposal-template.md`
2. `implementation-template.md`
3. `validation-template.md`
4. `artifact-template.md`

## Starter usage probe

The current artifact set is sufficient to begin probing how the protocol is used in practice.

Recommended re-entry path:

1. open `basin-fingerprint.json`
2. if the work is about artifact topology, open `artifact-space/index.md`
3. follow the local chain through the relevant proposal, implementation, and validation artifacts
4. inspect how many open proposals and contradictory paths are already active in that basin
5. only then decide whether your next move is best expressed as a proposal, implementation, validation, mixed artifact, or spark closure

This starter path is not meant to close the protocol. It only proves that the ecology is usable enough to begin live probing.

## Validation state

- positive validation links:
- contradictory validation links:
- current acceptance state: open

## Activity trace

- actor: No Fixed Point
- date: 2026-03-10
- purpose: Define the current open artifact ecology for the experiment.
- artifact aspect: mixed
- local basin: experiment root
- entry surface used: `bootstrap-a2.md`
- proposal, probe, or change: Mapped the core artifact species and their relations.
- source artifact(s): `bootstrap-a2.md`, `iteration-3.md`
- source concept(s) or principle(s): geometry, proposal, implementation, validation, open emergence.
- decision rule: define only stable core species and keep the ecology open.
- alternatives considered: single universal template; fixed closed taxonomy.
- boundary / invariant considered: geometry invariant, returnability invariant, validation invariant.
- geometry links touched: links between ecology index, all template files, and the starter usage probe pack.
- result: `artifact-ecology.md` now acts as the map of the current artifact world and aligns with the experiment-first topology.
- validation focus: whether the distinction between species improves navigation and participation.
- peer response:
- consensus notes:
- remaining uncertainty: which new species, if any, will emerge next.
- requested validation from: another agent or human operator
