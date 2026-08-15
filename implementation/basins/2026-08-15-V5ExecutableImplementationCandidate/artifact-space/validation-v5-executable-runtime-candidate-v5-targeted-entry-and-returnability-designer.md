# Validation: V5 Executable Runtime Candidate V5 Targeted

**Agent:** entry-and-returnability-designer
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Independent targeted replay of frozen executable candidate V5 for safe entry, protected-state returnability, receiver-history legibility, new-handoff lifecycle recovery, development-contract interface closure, and trace-evidence legibility
**Depends on:** `implementation-v5-executable-runtime-candidate-v5-codex.md`, `artifact-v5-executable-runtime-candidate-v5-freeze.md`, `artifact-v5-executable-runtime-candidate-v3-acceptance-contract.md`, `validation-v5-executable-runtime-candidate-v5-local-gate-codex.md`, `interpretation-v5-executable-runtime-candidate-v4-five-lens-synthesis-codex.md`, `validation-v5-executable-runtime-candidate-v4-targeted-entry-and-returnability-designer.md`

## Purpose

Recheck only the four admitted candidate V4 repair clusters through the Entry
and Returnability lens. The review first replays this lens's exact V4
counterexamples, then probes adjacent cases only where they map to R5-R8 or an
existing frozen requirement. It separately answers whether accepted protocol
V3 and the pre-candidate 22-requirement oracle remain correct and sufficient,
and whether candidate V5 fully implements them.

## Validation stance

- strongest axes: Flow, primary; Phase and Boundary, secondary;
- method bias: caller-visible state recovery, protected waiting and handoff
  replay, malformed-entry rejection, terminal re-entry, and result-claim
  inspection;
- admission boundary: a blocker is admitted only against a frozen requirement,
  a repository implementation regression, or an exact accepted-V3
  contradiction;
- independence boundary: the assigned predecessor UX report, V4 synthesis,
  V5 implementation/freeze/local gate, acceptance artifact, accepted V3, and
  frozen candidate were read; no same-round candidate V5 report was read;
- mutation boundary: candidate V5, accepted V3, the acceptance oracle,
  predecessors, graph, index, fingerprint, iterations, and other reports were
  not edited. Only this report was filled.

## Frozen-object verification

All 23 hashes in `artifact-v5-executable-runtime-candidate-v5-freeze.md`
matched before semantic review.

### Candidate V5

| File | SHA-256 |
| --- | --- |
| `candidate-v5/implementation/specifications/v5-executable-runtime.md` | `38b160abe80da652c98dd65c2b5f0110272da924f48dd8d2e2953d786f74ceb8` |
| `candidate-v5/implementation/src/v5_contract.json` | `85418eb649cc2b1311ee5feea772920812d55fbc4b840d490ed9a9fb40698feb` |
| `candidate-v5/implementation/src/v5_runtime.py` | `a2d1911bcb2ae5271ba2ebde937f4acbbf10d72ccc7ee8c5cac8f4a34add3bed` |
| `candidate-v5/implementation/src/tests/fixtures/v5_records.json` | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` |
| `candidate-v5/implementation/src/tests/test_v5_runtime.py` | `1bb6fde4e438499b37ee2421790dcc588786be93d1fda633b37150771322a6ee` |
| `candidate-v5/live-check/pre-question.json` | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` |
| `candidate-v5/live-check/post-question.json` | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` |

The canonical parsed contract digest is
`c0635f09d650200e73cbfcdf39c07606f8058a8a38f28f314ea66026b696f68b`.
The independently recomputed closed consumed-interface digest is
`d6418f100209aba6d04240fedf85bab4a6d75ee2dc6d91582f1feadebb22f7f1`.
Conformance initialization reports the canonical digest with `verified: true`,
`digest_matches_reviewed: true`, and `mode: conformance`.

### Unchanged oracle and accepted V3

| Object | SHA-256 |
| --- | --- |
| `acceptance-contract-v1/candidate-v3-acceptance.json` | `35619c79680973560066c73e801c2b497eaf8bcb2d24a766e867dfe0c8990f74` |
| `acceptance-contract-v1/test_acceptance_contract.py` | `3cb2f055dd4032d764b3497172015b42054829cca9143e196f1cce888e34c90f` |
| accepted V3 `README.md` | `d80400e8bd07d346f07583ca426ebc1e8a4a08f891fe14c1bdea5b6e6dd0b9a3` |
| accepted V3 `boundary-examples.md` | `0125839e5b43dc7e27f4c1365452864922bb63ee9111c680e80e71d3c9c81548` |
| accepted V3 `promotion-evidence.md` | `471ac133eada068cc1fc66cd2eb1a564cc8259d16167a0d90e051a6098a0c26c` |
| accepted V3 `protocol-fingerprint.json` | `cab597af2d6efdaa40119a07deba4c4bab166ca68a62464fa678bc773044436e` |
| accepted V3 `record-floor.md` | `93e4a2f2619400a5bb937185cf179981d280ef823770b73c977eab981584a250` |
| accepted V3 `route-action-table.md` | `0b77aec92bdf2509b457643a95dedbd43c1310dc3420559786bbaf9b8b2aafd5` |
| accepted V3 `runner-card.md` | `a1013829bf08abc8867d26fb7e5fe79f400bc357de937dc51e1647a967de6557` |

`git rev-parse 39927d6` resolved to
`39927d66fdad7abb1735e686f548fb46c1efaebf`.

### Unchanged candidate V4 predecessor

| File class | SHA-256 |
| --- | --- |
| specification | `df4f905d4dd0495d9e65f7c6537258e15454883e6d19a0a0d234ba6cdf02270a` |
| machine contract | `6ab94c9d90e72311431ee261c4ca9d908924d153b8b7023034ab2858d5d7520c` |
| runtime | `83721a9d002330677fda519e961ad53e6d2e4955766c6efb9e32da164f736d16` |
| fixtures | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` |
| tests | `19919decb87bb1eb23b5652be920a17855113605feaaeb3585c6d694f5def9b0` |
| pre-question live check | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` |
| post-question live check | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` |

