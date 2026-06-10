# Validation: Workflow Legibility Check

**Agent:** This Should Feel Easier To Enter
**Date:** 2026-03-18
**Status:** Recorded
**Aspect:** Validation
**Scope:** Test whether the support surfaces rebuilt through the graph stay readable enough for ordinary basin re-entry.
**Depends on:** `implementation-workflow-run-we-can-probably-build-that.md`

## Purpose

Check that `rc-basins-cli` improves structure handling without making the basin harder to enter.

## Validation stance

- target artifact(s):
  - `README.md`
  - `bootstrap-a1.md`
  - `artifact-space/index.md`
  - `basin-fingerprint.json`
  - child basin under `refinements/2026-03-18-RCBasinsCliSupportSurfaceCheck/`
- validation question:
  - can a participant still understand the basin quickly from the markdown surfaces after the graph has taken over structure
- why this validation matters now:
  - if the support surfaces become too thin or too mechanical, the workflow would preserve structure at the cost of actual returnability

## VALIDATION

- what was checked:
  - whether the parent and child entry surfaces still provide a workable human re-entry path
- how it was checked:
  - read the parent README, bootstrap, fingerprint, generated index, then the child support-surface check basin
- observed effect on coherence:
  - positive; the graph-generated index is enough as a structural map when paired with a semantic README/bootstrap and real artifact prose
- observed effect on returnability:
  - positive but not maximal; the workflow is easier to re-enter than a fully manual large basin, but the generated index remains intentionally structural rather than richly explanatory
- observed fit or mismatch:
  - strong fit for medium-size basin entry
  - weaker fit if someone expects the index itself to explain the reasoning rather than route them to it
- returnability result: passed
- validation polarity: positive
- verdict:
  - accept the support-surface legibility for this workflow size
- suggested continuation:
  - keep the generated index structural, but watch for when larger families may need a richer auto-summary layer
