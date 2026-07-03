# Validation: V5 Draft Specification Plan

**Agent:** basin-engineer
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Basin-engineer validation of the draft v5 specification and implementation plan.
**Depends on:** `proposal:proposal-v5-draft-specification-codex`, `proposal:proposal-v5-draft-implementation-plan-codex`

## Purpose

Check whether the draft spec/plan preserves returnability and basin structure
without forcing full v3 basin machinery into every v5 use.

## VALIDATION

### What was checked

- separation between protocol semantics and rollout mechanics;
- validation, repair, replay, promotion, and implementation sequencing;
- returnability of records and replay artifacts;
- parent/child basin boundaries;
- risk of turning v5 into v3-by-default.

### How it was checked

Local basin-engineering review of graph surfaces, semantic artifacts, iteration
flow, parent/child boundaries, and returnable record behavior.

### Result

```text
accepted_after_small_repair
```

### Strongest positives

- The draft spec and implementation plan are separate proposal artifacts.
- The basin keeps validation, repair, replay, promotion decision, and
  implementation as separate moves.
- The four-field floor and triggered-field discipline avoid forcing full v3
  basin machinery into every v5 use.
- Parent surfacing is correctly routed through `V5PromotionReadiness` rather
  than making root scoping track every internal child topology.
- `protocols/v5` is not created.

### Repair requirements

- Add a synthesis interpretation before editing proposals so the repair bundle
  is auditable.
- Repairs should be applied to proposal artifacts, not by creating a new
  protocol directory or stable selector changes.
- Replay artifacts should depend on the repaired proposals and record their
  starting surfaces.
- Human/maintainer review must remain a distinct evidence class; Codex cannot
  self-certify that gate.
- Parent surfaces should be updated only with child-basin semantic results, not
  internal grandchild paths.

### Replay risks

- If replay artifacts do not record dependencies on repaired proposals, future
  readers may not know which version was tested.
- If source-conversation preservation is used too broadly, v5 may become
  heavier than intended.
- If promotion interpretation is written before human/maintainer review, it
  could look like authorization by process momentum.

## Validation State

- returnability result: repair required before replay
- validation polarity: mixed-positive
- verdict: accepted_after_small_repair
