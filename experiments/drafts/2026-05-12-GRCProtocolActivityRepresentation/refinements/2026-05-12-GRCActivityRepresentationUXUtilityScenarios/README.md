# GRC Activity Representation UX Utility Scenarios

This refinement defines UX/utility scenarios before implementing the LGRC-style activity sidecar.

## Purpose

The parent and mapping-design child have validated that a bounded sidecar may be implemented, but they have not yet made the user value concrete enough. This basin asks what the system should enable in practice that is currently hard to do with `graph.json`, `show-budget`, artifact weights, and interpretation artifacts alone.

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

- define concrete usage scenarios before sidecar implementation
- express the scenarios in a BDD-style form where possible
- distinguish existing v0.3 utility from proposed dynamic-replay utility
- decide which scenarios are acceptance gates for the implementation
- reject scenarios that would require ranking, dashboarding, authority replacement, or direct PyGRC runtime integration

## Initial open questions

1. What can a user or agent do with the sidecar that is hard to do now?
2. Which scenarios justify implementation rather than adding maintenance surface?
3. Which scenarios are out of scope because they turn activity replay into ranking, automation, or authority?
