# Artifact: V5 Executable Runtime Candidate V5 Freeze

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Artifact
**Scope:** Immutable executable candidate V5 and unchanged oracle/source/candidate-V4 envelope for targeted independent review
**Depends on:** `implementation-v5-executable-runtime-candidate-v5-codex.md`, `interpretation-v5-executable-runtime-candidate-v5-freeze-readiness-codex.md`, `artifact-v5-executable-runtime-candidate-v3-acceptance-contract.md`, `artifact-v5-executable-runtime-candidate-v4-freeze.md`

## Purpose

Freeze one exact successor so R5-R8 can be independently revalidated without
moving the target or mutating any predecessor.

## Artifact

### Candidate V5 files

| File | SHA-256 |
|---|---|
| `candidate-v5/implementation/specifications/v5-executable-runtime.md` | `38b160abe80da652c98dd65c2b5f0110272da924f48dd8d2e2953d786f74ceb8` |
| `candidate-v5/implementation/src/v5_contract.json` | `85418eb649cc2b1311ee5feea772920812d55fbc4b840d490ed9a9fb40698feb` |
| `candidate-v5/implementation/src/v5_runtime.py` | `a2d1911bcb2ae5271ba2ebde937f4acbbf10d72ccc7ee8c5cac8f4a34add3bed` |
| `candidate-v5/implementation/src/tests/fixtures/v5_records.json` | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` |
| `candidate-v5/implementation/src/tests/test_v5_runtime.py` | `1bb6fde4e438499b37ee2421790dcc588786be93d1fda633b37150771322a6ee` |
| `candidate-v5/live-check/pre-question.json` | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` |
| `candidate-v5/live-check/post-question.json` | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` |

Canonical parsed contract digest:
`c0635f09d650200e73cbfcdf39c07606f8058a8a38f28f314ea66026b696f68b`.

Closed consumed-interface digest:
`d6418f100209aba6d04240fedf85bab4a6d75ee2dc6d91582f1feadebb22f7f1`.

### Unchanged acceptance oracle

| File | SHA-256 |
|---|---|
| `acceptance-contract-v1/candidate-v3-acceptance.json` | `35619c79680973560066c73e801c2b497eaf8bcb2d24a766e867dfe0c8990f74` |
| `acceptance-contract-v1/test_acceptance_contract.py` | `3cb2f055dd4032d764b3497172015b42054829cca9143e196f1cce888e34c90f` |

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

### Frozen candidate V4 predecessor

| File class | SHA-256 |
|---|---|
| specification | `df4f905d4dd0495d9e65f7c6537258e15454883e6d19a0a0d234ba6cdf02270a` |
| machine contract | `6ab94c9d90e72311431ee261c4ca9d908924d153b8b7023034ab2858d5d7520c` |
| runtime | `83721a9d002330677fda519e961ad53e6d2e4955766c6efb9e32da164f736d16` |
| fixtures | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` |
| tests | `19919decb87bb1eb23b5652be920a17855113605feaaeb3585c6d694f5def9b0` |
| pre-question live check | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` |
| post-question live check | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` |

### Targeted review closure

Review only these admitted clusters:

1. R5 / `A-HANDOFF-PHASE-EVIDENCE`: same-record offered/accepted equality;
2. R6 / `A-SOURCE-STATE-AUTHORIZATION`,
   `A-CANDIDATE-HANDOFF-INGRESS`, `A-HANDOFF-PHASE-EVIDENCE`, and
   `A-HANDOFF-POSTCONDITIONS`: obsolete acceptance retirement only at a new
   named handoff boundary;
3. R7 / `A-CONTRACT-SHAPE`, `A-RECORD-FLOOR`,
   `A-SOURCE-STATE-AUTHORIZATION`, and `A-CLOSURE-REOPEN-REDIRECT`: exact
   consumed-interface values in both contract modes;
4. R8 / `A-REQUIREMENT-TRACE`: trace evidence resolves only to collected
   tests.

Each reviewer verifies hashes first, replays its candidate V4 counterexamples,
and admits adjacent blockers only when they map to a frozen requirement,
repository regression, or exact V3 contradiction. A genuine omitted V3
requirement is `closure_oracle_reopen_required` with an exact source anchor.
Unmapped stronger policy, new functionality, authentication, persistence,
routing judgment, integration, and deployment remain non-blocking.

Verdict vocabulary remains `accept`, `accept_after_bounded_repair`,
`closure_oracle_reopen_required`, `specification_reopen_required`, or `reject`.
Candidate V5 and all authority objects are read-only during independent review;
reviewers edit only their assigned reports and do not read same-round reports.
