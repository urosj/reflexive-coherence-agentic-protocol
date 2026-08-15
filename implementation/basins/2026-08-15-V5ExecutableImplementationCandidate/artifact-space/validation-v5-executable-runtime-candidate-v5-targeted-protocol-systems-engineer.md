# Validation: V5 Executable Runtime Candidate V5 Targeted

**Agent:** protocol-systems-engineer
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Strict independent Engineering revalidation of frozen executable candidate V5 against accepted protocol V3, the unchanged 22-requirement oracle, candidate V4, and repair clusters R5-R8
**Depends on:** `validation-v5-executable-runtime-candidate-v4-targeted-protocol-systems-engineer.md`, `interpretation-v5-executable-runtime-candidate-v4-five-lens-synthesis-codex.md`, `implementation-v5-executable-runtime-candidate-v5-codex.md`, `validation-v5-executable-runtime-candidate-v5-local-gate-codex.md`, `interpretation-v5-executable-runtime-candidate-v5-freeze-readiness-codex.md`, `artifact-v5-executable-runtime-candidate-v5-freeze.md`, `artifact-v5-executable-runtime-candidate-v3-acceptance-contract.md`

## Purpose

Determine independently whether candidate V5 closes every admitted candidate
V4 counterexample while preserving accepted V3, the pre-frozen oracle,
authority-preserving rejection, and repository regressions. Replay the prior
Engineering matrices first, then falsify only R5-R8 and adjacent cases mapped
to a frozen requirement.

## VALIDATION

### What was checked

- all 23 frozen identities: seven candidate V5 files, two acceptance-oracle
  files, seven accepted V3 files, and seven candidate V4 predecessor files;
- both frozen derived identities: canonical parsed contract digest and closed
  consumed-interface digest;
- accepted V3 and oracle correctness and sufficiency for the bounded
  record-and-transition kernel;
- all 22 frozen requirements, with focused review of:
  - R5 / `A-HANDOFF-PHASE-EVIDENCE`: same-record offered/accepted equality;
  - R6 / `A-SOURCE-STATE-AUTHORIZATION`,
    `A-CANDIDATE-HANDOFF-INGRESS`, `A-HANDOFF-PHASE-EVIDENCE`, and
    `A-HANDOFF-POSTCONDITIONS`: retirement of obsolete acceptance only at a
    later named handoff offer;
  - R7 / `A-CONTRACT-SHAPE`, `A-RECORD-FLOOR`,
    `A-SOURCE-STATE-AUTHORIZATION`, and `A-CLOSURE-REOPEN-REDIRECT`: exact
    consumed interface in both contract modes;
  - R8 / `A-REQUIREMENT-TRACE`: test evidence resolves only to collected test
    methods;
- complete source authorization, lifecycle ingress, static authority,
  accepted-history egress, exact repeats, receiver/source continuity, explicit
  reopening, strict JSON, result claims, trace provenance, and rejection
  authority;
- the 8-test oracle suite, 72-test candidate suite, and 98-test repository
  implementation regression suite;
- direct-library and real CLI success, rejection, malformed-contract,
  development-identity, terminal, and non-finite JSON paths.

### Frozen identity result

All 23 hashes matched before semantic review and remained exact after every
probe.

