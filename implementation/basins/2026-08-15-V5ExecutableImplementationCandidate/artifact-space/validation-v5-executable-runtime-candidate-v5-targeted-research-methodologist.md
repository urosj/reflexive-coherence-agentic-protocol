# Validation: V5 Executable Runtime Candidate V5 — Targeted Research Revalidation

**Agent:** Research Methodologist  
**Actor slug:** `research-methodologist`  
**Date:** 2026-08-15  
**Status:** Complete  
**Aspect:** Validation  
**Scope:** Independent Research-lens revalidation of frozen executable candidate V5 against R5–R8, accepted protocol V3, and all 22 frozen acceptance requirements  
**Depends on:** `artifact-v5-executable-runtime-candidate-v5-freeze.md`, `implementation-v5-executable-runtime-candidate-v5-codex.md`, `validation-v5-executable-runtime-candidate-v5-local-gate-codex.md`, `interpretation-v5-executable-runtime-candidate-v4-five-lens-synthesis-codex.md`, `validation-v5-executable-runtime-candidate-v4-targeted-research-methodologist.md`, `artifact-v5-executable-runtime-candidate-v4-freeze.md`, `artifact-v5-executable-runtime-candidate-v3-acceptance-contract.md`, `acceptance-contract-v1/candidate-v3-acceptance.json`

## Purpose

Determine independently whether candidate V5 closes R5–R8, including the two
candidate V4 Research counterexamples, while accepted seven-file protocol V3
and its frozen 22-requirement oracle remain correct and sufficient. A candidate
blocker is admitted only when it maps to a frozen requirement, a repository
regression, or an exact accepted-V3 contradiction.

## Frozen review object

All 23 file hashes in `artifact-v5-executable-runtime-candidate-v5-freeze.md`
matched before behavioral review. The accepted V3 commit resolves to
`39927d66fdad7abb1735e686f548fb46c1efaebf`, and hashing its seven blobs through
`git show 39927d6:<path>` produced the same values as the working source files.
No drift was found in candidate V5, the acceptance oracle, accepted protocol
V3, or frozen candidate V4.

| Frozen group | Files checked | Result |
| --- | ---: | --- |
| candidate V5 | 7 | all exact |
| acceptance oracle | 2 | all exact |
| accepted V3 at `39927d6` | 7 | all exact in both commit and worktree |
| candidate V4 predecessor | 7 | all exact |

| Candidate V5 file | Observed SHA-256 |
| --- | --- |
| `candidate-v5/implementation/specifications/v5-executable-runtime.md` | `38b160abe80da652c98dd65c2b5f0110272da924f48dd8d2e2953d786f74ceb8` |
| `candidate-v5/implementation/src/v5_contract.json` | `85418eb649cc2b1311ee5feea772920812d55fbc4b840d490ed9a9fb40698feb` |
| `candidate-v5/implementation/src/v5_runtime.py` | `a2d1911bcb2ae5271ba2ebde937f4acbbf10d72ccc7ee8c5cac8f4a34add3bed` |
| `candidate-v5/implementation/src/tests/fixtures/v5_records.json` | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` |
| `candidate-v5/implementation/src/tests/test_v5_runtime.py` | `1bb6fde4e438499b37ee2421790dcc588786be93d1fda633b37150771322a6ee` |
| `candidate-v5/live-check/pre-question.json` | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` |
| `candidate-v5/live-check/post-question.json` | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` |

| Acceptance-oracle file | Observed SHA-256 |
| --- | --- |
| `acceptance-contract-v1/candidate-v3-acceptance.json` | `35619c79680973560066c73e801c2b497eaf8bcb2d24a766e867dfe0c8990f74` |
| `acceptance-contract-v1/test_acceptance_contract.py` | `3cb2f055dd4032d764b3497172015b42054829cca9143e196f1cce888e34c90f` |

| Accepted V3 file | Observed SHA-256 |
| --- | --- |
| `README.md` | `d80400e8bd07d346f07583ca426ebc1e8a4a08f891fe14c1bdea5b6e6dd0b9a3` |
| `boundary-examples.md` | `0125839e5b43dc7e27f4c1365452864922bb63ee9111c680e80e71d3c9c81548` |
| `promotion-evidence.md` | `471ac133eada068cc1fc66cd2eb1a564cc8259d16167a0d90e051a6098a0c26c` |
| `protocol-fingerprint.json` | `cab597af2d6efdaa40119a07deba4c4bab166ca68a62464fa678bc773044436e` |
| `record-floor.md` | `93e4a2f2619400a5bb937185cf179981d280ef823770b73c977eab981584a250` |
| `route-action-table.md` | `0b77aec92bdf2509b457643a95dedbd43c1310dc3420559786bbaf9b8b2aafd5` |
| `runner-card.md` | `a1013829bf08abc8867d26fb7e5fe79f400bc357de937dc51e1647a967de6557` |

| Candidate V4 predecessor file | Observed SHA-256 |
| --- | --- |
| `candidate-v4/implementation/specifications/v5-executable-runtime.md` | `df4f905d4dd0495d9e65f7c6537258e15454883e6d19a0a0d234ba6cdf02270a` |
| `candidate-v4/implementation/src/v5_contract.json` | `6ab94c9d90e72311431ee261c4ca9d908924d153b8b7023034ab2858d5d7520c` |
| `candidate-v4/implementation/src/v5_runtime.py` | `83721a9d002330677fda519e961ad53e6d2e4955766c6efb9e32da164f736d16` |
| `candidate-v4/implementation/src/tests/fixtures/v5_records.json` | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` |
| `candidate-v4/implementation/src/tests/test_v5_runtime.py` | `19919decb87bb1eb23b5652be920a17855113605feaaeb3585c6d694f5def9b0` |
| `candidate-v4/live-check/pre-question.json` | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` |
| `candidate-v4/live-check/post-question.json` | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` |

