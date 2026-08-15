# Validation: V5 Executable Runtime Candidate V4 — Targeted Research Revalidation

**Agent:** Research Methodologist  
**Actor slug:** `research-methodologist`  
**Date:** 2026-08-15  
**Status:** Complete  
**Aspect:** Validation  
**Scope:** Independent Research-lens revalidation of frozen executable candidate V4 against R1–R4, accepted protocol V3, and all 22 frozen acceptance requirements  
**Depends on:** `artifact-v5-executable-runtime-candidate-v4-freeze.md`, `implementation-v5-executable-runtime-candidate-v4-codex.md`, `validation-v5-executable-runtime-candidate-v4-local-gate-codex.md`, `interpretation-v5-executable-runtime-candidate-v4-freeze-readiness-codex.md`, `interpretation-v5-executable-runtime-candidate-v3-five-lens-synthesis-codex.md`, `artifact-v5-executable-runtime-candidate-v3-acceptance-contract.md`, `validation-v5-executable-runtime-candidate-v3-targeted-research-methodologist.md`

## Purpose

Determine independently whether candidate V4 closes the four admitted V3
repair clusters, whether accepted seven-file protocol V3 and its frozen
22-requirement oracle remain correct and sufficient, and whether the claim of
complete implementation is falsifiable. A candidate blocker is admitted only
when it maps to a frozen requirement, a repository regression, or an exact
accepted-V3 contradiction.

## Frozen review object

All hashes in `artifact-v5-executable-runtime-candidate-v4-freeze.md` matched
before behavioral review. No drift was found in candidate V4, the acceptance
oracle, accepted protocol V3, or frozen candidate V3.

| Frozen group | Files checked | Result |
| --- | ---: | --- |
| candidate V4 | 7 | all exact |
| acceptance oracle | 2 | all exact |
| accepted V3 at `39927d6` | 7 | all exact |
| candidate V3 predecessor | 7 | all exact |

