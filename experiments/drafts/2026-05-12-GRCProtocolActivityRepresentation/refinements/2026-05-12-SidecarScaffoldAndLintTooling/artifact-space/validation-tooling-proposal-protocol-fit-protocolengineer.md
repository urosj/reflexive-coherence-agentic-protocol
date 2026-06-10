# Validation: Tooling Proposal Protocol Fit

**Agent:** ProtocolEngineer
**Date:** 2026-05-12
**Status:** Positive with command-surface constraint
**Aspect:** Validation
**Scope:** Protocol fit of the sidecar scaffold/lint tooling proposal.
**Depends on:** `proposal-sidecar-scaffold-and-lint-tooling-qingxu.md`

## Purpose

This validation checks whether the proposed code slice fits the protocol's graph-authoritative, markdown-semantic discipline.

## VALIDATION

- what was checked:
  - whether sidecar scaffolding can create a graph-registered markdown artifact without inventing semantic content;
  - whether sidecar linting can check shape without becoming an authority over meaning;
  - whether the proposal preserves source basin read-only behavior.
- how it was checked:
  - compared the proposal against the validated parent integration and the existing `rc-basins-cli add-artifact` / `protocol_lint.py` split.
- observed effect on coherence:
  - positive;
  - the proposal keeps sidecars inside the existing artifact system and does not require new graph authority.
- observed effect on returnability:
  - positive;
  - a consistent scaffold makes future sidecars easier to recognize and audit.
- observed fit or mismatch:
  - fit:
    - scaffold creation belongs in `rc-basins-cli` because it registers an artifact in the graph;
    - linting should reuse `protocol_lint.py` or be callable from it because it is artifact-shape validation.
  - constraint:
    - implementation should not add a new artifact kind unless required; sidecar can remain an `artifact` node with a sidecar template.
- returnability result: improved
- validation polarity: positive
- verdict:
  - support implementation of `add-sidecar` or equivalent graph-registered scaffold plus sidecar lint checks.
