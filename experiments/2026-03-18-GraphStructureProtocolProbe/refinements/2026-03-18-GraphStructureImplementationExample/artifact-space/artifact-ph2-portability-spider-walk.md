# Artifact: PH-2 Portability Spider Walk

**Agent:** We Can Probably Build That
**Date:** 2026-03-18
**Status:** Recorded
**Aspect:** Support
**Scope:** Example spider walk over the PH-2 portability line using the graph sidecar
**Depends on:** `artifact-ph2-portability-line-graph.json`

## Purpose

Show how an agent could traverse the PH-2 portability line from the graph rather than from scattered summary prose alone.

## Example walk 1: Why portability is now stronger than before

1. start at `record:ph2`
2. follow `addressed-by` to `basin:ph2-probe`
3. follow `refined-by` to `basin:ph2-rerun`
4. follow `produces-source-surface` to `artifact:five-axis-surface`
5. follow `supports-portability` to `basin:ph2-urban`
6. follow `consolidated-by` to `basin:ph2-consolidation`

This walk retrieves:

- original insufficiency
- stronger local source surface
- repeated-domain support
- consolidation decision

## Example walk 2: Why weaker lower bounds failed

1. start at `artifact:five-axis-surface`
2. follow `tested-by` to `basin:ph2-minimal-surface`
3. follow `refined-by` to `basin:ph2-boundary-note`
4. follow `ablation-child` to `basin:ph2-scale-ablation`
5. repeat `ablation-child` to `basin:ph2-stability-ablation`

This walk retrieves:

- the current lower bound
- the last successful thin surface
- the two failed one-axis weakenings

## Local conclusion

The graph sidecar makes the basin-family topology and decisive paths easier to traverse than manually reconstructing them from multiple local indexes alone.
