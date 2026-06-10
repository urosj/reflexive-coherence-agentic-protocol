# Implementation: Child Ledger Sync Transfer Path

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Land the bounded child-ledger synchronization rule inside `transfer-budget` so real parent-child transfer updates both the parent ledger and the child basin's local `0.3` ledger state.
**Depends on:** `interpretation-child-ledger-sync-validation-synthesis-qingxu.md`

## Purpose

This implementation records the narrow transfer-path repair accepted by the first validation line.

## IMPLEMENTATION

- move:
  - updated [rc_basins_cli.py](../../../../../src/rc_basins_cli.py) so `transfer-budget` now:
    - seeds a child `0.3` ledger on first inbound parent transfer
    - adds to an initialized child `0.3` ledger on later inbound transfer
    - reduces child `initial_budget` and child root balance on outbound pull
    - rejects pull when the child root balance cannot cover it
  - kept artifact-local `weight` untouched
  - added regression coverage in [test_rc_basins_cli.py](../../../../../src/tests/test_rc_basins_cli.py) for:
    - child-ledger auto-seed in split mode
    - add-to-existing-child-ledger behavior
    - pull rejection when the child root balance is insufficient
  - updated [rc-basins-cli-v0.3.md](../../../../../specifications/rc-basins-cli-v0.3.md) and CLI help text
- reasoning:
  - this keeps the behavior on the existing operator that expresses real basin commitment
  - it closes the parent/child ledger mismatch without widening transfer semantics
  - the child-side pull guard prevents hidden draining of descendant commitments
- expected effect on coherence:
  - parent and child should now tell the same funding story after real transfer
  - child-local conservation should remain honest
- expected effect on returnability:
  - re-entry into a funded child no longer shows `Initial Budget: None` and `Root Basin: 0.0` after legitimate parent commitment

## Validation state

- positive validation links:
  - `validation-child-ledger-sync-implementation-engineering-engineer.md`
  - `validation-child-ledger-sync-implementation-conservation-mathematician.md`
  - `validation-child-ledger-sync-implementation-legibility-ux-engineer.md`
  - `validation-child-ledger-sync-implementation-currency-mechanism-design-critic.md`
- contradictory validation links:
- current acceptance state: supported-local
