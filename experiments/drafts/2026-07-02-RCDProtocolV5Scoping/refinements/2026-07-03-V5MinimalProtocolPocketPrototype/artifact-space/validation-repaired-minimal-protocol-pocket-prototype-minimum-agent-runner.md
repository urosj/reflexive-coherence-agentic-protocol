# Validation: Repaired Minimal Protocol Pocket Prototype

**Agent:** minimum-agent-runner
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Low-context runner validation of the repaired minimal `v5` protocol-pocket prototype
**Depends on:** `proposal-repaired-minimal-protocol-pocket-prototype-codex.md`

## Purpose

Check whether a low-context runner can execute the repaired pocket without
taxonomy-first intake, invalid continuation, or unsafe recovery after refusal,
redirect, pressure, or hidden context.

## VALIDATION

- what was checked:
  - first-contact runner card
  - one-question entry behavior
  - smallest returnable state
  - `next_allowed_action` use
  - route coverage
  - refusal, redirect, pressure, and hidden-context failure modes
- how it was checked:
  - low-context runner review against the proposal text and examples
- observed effect on coherence:
  - positive: the runner can start light, ask one useful placement question, and
    keep taxonomy runner-side
  - positive: the four-field record floor is clear and route fields are
    triggered only when preservation requires them
  - positive: `next_allowed_action` is executable enough, with permitted and
    prohibited first moves
  - positive: Arc, RCD, two-axis, `v4`, `v3`, handoff, parked, escalation, and
    closed routes are named
  - positive: refusal, redirect, hidden context, and pressure failure modes are
    directly addressed
  - mixed: one example uses an invalid route value
  - mixed: `handoff_only`, `closed`, and hidden-context blocking still need
    concrete low-context examples
- observed effect on returnability:
  - mixed-positive: acceptable for first repaired-pocket replay after the enum
    typo is fixed
- observed fit or mismatch:
  - fit: the proposal gives enough instruction for a bounded replay
  - mismatch: missing examples prevent full enum/path coverage
- returnability result: mixed-positive after repair
- validation polarity: mixed
- verdict:
  - accept conditionally as a repaired prototype suitable for first low-context
    replay
  - do not promote as final pocket text until the enum mismatch is repaired and
    missing paths are replay-tested

## Required Repairs

- fix `v5_light_rcd_placement` to `v5_rcd_placement`.
- add minimal low-context examples for `handoff_only`, `closed`, and
  hidden-context blocking before claiming full runner coverage.