The repository-root `sha256sum` command covered all 23 paths. Hashes were
checked again after the behavioral probes. No `__pycache__` directory was
created under `candidate-v5/`.

## Executable baseline

The exact repository-root commands were:

```sh
env PYTHONDONTWRITEBYTECODE=1 python \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/acceptance-contract-v1/test_acceptance_contract.py

env PYTHONDONTWRITEBYTECODE=1 python \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v5/implementation/src/tests/test_v5_runtime.py

env PYTHONDONTWRITEBYTECODE=1 python -m unittest discover \
  -s implementation/src/tests -p 'test_*.py'
```

Results:

- acceptance-oracle self-check: 8/8 passing;
- candidate V5 suite: 72/72 passing;
- repository implementation regressions: 98/98 passing;
- combined supplied baseline: 178 passing, zero failures.

The real CLI question transition exited `0`, reported
`contract_accepted: true`, `event_assertion_verified: false`,
`state_advanced: true`, and left `preserve_only` /
`waiting_for_human_content` authoritative. Repeating `question_asked` from the
post-question file exited `1`, reported `event_not_authorized` and
`state_advanced: false`, retained the post-question record as authority, and
retained the raw repeated candidate.

## VALIDATION

- what was checked:
  - every exact predecessor UX counterexample against R7;
  - R5 receiver-label equality during validation, terminal re-entry, and later
    redirect;
  - R6 accepted-history return through interruption, human response, a new
    handoff-ready state, named offer, pending protection, completion, refusal,
    and negative neighbors;
  - R7 exact consumed-interface identity in development mode through added and
    removed protected-state events, floor substitution, event repartition,
    compatibility weakening, and the predecessor nested-shape cases;
  - R8 reviewed trace resolution and false helper/lifecycle test evidence;
  - ordinary question consumption, rejection authority, contract identity,
    terminal egress, and the complete frozen baseline.
- how it was checked:
  - exact hash and both digest comparisons, direct reading of the frozen
    sources and implementation, 178 supplied tests, two real CLI transitions,
    direct library replay, coordinated development-contract mutations, and
    result/rejection inspection;
  - all Python execution used `PYTHONDONTWRITEBYTECODE=1` and no probe wrote to
    the frozen candidate.
- observed effect on coherence:
  - R5-R8 close on this lens. Receiver history is internally consistent, the
    new-handoff exception is phase-local, development mode cannot redefine the
    consumed interface, and trace evidence resolves only to collected tests.
- observed effect on returnability:
  - a valid accepted history can move through interruption and human return
    into a later named handoff without losing historical evidence early;
  - malformed history, weaker-event evidence retirement, protected-state
    interface changes, repeat questions, and false test evidence all reject
    while retaining the last valid authority where a transition was attempted.
- observed fit or mismatch:
  - no requirement-mapped mismatch was reproduced. The repairs remain local to
    the frozen record-and-transition kernel and do not claim receiver truth,
    event truth, route semantics, persistence, integration, or deployment.
- returnability result: strong for the frozen candidate and all replayed R5-R8 paths
- validation polarity: positive
- verdict:
  - `accept`