| Candidate V5 file | SHA-256 |
| --- | --- |
| `candidate-v5/implementation/specifications/v5-executable-runtime.md` | `38b160abe80da652c98dd65c2b5f0110272da924f48dd8d2e2953d786f74ceb8` |
| `candidate-v5/implementation/src/v5_contract.json` | `85418eb649cc2b1311ee5feea772920812d55fbc4b840d490ed9a9fb40698feb` |
| `candidate-v5/implementation/src/v5_runtime.py` | `a2d1911bcb2ae5271ba2ebde937f4acbbf10d72ccc7ee8c5cac8f4a34add3bed` |
| `candidate-v5/implementation/src/tests/fixtures/v5_records.json` | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` |
| `candidate-v5/implementation/src/tests/test_v5_runtime.py` | `1bb6fde4e438499b37ee2421790dcc588786be93d1fda633b37150771322a6ee` |
| `candidate-v5/live-check/pre-question.json` | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` |
| `candidate-v5/live-check/post-question.json` | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` |

The acceptance JSON and test matched
`35619c79680973560066c73e801c2b497eaf8bcb2d24a766e867dfe0c8990f74`
and `3cb2f055dd4032d764b3497172015b42054829cca9143e196f1cce888e34c90f`.
All accepted V3 and candidate V4 hashes also matched the freeze.

Independent canonical recomputation produced:

- parsed contract:
  `c0635f09d650200e73cbfcdf39c07606f8058a8a38f28f314ea66026b696f68b`;
- closed consumed interface:
  `d6418f100209aba6d04240fedf85bab4a6d75ee2dc6d91582f1feadebb22f7f1`.

### How it was checked

- `sha256sum` over the 23 frozen files, followed by independent
  `json.dumps(..., sort_keys=True, separators=(",", ":"))` SHA-256
  calculations for the complete contract and the twelve-key interface;
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest -v implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/acceptance-contract-v1/test_acceptance_contract.py`:
  8 of 8 passed;
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest -v implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v5/implementation/src/tests/test_v5_runtime.py`:
  72 of 72 passed;
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -v -s implementation/src/tests -p 'test_*.py'`:
  98 of 98 passed;
- read-only `PYTHONDONTWRITEBYTECODE=1 python - <<'PY'` probes loaded the
  frozen runtime with `importlib`, deep-copied frozen fixtures/contracts, and
  wrote subprocess inputs only beneath `TemporaryDirectory`.

### Candidate V4 Engineering replay

- all nine ordered source classes and 15 events were exercised. All 94
  unauthorized pairs rejected with `event_not_authorized`, no advance,
  unchanged last-valid authority, and retained raw input;
- all 40 authorized non-terminal exact-repeat candidates rejected with
  `unchanged_transition_record` and truthful non-advance;
- 70 pending-handoff/pending-escalation manufacturing attacks across authorized
  branches produced `invalid_lifecycle_ingress` with zero failures;
- removing `source_authority` from the five prior lifecycle records rejected
  with `missing_event_evidence`; the three prior authoritative re-entry paths
  also rejected with `invalid_authoritative_record` and no replacement
  authority;
- all 17 retained/dropped acceptance-history priority, redirect, closure, and
  reopening cases retained the candidate V4 disposition;
- all 114 prior nested-shape mutations rejected deterministically with
  `ValueError`;
- all 22 trace rows independently resolved: 58 source associations, 50 typed
  runtime relations, and 69 collected-test links, with zero unresolved items.

### R5 falsification: receiver equality

Thirty direct/CLI R5-R6 core checks included these R5 cases:

- a retained offered label exactly equal to `handoff_accepted_by` validates and
  enters terminal V3/V4 execution;
- different, case-varied, and trailing-space offered labels each reject with
  `handoff_identity_mismatch`;
- a contradictory authoritative accepted record cannot enter terminal
  execution and reports `invalid_authoritative_record`;
- equal history advances through hidden context, pressure, redirect, and
  closure, while a contradictory pair on each corresponding candidate rejects
  without authority advance;
- real CLI validation and terminal transition of a contradictory record both
  return status 1 with strict JSON diagnostics.

R5 passes. The check is literal equality only; it does not normalize labels or
claim that either label names a real receiver.

### R6 falsification: later handoff boundary

- the full accepted-history path advanced through interruption, human response
  into `handoff_ready`, `handoff_offered` into a fresh pending lifecycle,
  explicit acceptance by the new receiver, and terminal execution;
- twelve additional route variants covered V3 and V4 sources, with and without
  a retained old offered label, through new offer, new acceptance, and terminal
  entry; all passed;
- only `handoff_offered` retired the obsolete accepted label. Early removal by
  `human_response`; removal under redirect, hidden context, pressure, or
  closure; retention in the new pending record; and relabeling instead of
  retirement all rejected with `invalid_handoff_phase_evidence`;
- the accepted offer retained a non-empty new receiver label and source
  authority, and the subsequent acceptance matched that new offered label;
