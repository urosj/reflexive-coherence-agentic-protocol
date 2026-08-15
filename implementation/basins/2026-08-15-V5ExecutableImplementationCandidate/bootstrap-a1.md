# Bootstrap A1: V5 Executable Implementation Candidate

**Agent:** codex
**Date:** 2026-08-15
**Status:** In use
**Scope:** `implementation/basins/2026-08-15-V5ExecutableImplementationCandidate`

## Purpose

Turn the accepted V5 V3 specification into an executable, candidate-local
record validator and transition guard. The work begins now because the
specification has closed, while stable installation and public visibility have
been explicitly deferred until executable implementation is complete.

## Source surfaces

- `basin-fingerprint.json`
- `artifact-space/index.md`
- `artifact-space/graph.json`
- accepted V3 specification at the repository-relative path named in
  `README.md`
- predecessor commit `39927d6`

## Local rules

This initial build and mechanical gate run in `single-identity-weak` mode.
Their evidence is explicitly weaker than independent validation and cannot
accept or promote the candidate.

### 1. Markdown keeps semantic authority

Use markdown artifacts for purpose, reasoning, validation logic, and interpretation.

### 2. Graph keeps structural authority

Use `artifact-space/graph.json` for cross-artifact relations and basin-family topology.

### 3. Iterations should record structural progression

After meaningful structural changes, add an `iteration-N.md` note that says what moved and why.

## Active tensions

- closed mechanical rules must become executable without claiming to automate
  open judgment predicates;
- rejection must preserve the last valid record and raw input without hidden
  coercion or state advance;
- transition checks must be strict enough to enforce consumption and release
  rules without inventing requirements absent from V3;
- the candidate must mirror likely promotion paths while remaining entirely
  basin-local.

## Expected outcome

A successful run should leave:

- a machine-readable contract tied to the exact V3 hashes;
- executable validation and transition code;
- positive, negative, fixture, and CLI tests;
- at least one inspected produced-state transition and one rejection showing
  unchanged authority;
- a structurally valid basin ready for independent validation.

## First likely steps

1. Freeze executable claims to the accepted V3 hashes.
2. Implement the closed record and compatibility contract.
3. Implement bounded event/postcondition enforcement and rejection behavior.
4. Exercise the implementation with conformance fixtures and live CLI output.
5. Record what remains interpretive and request independent validation.
