# Validation: V5 Executable Runtime Candidate V4 Targeted

**Agent:** protocol-systems-engineer
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Strict independent Engineering revalidation of frozen executable candidate V4 against accepted protocol V3, the unchanged 22-requirement acceptance oracle, and repair clusters R1-R4
**Depends on:** `validation-v5-executable-runtime-candidate-v3-targeted-protocol-systems-engineer.md`, `interpretation-v5-executable-runtime-candidate-v3-five-lens-synthesis-codex.md`, `implementation-v5-executable-runtime-candidate-v4-codex.md`, `artifact-v5-executable-runtime-candidate-v4-freeze.md`, `validation-v5-executable-runtime-candidate-v4-local-gate-codex.md`, `artifact-v5-executable-runtime-candidate-v3-acceptance-contract.md`

## Purpose

Determine independently whether candidate V4 closes the four admitted
candidate V3 repair clusters without moving accepted protocol V3, widening the
pre-frozen oracle, regressing the repository implementation, or weakening
authority-preserving rejection. Replay every prior Engineering counterexample
first, then admit adjacent probes only when they map to R1-R4 or another frozen
requirement.

## VALIDATION

### What was checked

- all 23 frozen identities: seven candidate V4 files, two acceptance-oracle
  files, seven accepted V3 files, and seven candidate V3 predecessor files;
- the candidate V4 canonical parsed machine-contract digest;
- accepted V3 and oracle correctness and sufficiency for the bounded
  record-and-transition kernel;
- all 22 frozen requirements, with focused review of:
  - R1 / `A-AUTHORITY-DISPOSITION` static handoff authority and re-entry;
  - R2 / `A-HANDOFF-PHASE-EVIDENCE`,
    `A-SOURCE-STATE-AUTHORIZATION`, `A-CLOSURE-REOPEN-REDIRECT`, and
    `A-PRIORITY-POSTCONDITIONS` accepted-history egress;
  - R3 / `A-CONTRACT-SHAPE` complete nested typing, shape, totality, and
    deterministic CLI failure;
  - R4 / `A-REQUIREMENT-TRACE` frozen source associations and structural
    runtime/test resolution;
- complete nine-class/fifteen-event authorization, protected lifecycle
  ingress, non-idempotent acceptance, authority-preserving rejection, strict
  JSON, result claims, source/receiver continuity, and explicit reopening;
- the 8-test acceptance suite, 70-test candidate suite, and 98-test repository
  implementation regression suite;
- real CLI conformance, rejection, terminal, strict-JSON, canonical
  development, altered-development, and malformed-contract paths.

### Frozen identity result

Every frozen hash matched before semantic inspection and remained exact after
all probes.

| Candidate V4 file | SHA-256 |
| --- | --- |
| `candidate-v4/implementation/specifications/v5-executable-runtime.md` | `df4f905d4dd0495d9e65f7c6537258e15454883e6d19a0a0d234ba6cdf02270a` |
| `candidate-v4/implementation/src/v5_contract.json` | `6ab94c9d90e72311431ee261c4ca9d908924d153b8b7023034ab2858d5d7520c` |
| `candidate-v4/implementation/src/v5_runtime.py` | `83721a9d002330677fda519e961ad53e6d2e4955766c6efb9e32da164f736d16` |
| `candidate-v4/implementation/src/tests/fixtures/v5_records.json` | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` |
| `candidate-v4/implementation/src/tests/test_v5_runtime.py` | `19919decb87bb1eb23b5652be920a17855113605feaaeb3585c6d694f5def9b0` |
| `candidate-v4/live-check/pre-question.json` | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` |
| `candidate-v4/live-check/post-question.json` | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` |

The acceptance JSON and self-test matched
`35619c79680973560066c73e801c2b497eaf8bcb2d24a766e867dfe0c8990f74`
and `3cb2f055dd4032d764b3497172015b42054829cca9143e196f1cce888e34c90f`.
All accepted V3 and candidate V3 predecessor hashes also matched the freeze.
The candidate V4 canonical parsed contract digest is exactly
`bad53a3125e0b26372ed29425c22c75d4d17cfe94fb9933358a0c454e459f12f`.

### How it was checked

- `sha256sum` over the 23 frozen files, followed by an independent canonical
  JSON digest calculation;
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest -v implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/acceptance-contract-v1/test_acceptance_contract.py`:
  8 of 8 passed;
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest -v implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v4/implementation/src/tests/test_v5_runtime.py`:
  70 of 70 passed;
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -v -s implementation/src/tests -p 'test_*.py'`:
  98 of 98 passed;
- independently instantiated conforming records for all nine ordered source
  classes and exercised all 15 events. All 94 unauthorized pairs rejected
  with `event_not_authorized`, no state advance, unchanged last-valid
  authority, and retained raw candidate; there were zero failures;
- replayed all 40 authorized non-terminal pairs with a byte-identical
  candidate. Every pair rejected with `unchanged_transition_record`, no state
  advance, unchanged authority, and retained raw input;
- ran 70 protected-ingress attacks across authorized event paths by attempting
  to manufacture pending handoff or pending escalation outside their exclusive
  ingress/re-entry events; every attack produced `invalid_lifecycle_ingress`;