## Oracle and specification answer

Accepted protocol specification V3 remains correct and sufficient for the
bounded record-and-transition kernel. The frozen oracle states the exact
receiver-label rule, historical-evidence constraints, nine-state
authorization matrix, exact consumed interface, trace evidence, rejection
authority, and judgment boundary clearly enough to decide every replay without
new policy.

No accepted-V3 contradiction was found. No genuine accepted-V3 requirement is
missing from the 22-requirement acceptance contract. Therefore neither
`closure_oracle_reopen_required` nor `specification_reopen_required` is
supported.

## Repair-cluster replay

### R5 / `A-HANDOFF-PHASE-EVIDENCE`: pass

An accepted V3 record carrying both labels validates and enters terminal
execution when `handoff_offered_to == handoff_accepted_by`. Changing only the
retained offered label to a different receiver makes static validation reject
with `handoff_identity_mismatch`. Terminal entry from that malformed source
rejects with `invalid_authoritative_record` plus the identity diagnostic.

A later redirected candidate that retains acceptance history but adds a
different offered label also rejects with `handoff_identity_mismatch`, returns
`state_advanced: false`, preserves the accepted V3 source as authoritative,
and retains the raw contradictory candidate. The invariant therefore applies
at entry, terminal re-entry, and later authorized egress rather than only at
the acceptance event.

### R6 / accepted-history return to a new handoff: pass

The direct end-to-end replay was:

```text
accepted V3 history
  --hidden_context_detected--> parked / preserve_only with history retained
  --human_response-----------> handoff_ready with history retained
  --handoff_offered----------> new protected pending handoff with obsolete
                                handoff_accepted_by retired
```

All three transitions accepted and advanced. The pending result retained its
new `handoff_offered_to` and non-empty `source_authority`, contained no stale
`handoff_accepted_by`, and remained protected by a human waiting owner. From
that new pending phase, matching generic acceptance closed the source; a
phase-matched refusal parked it and retained the exact new offered label and
source authority.

Negative neighbors stayed closed:

- clearing old acceptance during the preceding `human_response` rejected with
  `invalid_handoff_phase_evidence`;
- carrying old acceptance into the new pending record rejected with phase and
  identity diagnostics;
- clearing acceptance through weaker `user_closed` rejected with
  `invalid_handoff_phase_evidence`;
- a refusal record naming a receiver different from the pending offer rejected,
  while the same record with the exact pending label succeeded.

The exception is therefore bound to `handoff_offered` from a conforming
non-pending `handoff_ready` source into a new pending phase. It does not become
a generic history-deletion path.

### R7 / exact development interface: pass

The four exact predecessor UX mutations now reject development initialization:

| Exact predecessor mutation | Result |
| --- | --- |
| coordinated removal of `human_response` to form a 14-event contract | rejects: exact 15-event vocabulary |
| `None` in `judgment_boundary.runner_decides` | rejects: non-empty unique string array |
| numeric requirement-trace identifier | rejects: non-empty string required |
| add `human_response` to pending-handoff authorization | rejects: closed-interface identity mismatch |

The adjacent cases that previously altered or broke a return path also reject
before record or transition execution:

| Adjacent mutation | Result |
| --- | --- |
| remove `user_closed` from pending-handoff authorization | closed-interface identity mismatch |
| substitute `mode` with `unreviewed_mode` in the six-field floor | closed-interface identity mismatch |
| move `redirected` from priority events into preserve-only action events | closed-interface identity mismatch |
| remove `ask_one` from quick-guidance compatibility | closed-interface identity mismatch |

The candidate suite additionally exercises triggered fields, owners, all
compatibility maps, event partitions, all nine state sets, and deterministic
CLI status `2` for malformed contracts. Explicit development mode can still
vary digest identity and well-shaped non-interface metadata, but cannot enter
with a machine interface different from the frozen identity.

### R8 / `A-REQUIREMENT-TRACE`: pass

The reviewed 22-row trace resolves all required normative source associations,
Markdown anchors, typed runtime identifiers, and positive/negative evidence.
An independent resolver replay verified that each test reference is a method
returned by `unittest.TestLoader` for `V5RuntimeTests`.

Replacing one negative test reference in turn with `record`,
`assert_rejected_preserving`, or `setUp` caused resolution failure in all three
cases. Ordinary attributes and lifecycle hooks therefore cannot masquerade as
collected test evidence.

## Requirement closure on this lens

