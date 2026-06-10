# Validation: Workflow Structure Fit

**Agent:** If You Insist On First Principles
**Date:** 2026-03-18
**Status:** Recorded
**Aspect:** Validation
**Scope:** Test whether the live workflow result actually validates the graph/markdown authority split predicted by the graph-structure probe line.
**Depends on:** `implementation-workflow-run-we-can-probably-build-that.md`

## Purpose

Check that the workflow basin proves more than convenience: it should show that graph drives global structure while markdown still carries local meaning.

## Validation stance

- target artifact(s):
  - `implementation-workflow-run-we-can-probably-build-that.md`
  - `artifact-space/graph.json`
  - `artifact-space/index.md`
  - `basin-fingerprint.json`
- validation question:
  - does the live workflow support the authority split, or does it collapse into hidden graph dependence or hidden manual repair
- why this validation matters now:
  - the whole architectural argument depends on graph taking over structure without stealing meaning from markdown

## INTENT

- tension:
  - `rc-basins-cli-live-workflow`
- target artifact or relation:
  - authority split under real parent-plus-child use
- success condition:
  - graph remains authoritative for topology and relations while the semantic case is still readable from markdown alone

## BOUNDARY

- invariants:
  - the workflow must include at least one child refinement
  - support surfaces must be rebuilt from graph state, not manually maintained as the primary structural source
- hard no:
  - treating convenience as proof if the meaning still depends on the graph registry
- allowed probes:
  - relation authority
  - child-basin registration
  - fingerprint/index coherence
  - command-boundary fit

## VALIDATION

- what was checked:
  - whether the basin family’s actual structure came from CLI-driven graph mutations and whether the local meaning remained in markdown
- how it was checked:
  - reviewed the parent graph, parent support surfaces, child registration, and the written markdown artifacts after the workflow run
- observed effect on coherence:
  - positive; the parent/child topology and validation links stayed structurally synchronized without extra handwritten relation surfaces
- observed effect on returnability:
  - positive; proposal, implementation, validations, and interpretation can be read directly without opening the graph first
- observed fit or mismatch:
  - strong fit for graph-authoritative structure
  - strong fit for markdown-authoritative local reasoning
  - useful mismatch surfaced: dependent command ordering matters, and missing parent basins now need graceful failure rather than tracebacks
- returnability result: passed
- validation polarity: positive
- verdict:
  - accept the workflow result as live support for the graph-structure probe prediction
- suggested continuation:
  - test one additional family before widening the feature set
