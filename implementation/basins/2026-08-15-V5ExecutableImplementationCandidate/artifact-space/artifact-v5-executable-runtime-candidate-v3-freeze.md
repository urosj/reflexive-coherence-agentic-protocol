# Artifact: V5 Executable Runtime Candidate V3 Freeze

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Artifact
**Scope:** Immutable candidate V3, acceptance-oracle, normative-source, and predecessor envelope for independent five-lens review
**Depends on:** `implementation:implementation-v5-executable-runtime-candidate-v3-codex`, `interpretation:interpretation-v5-executable-runtime-candidate-v3-freeze-readiness-codex`, `artifact:artifact-v5-executable-runtime-candidate-v3-acceptance-contract`

## Purpose

Freeze one exact review object so independent evaluation cannot move the
implementation target, alter its oracle, or silently widen the blocking scope.

## Artifact

### Candidate V3 files

| File | SHA-256 |
|---|---|
| `candidate-v3/implementation/specifications/v5-executable-runtime.md` | `867fadb24991952e6c089285cd5b9e3a4753a6252fa410f672e604c2c41658ba` |
| `candidate-v3/implementation/src/v5_contract.json` | `fd4cd76cd07860c03131d402756ee9244a7885474fd3722d1de179ec94b071c6` |
| `candidate-v3/implementation/src/v5_runtime.py` | `b2080a06bb3420076726f618ad69d354f9b2f2e7537330ae3ee24cf30b8c9258` |
| `candidate-v3/implementation/src/tests/fixtures/v5_records.json` | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` |
| `candidate-v3/implementation/src/tests/test_v5_runtime.py` | `e701ebd09a077f68f2ec522d8b3e96838c81e335c316a6b1d106609619d1affe` |
| `candidate-v3/live-check/pre-question.json` | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` |
| `candidate-v3/live-check/post-question.json` | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` |

The canonical JSON digest of the reviewed V3 machine contract is
`21897c29d443563e8d0f61212640800e942b41a36c4dbf031b052440000ed9e0`.

### Pre-candidate acceptance oracle

| File | SHA-256 |
|---|---|
| `acceptance-contract-v1/candidate-v3-acceptance.json` | `35619c79680973560066c73e801c2b497eaf8bcb2d24a766e867dfe0c8990f74` |
| `acceptance-contract-v1/test_acceptance_contract.py` | `3cb2f055dd4032d764b3497172015b42054829cca9143e196f1cce888e34c90f` |

The acceptance JSON was recorded before candidate V3 and closes 22 named
requirements. It is the machine-checkable review gate, not another candidate
file.

### Accepted V3 normative source

Commit identity: `39927d6`.

Base path:
`experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ImplementationAuthorizationPacket/refinements/2026-08-15-V5ProtocolSpecificationCandidate/specification-candidate-v3/protocols/v5/`

| File | SHA-256 |
|---|---|
| `README.md` | `d80400e8bd07d346f07583ca426ebc1e8a4a08f891fe14c1bdea5b6e6dd0b9a3` |
| `boundary-examples.md` | `0125839e5b43dc7e27f4c1365452864922bb63ee9111c680e80e71d3c9c81548` |
| `promotion-evidence.md` | `471ac133eada068cc1fc66cd2eb1a564cc8259d16167a0d90e051a6098a0c26c` |
| `protocol-fingerprint.json` | `cab597af2d6efdaa40119a07deba4c4bab166ca68a62464fa678bc773044436e` |
| `record-floor.md` | `93e4a2f2619400a5bb937185cf179981d280ef823770b73c977eab981584a250` |
| `route-action-table.md` | `0b77aec92bdf2509b457643a95dedbd43c1310dc3420559786bbaf9b8b2aafd5` |
| `runner-card.md` | `a1013829bf08abc8867d26fb7e5fe79f400bc357de937dc51e1647a967de6557` |

### Frozen predecessor

Candidate V2 remains immutable and recoverable under its earlier freeze. Its
seven hashes are:

- specification: `280ee09147c7ffdfb1415d1ccbf504ff98b8a7a34dceac3e13f107922300d9f1`;
- machine contract: `87d6e771d5a1e5f759a780956c09bf2d7d4e7ce4eb6e282bffe3f57d8bbefa91`;
- runtime: `0d0a8f9f50a1006884a34bb41310a3c6a77304c8f02f6632a7baa44c2b7bb1f9`;
- fixtures: `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc`;
- tests: `9e732650e42d0b2637b90cdcf5f8a8b2c5c5e2f960a0929814bae27f3e65781a`;
- pre-question live check: `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f`;
- post-question live check: `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a`.

### Independent-review protocol

Each Management, Product, UX, Engineering, and Research reviewer must:

1. verify the frozen hashes before substantive review;
2. assess both whether accepted V3 is correct and sufficient for the bounded
   record-and-transition kernel and whether candidate V3 fully implements the
   22-requirement acceptance closure;
3. name a frozen acceptance requirement id for every candidate blocker, or
   demonstrate a reproducible repository regression or exact contradiction in
   accepted V3;
4. classify a genuine V3 requirement omitted from the acceptance oracle as
   `closure_oracle_reopen_required`, with an exact source anchor, rather than
   silently adding it to candidate acceptance;
5. keep unmapped preferences, stronger policies, and out-of-scope integration,
   authentication, persistence, routing-judgment, or deployment concerns
   non-blocking;
6. read no same-round report and modify only the reviewer's assigned report.

The exact verdict vocabulary is `accept`, `accept_after_bounded_repair`,
`closure_oracle_reopen_required`, `specification_reopen_required`, or `reject`.
Candidate, acceptance-oracle, normative-source, predecessor, graph, index, and
fingerprint files are read-only during the independent round.
