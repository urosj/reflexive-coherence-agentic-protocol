# Artifact: V5 Executable Runtime Candidate V4 Freeze

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Artifact
**Scope:** Immutable executable candidate V4 and unchanged oracle/source/predecessor envelope for targeted independent review
**Depends on:** `implementation:implementation-v5-executable-runtime-candidate-v4-codex`, `interpretation:interpretation-v5-executable-runtime-candidate-v4-freeze-readiness-codex`, `artifact:artifact-v5-executable-runtime-candidate-v3-acceptance-contract`

## Purpose

Freeze one exact successor so R1-R4 can be independently revalidated without
moving the target or mutating any predecessor.

## Artifact

### Candidate V4 files

| File | SHA-256 |
|---|---|
| `candidate-v4/implementation/specifications/v5-executable-runtime.md` | `df4f905d4dd0495d9e65f7c6537258e15454883e6d19a0a0d234ba6cdf02270a` |
| `candidate-v4/implementation/src/v5_contract.json` | `6ab94c9d90e72311431ee261c4ca9d908924d153b8b7023034ab2858d5d7520c` |
| `candidate-v4/implementation/src/v5_runtime.py` | `83721a9d002330677fda519e961ad53e6d2e4955766c6efb9e32da164f736d16` |
| `candidate-v4/implementation/src/tests/fixtures/v5_records.json` | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` |
| `candidate-v4/implementation/src/tests/test_v5_runtime.py` | `19919decb87bb1eb23b5652be920a17855113605feaaeb3585c6d694f5def9b0` |
| `candidate-v4/live-check/pre-question.json` | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` |
| `candidate-v4/live-check/post-question.json` | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` |

Canonical parsed machine-contract digest:
`bad53a3125e0b26372ed29425c22c75d4d17cfe94fb9933358a0c454e459f12f`.

### Unchanged acceptance oracle

| File | SHA-256 |
|---|---|
| `acceptance-contract-v1/candidate-v3-acceptance.json` | `35619c79680973560066c73e801c2b497eaf8bcb2d24a766e867dfe0c8990f74` |
| `acceptance-contract-v1/test_acceptance_contract.py` | `3cb2f055dd4032d764b3497172015b42054829cca9143e196f1cce888e34c90f` |

The same 22 requirements and no-silent-scope-widening rule govern this review.

### Unchanged accepted protocol V3

Commit: `39927d6`.

| File | SHA-256 |
|---|---|
| `README.md` | `d80400e8bd07d346f07583ca426ebc1e8a4a08f891fe14c1bdea5b6e6dd0b9a3` |
| `boundary-examples.md` | `0125839e5b43dc7e27f4c1365452864922bb63ee9111c680e80e71d3c9c81548` |
| `promotion-evidence.md` | `471ac133eada068cc1fc66cd2eb1a564cc8259d16167a0d90e051a6098a0c26c` |
| `protocol-fingerprint.json` | `cab597af2d6efdaa40119a07deba4c4bab166ca68a62464fa678bc773044436e` |
| `record-floor.md` | `93e4a2f2619400a5bb937185cf179981d280ef823770b73c977eab981584a250` |
| `route-action-table.md` | `0b77aec92bdf2509b457643a95dedbd43c1310dc3420559786bbaf9b8b2aafd5` |
| `runner-card.md` | `a1013829bf08abc8867d26fb7e5fe79f400bc357de937dc51e1647a967de6557` |

### Frozen candidate V3 predecessor

| File class | SHA-256 |
|---|---|
| specification | `867fadb24991952e6c089285cd5b9e3a4753a6252fa410f672e604c2c41658ba` |
| machine contract | `fd4cd76cd07860c03131d402756ee9244a7885474fd3722d1de179ec94b071c6` |
| runtime | `b2080a06bb3420076726f618ad69d354f9b2f2e7537330ae3ee24cf30b8c9258` |
| fixtures | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` |
| tests | `e701ebd09a077f68f2ec522d8b3e96838c81e335c316a6b1d106609619d1affe` |
| pre-question live check | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` |
| post-question live check | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` |

### Targeted review closure

Review only these already admitted clusters:

1. R1 / `A-AUTHORITY-DISPOSITION`: static authority evidence and re-entry;
2. R2 / `A-HANDOFF-PHASE-EVIDENCE`,
   `A-SOURCE-STATE-AUTHORIZATION`, `A-CLOSURE-REOPEN-REDIRECT`, and
   `A-PRIORITY-POSTCONDITIONS`: accepted-history lifecycle egress;
3. R3 / `A-CONTRACT-SHAPE`: complete nested validation and deterministic CLI
   failure;
4. R4 / `A-REQUIREMENT-TRACE`: frozen source associations and structural
   symbol/branch/test resolution.

Each reviewer must verify all hashes first, replay the prior same-role
counterexamples, and run adjacent probes only when they remain mapped to a
frozen requirement. A genuine omitted V3 requirement is
`closure_oracle_reopen_required` with an exact source anchor. Unmapped stronger
policy, new functionality, authentication, persistence, routing judgment,
integration, or deployment concerns remain non-blocking.

The exact verdict vocabulary remains `accept`,
`accept_after_bounded_repair`, `closure_oracle_reopen_required`,
`specification_reopen_required`, or `reject`.

Candidate V4, candidate V3, accepted V3, and the acceptance oracle are
read-only during independent review. Reviewers edit only their assigned report
and do not read same-round reports.
