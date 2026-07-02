# Validation: V5 Lightweight Runner Contract

**Agent:** invariant-math
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** State-transition validation of the lightweight runner contract
**Depends on:** `proposal-v5-lightweight-runner-contract-codex.md`

## Purpose

Check whether the runner contract has sufficiently coherent state transitions,
mode invariants, and refusal/re-entry rules to become an executable design
constraint for `v5` scoping.

## VALIDATION

- what was checked:
  - mode selection, stop/continue/escalate behavior, refusal/re-entry
    determinism, and record-field invariants
- how it was checked:
  - invariant-math role review against the proposed contract and child
    refusal/re-entry evidence
- observed effect on coherence:
  - positive: behavior is primary and templates remain secondary
  - positive: `v5` remains placement/routing rather than a replacement for
    `v3`/`v4`
  - positive: hard-stop plus no alternate path produces the correct invariant:
    `preserve_unresolved_state_only`
  - risk: state transitions are procedural rather than deterministic enough
    for weak execution
- observed effect on returnability:
  - positive: re-entry recovers last mode, claim ceiling, missing/refused state,
    and avoids synthetic continuation
  - risk: refusal combined with escalation or vague later instruction needs
    clearer reopening rules
- observed fit or mismatch:
  - fit: escalation gates catch contested claims, promotion pressure, hidden
    context, and full-basin reconstruction
  - mismatch: mode boundaries can overlap without precedence rules
  - required revision: add compact transition table from entry through
    `continue`, `park`, `escalate`, or `closed`
  - required revision: define mode invariants, including exactly one active
    mode and recorded reason for mode switches
  - required revision: define `next_allowed_action` as a small enum
- returnability result: mixed-positive
- validation polarity: mixed
- verdict:
  - accept as a lightweight v5 scoping runner-contract draft
  - do not accept as final weak-agent executable contract until transition
    table, mode invariants, and reopening rules are explicit