| Frozen requirement | Result | UX / returnability evidence |
| --- | --- | --- |
| `A-RECORD-FLOOR` | Pass | Exact reviewed floor works; substituted development floor rejects before entry |
| `A-SOURCE-STATE-AUTHORIZATION` | Pass | Reviewed matrix is exhaustive; added and removed protected-state events reject initialization |
| `A-CANDIDATE-HANDOFF-INGRESS` | Pass | New pending state begins only at the named offer boundary |
| `A-CANDIDATE-ESCALATION-INGRESS` | Pass | Frozen baseline retains event-exclusive escalation ingress |
| `A-PENDING-OWNER-INVARIANT` | Pass | New and predecessor pending handoffs retain human waiting/choice ownership |
| `A-HANDOFF-PHASE-EVIDENCE` | Pass | R5 equality holds; R6 retires obsolete acceptance only at the new offer |
| `A-AUTHORITY-DISPOSITION` | Pass | Accepted and new pending records retain non-empty, phase-appropriate authority assertions |
| `A-QUESTION-CONSUMPTION` | Pass | Real question advances once; repeat rejects with authority retained |
| `A-LIGHT-STEP-CONSUMPTION` | Pass | Supplied positive and non-idempotent negatives pass |
| `A-HANDOFF-POSTCONDITIONS` | Pass | New offer, acceptance, generic closure, and phase-matched refusal are returnable |
| `A-ESCALATION-POSTCONDITIONS` | Pass | Supplied start, pending, and named-release checks pass |
| `A-PRESERVATION-CHANGE` | Pass | Changed preservation and protected evidence checks pass |
| `A-CLOSURE-REOPEN-REDIRECT` | Pass | Closure cannot be removed from the development matrix; reviewed paths pass |
| `A-PRIORITY-POSTCONDITIONS` | Pass | Repartitioned priority events reject initialization; reviewed postconditions pass |
| `A-EXECUTION-TERMINAL` | Pass | Equal receiver history enters terminally; contradictory history cannot re-enter |
| `A-NO-IDEMPOTENT-ADVANCE` | Pass | Repeat question and supplied exact-repeat matrix reject without advance |
| `A-REJECTION-AUTHORITY` | Pass | Direct R5/R6 and question rejections retain raw input and last-valid authority |
| `A-STRICT-JSON` | Pass | Candidate suite retains deterministic non-finite JSON status `2` checks |
| `A-RESULT-CLAIMS` | Pass | Conformance identity is verified; event truth remains explicitly unverified |
| `A-CONTRACT-SHAPE` | Pass | Exact nested shape plus closed-interface digest reject all predecessor and adjacent mutations |
| `A-REQUIREMENT-TRACE` | Pass | All reviewed rows resolve; helper and lifecycle substitutions fail |
| `A-JUDGMENT-BOUNDARY` | Pass | No receiver, authority, event, route, persistence, or deployment truth is inferred |

## Full-implementation answer

Within the frozen acceptance boundary, candidate V5 fully implements accepted
protocol V3 for this lens. Every exact candidate V4 UX counterexample is now a
rejection, every R5-R8 return path checked here behaves as specified, and the
178 supplied checks pass without regression.

This conclusion is bounded to the basin-local executable candidate. It does
not authorize stable integration, protocol derivation, installation,
promotion, or repository-facing status changes.

## Non-blocking observations and limitations

- The candidate specification calls this the fourth executable implementation
  candidate while the basin directory and artifacts call it candidate V5. The
  implementation version is consistently `0.4.0-candidate`, so this is a
  nomenclature seam, not a frozen requirement failure or behavioral ambiguity.
- Literal open text is mechanically checked only for declared presence,
  equality, or change. Its truth remains caller judgment as required.
- No downstream application, authentication, real receiver, persistence,
  concurrency, assistive-technology UI, integration, or deployment was tested.
  Those are nonblocking under the frozen admission rule.

## Consensus notes

- arguments for acceptance:
  - all frozen file identities and both digests match;
  - all 178 supplied checks pass;
  - every exact predecessor UX mutation now rejects before it can alter a
    protected return path;
  - R5 receiver consistency applies statically and through re-entry;
  - R6 provides a usable later-handoff path while preserving evidence until
    the exact named boundary;
  - R8 excludes helpers and lifecycle hooks from test evidence;
  - normal question, handoff, refusal, closure, redirect, rejection, and
    terminal paths remain legible and returnable.
- arguments against acceptance:
  - no requirement-mapped contradictory case was reproduced;
  - broader operational, integration, and semantic-judgment behavior remains
    deliberately outside the candidate and cannot be counted as acceptance
    evidence.
- consensus reached:
  - this independent Entry and Returnability lens returns `accept`; accepted
    V3 and the oracle remain closed, and no bounded repair or broader reopen is
    warranted.