An independent canonical JSON computation produced contract digest
`c0635f09d650200e73cbfcdf39c07606f8058a8a38f28f314ea66026b696f68b`.
Independently selecting the 12 consumed-interface members and canonicalizing
that object produced closed-interface digest
`d6418f100209aba6d04240fedf85bab4a6d75ee2dc6d91582f1feadebb22f7f1`.
Both match the freeze and the runtime constants.

## Validation stance

- primary Research axis: `Scale`;
- secondary axis: `Boundary`;
- adjacent axis: `Phase`;
- independence boundary:
  - the candidate V4 Research report and five-lens synthesis; V5 freeze,
    implementation, author-side local gate; acceptance artifact and JSON; all
    seven accepted V3 files; and all seven candidate V5 files were read;
  - no same-round candidate V5 targeted role report was read;
  - no frozen candidate, oracle, normative source, predecessor, graph, index,
    fingerprint, iteration, or other validation file was modified;
  - only this assigned report was written, after behavioral evidence was
    collected.

## INTENT

- tension:
  - verify that the locally green R5–R8 repair closes the admitted
    counterexamples at static-record, chained-lifecycle, development-contract,
    CLI, and evidence-resolution boundaries rather than only in authored test
    examples.
- success condition:
  - contradictory receiver labels cannot validate, re-enter, terminate, or
    escape through a later event;
  - obsolete acceptance can retire exactly at a new named handoff offer, but
    not under any weaker authorized event;
  - every consumed closed-interface value is immutable in both contract modes
    and fails deterministically through library and CLI;
  - only collected test methods resolve as requirement-trace evidence;
  - all compatibility, authorization, record, rejection-authority, source, and
    repository regression complements remain green.

## BOUNDARY

This review does not require authentication, persistence, deployment,
integration, concurrency, autonomous route choice, semantic evidence
judgment, or proof that a named receiver, event, or authority assertion is
real. Those remain outside the accepted mechanical kernel. It does require
literal receiver-label consistency, correct lifecycle evidence, exact values
for the declared machine interface consumed by the runtime, deterministic
public errors, and concrete collected-test evidence because those are already
closed by the frozen oracle.

## Methods and reproducible evidence

All suite and probe commands used `PYTHONDONTWRITEBYTECODE=1`; candidate V5 was
therefore read-only. The exact authored-suite commands were:

```bash
(cd implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/acceptance-contract-v1 && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v test_acceptance_contract.py)
(cd implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v5/implementation/src && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v tests/test_v5_runtime.py)
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s implementation/src/tests -p 'test_*.py' -q
```