| Candidate file | Observed SHA-256 |
| --- | --- |
| `candidate-v4/implementation/specifications/v5-executable-runtime.md` | `df4f905d4dd0495d9e65f7c6537258e15454883e6d19a0a0d234ba6cdf02270a` |
| `candidate-v4/implementation/src/v5_contract.json` | `6ab94c9d90e72311431ee261c4ca9d908924d153b8b7023034ab2858d5d7520c` |
| `candidate-v4/implementation/src/v5_runtime.py` | `83721a9d002330677fda519e961ad53e6d2e4955766c6efb9e32da164f736d16` |
| `candidate-v4/implementation/src/tests/fixtures/v5_records.json` | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` |
| `candidate-v4/implementation/src/tests/test_v5_runtime.py` | `19919decb87bb1eb23b5652be920a17855113605feaaeb3585c6d694f5def9b0` |
| `candidate-v4/live-check/pre-question.json` | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` |
| `candidate-v4/live-check/post-question.json` | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` |

The independently canonicalized contract digest is
`bad53a3125e0b26372ed29425c22c75d4d17cfe94fb9933358a0c454e459f12f`.
The acceptance JSON remains
`35619c79680973560066c73e801c2b497eaf8bcb2d24a766e867dfe0c8990f74`.

## Validation stance

- primary Research axis: `Scale`;
- secondary axis: `Boundary`;
- adjacent axis: `Phase`;
- independence boundary:
  - the predecessor Research report, V3 five-lens synthesis, V4 freeze,
    implementation, readiness and local-gate artifacts, acceptance artifact
    and JSON, all seven accepted V3 files, and the complete V4 specification,
    contract, runtime, fixtures, and tests were read;
  - no same-round candidate V4 role report was read;
  - no frozen candidate, oracle, normative source, graph, index, fingerprint,
    iteration, or other validation file was modified.

## INTENT

- tension:
  - verify that a locally green repair closes R1–R4 at their adjacent
    boundaries rather than only on authored examples.
- success condition:
  - every V3 Research counterexample is closed;
  - all compatibility and authorization complements still hold;
  - the development-mode shape gate cannot admit a contract inconsistent
    with public runtime operations;
  - the trace rejects false source, runtime, and test evidence;
  - open event truth, semantic route choice, authority, and evidence quality
    remain runner judgment.

## BOUNDARY

This review does not require authentication, persistence, deployment,
integration, concurrency, autonomous route choice, semantic evidence
judgment, or proof that a named receiver or event is real. Those are outside
the accepted mechanical kernel. Development mode may disclaim reviewed V3
conformance; it may not claim a valid machine-contract shape and then expose
an uncaught public-operation failure caused by that admitted shape.

## Methods and reproducible evidence

The exact authored-suite commands were:

```bash
(cd implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/acceptance-contract-v1 && python3 -m unittest -v test_acceptance_contract.py)
(cd implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v4/implementation/src && python3 -m unittest -v tests/test_v5_runtime.py)
python3 -m unittest discover -s implementation/src/tests -p 'test_*.py' -q
```

Observed results were 8/8 acceptance-oracle checks, 70/70 candidate V4 tests,
and 98/98 repository implementation regressions: 176/176 authored checks.

Independent read-only probes then:

- replayed every Research V3 lifecycle and nested-shape counterexample;
- checked all 70 route/action pairs: 27 accepted and 43 rejected, with zero
  disagreement from the declared matrix;
- checked all 28 action/owner pairs: 9 accepted and 19 rejected, with zero
  disagreement;
- replayed 625 record-boundary mutations:
  - 162/162 required-field removals rejected;
  - 218/218 present-field empty-string mutations rejected;
  - 218/218 present-field integer mutations rejected;
  - 27/27 unknown-field additions rejected;
- replayed all 94 absent source-state/event pairs: all rejected with
  `event_not_authorized`, `state_advanced: false`, unchanged authority, and
  retained raw candidate;
- used the unchanged fixture and accepted-source hashes to re-establish the
  predecessor Research extraction result: the 27 full normative example
  records and 27 fixtures remain the same canonical multiset;
- compared all 22 trace source sets to the frozen acceptance JSON, resolved
  current structural rules and anchors, and mutation-tested the test-name
  resolver.

## Accepted V3 and closure-oracle decision

**Accepted protocol V3 remains internally coherent, sufficiently determinate,
and falsifiable for the bounded record/transition kernel. The frozen
22-requirement oracle contains the requirements needed to classify both
residuals below. Neither `specification_reopen_required` nor
`closure_oracle_reopen_required` is warranted.**

The exact six-field identity is normative in
`record-floor.md#global-floor`; field semantics are in
`record-floor.md#field-rules`; and the implementation-local shape and trace
claims are already closed by `A-CONTRACT-SHAPE` and
`A-REQUIREMENT-TRACE`. No omitted V3 rule had to be invented.

## R1–R4 closure result

| Cluster and frozen requirement | Result | Independent evidence |
| --- | --- | --- |
| R1 / `A-AUTHORITY-DISPOSITION` | pass | Removing `source_authority` from each of six mechanically identified offer/pending/accepted/refused fixtures rejected with `missing_event_evidence`; re-entry, completion, refusal, terminal, and CLI negatives pass. The pre-offer `boundary_handoff_offer`, which has no `handoff_offered_to`, correctly remains merely handoff-ready. |
| R2 / `A-HANDOFF-PHASE-EVIDENCE`, `A-SOURCE-STATE-AUTHORIZATION`, `A-CLOSURE-REOPEN-REDIRECT`, `A-PRIORITY-POSTCONDITIONS` | pass | Accepted V3 history survived hidden context, pressure, redirect, and closure; generic completion reopened; dropping `handoff_accepted_by` in each case rejected with `invalid_handoff_phase_evidence`. From the resulting ordinary parked state, all seven authorized response/preserve/reopen/redirect/hidden/pressure/closure paths accepted while retaining unchanged history. |
| R3 / `A-CONTRACT-SHAPE`, with exact floor from `A-RECORD-FLOOR` | fail on one adjacent declared-interface mutation | All seven predecessor malformed-shape mutations now reject, but replacing one required-field identity while retaining six unique entries is admitted in development mode and later causes uncaught `KeyError` in public `transition`. |
| R4 / `A-REQUIREMENT-TRACE` | fail on test-evidence falsification | All 22 current rows, 13 formerly missing normative associations, current anchors/rules, and all 64 named test references resolve. The verifier nevertheless accepts non-test helpers and lifecycle hooks as concrete positive/negative test evidence. |