- replayed the exact Engineering candidate V3 authority counterexamples by
  removing `source_authority` from
  `boundary_v3_handoff_offer`, `boundary_v3_handoff_pending`,
  `boundary_v3_handoff_accepted`, `boundary_generic_handoff_completed`, and
  `boundary_handoff_not_completed`. All five now reject record validation with
  `missing_event_evidence`;
- retried missing-authority pending acceptance, accepted execution entry, and
  refused-handoff human response. All three reject the authoritative record,
  advance no state, and cannot install a replacement authority. The real CLI
  returns status 1 for both missing-authority validation and transition;
- exercised 17 accepted-history cases: V3 and V4 accepted records through
  hidden context, pressure, redirect, and closure, corresponding dropped-
  history negatives, and generic completed-handoff reopening. All retained-
  history paths advance, every dropped-history path rejects, and explicit
  reopening creates a fresh non-closed record;
- replayed every prior malformed-contract counterexample: numeric and duplicate
  judgment entries, wrong-typed and undeclared transition-rule members,
  numeric trace ids, and a non-object trace entry. All direct constructors now
  raise `ValueError`; the non-object trace CLI path returns status 2 with JSON
  error output rather than an uncaught exception;
- independently ran 114 adjacent nested-shape mutations over result claims,
  source and oracle identities, arrays, compatibility maps, event partitions,
  state matrices, transition variants, trace entries, and judgment arrays.
  All 114 rejected deterministically with `ValueError`;
- independently resolved all 22 trace rows: 58 source associations, 50 typed
  runtime rules, and 64 positive/negative test links. No frozen normative
  association was missing and no source, structural runtime rule, or test name
  was unresolved;
- ran real CLI paths for record validation, question consumption, unauthorized
  repeat, terminal execution, `NaN`, canonical development contract, and
  altered development contract. Statuses were respectively 0, 0, 1, 0, 2, 0,
  and 0; every emitted payload parsed as strict JSON. Transition results kept
  `event_assertion_verified: false`; reviewed conformance reported
  `(verified=true, digest_matches_reviewed=true)`, canonical development
  reported `(false, true)`, and altered development reported `(false, false)`.

## V3 and closure-oracle result

Accepted protocol V3 remains coherent and sufficiently determinate for this
mechanical support layer. The named-event model, literal non-empty string rule,
complete ordered source authorization, explicit reopening, handoff authority,
and open judgment boundary remain mutually implementable. No exact V3
contradiction was found.

The 22-requirement oracle remains sufficient. No genuine V3 requirement was
found outside its closure, and no repository regression occurred. Real event
truth, receiver authentication, persistence, integration, deployment, and
semantic route adequacy remain correctly outside this review.

## R1-R4 disposition

### R1 — static authority and re-entry

Pass. Every mechanically identifiable offer, pending, accepted, or refused
handoff snapshot requires literal `source_authority`; invalid snapshots cannot
become authoritative transition inputs. The generic pre-offer `handoff_only`
preparation record remains valid without a named receiver, preserving the
frozen anti-overreach boundary. Receiver acceptance still changes the asserted
disposition, while refusal retains receiver and source continuity.

### R2 — accepted-history lifecycle egress

Pass. Only `receiver_accepted` may introduce or change acceptance evidence,
pending and refused results cannot carry it, and unchanged accepted history can
take every already-authorized V3/V4 priority, redirect, closure, terminal, and
generic reopening path. Dropping or changing that history rejects without
authority advance.

### R3 — nested contract shape and error path

Pass. Both conformance and development modes enforce the declared nested
interface, exact event vocabulary and partitions, typed transition variants,
field disjointness, unique string arrays, trace/judgment types, and required
result claims. All replayed and adjacent malformed contracts reject through a
CLI-handled error class.

### R4 — evidential requirement trace

Pass. Every frozen normative association is present. Runtime relations resolve
as typed functions, classes, methods, diagnostic branches, or exact contract
branches, and every positive/negative test link resolves to a concrete method.
False symbols, missing sources, and nonexistent tests are covered by negative
evidence rather than coincidental token presence.

## Result

- observed effect on coherence:
  - candidate V4 closes all four admitted repair clusters while retaining the
    exact accepted event vocabulary, state model, and judgment boundary;
- observed effect on returnability:
  - authorityless lifecycle snapshots cannot re-enter, accepted history can
    take its authorized exits, every rejection preserves last-valid authority,
    and all repairs remain traceable to source and tests;
- observed fit or mismatch:
  - full fit with accepted V3, the unchanged acceptance oracle, and repository
    implementation regressions; no admitted mismatch remains;
- returnability result: targeted Engineering closure established;
- validation polarity: positive;
- verdict: `accept`

## Consensus notes

- arguments for acceptance:
  - all frozen identities and the canonical digest match;
  - all 176 supplied executable checks pass;
  - every prior Engineering counterexample and every bounded adjacent probe is
    closed with authority-preserving behavior;
  - R1-R4 resolve to the unchanged oracle and accepted V3 without scope
    widening.
- arguments against treating this as integration or public readiness:
  - this targeted result does not test authentication, persistence,
    concurrency, deployment, stable API compatibility, protocol derivation,
    or repository-surface promotion;
  - those concerns are outside the frozen candidate and do not contradict its
    bounded acceptance.
- consensus reached:
  - this independent Engineering lens accepts the exact frozen candidate V4;
    no same-round candidate V4 role report was read.
