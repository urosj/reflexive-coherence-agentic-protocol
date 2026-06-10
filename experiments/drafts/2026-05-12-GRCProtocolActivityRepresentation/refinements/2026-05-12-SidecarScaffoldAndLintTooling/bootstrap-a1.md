# Bootstrap A1: Sidecar Scaffold and Lint Tooling

**Agent:** Qingxu
**Date:** 2026-05-12
**Status:** In use
**Scope:** `.`

## Purpose

Define a bounded first code slice for LGRC-style sidecar tooling: scaffold sidecar artifacts and lint their required structure without generating semantic conclusions, assigning LGRC roles, or creating visualization/routing surfaces.

## Source surfaces

- `basin-fingerprint.json`
- `artifact-space/index.md`
- `artifact-space/graph.json`
- `../../artifact-space/interpretation-sidecar-spec-checklist-parent-integration-qingxu.md`
- `../2026-05-12-SidecarImplementationSpecAndChecklist/artifact-space/interpretation-sidecar-spec-validation-synthesis-qingxu.md`

## Local rules

### 1. Markdown keeps semantic authority

Use markdown artifacts for purpose, reasoning, validation logic, and interpretation.

### 2. Graph keeps structural authority

Use `artifact-space/graph.json` for cross-artifact relations and basin-family topology.

### 3. Iterations should record structural progression

After meaningful structural changes, add an `iteration-N.md` note that says what moved and why.

## Active tensions

- useful-tooling-vs-semantic-overautomation
- scaffold-and-lint-vs-generation-or-dashboard
- returnability-support-vs-authority-replacement

## Expected outcome

A successful run should leave:

- coherent markdown artifacts
- a validated tooling proposal before any code changes
- coherent graph structure
- synchronized support surfaces
- a readable local interpretation of what changed and what remains open

## First likely steps

1. Replace the placeholder tension with the real local pressure.
2. Decide whether this basin should begin with a proposal artifact, a validation artifact, or a comparison setup.
3. Add the first semantic artifact through `rc-basins-cli add-artifact ... --scaffold`.
4. After that structural move lands, add the next `iteration-N.md` note.
