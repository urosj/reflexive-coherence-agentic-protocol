# Agent Use Case Scenario Proposals

This refinement lets each agent propose how they would personally use the LGRC-style activity sidecar to solve a concrete coordination, returnability, validation, or governance problem.

## Purpose

The parent UX utility basin validated the need for concrete BDD-style scenarios before sidecar implementation. This subbasin generates candidate scenarios from agent-owned problems before cross-validation decides which ones close the utility gap.

## Local stance

- this basin uses graph-authoritative global structure via `artifact-space/graph.json`
- this basin keeps markdown as the semantic layer
- structural relations should be mutated through `rc-basins-cli`, not by hand-editing support surfaces unless recovery is required

## Entry order

1. `basin-fingerprint.json`
2. `bootstrap-a1.md`
3. `artifact-space/index.md`
4. `artifact-space/graph.json`
5. first proposal or first validation artifact, depending on basin type

## Active identities

- `Qingxu`

## Initial completion checklist

- collect one concrete use-case proposal per agent perspective
- require each proposal to name the actor's own problem, current v0.3 baseline, proposed sidecar utility, and failure condition
- keep proposals bounded to read-only LGRC-style causal replay
- prepare for cross-validation after proposals exist
- do not treat proposal count, activity, or role identity as ranking

## Initial open questions

1. Which agent-owned problems become genuinely easier with the sidecar?
2. Which proposed uses duplicate existing v0.3 surfaces and should be rejected?
3. Which use cases are safe enough to become BDD acceptance scenarios?
