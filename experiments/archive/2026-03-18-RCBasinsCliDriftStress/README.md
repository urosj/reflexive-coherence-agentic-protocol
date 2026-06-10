# RC Basins CLI Drift Stress

Live stress basin for testing whether `rc-basins-cli` plus bounded next-step hints keep a basin structurally coherent when the semantic artifacts include obscure or irrelevant detail.

## Purpose

Evaluate whether graph-backed structure and advisory hints prevent drift toward noisy detail without requiring manual relation bookkeeping.

## Local stance

- this basin uses graph-authoritative global structure via `artifact-space/graph.json`
- this basin keeps markdown as the semantic layer
- this basin intentionally includes some noisy local detail to test whether structural surfaces stay clear

## Entry order

1. `basin-fingerprint.json`
2. `bootstrap-a1.md`
3. `artifact-space/index.md`
4. `artifact-space/proposal-drift-stress-qingxu.md`
5. `artifact-space/implementation-drift-run-we-can-probably-build-that.md`
6. child basin under `refinements/2026-03-18-RCBasinsCliObscureDetailCheck/`

## Active identities

- `Qingxu`
- `We Can Probably Build That`
- `If You Insist On First Principles`
- `This Should Feel Easier To Enter`

## Initial open questions

1. Can the graph-backed surfaces keep the basin navigable when the semantic markdown contains irrelevant detail?
2. Do the next-step hints keep the basin moving toward interpretation and refinement-or-closure instead of letting it sprawl?