## Reproducible candidate blockers

### 1. R3 admits a declared floor that contradicts its hard-coded runtime

The predecessor Research mutations now all reject with `ValueError`: missing
or unknown transition-rule members, numeric trace id, numeric or duplicate
judgment entries, invalid event partition, and required/triggered overlap.

An adjacent mutation retains the required array's accepted shape—six unique,
non-empty strings—but replaces `next_allowed_action` with
`alternate_action_field`. `_validate_contract_shape` accepts it in explicit
development mode. `validate_record` accepts a record with the alternate field
and no `next_allowed_action`; public `transition` then raises:

```text
development_init=accepted
record_valid= True
transition_exception= KeyError 'next_allowed_action'
```

Exact reproducer, run in `candidate-v4/implementation/src`:

```bash
python3 - <<'PY'
import copy, importlib.util, sys
s = importlib.util.spec_from_file_location("v4_runtime_probe", "v5_runtime.py")
m = importlib.util.module_from_spec(s)
sys.modules[s.name] = m
s.loader.exec_module(m)
c = copy.deepcopy(m.load_contract("v5_contract.json"))
c["required_fields"][c["required_fields"].index("next_allowed_action")] = "alternate_action_field"
r = m.V5Runtime(c, verify_contract=False)
record = {"mode":"test", "claim_ceiling":"bounded", "state_summary":"shape probe",
          "execution_route":"v3_full_basin", "alternate_action_field":"ask_one",
          "action_owner":"runner_will_act"}
print("development_init=accepted")
print("record_valid=", r.validate_record(record).valid)
try:
    r.transition(record, "user_closed", dict(record, state_summary="closed"))
except Exception as error:
    print("transition_exception=", type(error).__name__, str(error))
PY
```

This is not a request to make an altered development contract claim reviewed
V3 conformance. It is a contradiction between an admitted nested interface
and its consumer. It maps to `A-CONTRACT-SHAPE`, which applies in both modes,
and to the exact floor in `A-RECORD-FLOOR` and accepted
`record-floor.md#global-floor`. It also contradicts the candidate
specification's `#machine-contract-shape` deterministic-error promise.

Required bounded repair:

1. Require `required_fields` to contain the exact six accepted identities,
   preferably by comparison with the source-locked fingerprint, not merely
   six unique strings.
2. Add this substitution to the development-mode mutation matrix and assert
   deterministic library and CLI contract rejection.
3. Retain explicit unverified development identity; no digest or V3
   conformance claim needs widening.

### 2. R4 false-resolves ordinary methods as positive/negative tests

The reviewed V4 trace itself is materially complete: its 22 acceptance ids
match the oracle, the normative-source omission set is empty, its structural
source/runtime resolver passes, and all 64 current test references begin with
`test_` and exist.

The falsification check is weaker than the trace claim. It uses
`hasattr(self, test_name)`, so replacing a row's `negative_tests` with each of
the following is accepted:

```text
record accepted_as_test_evidence
assert_rejected_preserving accepted_as_test_evidence
setUp accepted_as_test_evidence
```

Exact mutation core, run after loading `tests/test_v5_runtime.py`, invoking
`V5RuntimeTests.setUpClass()`, and creating one test instance:

```python
for replacement in ("record", "assert_rejected_preserving", "setUp"):
    mutated = copy.deepcopy(V5RuntimeTests.contract)
    mutated["requirement_trace"][0]["negative_tests"] = [replacement]
    instance.assert_trace_resolves(mutated)  # unexpectedly returns normally
```

These attributes are not concrete tests and cannot supply positive or
negative evidence. The finding maps exactly to `A-REQUIREMENT-TRACE`, which
requires concrete positive and negative tests and test-name verification, and
to the candidate specification's `#requirement-trace` claim. It does not
invalidate the current 64 references; it shows that their advertised evidence
gate is false-positive-capable.

Required bounded repair:

1. Resolve trace test references against methods discoverable by
   `unittest.TestLoader().getTestCaseNames(V5RuntimeTests)` or an equivalent
   exact collected-test set, not arbitrary instance attributes.
