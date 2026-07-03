# Validation: V5 Draft Specification Plan

**Agent:** operating-viability
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Operating-viability validation of the draft v5 specification and implementation plan.
**Depends on:** `proposal:proposal-v5-draft-specification-codex`, `proposal:proposal-v5-draft-implementation-plan-codex`

## Purpose

Check whether the draft can become a repository implementation plan without
confusing selector surfaces or promoting `protocols/v5` prematurely.

## VALIDATION

### What was checked

- candidate file inventory;
- selector and guide-surface diff plan;
- repository rollout burden;
- future maintenance and validation support;
- promotion boundary.

### How it was checked

Operational review of repository rollout, selector planning, maintenance
burden, and implementation sequencing.

### Result

```text
accepted_after_small_repair
```

### Strongest positives

- Claim ceiling is clear: experiment-local draft only, no `protocols/v5`, no
  selector edits, no public recommendation.
- Future file inventory is deliberately small and executable:
  `README.md`, `runner-card.md`, `route-action-table.md`, `record-floor.md`,
  `boundary-examples.md`, `promotion-evidence.md`, and
  `protocol-fingerprint.json`.
- Closed route/action enums and four-field floor limit maintenance burden.
- Selector/guide changes are correctly treated as later minimal diffs.

### Repair requirements

- Add an experiment-local replay path: proposed selector wording must route to
  the candidate runner card without creating `protocols/v5` or editing stable
  selectors.
- Add a repo-specific selector diff matrix for `protocols/README.md`,
  `protocols/ProtocolGuide.md`, `FIRST_PASS_GUIDE.md`, root `README.md`, and
  `CONTRIBUTING.md`.
- Preserve `v3`/`v4-elegant` execution roles in every selector diff.
- Normalize validation outcome vocabulary.
- Clarify whether lint/schema/tooling support is intentionally deferred.

### Replay risks

- A low-context runner may treat v5 as a replacement selector unless every
  guide diff preserves `v3`/`v4-elegant`.
- Action-owner labels may be skipped unless runner-card replay checks waiting
  states explicitly.
- Source-conversation preservation could inflate records unless bounded
  examples show when it is actually evidence.

## Validation State

- returnability result: repair required before replay
- validation polarity: mixed-positive
- verdict: accepted_after_small_repair
