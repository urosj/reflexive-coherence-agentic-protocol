# Artifact: V5 Executable Runtime Successor V2 Freeze

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Artifact
**Scope:** Immutable successor V2 and accepted-source envelope for five-lens targeted revalidation
**Depends on:** `implementation:implementation-v5-executable-runtime-successor-v2-codex`, `interpretation:interpretation-v5-executable-runtime-successor-v2-readiness-codex`

## Purpose

Freeze the exact successor, normative source, repaired-boundary checklist,
shared review questions, and verdict vocabulary so all five reviewers evaluate
one object without same-round drift.

## Artifact

## Frozen successor

Review these exact files without modifying them:

| Successor file | SHA-256 |
| --- | --- |
| `candidate-v2/implementation/specifications/v5-executable-runtime.md` | `280ee09147c7ffdfb1415d1ccbf504ff98b8a7a34dceac3e13f107922300d9f1` |
| `candidate-v2/implementation/src/v5_contract.json` | `87d6e771d5a1e5f759a780956c09bf2d7d4e7ce4eb6e282bffe3f57d8bbefa91` |
| `candidate-v2/implementation/src/v5_runtime.py` | `0d0a8f9f50a1006884a34bb41310a3c6a77304c8f02f6632a7baa44c2b7bb1f9` |
| `candidate-v2/implementation/src/tests/fixtures/v5_records.json` | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` |
| `candidate-v2/implementation/src/tests/test_v5_runtime.py` | `9e732650e42d0b2637b90cdcf5f8a8b2c5c5e2f960a0929814bae27f3e65781a` |
| `candidate-v2/live-check/pre-question.json` | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` |
| `candidate-v2/live-check/post-question.json` | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` |

The canonical reviewed JSON contract identity embedded in the runtime is:

```text
bfa8710b9b16575c57e558272e2853d51e66977d71f378e3b4526f4453323c9b
```

The earlier `candidate/` remains frozen by
`artifact-v5-executable-runtime-candidate-freeze.md`; reviewers must report any
drift in either object before semantic evaluation.

## Frozen normative source

The V3 source remains the seven-file pocket at commit `39927d6` recorded in the
first freeze. Its hashes are unchanged:

| Normative file | SHA-256 |
| --- | --- |
| `README.md` | `d80400e8bd07d346f07583ca426ebc1e8a4a08f891fe14c1bdea5b6e6dd0b9a3` |
| `runner-card.md` | `a1013829bf08abc8867d26fb7e5fe79f400bc357de937dc51e1647a967de6557` |
| `route-action-table.md` | `0b77aec92bdf2509b457643a95dedbd43c1310dc3420559786bbaf9b8b2aafd5` |
| `record-floor.md` | `93e4a2f2619400a5bb937185cf179981d280ef823770b73c977eab981584a250` |
| `boundary-examples.md` | `0125839e5b43dc7e27f4c1365452864922bb63ee9111c680e80e71d3c9c81548` |
| `promotion-evidence.md` | `471ac133eada068cc1fc66cd2eb1a564cc8259d16167a0d90e051a6098a0c26c` |
| `protocol-fingerprint.json` | `cab597af2d6efdaa40119a07deba4c4bab166ca68a62464fa678bc773044436e` |

## Required targeted checks

Every reviewer should verify, through its strongest lens:

1. closed records reject every event except explicit reopening;
2. pending handoff and escalation cannot escape through generic response or an
   unrelated priority event;
3. both handoff waiting owners work and receiver/source evidence remains
   returnable through the lifecycle;
4. exact declared receiver-label continuity is enforced without claiming real
   identity authentication;
5. renewed `ask_one` requires changed reason evidence;
6. explicit reopening works from closure and ordinary preservation but not
   protected pending states;
7. literal non-empty strings, strict wire JSON, reviewed/development contract
   identity, and result claim language match the stated contract;
8. transition rules and tests cover every mechanical V3 requirement without
   automating open judgment;
9. every rejection retains raw input and last-valid authority;
10. no repair introduced a new bypass, contradiction, or false readiness
    claim.

The named incomplete-handoff event remains a caller assertion. Silence or time
alone is not an event. Redirect destination remains open runner judgment; the
runtime checks evidence and conformance, not semantic narrowing.

## Validation independence

- Do not modify successor or normative files.
- Do not read another same-round report until all five reports are recorded.
- Run read-only tests and adversarial probes as needed.
- Record exact hashes, methods, counterexamples, and authority effects.
- Distinguish implementation defects from any genuine V3 contradiction.

## Verdict vocabulary

Use exactly one primary verdict:

```text
accept
accept_after_bounded_repair
specification_reopen_required
reject
```

No verdict in this round authorizes stable promotion by itself.