Observed results were 8/8 acceptance-oracle checks, 72/72 candidate V5 tests,
and 98/98 repository implementation regressions: 178/178 authored checks.

The exact authored R5–R8 regression selectors were also replayed directly
(4/4 passing; these four are already included in the 72-test total):

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v \
  tests.test_v5_runtime.V5RuntimeTests.test_retained_handoff_receiver_labels_must_agree \
  tests.test_v5_runtime.V5RuntimeTests.test_new_handoff_retires_only_obsolete_acceptance_at_named_offer \
  tests.test_v5_runtime.V5RuntimeTests.test_malformed_nested_contract_is_deterministic_cli_error \
  tests.test_v5_runtime.V5RuntimeTests.test_requirement_trace_rejects_false_resolution_and_missing_evidence
```

The exact digest algorithm was independently replayed from
`candidate-v5/implementation/src` with:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY'
import hashlib, json
from pathlib import Path
c = json.loads(Path("v5_contract.json").read_text(encoding="utf-8"))
def digest(value):
    raw = json.dumps(value, allow_nan=False, ensure_ascii=False,
                     separators=(",", ":"), sort_keys=True).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()
keys = ("required_fields", "triggered_fields", "routes", "actions", "owners",
        "foreground_axes", "route_action_compatibility",
        "action_owner_compatibility", "events", "priority_events",
        "action_events", "source_state_event_matrix")
print(digest(c))
print(digest({key: c[key] for key in keys}))
PY
```

Independent read-only probes then established:

- all 70 route/action pairs: 27 accepted and 43 rejected, with zero
  disagreement from the declared matrix;
- all 28 action/owner pairs: 9 accepted and 19 rejected, with zero
  disagreement;
- all 625 record-boundary mutations rejected as declared:
  - 162/162 required-field removals;
  - 218/218 present-field empty-string mutations;
  - 218/218 present-field integer mutations;
  - 27/27 unknown-field additions;
- all 94 absent source-state/event pairs rejected with
  `event_not_authorized`, `state_advanced: false`, unchanged authority, and
  retained raw candidate;
- scanning 33 YAML fences across the accepted normative Markdown produced 27
  conforming full records; their canonical multiset exactly equaled the 27
  fixture records;
- the canonical 22-row requirement trace resolved 58 source references, 50
  runtime references, and all 69 test references; the latter comprise 51
  unique names, all members of the exact 72-test collected set.

## Accepted V3 and closure-oracle decision

**Accepted protocol V3 remains internally coherent, sufficiently determinate,
and falsifiable for the bounded record/transition kernel. The frozen
22-requirement oracle contains every rule needed to classify R5–R8. Neither
`specification_reopen_required` nor `closure_oracle_reopen_required` is
warranted.**

R5 is the literal-equality clause already present in
`A-HANDOFF-PHASE-EVIDENCE`. R6 is bounded by the already-authorized
`handoff_ready` → `handoff_offered` lifecycle and requirements
`A-SOURCE-STATE-AUTHORIZATION`, `A-CANDIDATE-HANDOFF-INGRESS`,
`A-HANDOFF-PHASE-EVIDENCE`, and `A-HANDOFF-POSTCONDITIONS`. R7 is closed by
the exact floor and accepted fingerprint under `A-CONTRACT-SHAPE` and
`A-RECORD-FLOOR`. R8 is the concrete test-evidence rule in
`A-REQUIREMENT-TRACE`. No new normative policy was needed.

## R5–R8 closure result

