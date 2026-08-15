# Validation: V5 Executable Runtime Successor V2 Local Gate

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Author-side executable, regression, source-lock, wire-contract, freeze-preservation, and structural gate for successor V2
**Depends on:** `implementation-v5-executable-runtime-successor-v2-codex.md`

## Purpose

Determine whether successor V2 is internally coherent and stable enough to
freeze for independent targeted revalidation, without treating author-side
tests as acceptance.

## VALIDATION

- what was checked:
  - all seven files under `candidate-v2/`;
  - the unchanged accepted V3 source lock;
  - preservation of all seven first-candidate freeze hashes;
  - the complete successor and repository implementation test suites;
  - strict JSON, reviewed/development contract identity, Python syntax, live
    accepted and rejected transitions, and basin structure.
- how it was checked:
  - ran 50 successor tests with bytecode writes disabled;
  - ran 98 repository implementation regression tests;
  - parsed `v5_contract.json` as strict JSON and compiled `v5_runtime.py`;
  - replayed the live question transition and invalid repeat through the real
    CLI;
  - recomputed successor and frozen-predecessor SHA-256 values;
  - ran `rc-basins-cli validate-structure --validate-all`.
- positive invariant(s) checked:
  - every candidate test passes, including all absent compatibility pairs,
    exact-empty/whitespace behavior, protected state/event matrices,
    receiver-label continuity, handoff authority fields, repeat-question
    reason evidence, strict non-finite JSON rejection, tampered-contract
    separation, and result claim language;
  - all 27 accepted example records remain exact fixtures and conform;
  - all seven V3 source hashes match;
  - valid CLI output carries verified reviewed-contract identity;
  - rejected CLI output reports `contract_accepted: false`, preserves the
    authoritative waiting record, and retains raw rejected input;
  - the frozen first candidate remains byte-identical.
- negative invariant(s) checked:
  - no priority event can escape closure;
  - no generic response can release pending handoff or escalation;
  - no declared receiver-label mismatch advances state;
  - no stale question reason, non-finite JSON token, or altered unreviewed
    contract receives a conformance result;
  - no rejected transition mutates or replaces the last-valid record.
- live produced state inspected:
  - accepted `question_asked`: status 0, `contract_accepted: true`, verified
    contract digest, waiting record authoritative;
  - invalid repeated `question_asked`: status 1, `contract_accepted: false`,
    `state_advanced: false`, waiting record retained.
- observed effect on coherence:
  - contract vocabulary, protected-state matrices, source-linked transition
    trace, runtime dispatch, diagnostics, and tests agree locally.
- observed effect on returnability:
  - rejected attempts and terminal exits preserve the correct authoritative or
    historical record, while contract identity and claim limits remain visible.
- observed fit or mismatch:
  - fit: the successor closes every consolidated predecessor repair without
    adding open route judgment or touching stable destinations;
  - limitation: this is same-identity author-side validation and cannot accept
    the successor.
- returnability result: positive within the local executable gate
- validation polarity: positive
- verdict: `local_gate_passed_independent_revalidation_required`

## Hash inventory

| Successor file | SHA-256 |
| --- | --- |
| `candidate-v2/implementation/specifications/v5-executable-runtime.md` | `280ee09147c7ffdfb1415d1ccbf504ff98b8a7a34dceac3e13f107922300d9f1` |
| `candidate-v2/implementation/src/v5_contract.json` | `87d6e771d5a1e5f759a780956c09bf2d7d4e7ce4eb6e282bffe3f57d8bbefa91` |
| `candidate-v2/implementation/src/v5_runtime.py` | `0d0a8f9f50a1006884a34bb41310a3c6a77304c8f02f6632a7baa44c2b7bb1f9` |
| `candidate-v2/implementation/src/tests/fixtures/v5_records.json` | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` |
| `candidate-v2/implementation/src/tests/test_v5_runtime.py` | `9e732650e42d0b2637b90cdcf5f8a8b2c5c5e2f960a0929814bae27f3e65781a` |
| `candidate-v2/live-check/pre-question.json` | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` |
| `candidate-v2/live-check/post-question.json` | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` |

The contract file's byte hash above is distinct from its canonical reviewed
JSON identity, `bfa8710b9b16575c57e558272e2853d51e66977d71f378e3b4526f4453323c9b`.

## Consensus notes

- arguments for targeted review:
  - the successor has a stable, source-locked object and every predecessor
    defect has a named executable regression;
  - local and repository suites pass without stable-path changes.
- arguments against acceptance from this artifact:
  - implementation and local validation share the `codex` identity;
  - no independent lens has yet inspected the successor hashes or adversarially
    tested the repaired boundaries.
- consensus reached:
  - none; freeze and independent targeted revalidation are the next move.
