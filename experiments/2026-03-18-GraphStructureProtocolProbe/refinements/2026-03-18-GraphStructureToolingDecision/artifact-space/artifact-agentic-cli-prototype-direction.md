# Artifact: Agentic CLI Prototype Direction Note

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** Recorded
**Aspect:** Support
**Scope:** Record what the existing graph-cli prototype already demonstrated and how it should influence the next tooling step.
**Depends on:** `../../../../../implementation/prototypes/graph-cli-prototype/agentic-basin-cli.md`, `../../../../../implementation/prototypes/graph-cli-prototype/agentic-cli-quick-reference.md`, `../../../../../implementation/prototypes/graph-cli-prototype/query-patterns.md`

## Purpose

Preserve the prototype feedback as direct evidence for the tooling decision without confusing it with the stricter graph-authoritative CLI design.

## Prototype findings

Observed outcome from running the prototype:

- agentic-first is not structurally necessary but is practically valuable
- time-cost reduction looked very large for operations
- re-entry became materially faster
- protocol invariance was preserved
- human agency remained intact because raw files were still readable directly

Operational conclusion from that run:

- optional agentic-first tooling already looks justified for medium-to-large basins
- small basins should still prefer the simpler direct protocol path

## Why this matters

This does not settle the architecture.

It does show something important:

- the operational need for tooling is now independently supported
- a convenience/operator layer is not merely speculative
- the stricter graph-structure line should therefore focus on structural authority, not on re-proving whether tooling is useful at all

## Boundary

What this prototype supports:

- the value of a tooling layer
- the value of an optional operator/query surface
- the value of preserving raw-file inspection

What this prototype does not yet settle:

- graph as the authoritative global structure layer
- local graph registry format
- CLI command boundary for the final structural tool
- protocol integration

## Local conclusion

Treat the prototype as positive directional evidence:

- use it to support the move into tooling
- do not mistake it for the final structural CLI design
- build the bounded graph-authoritative CLI first
- layer optional agentic/operator affordances on top later if the structural base remains clean
