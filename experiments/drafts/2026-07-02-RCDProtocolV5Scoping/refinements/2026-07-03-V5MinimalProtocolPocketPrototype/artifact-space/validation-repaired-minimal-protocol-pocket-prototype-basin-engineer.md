# Validation: Repaired Minimal Protocol Pocket Prototype

**Agent:** basin-engineer
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Engineering validation of the repaired minimal `v5` protocol-pocket prototype
**Depends on:** `proposal-repaired-minimal-protocol-pocket-prototype-codex.md`

## Purpose

Check whether the repaired prototype is structurally executable enough for a
first low-context replay without changing the accepted minimal record floor or
promoting the work to final `v5` protocol text.

## VALIDATION

- what was checked:
  - `foreground_axis` versus `execution_route`
  - compatibility with the four-field global record floor
  - `next_allowed_action` enum and transition semantics
  - pressure, social-role, refusal, redirect, and hidden-context handling
  - runner-side taxonomy and human override
  - minimal example coverage
- how it was checked:
  - engineering review against the parent repair bundle and the existing compact
    runtime/record-floor results
- observed effect on coherence:
  - positive: the split between attention axis and execution route repairs the
    parent `placement` ambiguity
  - positive: the global record floor remains exactly `mode`, `claim_ceiling`,
    `state_summary`, and `next_allowed_action`
  - positive: route fields are triggered, not promoted to global fields
  - positive: refusal, redirect, hidden-context, and pressure prohibitions are
    explicit enough for runner use
  - mixed: one example uses `v5_light_rcd_placement`, which is not in the
    declared execution-route enum
- observed effect on returnability:
  - mixed-positive: enough for first repaired-pocket replay after the enum
    mismatch is fixed
- observed fit or mismatch:
  - fit: the proposal remains a prototype repair rather than a replacement for
    `v3` or `v4`
  - mismatch: `handoff_only` and `closed` are defined but not demonstrated
- returnability result: mixed-positive after one blocking typo repair
- validation polarity: mixed
- verdict:
  - conditionally accept as a repaired prototype target
  - do not promote as final `v5` text, selector guidance, or schema

## Required Repair

- replace `execution_route: v5_light_rcd_placement` with the declared enum
  value `execution_route: v5_rcd_placement`.

## Non-Blocking Gaps

- add minimal coverage for `handoff_only` and `closed` before claiming full enum
  replay coverage.
- bound the next replay claim as first repaired-pocket replay, not proof of
  general weak-runner independence.
