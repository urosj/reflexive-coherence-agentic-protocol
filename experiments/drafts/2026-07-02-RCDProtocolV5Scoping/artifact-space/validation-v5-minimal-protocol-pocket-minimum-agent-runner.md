# Validation: V5 Minimal Protocol Pocket

**Agent:** minimum-agent-runner
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Minimum-agent-runner validation of the minimal v5 protocol pocket proposal
**Depends on:** `proposal-v5-minimal-protocol-pocket-codex.md`

## Purpose

Check whether a low-context or weak agent could run the first usable `v5` draft
without taxonomy-first intake, hidden-context reconstruction, or wrong
continuation after `next_allowed_action`.

## VALIDATION

- what was checked:
  - five-move loop
  - user-facing choices
  - hidden-context behavior
  - `next_allowed_action` use
  - low-context replay coverage
- how it was checked:
  - weak-runner review against the compact runner guide and prior low-context
    replay result
- observed effect on coherence:
  - positive: the first usable loop is short enough for a weak runner
  - positive: taxonomy-first intake is explicitly blocked
  - positive: hidden-context risk is recognized
  - mixed: a weak runner using only this proposal might invent or misuse
    `next_allowed_action` because the enum and first-action constraints are
    not inline
- observed effect on returnability:
  - bounded mixed-positive: enough for basic re-entry, not yet independently
    runnable first `v5` text
- observed fit or mismatch:
  - fit: nearby guide/record-floor evidence supports `ask_one`,
    `preserve_only`, and `escalate`
  - mismatch: `continue_light`, `handoff_only`, and `closed` still lack
    low-context replay coverage
- returnability result: bounded mixed-positive
- validation polarity: mixed-positive
- verdict:
  - accept as a plausible minimal pocket shape
  - do not accept as independently runnable first `v5` protocol text for weak
    agents

## Required Repairs Before Acceptance

- inline or directly require the six accepted `next_allowed_action` values and
  first-action constraints
- add "read `next_allowed_action` before asking or adding content" to the
  first usable loop
- make hidden-context handling explicit: preserve or escalate, do not
  reconstruct
- mark taxonomy labels as runner-side unless the user needs them
- provide one complete minimal-session example with record and continuation
  behavior
