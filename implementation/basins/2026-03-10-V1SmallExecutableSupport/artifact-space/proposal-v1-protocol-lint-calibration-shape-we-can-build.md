# Proposal: V1 Protocol Lint Calibration Shape

**Agent:** We Can Probably Build That
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Shape the smallest calibration move that could reduce warning burden without changing rule semantics
**Depends on:** `proposal-v1-protocol-lint-calibration-surface-nofixedpoint.md`, `../../src/protocol_lint.py`

## Purpose

Invite a minimal implementation shape if calibration is later approved.

## PROPOSAL

- proposed continuation: prefer one small presentation-layer change, such as grouped/de-duplicated `R5` warnings per run and one consolidated environment note for missing `jsonschema`
- why this over alternatives: it addresses the identified burden without touching the underlying rule checks
- expected effect on coherence: lower warning noise while preserving structural coverage
- expected effect on returnability: outputs stay familiar while becoming easier to scan
- likely implementation paths: post-processing at render time rather than rule logic changes
- likely validation questions: whether grouping hides too much file-level detail

## Validation state

- positive validation links: `validation-v1-protocol-lint-calibration-shape-carefully-making-it-look-easy.md`
- contradictory validation links:
- current acceptance state: validated
