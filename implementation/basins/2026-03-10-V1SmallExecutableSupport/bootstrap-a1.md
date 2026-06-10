# Bootstrap A1: V1 Small Executable Support

**Agent:** No Fixed Point
**Date:** 2026-03-10
**Status:** In use
**Scope:** `implementation/basins/2026-03-10-V1SmallExecutableSupport`

## Purpose

This basin sets up the local implementation surface for the first executable integrity support iteration.

Its role is to keep the v1 implementation effort returnable while building support tooling from the existing reusable protocol layer.

## Source surfaces

- `../../../protocols/v3/README.md`
- `../../../protocols/v3/protocol-fingerprint.json`
- `../../../protocols/v3/entry-paths.md`
- `../../../protocols/v3/v3-derivation.md`
- `../../../protocols/v3/v3-evidence-map.md`
- `../../../protocols/v3/rule-registry.json`
- `../../../protocols/v3/artifact-filename-convention.md`
- `../../../protocols/v3/experiment-start-guide.md`
- `../../../protocols/v3/bootstrap-v3.md`
- `../../../protocols/v3/agent-protocol-instructions-v3.md`
- `../../specifications/protocol-implementation-gap-and-plan.md`
- `../../specifications/implementation-iteration-checklist.md`
- `../../specifications/v1-small-executable-support.md`
- `agent-two-identity.md`
- `agent-three-identity.md`

## Local rules

### 1. Protocol-derived implementation only

This basin implements support for the existing `protocols/` layer.

It does not define a parallel protocol.

### 2. Implementation stays local

This basin may read historical experiment basins for replay validation later, but its own artifact chains remain under `implementation/basins/`.

### 3. Step 7 false-positive review boundary

The first replay bundle is now validated.

Step 7 should now:

- use an already relatively coherent basin first
- review warning quality and severity appropriateness manually
- avoid code changes until validation and interpretation decide whether tuning is needed

The Step 7 proposal is now validated and interpreted at baseline.

The calibration field is now validated across five proposal angles, and its first bounded implementation step is now implemented and validated.

Step 7A now adds one validated follow-up direction: detect weak same-identity chains and flag them as weaker evidence in the linter.

That bounded Step 7A warning-oriented check is now implemented and independently validated in the local linter surface.

This basin currently declares `single-identity-weak` mode so historical same-identity chain stretches are treated as weaker evidence (`note`) rather than immediate warning-level failure.

That validator choice is now closed by an explicit identity vote:

- `If You Insist On First Principles` -> dedicated-rule consolidation
- `We Can Probably Build That` -> dedicated-rule consolidation
- `This Should Feel Easier To Enter` -> dedicated-rule consolidation
- `Remind Me What Problem We Are Solving` -> R6-extension-first consolidation

The selected implementation path is the dedicated-rule consolidation.

The R6-extension-first path remains recorded as a closed historical alternative and should not be implemented in this basin.

That selected dedicated-rule path is now implemented in the local linter as `R8_IMPLEMENTATION_RECONCILIATION` and is positively validated.

The bounded historical cleanup for the stale proposal states surfaced by `R8` has now been performed.

## Active tensions

- `implementation-locality`
- `protocol-derived-lint-scope`
- `v1-lint-rule-grounding`
- `v1-lint-output-legibility`
- `v1-lint-adoption-boundary`
- `v1-lint-consolidation`
- `v1-fingerprint-schema-surface`
- `v1-fingerprint-schema-grounding`
- `v1-fingerprint-schema-shape`
- `v1-fingerprint-schema-entry-legibility`
- `v1-fingerprint-schema-boundary`
- `v1-fingerprint-schema-consolidation`
- `v1-validation-in-use-surface`
- `v1-validation-in-use-grounding`
- `v1-validation-in-use-shape`
- `v1-validation-in-use-legibility`
- `v1-validation-in-use-boundary`
- `v1-validation-in-use-consolidation`
- `v1-protocol-lint-surface`
- `v1-protocol-lint-grounding`
- `v1-protocol-lint-shape`
- `v1-protocol-lint-legibility`
- `v1-protocol-lint-boundary`
- `v1-protocol-lint-consolidation`
- `v1-protocol-lint-test-bundle`
- `v1-protocol-lint-replay-validation`
- `v1-protocol-lint-false-positive-review`
- `v1-protocol-lint-false-positive-calibration`
- `v1-protocol-lint-weak-chain-detection`
- `v1-implementation-reconciliation-gap`
- `v1-implementation-reconciliation-consolidation`
- `v1-implementation-reconciliation-selection`

## Expected outcome

A successful first-pass calibration phase should leave:

- a local basin under `implementation/basins/`
- coherent root entry surfaces
- a basin-local `agent-two-identity.md`
- a basin-local `agent-three-identity.md`
- one validated Step 7 review baseline
- a bounded multi-proposal calibration field with validation counterparts
- one validated consolidation proposal as the single candidate calibration direction
- one bounded calibration implementation artifact and one implementation validation artifact
- one interpretation artifact describing post-calibration baseline behavior
- one validated Step 7A proposal for weak same-identity chain detection
- one Step 7A implementation artifact, independent validation artifact, and interpretation artifact
- two competing implementation-reconciliation proposals with comparative validations
- one selected consolidation proposal now implemented as the dedicated-rule path
- one implementation artifact plus independent validation for that selected path
- one explicit note that the historical `R8` cleanup has been completed without reopening unrelated warning families
- one closed not-selected consolidation alternative retained for returnability
- counts and summaries that reflect first-pass calibration state honestly
