# Artifact: V5 Executable Runtime Candidate Freeze

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Artifact
**Scope:** Immutable candidate and normative-source envelope for five-lens independent validation
**Depends on:** `implementation-v5-executable-runtime-candidate-codex.md`

## Purpose

Freeze the exact executable candidate, accepted V3 source, shared validation
questions, and verdict vocabulary so five reviewers evaluate the same object
without same-round drift.

## Artifact

## Frozen executable candidate

Review these exact files without modifying them:

| Candidate file | SHA-256 |
| --- | --- |
| `candidate/implementation/specifications/v5-executable-runtime.md` | `848f0f0de42109d2f8401bd3ec6109cb51ddbc1c15ba5d7d6cbd7a9df7fcc560` |
| `candidate/implementation/src/v5_contract.json` | `e1759f37834219829bfd80301f7d22de7bc1895bb5b99594a53a739a05b998f2` |
| `candidate/implementation/src/v5_runtime.py` | `12f917b3602886ead49de0019cecc46ccd8a82b706f8f7dc7197e37f62fe7b3c` |
| `candidate/implementation/src/tests/fixtures/v5_records.json` | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` |
| `candidate/implementation/src/tests/test_v5_runtime.py` | `b466866adbe2e051072683677cae36cb4c6850d863242972d789d1d41fa4ffec` |
| `candidate/live-check/pre-question.json` | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` |
| `candidate/live-check/post-question.json` | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` |

The implementation artifact and local gate are context, not substitutes for
inspection. If any candidate hash differs, stop and report candidate drift.

## Frozen normative source

The accepted specification source is:

`experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ImplementationAuthorizationPacket/refinements/2026-08-15-V5ProtocolSpecificationCandidate/specification-candidate-v3/protocols/v5/`

| Normative file | SHA-256 |
| --- | --- |
| `README.md` | `d80400e8bd07d346f07583ca426ebc1e8a4a08f891fe14c1bdea5b6e6dd0b9a3` |
| `runner-card.md` | `a1013829bf08abc8867d26fb7e5fe79f400bc357de937dc51e1647a967de6557` |
| `route-action-table.md` | `0b77aec92bdf2509b457643a95dedbd43c1310dc3420559786bbaf9b8b2aafd5` |
| `record-floor.md` | `93e4a2f2619400a5bb937185cf179981d280ef823770b73c977eab981584a250` |
| `boundary-examples.md` | `0125839e5b43dc7e27f4c1365452864922bb63ee9111c680e80e71d3c9c81548` |
| `promotion-evidence.md` | `471ac133eada068cc1fc66cd2eb1a564cc8259d16167a0d90e051a6098a0c26c` |
| `protocol-fingerprint.json` | `cab597af2d6efdaa40119a07deba4c4bab166ca68a62464fa678bc773044436e` |

Do not assume this source is executable-correct merely because the earlier
specification process accepted it. Recheck whether its closed values,
compatibility, timing, rejection, handoff, escalation, preservation,
reopening, and execution-exit statements form a consistent implementable
oracle. If they do not, distinguish a specification defect from a code defect.

## Meaning of full implementation

For this candidate, “fully implements” means every mechanically decidable V3
requirement in scope has:

1. an unambiguous contract representation or explicit code rule;
2. executable enforcement with authority-preserving rejection;
3. positive and negative test coverage proportionate to risk; and
4. traceability to the accepted V3 source.

It does not mean automating open predicates. Pressure, enough direction,
already-shaped work, route fit, evidence adequacy, meaningful preservation,
and genuine authority or acceptance remain human/agent judgments. Reviewers
must flag both missing mechanical enforcement and code that falsely mechanizes
those open judgments.

## Required shared checks

Every reviewer should answer, through their strongest lens:

1. Is the accepted V3 specification internally coherent and sufficiently
   determinate to serve as the implementation oracle?
2. Does `v5_contract.json` reproduce the full closed contract without drift?
3. Does `v5_runtime.py` enforce every mechanically decidable rule, including
   rejection without state advance?
4. Do fixtures and tests cover every normative example, compatibility pair,
   transition family, negative invariant, and boundary that can be executed?
5. Are any candidate event or postcondition rules invented, narrower, or
   broader than V3?
6. Does the implementation preserve the judgment boundary and claim ceiling?
7. What exact repair is required before acceptance, if any?

Reviewers may run read-only tests and create temporary inputs. They must not
edit candidate files, graph/index/fingerprint files, or another reviewer's
report. Same-round reports must not be read until all five are complete.

## Lens emphases

- Management: authority, ownership, release, auditability, operational and
  promotion boundaries.
- Product: minimum useful surface, completeness, interface fit, and whether
  the executable behavior matches the intended V5 product identity.
- UX: diagnostic/action clarity, recovery, returnability, and human-visible
  consequences of strictness or gaps.
- Engineering: source-level correctness, totality, data types, transition
  semantics, failure behavior, test adequacy, and maintainability.
- Research: specification validity, requirement-to-code traceability,
  evidence strength, falsifiability, and claim discipline.

## Verdict vocabulary

Use exactly one primary verdict:

```text
accept
accept_after_bounded_repair
specification_reopen_required
reject
```

`accept` means both the V3 oracle and the implementation are sufficient within
the stated mechanical scope. A specification problem must not be disguised as
a code repair, and a code/test gap must not reopen V3 unnecessarily.
