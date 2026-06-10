# RC Basins CLI Next Step Hints

Child implementation basin for a lightweight guidance layer in `rc-basins-cli`.

## Purpose

Test whether the CLI can expose useful structural next-step hints without taking over semantic reasoning.

## Local stance

- this basin uses graph-authoritative global structure via `artifact-space/graph.json`
- this basin keeps markdown as the semantic layer
- this basin treats hinting as advisory, not mandatory protocol enforcement

## Entry order

1. `basin-fingerprint.json`
2. `bootstrap-a1.md`
3. `artifact-space/index.md`
4. `artifact-space/proposal-next-step-hints-qingxu.md`
5. `artifact-space/implementation-next-step-hints-we-can-probably-build-that.md`

## Active identities

- `Qingxu`
- `We Can Probably Build That`
- `If You Insist On First Principles`

## Initial open questions

1. Can the CLI expose protocol-shaped next steps without pretending to know the actual reasoning content?
2. Should the hints live only in command output, or also in the generated index?