2. Add the three helper/lifecycle substitutions above as negative resolver
   mutations.
3. Keep the complete source associations and structural runtime-rule resolver
   unchanged.

## Falsifiability and claim discipline

Candidate V4 is otherwise strongly falsifiable. It closes the R1/R2
returnability defects, preserves all compatibility and authorization
complements, rejects every predecessor R3 mutation, and carries a currently
complete 22-row trace. Every rejected transition probe retained last-valid
authority and raw candidate without advancing state.

The two residuals are candidate implementation/evidence defects, not empirical
claims about real participation. The 176 authored checks and independent
matrices establish local engineered conformance only. They do not establish
event truth, receiver identity, semantic route correctness, evidence
adequacy, deployment readiness, or generalized safety/usability. The
open-judgment boundary remains intact.

## Required bounded repair

No accepted V3, acceptance-oracle, event, route, policy, or integration change
is required. A hash-updated bounded successor should only:

1. close the exact required-field identity hole in the development-mode
   contract shape gate and freeze its library/CLI negative tests;
2. restrict trace test-name resolution to actually collected test methods and
   freeze helper-name negative mutations;
3. rerun the 8 acceptance, successor candidate, 98 repository, R1/R2
   lifecycle, exhaustive complement, and two Research falsification probes;
4. freeze new hashes before targeted Research and Engineering recheck.

Preferences, richer trace tooling, authentication, persistence, integration,
deployment, and semantic policy remain non-blocking and outside this repair.

## VALIDATION

- what was checked:
  - frozen identity; accepted V3 and closure-oracle sufficiency; R1 static
    authority; R2 accepted-history egress; R3 nested shape and deterministic
    failure; R4 source/runtime/test trace evidence; all 22 frozen
    requirements; compatibility and authorization complements; record
    mutations; rejection authority; and open-judgment boundaries.
- how it was checked:
  - complete source/candidate inspection, exact SHA-256 and canonical-digest
    verification, 176 authored checks, exhaustive 70 and 28 pair matrices,
    625 record mutations, 94 unauthorized transition probes, full predecessor
    Research replay, accepted-history chaining, nested-contract substitution,
    and false-test-name trace mutations.
- observed effect on coherence:
  - accepted V3 and its closure oracle remain coherent; V4 closes R1/R2 and
    predecessor R3/R4 defects, but its development shape and test-evidence
    gates each admit one adjacent contradiction to frozen claims.
- observed effect on returnability:
  - legitimate accepted history now returns through every probed authorized
    exit and rejection authority remains strong; an admitted development
    contract can still fail by uncaught exception, while false trace evidence
    weakens recoverable auditability.
- observed fit or mismatch:
  - the runtime fits the bounded mechanical and open-judgment boundary; the
    remaining mismatches are exact candidate-local implementation/evidence
    defects, not reasons to reopen protocol V3 or widen functionality.
- returnability result: mixed
- validation polarity: mixed
- verdict: `accept_after_bounded_repair`

## What this validation does not establish

- agreement by the other four same-round lenses or a five-lens synthesis;
- real event truth, receiver identity, authority, or semantic meaningfulness;
- correct natural-language placement or evidence adequacy;
- persistence, authentication, concurrency, deployment, or integration;
- stable promotion, protocol derivation, or repository-surface readiness;
- generalized usability, safety, or empirical effectiveness.

## Consensus notes

- arguments for continuation:
  - all 23 frozen hashes and the canonical digest match;
  - accepted V3 and the 22-requirement oracle remain sufficient;
  - all 176 authored checks and every exhaustive complement pass;
  - R1 static evidence and R2 lifecycle returnability are closed;
  - both residuals are exact, reproducible, frozen-requirement-mapped, and
    candidate-local.
- arguments against accepting candidate V4 as-is:
  - the development shape gate admits a declared global floor that causes an
    uncaught public-operation failure;
  - the requirement-trace verifier accepts ordinary helpers and lifecycle
    hooks as concrete positive/negative tests.
- consensus position from this lens:
  - continue through only the two bounded repairs above; do not reopen V3 or
    the closure oracle, and do not promote V4 at its current hashes.
