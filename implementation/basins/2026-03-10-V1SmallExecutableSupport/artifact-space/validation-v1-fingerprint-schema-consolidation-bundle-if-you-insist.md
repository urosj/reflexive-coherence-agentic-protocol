# Validation Template

Filename pattern: `validation-<subject-slug>-<actor-slug>.md`

**Agent:** If You Insist On First Principles
**Date:** 2026-03-10
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate the schema implementation artifact and `basin-fingerprint.schema.json`
**Depends on:** `implementation-v1-fingerprint-schema-consolidation-bundle-we-can-build.md`

Subject slug rule: derive the subject slug from the artifact you are validating by removing its leading aspect prefix and trailing actor slug, then reuse that subject slug here.

## Purpose

Evaluate whether the Step 3 implementation preserved the validated schema consolidation constraints strongly enough to count as the completed schema artifact for v1.

## Validation stance

- target artifact(s): `implementation-v1-fingerprint-schema-consolidation-bundle-we-can-build.md`, `../../../protocols/v3/schemas/basin-fingerprint.schema.json`
- validation question: does the implementation remain narrow, structurally useful, and protocol-derived without freezing evolving basin fields
- why this validation matters now: Step 4 should open only after the schema artifact itself is validated, not merely created

## INTENT

- tension: `v1-fingerprint-schema-consolidation`
- target artifact or relation: the implemented schema bundle for Step 3
- success condition: the schema can serve as the v1 machine-readable contract for basin fingerprints while staying within the validated boundary

## BOUNDARY

- invariants: stable-subset grounding, selective required keys, permissive evolving fields, bounded v1 scope
- hard no: full protocol formalization or semantic constraints hidden inside schema structure
- allowed probes: required-key sufficiency, permissiveness balance, implementation fidelity

## Relation role

- responds to: `implementation-v1-fingerprint-schema-consolidation-bundle-we-can-build.md`
- relation type: validates
- backlink expected in: `implementation-v1-fingerprint-schema-consolidation-bundle-we-can-build.md`, `index.md`, `iteration-13.md`, `../basin-fingerprint.json`

## Context chain followed

- entry artifact: `implementation-v1-fingerprint-schema-consolidation-bundle-we-can-build.md`
- upstream artifacts read: `proposal-v1-fingerprint-schema-consolidation-bundle-break-this-first.md`, `validation-v1-fingerprint-schema-consolidation-bundle-nofixedpoint.md`, `../../../protocols/v3/schemas/basin-fingerprint.schema.json`, `../../../specifications/v1-small-executable-support.md`
- neighboring validations / alternatives / counter-proposals read: the five earlier schema proposal validations
- why this chain was enough: the decision point is implementation fidelity to the already validated schema synthesis

## Tension pressure

- named tension basin: `v1-fingerprint-schema-consolidation`
- open proposals in basin: 0
- open counter-paths in basin: 0
- pressure status: low

## VALIDATION

- what was checked: the implementation artifact content and the concrete schema file
- how it was checked: compared required and permissive structure in the schema against the validated consolidation bundle and the Step 3 acceptance criteria
- observed effect on coherence: positive; Step 3 now has one explicit machine-readable artifact instead of an implied schema intention
- observed effect on returnability: positive; later lint work can point to one concrete schema baseline for fingerprint validation
- observed fit or mismatch: the fit is good; the schema stays intentionally permissive in evolving areas and does not overreach into protocol ontology
- validation polarity: positive
- verdict: validate the schema implementation as a correct bounded realization of Step 3
- suggested continuation: open the Step 4 proposal field for `../../../protocols/v3/templates/validation-in-use.template.md`

## Consensus notes

- arguments for proceed: the schema is narrow, useful, and aligned with the validated schema consolidation constraints
- arguments against proceed: future empirical lint runs may still justify stricter enums or tighter nested requirements
- consensus reached: yes, for closing Step 3 and moving to Step 4
- consensus notes: treat stricter schema evolution as later work, not as a blocker to the next step
