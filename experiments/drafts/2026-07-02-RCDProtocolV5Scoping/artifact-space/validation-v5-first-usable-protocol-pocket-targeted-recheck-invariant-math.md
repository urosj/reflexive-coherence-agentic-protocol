# Validation: V5 First Usable Protocol Pocket Targeted Recheck

**Agent:** invariant-math
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Invariant-math targeted recheck of the repaired first usable `v5` protocol-pocket proposal
**Depends on:** `proposal-v5-first-usable-protocol-pocket-codex.md`, `interpretation-v5-first-usable-protocol-pocket-seven-role-synthesis-consensus-steward.md`

## Purpose

Check whether the repair preserves route/action invariants and removes the
ask-before-precedence inconsistency without opening an enum or transition
mismatch.

## VALIDATION

- what was checked:
  - route precedence
  - timing rule
  - first usable loop
  - `next_allowed_action` enum usage
  - minimal examples
  - guide-card ordering
- how it was checked:
  - invariant review of route/action order and example records
- observed effect on coherence:
  - positive: the normative loop now makes route selection precede questioning
  - positive: questions are gated by precedence and `next_allowed_action`
  - positive: stop/refusal/closure, hidden-context, and pressure remain ahead
    of light continuation
  - positive: no enum change or transition mismatch is introduced
- observed effect on returnability:
  - positive: the post-question example consumes `ask_one` and returns with
    `preserve_only`
  - positive: repeated questioning can no longer masquerade as unused
    permission
- observed fit or mismatch:
  - fit: route/action invariants are clean in the normative loop, precedence,
    timing rule, and examples
  - mixed: the compact guide card initially still placed asking before the
    route/action gate, creating a presentation risk if extracted alone
  - repair applied in this pass: the guide card now places route choice and
    `next_allowed_action` before optional questioning
- returnability result: positive
- validation polarity: mixed-positive
- verdict:
  - invariant-clean under the experiment ceiling after the guide-card ordering
    cleanup
  - this does not promote final `v5`
