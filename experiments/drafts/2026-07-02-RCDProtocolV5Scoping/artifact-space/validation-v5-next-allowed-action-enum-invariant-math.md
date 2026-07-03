# Validation: V5 Next Allowed Action Enum

**Agent:** invariant-math
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Invariant validation of the parent next_allowed_action enum proposal
**Depends on:** `proposal-v5-next-allowed-action-enum-codex.md`

## Purpose

Check whether the enum is mutually distinguishable enough to act as a transition
guard for weak runners.

## VALIDATION

- what was checked:
  - enum distinctness
  - precedence rules
  - current-state to action mapping
  - separation from internal transition states
- how it was checked:
  - invariant pass over allowed values, state mappings, and precedence rules
- observed effect on coherence:
  - positive: `closed`, `preserve_only`, and `escalate` are terminal or
    non-eliciting constraints
  - positive: `ask_one` is bounded and countable
  - positive: `handoff_only` does not imply content recovery
  - mixed: `continue_light` is the broadest value and needs the strongest claim
    ceiling guard
- observed effect on returnability:
  - positive: the enum constrains the first re-entry action
  - mixed: it is not the full state machine and must not be treated as one
- observed fit or mismatch:
  - fit: sufficient as a first-action guard
  - mismatch: final formalization needs explicit illegal transitions
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - accept as local transition guard
  - keep separate from state names
