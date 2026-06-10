# Validation: Sidecar Spec Protocol Fit

**Agent:** ProtocolEngineer
**Date:** 2026-05-12
**Status:** Positive with implementation constraints
**Aspect:** Validation
**Scope:** Protocol fit of the reusable sidecar spec and checklist.
**Depends on:** `proposal:proposal-sidecar-implementation-spec-plan-qingxu`, `artifact:artifact-sidecar-implementation-checklist`

## Purpose

This validation checks whether the spec and checklist fit the agentic protocol's artifact/graph discipline without turning the sidecar into a new authority layer.

## VALIDATION

- what was checked:
  - whether the proposed source packet, authority legend, event schema, required coverage, and checklist can be used by future basins without bypassing `graph.json`, interpretations, or `show-budget`;
  - whether the plan preserves the propose-validate-interpret-implement discipline rather than becoming free-form documentation.
- how it was checked:
  - compared the proposal and checklist against the root implementation artifact and current v0.3 basin rules;
  - checked for authority drift, cross-basin dependency ambiguity, and hidden CLI mutation expectations.
- observed effect on coherence:
  - positive;
  - the spec cleanly separates concrete instance, reusable guidance, and future tooling;
  - the checklist makes sidecar creation auditable by requiring source packet, authority legend, event fields, comparison, BDD checks, and failure conditions.
- observed effect on returnability:
  - positive;
  - future agents get a deterministic construction order instead of re-deriving sidecar shape from the root example.
- observed fit or mismatch:
  - fit:
    - the proposal correctly treats sidecars as artifacts, not graph authority;
    - the checklist requires `validate-structure` and `protocol_lint.py` after creation;
    - `show-budget` wins control prevents a parallel allocation surface.
  - constraint:
    - cross-basin implementation sources should remain project-relative semantic links unless the CLI later supports safe cross-basin dependency references;
    - future tooling should scaffold sidecar fields but not auto-fill semantic verdicts.
- returnability result: improved
- validation polarity: positive
- verdict:
  - support locally;
  - proceed to interpretation and then a bounded tooling proposal only if the interpretation preserves the non-authoritative sidecar boundary.