- the real CLI accepted the later `handoff_offered` transition with status 0.

R6 passes. No weaker event can erase, introduce, or relabel acceptance history.

### R7 falsification: exact consumed interface

All twelve consumed interface components were independently compared with the
accepted fingerprint and frozen oracle: required fields, triggered fields,
routes, actions, owners, foreground axes, both compatibility maps, events,
priority events, action-event mapping, and nine-class state/event matrix.
There were zero mismatches.

Fourteen direct probes and twelve real CLI probes then covered:

- required- and triggered-field substitution;
- coordinated route, action, and owner renaming;
- foreground-axis substitution;
- weakened route/action and action/owner compatibility;
- event-order mutation and priority/action repartition;
- pending-handoff authorization expansion;
- action-event reassociation.

Every interface mutation changed the interface digest and raised the
deterministic `closed machine interface` `ValueError`; every CLI case returned
status 2 with strict JSON error output. Canonical development mode still
reported `(verified=false, digest_matches_reviewed=true)`. Two structurally
valid non-interface development changes initialized with
`(false, false)` while retaining the exact interface digest. R7 passes.

### R8 falsification: collected tests

The test loader collected exactly 72 methods. All 69 reviewed trace links
belong to that set. Twenty-one direct resolver checks established that:

- the reviewed 22-row trace resolves;
- `record`, `assert_rejected_preserving`, `setUp`, `setUpClass`, `assertTrue`,
  a nonexistent name, and a nonexistent `test_`-prefixed name all fail when
  substituted into either test-evidence polarity;
- three representative real collected methods resolve in either polarity.

R8 passes. Arbitrary instance attributes, helpers, and lifecycle hooks no
longer satisfy the trace evidence claim.

### Live CLI and result-claim result

Real CLI record validation, question transition, unauthorized repeat,
terminal execution, `NaN`, canonical development, and altered non-interface
development paths returned statuses 0, 0, 1, 0, 2, 0, and 0. Every emitted
payload parsed as strict JSON. All transition results retained
`event_assertion_verified: false`; reviewed conformance reported
`(verified=true, digest_matches_reviewed=true)`, canonical development
reported `(false, true)`, and altered development reported `(false, false)`.

## V3 and closure-oracle result

Accepted V3 remains coherent and sufficiently determinate for this mechanical
support layer. Its handoff examples, named-event boundary, literal string
rules, route/action contract, explicit reopening, rejection authority, and
open judgment boundary remain mutually implementable. No exact V3
contradiction was found.

The 22-requirement oracle remains sufficient. R5-R8 map to already frozen
requirements; no omitted normative requirement or repository regression was
found. Authentication, actual event truth, persistence, concurrency,
integration, deployment, stable APIs, and semantic route judgment remain
correctly outside this candidate.

## Result

- observed effect on coherence:
  - candidate V5 closes R5-R8 while preserving the exact accepted state/event
    model, result-claim ceiling, and open-judgment boundary;
- observed effect on returnability:
  - receiver history cannot contradict itself, old acceptance can be retired
    only by a later named offer, altered interfaces fail before use, and trace
    evidence re-enters only through collected tests;
- observed fit or mismatch:
  - full fit with accepted V3, the unchanged oracle, frozen candidate V4, and
    repository regressions; no admitted mismatch remains;
- returnability result: targeted Engineering closure established;
- validation polarity: positive;
- verdict: `accept`

## Consensus notes

- arguments for acceptance:
  - all frozen hashes and both derived digests match;
  - all 178 supplied executable checks pass;
  - every candidate V4 Engineering probe and each R5-R8 counterexample or
    bounded neighbor closes with deterministic authority-preserving behavior;
  - the exact interface and collected-test sets make the repaired claims
    independently falsifiable.
- arguments against treating this as integration or public readiness:
  - this targeted result does not establish authentication, persistence,
    concurrency, deployment, stable API compatibility, protocol derivation,
    repository installation, or public status;
  - those concerns are outside the frozen candidate and do not contradict its
    bounded acceptance.
- consensus reached:
  - this independent Engineering lens accepts the exact frozen candidate V5;
    no same-round candidate V5 role report was read.
