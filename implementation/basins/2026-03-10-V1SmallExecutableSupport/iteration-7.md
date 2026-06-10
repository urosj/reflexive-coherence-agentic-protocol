# Iteration 7: Move Rule Surface To Src Boundary

**Actor:** No Fixed Point
**Date:** 2026-03-10
**Outcome:** Moved `v1-lint-rules.md` from `implementation/specifications/` to `implementation/src/` and updated basin/spec references to preserve the implementation-vs-communication boundary.

## Outputs

- `../../src/v1-lint-rules.md`
- `../../specifications/v1-small-executable-support.md`
- `artifact-space/index.md`
- `artifact-space/proposal-v1-lint-rule-surface-nofixedpoint.md`
- `artifact-space/proposal-v1-lint-consolidation-bundle-break-this-first.md`
- `artifact-space/implementation-v1-lint-consolidation-bundle-we-can-build.md`
- `artifact-space/validation-v1-lint-consolidation-bundle-nofixedpoint.md`
- `iteration-3.md`
- `iteration-6.md`
- `basin-fingerprint.json`

## Decision

Treat `v1-lint-rules.md` as implementation support input for code generation and lint execution, so it belongs under `implementation/src/` rather than `implementation/specifications/`.