| Cluster and frozen requirement | Result | Independent falsification evidence |
| --- | --- | --- |
| R5 / `A-HANDOFF-PHASE-EVIDENCE` | pass | Adding unequal offered/accepted labels plus authority evidence to every one of the 27 valid fixtures produced 27/27 `handoff_identity_mismatch` rejections. Equal coexisting labels validate and terminate. The exact contradictory accepted record fails static validation, terminal re-entry, and later redirect; the latter two do not advance state, and redirect retains the authoritative source. |
| R6 / `A-SOURCE-STATE-AUTHORIZATION`, `A-CANDIDATE-HANDOFF-INGRESS`, `A-HANDOFF-PHASE-EVIDENCE`, `A-HANDOFF-POSTCONDITIONS` | pass | The exact accepted-history → hidden-context → `handoff_ready` → new `handoff_offered` chain accepted at all three transitions and retired old acceptance only on the final offer. All 7/7 weaker events authorized from the intermediate ordinary-preserve state rejected early retirement with unchanged authority. Retaining obsolete acceptance in the new pending record rejected. Preservation, redirect, acceptance, and refusal all accepted from the clean new pending state while preserving its new offer evidence. |
| R7 / `A-CONTRACT-SHAPE`, `A-RECORD-FLOOR`, `A-SOURCE-STATE-AUTHORIZATION`, `A-CLOSURE-REOPEN-REDIRECT` | pass | The exact Research floor substitution now fails development initialization with `ValueError`. Five exact V4 interface counterexamples and one structurally valid mutation on each of all 12 consumed-interface axes rejected 5/5 and 12/12 through the library. The same inputs rejected 5/5 and 12/12 through the CLI with status 2, empty stdout, strict JSON stderr, and the identical `closed machine interface does not match the frozen accepted identity` error. |
| R8 / `A-REQUIREMENT-TRACE` | pass | The canonical trace resolves. Exact substitutions `record`, `assert_rejected_preserving`, and `setUp` are absent from the 72-name collected set and reject as evidence. Substituting each name into both positive and negative evidence for every trace row rejected 132/132 mutations. |

## Exact candidate V4 Research counterexample replays

### Floor substitution

Run in `candidate-v5/implementation/src`:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY'
import copy, importlib.util, sys
s = importlib.util.spec_from_file_location("v5_runtime_probe", "v5_runtime.py")
m = importlib.util.module_from_spec(s)
sys.modules[s.name] = m
s.loader.exec_module(m)
c = copy.deepcopy(m.load_contract("v5_contract.json"))
c["required_fields"][c["required_fields"].index("next_allowed_action")] = "alternate_action_field"
try:
    m.V5Runtime(c, verify_contract=False)
except Exception as error:
    print("development_init=rejected")
    print("exception=", type(error).__name__, str(error))
else:
    print("development_init=accepted_UNEXPECTED")
PY
```

Observed output:

```text
development_init=rejected
exception= ValueError closed machine interface does not match the frozen accepted identity
```

The failure precedes record validation or transition dispatch, closing the V4
uncaught-`KeyError` path. A temporary-file CLI replay of the same mutated JSON
returned status `2`, no stdout, and strict JSON stderr carrying the same error.

### Helpers and lifecycle hooks as test evidence

After loading `tests/test_v5_runtime.py`, invoking
`V5RuntimeTests.setUpClass()`, and creating the named test instance, the exact
V4 mutation core was replayed:

```python
for replacement in ("record", "assert_rejected_preserving", "setUp"):
    mutated = copy.deepcopy(V5RuntimeTests.contract)
    mutated["requirement_trace"][0]["negative_tests"] = [replacement]
    try:
        instance.assert_trace_resolves(mutated)
    except AssertionError:
        print(replacement, "rejected_as_test_evidence", replacement in collected)
    else:
        print(replacement, "accepted_UNEXPECTED", replacement in collected)
