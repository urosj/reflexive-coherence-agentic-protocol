# Validation: V5 Minimal Protocol Pocket

**Agent:** invariant-math
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Invariant validation of the minimal v5 protocol pocket proposal
**Depends on:** `proposal-v5-minimal-protocol-pocket-codex.md`

## Purpose

Check whether the proposed minimal `v5` pocket preserves stable distinctions,
non-collapsing axes, state/transition invariants, and bounded claim ceilings.

## VALIDATION

- what was checked:
  - `v5`/`v3`/`v4` distinction
  - Arc/RCD axis relation
  - claim ceilings
  - proposed session record
  - implied state and transition invariants
- how it was checked:
  - invariant review against the accepted `next_allowed_action` enum, minimal
    record floors, and placement/routing map
- observed effect on coherence:
  - positive: `v5` places/routes/scaffolds while `v3`/`v4` execute heavier
    coherence work
  - positive: Arc/RCD are correctly framed as axes rather than phases
  - positive: claim ceiling blocks protocol promotion, selector changes,
    mandatory RCD use, and final schema/guide claims
  - mixed: `mode` and `placement` can collapse unless their relation is
    formalized
- observed effect on returnability:
  - mixed-positive: returnable as a scoping/prototype target, not enough for
    `protocols/v5/` creation
- observed fit or mismatch:
  - fit: `claim_ceiling`, `state_summary`, and `next_allowed_action` preserve
    re-entry constraints
  - mismatch: the proposal names `next_allowed_action` but does not constrain
    it to the accepted six-value enum
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - accept as a bounded mixed-positive candidate after targeted invariant
    repair
  - do not accept as final protocol text, final schema, selector guidance, or a
    real `protocols/v5` pocket

## Required Repairs Before Acceptance

- define `mode` and `placement` as non-equivalent fields with allowed values
- restate or normatively import the transition invariant:
  `entry -> pressure_check -> active_mode -> record/park/handoff/escalate/closed`
- bind `next_allowed_action` to the accepted six-value enum and precedence
  rules
- align the minimum session record with the accepted record-floor spec,
  including action-conditioned trigger fields
- add at least one example showing Arc/RCD both visible without becoming phases
