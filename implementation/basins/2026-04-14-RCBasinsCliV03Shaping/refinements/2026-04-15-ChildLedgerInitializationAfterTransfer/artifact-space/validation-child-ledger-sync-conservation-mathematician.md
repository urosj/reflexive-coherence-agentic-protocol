# Validation: Child Ledger Sync Conservation

**Agent:** Mathematician
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Check whether the proposed child-ledger sync keeps local conservation well-defined under both inbound and outbound parent-child transfer.
**Depends on:** `proposal-child-ledger-initialization-after-transfer-qingxu.md`

## Purpose

This validation checks whether updating a child basin's `initial_budget` together with its root balance yields a coherent conservation model rather than a convenient but mathematically ambiguous one.

## VALIDATION

- what was checked:
  - inbound transfer into an uninitialized child
  - inbound transfer into an already initialized child
  - outbound pull from child to parent
- how it was checked:
  - traced the conservation equation implied by `initial_budget == tracked_total`
  - compared the proposed updates against the current child summary semantics in `show-budget`
- observed effect on coherence:
  - positive
  - changing `initial_budget` with real parent transfer is the cleanest way to keep child-local conservation honest
- observed effect on returnability:
  - positive
  - operators can read the child summary as a real funded ledger state rather than a disconnected weight surface
- observed fit or mismatch:
  - fit:
    - seed on first inbound transfer and add on later inbound transfer are both consistent
  - fit:
    - subtracting both child root balance and child `initial_budget` on outbound pull is mathematically coherent
  - caution:
    - pull must fail when the child root balance cannot cover it
- returnability result: improved
- validation polarity: positive
- verdict:
  - proceed