```

Observed classification:

```text
record rejected_as_test_evidence False
assert_rejected_preserving rejected_as_test_evidence False
setUp rejected_as_test_evidence False
```

The trailing values are membership in the collected-test set. Expansion over
all 22 rows and both evidence polarities rejected 132/132 substitutions.

## Adjacent falsification and claim discipline

The R5 static invariant is applied by `validate_record` before public
transition dispatch, so an unequal same-record receiver pair cannot bypass the
rule through terminal re-entry or another authorized event. The positive
control—equal coexisting labels—remains valid and terminal, so the repair does
not forbid retained consistent provenance.

The R6 exception is narrower than generic acceptance removal: source
authorization requires `handoff_ready`; the candidate must become a protected
named pending handoff; the event must be `handoff_offered`; and validation
requires non-empty offer and authority evidence. Relabeling, clearing early,
or retaining old acceptance into pending state remains rejected. The new
pending handoff then retains its own offer label across preservation and
redirect and uses that label for acceptance or refusal.

The R7 interface digest covers exactly these consumed members:
`required_fields`, `triggered_fields`, `routes`, `actions`, `owners`,
`foreground_axes`, `route_action_compatibility`,
`action_owner_compatibility`, `events`, `priority_events`, `action_events`,
and `source_state_event_matrix`. Coordinated mutations that preserve ordinary
shape still fail this fingerprint in development mode. Non-interface metadata
may still vary there, but every result remains explicitly unverified as
required.

The R8 resolver uses
`unittest.TestLoader().getTestCaseNames(V5RuntimeTests)`, not arbitrary
instance attributes. All current trace references resolve, while nonexistent
names, helpers, lifecycle hooks, false runtime methods, and omitted source
associations fail. This is evidence-structure validation, not a claim that the
tests prove real event truth or empirical effectiveness.

No adjacent counterexample mapped to a frozen requirement, repository
regression, or exact V3 contradiction survived. Candidate V5 remains a bounded
mechanical conformance object. The 178 authored checks and independent
matrices do not establish event truth, receiver authenticity, semantic route
fit, evidence adequacy, deployment readiness, or generalized safety or
usability.

## Required bounded repair

None. R5–R8 close at the frozen candidate V5 hashes. No accepted V3,
acceptance-oracle, candidate, event, route, policy, test-evidence, or
integration change is required by this lens.

## VALIDATION

- what was checked:
  - frozen identity and both digests; accepted V3 and closure-oracle
    sufficiency; R5 receiver equality; R6 handoff-history retirement; R7 exact
    interface identity and deterministic library/CLI failure; R8 collected-test
    evidence; all 22 frozen requirements; compatibility and authorization
    complements; record mutations; rejection authority; source/fixture
    equivalence; and open-judgment boundaries.
- how it was checked:
  - complete allowed-source and candidate inspection; exact SHA-256 and
    independent canonical-digest verification; 178 authored checks; exhaustive
    70 and 28 pair matrices; 625 record mutations; 94 unauthorized transition
    probes; exact candidate V4 Research replay; 27-fixture R5 mutation panel;
    chained R6 lifecycle plus seven weaker-event negatives; five exact and 12
    axis-complete R7 library/CLI mutations; and 132 R8 false-evidence
    substitutions.
- observed effect on coherence:
  - accepted V3 and its closure oracle remain coherent; candidate V5 closes
    all four admitted V4 repair clusters without altering their authority.
- observed effect on returnability:
  - contradictory receiver history cannot re-enter; legitimate accepted
    history can start a later named handoff; malformed interfaces stop before
    operations; false trace evidence fails resolution; every probed rejection
    preserves last-valid authority.
- observed fit or mismatch:
  - the implementation fits the bounded mechanical and open-judgment boundary;
    no candidate-local mismatch was found.
- returnability result: positive
- validation polarity: positive
- verdict: `accept`

## What this validation does not establish

- agreement by the other four same-round lenses or a five-lens synthesis;
- real event truth, receiver identity, receiver authority, or semantic
  meaningfulness;
- correct natural-language placement, route selection, or evidence adequacy;
- persistence, authentication, concurrency, deployment, or integration;
- stable promotion, protocol derivation, or repository-surface readiness;
- generalized usability, safety, or empirical effectiveness.

## Consensus notes

- arguments for accepting candidate V5:
  - all 23 frozen hashes and both independently recomputed digests match;
  - accepted V3 and the 22-requirement oracle remain sufficient;
  - all 178 authored checks and every independent scale/complement probe pass;
  - both exact candidate V4 Research counterexamples are closed;
  - R5 survives 27 static mismatch mutations plus re-entry and egress probes;
  - R6 admits the intended later handoff while rejecting all seven weaker
    retirement paths and preserving new lifecycle evidence;
  - R7 rejects all exact and axis-complete interface mutations identically
    through library and CLI;
  - R8 resolves all current evidence to collected tests and rejects all 132
    helper/lifecycle substitutions.
- arguments against overclaiming from this acceptance:
  - this remains same-repository engineered conformance evidence for a bounded
    kernel, not authentication, semantic judgment, integration, deployment,
    live robustness, generalized usability, or a stable promotion decision.
- consensus position from this lens:
  - accept frozen candidate V5 at its current hashes for five-lens synthesis;
    do not reopen V3 or the closure oracle, and do not infer integration or
    promotion authority from this targeted validation.
