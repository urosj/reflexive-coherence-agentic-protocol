# Artifact: V5 Executable Runtime Candidate V3 Acceptance Contract

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Artifact
**Scope:** Frozen pre-implementation acceptance oracle for the third executable V5 candidate
**Depends on:** `interpretation:interpretation-v5-executable-runtime-successor-v2-targeted-synthesis-codex`

## Purpose

Prevent an open-ended candidate V2 → V3 → V4 repair chain by closing the
blocking requirements, transition classes, evidence rules, test families, and
reviewer admission rule before `candidate-v3/` is created.

## Artifact

## Frozen files

| File | SHA-256 |
| --- | --- |
| `acceptance-contract-v1/candidate-v3-acceptance.json` | `35619c79680973560066c73e801c2b497eaf8bcb2d24a766e867dfe0c8990f74` |
| `acceptance-contract-v1/test_acceptance_contract.py` | `3cb2f055dd4032d764b3497172015b42054829cca9143e196f1cce888e34c90f` |

The JSON is the acceptance authority. The test is its pre-implementation
self-check. Both were written and tested before any `candidate-v3/` directory
existed. The self-check passes 8 of 8 tests and verifies:

- all seven accepted V3 source hashes;
- the exact 15-event vocabulary;
- nine mutually ordered authoritative state classes and their complete event
  authorization sets;
- 22 closed acceptance requirement identifiers;
- resolution of every normative and implementation-local source anchor;
- mapping of every accepted blocker to a frozen requirement;
- explicit rejection of one validator overreach;
- the rule preventing silent scope widening.

## Source reconciliation

The targeted V2 findings were not adopted wholesale. Each was classified
against accepted V3 or an already declared implementation-local promise.

Accepted as blockers:

- weaker events creating protected pending handoff or escalation;
- loss of protected human waiting owners;
- premature or contradictory acceptance fields;
- unchanged authority-disposition text after accepted transfer;
- exact-repeat transitions claiming state advance;
- development mode claiming reviewed verification;
- incomplete nested contract validation and requirement trace.

Rejected as an overreach:

- the claim that a new `handoff_offered_to` value may appear only under
  `handoff_offered`.

V3's execution-handoff example permits a named receiver while `handoff_only`
is still the next action. The closed rule is narrower: only
`handoff_offered` may move a non-pending source into protected
`pending_handoff`; naming the intended receiver in a non-pending
`handoff_ready` record remains valid.

## Closed transition model

The acceptance JSON fixes both sides of transition validity:

1. the authoritative record is classified as closed, pending handoff, pending
   escalation, ordinary preservation, or one of five action-ready states;
2. the event must appear in that class's complete authorization set;
3. the candidate must satisfy the named event postcondition;
4. candidate-side lifecycle ingress, phase evidence, protected owners, and
   authority disposition are checked independently of source authorization;
5. every accepted non-terminal transition changes the record; there are no
   accepted idempotent no-ops;
6. every rejection retains raw input and last-valid authority without state
   advance.

The contract also fixes strict JSON, result-claim semantics, complete nested
contract-shape validation, source/runtime/test trace resolution, and the
judgment boundary.

## Reviewer admission rule

A candidate blocker must name either:

- a violated requirement id from the frozen JSON;
- a reproducible contradiction in the exact frozen V3 source; or
- a repository implementation regression.

An unmapped preference, stronger policy, new feature, authentication or
deployment concern, or other out-of-scope improvement is non-blocking. A
reviewer who discovers a genuine V3 requirement omitted from this acceptance
contract must return `closure_oracle_reopen_required` with an exact source
anchor; the requirement cannot be silently added while judging the candidate.

This does not make new discovery impossible. It makes any further iteration
accountable: another executable candidate is justified only by a reproducible
failure against the same frozen oracle, while an oracle omission is named as
an oracle-authoring failure rather than disguised as a new implementation
preference.

## Candidate V3 gate

The next candidate must identify the exact acceptance JSON hash, preserve both
earlier candidates, implement all 22 requirements, resolve each requirement to
source, runtime rule, and positive/negative tests, pass every frozen test
family and repository regression, and be frozen before the five independent
reviews begin.

No implementation, protocol derivation, integration, or repository-facing
promotion is authorized by this artifact alone.
