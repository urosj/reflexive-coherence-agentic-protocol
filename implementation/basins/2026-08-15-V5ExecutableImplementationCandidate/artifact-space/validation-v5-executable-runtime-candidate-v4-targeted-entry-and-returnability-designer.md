# Validation: V5 Executable Runtime Candidate V4 Targeted

**Agent:** entry-and-returnability-designer
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Independent targeted replay of frozen candidate V4 for safe entry, protected-state returnability, result-claim legibility, rejection authority, question recovery, handoff lifecycle egress, and development-contract interface closure
**Depends on:** `implementation-v5-executable-runtime-candidate-v4-codex.md`, `artifact-v5-executable-runtime-candidate-v4-freeze.md`, `artifact-v5-executable-runtime-candidate-v3-acceptance-contract.md`, `validation-v5-executable-runtime-candidate-v4-local-gate-codex.md`, `interpretation-v5-executable-runtime-candidate-v3-five-lens-synthesis-codex.md`, `validation-v5-executable-runtime-candidate-v3-targeted-entry-and-returnability-designer.md`

## Purpose

Recheck only the four frozen candidate V3 repair clusters through the Entry and
Returnability lens. The review first replays this lens's exact V3
counterexamples, then probes adjacent cases only where they map to an existing
frozen requirement. It separately answers whether accepted protocol V3 and the
pre-candidate 22-requirement oracle remain correct and sufficient, and whether
candidate V4 fully implements them.

## Validation stance

- strongest axes: Flow, primary; Phase and Boundary, secondary;
- method bias: caller-visible state recovery, protected waiting and handoff
  replay, malformed-entry rejection, and result-claim inspection;
- admission boundary: a blocker is admitted only against a frozen requirement,
  a repository implementation regression, or an exact accepted-V3
  contradiction;
- independence boundary: the assigned predecessor UX report, V3 synthesis,
  V4 implementation/freeze/local gate, acceptance artifact, accepted V3, and
  frozen candidate were read; no same-round candidate V4 report was read;
- mutation boundary: candidate V4, accepted V3, the acceptance oracle,
  predecessors, graph, index, fingerprint, iterations, and other reports were
  not edited. Only this report was filled.

## Frozen-object verification

All 23 hashes in `artifact-v5-executable-runtime-candidate-v4-freeze.md`
matched before semantic review.

### Candidate V4

| File | SHA-256 |
| --- | --- |
| `candidate-v4/implementation/specifications/v5-executable-runtime.md` | `df4f905d4dd0495d9e65f7c6537258e15454883e6d19a0a0d234ba6cdf02270a` |
| `candidate-v4/implementation/src/v5_contract.json` | `6ab94c9d90e72311431ee261c4ca9d908924d153b8b7023034ab2858d5d7520c` |
| `candidate-v4/implementation/src/v5_runtime.py` | `83721a9d002330677fda519e961ad53e6d2e4955766c6efb9e32da164f736d16` |
| `candidate-v4/implementation/src/tests/fixtures/v5_records.json` | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` |
| `candidate-v4/implementation/src/tests/test_v5_runtime.py` | `19919decb87bb1eb23b5652be920a17855113605feaaeb3585c6d694f5def9b0` |
| `candidate-v4/live-check/pre-question.json` | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` |
| `candidate-v4/live-check/post-question.json` | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` |

The canonical parsed contract digest is
`bad53a3125e0b26372ed29425c22c75d4d17cfe94fb9933358a0c454e459f12f`.
Conformance initialization reports that digest with `verified: true`,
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

### Unchanged candidate V3 predecessor

| File class | SHA-256 |
| --- | --- |
| specification | `867fadb24991952e6c089285cd5b9e3a4753a6252fa410f672e604c2c41658ba` |
| machine contract | `fd4cd76cd07860c03131d402756ee9244a7885474fd3722d1de179ec94b071c6` |
| runtime | `b2080a06bb3420076726f618ad69d354f9b2f2e7537330ae3ee24cf30b8c9258` |
| fixtures | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` |
| tests | `e701ebd09a077f68f2ec522d8b3e96838c81e335c316a6b1d106609619d1affe` |
| pre-question live check | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` |
| post-question live check | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` |

The hash command was the repository-root `sha256sum` over the seven V4
candidate paths, both acceptance paths, all seven accepted-V3 paths, and all
seven candidate-V3 predecessor paths. It was rerun after all probes. No
`__pycache__` directory was created under `candidate-v4/`.

## Executable baseline

The exact repository-root commands were:

```sh
env PYTHONDONTWRITEBYTECODE=1 python \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/acceptance-contract-v1/test_acceptance_contract.py

env PYTHONDONTWRITEBYTECODE=1 python \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v4/implementation/src/tests/test_v5_runtime.py

env PYTHONDONTWRITEBYTECODE=1 python -m unittest discover \
  -s implementation/src/tests -p 'test_*.py'
```

Results:

- acceptance-oracle self-check: 8/8 passing;
- candidate V4 suite: 70/70 passing;
- repository implementation regressions: 98/98 passing;
- combined supplied baseline: 176 passing, zero failures.

The real CLI question transition also exited `0`, reported
`contract_accepted: true`, `event_assertion_verified: false`,
`state_advanced: true`, and left `preserve_only` /
`waiting_for_human_content` authoritative:

```sh
env PYTHONDONTWRITEBYTECODE=1 python \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v4/implementation/src/v5_runtime.py \
  transition \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v4/live-check/pre-question.json \
  --event question_asked \
  --candidate implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v4/live-check/post-question.json
```

Repeating `question_asked` from the post-question file exited `1`, retained
that post-question record as authoritative, retained the raw pre-question
candidate, reported `state_advanced: false`, and returned
`event_not_authorized`.

## VALIDATION

- what was checked:
  - all exact V3 UX counterexamples against R1 and R3;
  - accepted V3 and V4 handoff-history egress across hidden context, pressure,
    redirect, closure, and generic completion reopening under R2;
  - base-contract trace source, runtime-symbol/branch, and positive/negative
    test resolution under R4;
  - ordinary question consumption, rejection authority, development-mode
    result identity, and protected-state return paths;
  - adjacent development-contract mutations only where they map to
    `A-CONTRACT-SHAPE`, `A-RECORD-FLOOR`,
    `A-SOURCE-STATE-AUTHORIZATION`, or
    `A-CLOSURE-REOPEN-REDIRECT`.
- how it was checked:
  - exact hash and canonical-digest comparison, direct reading of the frozen
    sources and implementation, 176 supplied tests, two real CLI transitions,
    direct library replays, coordinated development-contract mutation, and
    result/rejection inspection.
- observed effect on coherence:
  - R1, R2, and R4 close on this lens, and three of the four exact V3 UX R3
    mutations now reject. The exact `pending_handoff` event-set mutation still
    initializes in development mode. Adjacent exact-interface mutations show
    the same incomplete closure for the six-field floor, priority/action event
    partition, and compatibility values.
- observed effect on returnability:
  - normal conformance-mode question, handoff, priority, redirect, closure,
    reopening, rejection, and terminal paths are returnable. A malformed but
    initialized development contract can authorize `human_response` to bypass
    pending handoff, remove the closure return path, or crash when a priority
    event is repartitioned as an action event. That is a caller-visible entry
    defect, even though development results truthfully say `verified: false`.
- observed fit or mismatch:
  - the remaining mismatch is local to complete development-contract shape
    enforcement and negative tests. It does not require a change to accepted
    V3, the frozen oracle, event truth, authentication, persistence, routing
    judgment, integration, or deployment.
- returnability result: strong for the reviewed contract; malformed development interfaces can still enter and alter or break protected return paths
- validation polarity: mixed
- verdict:
  - `accept_after_bounded_repair`

## Oracle and specification answer

Accepted protocol specification V3 remains correct and sufficient for the
bounded record-and-transition kernel. The frozen oracle names the exact
six-field floor, exact ordered state/event authorization matrix, lifecycle
evidence, rejection authority, and both-mode contract-shape rule clearly
enough to decide the reproduced case without new policy.

No accepted-V3 contradiction was found. No genuine accepted-V3 requirement is
missing from the 22-requirement acceptance contract. Therefore neither
`closure_oracle_reopen_required` nor `specification_reopen_required` is
supported.

Development mode's truthful `verified: false` label does not resolve the
finding. R3 was frozen specifically because development mode may relax the
reviewed digest but not silently replace the declared interface shape. The
candidate V4 specification repeats that both modes apply the shape gate.

## Repair-cluster replay

### R1 / `A-AUTHORITY-DISPOSITION`: pass

Removing `source_authority` from each of these records now makes
`validate_record` return `valid: false` with `missing_event_evidence`:

- V3 offer;
- V3 pending;
- V3 accepted;
- generic pending;
- generic completed;
- refused/incomplete.

Starting `receiver_accepted` from an authority-less pending record now returns
`contract_accepted: false`, `state_advanced: false`, no authoritative record,
and both `invalid_authoritative_record` and `missing_event_evidence`.
Starting terminal execution from an authority-less accepted record produces
the same non-advance behavior. These are the exact predecessor UX
counterexamples plus the terminal adjacent case required by R1.

### R2 / accepted-history lifecycle egress: pass

For both `v3_full_basin` and `v4_elegant_continuation` accepted records, the
following transitions succeed with unchanged `handoff_accepted_by` and
`source_authority` history:

```text
hidden_context_detected  accepted / advanced
pressure_detected        accepted / advanced
redirected               accepted / advanced
user_closed              accepted / advanced
```

Dropping the history during `hidden_context_detected` rejects with
`invalid_handoff_phase_evidence` and no advance. Reopening a generic completed
handoff with unchanged acceptance history succeeds and advances. The former
dead ends are closed without allowing a weaker event to manufacture or change
acceptance evidence.

### R3 / `A-CONTRACT-SHAPE`: incomplete

The four exact predecessor UX mutations now behave as follows:

| Mutation | Development initialization |
| --- | --- |
| coordinated 14-event contract | rejects: exact 15-event vocabulary |
| non-string judgment-boundary entry | rejects: unique non-empty strings required |
| numeric trace identifier | rejects: non-empty string required |
| add `human_response` to `pending_handoff` authorized events | **initializes** |

The still-accepted mutation is the exact prior UX counterexample, not a new
review preference. `_validate_contract_shape` checks that all nine class keys
exist and each value is a unique subset of declared events, but it does not
compare each class's event set with the frozen exact matrix.

The consequence is operational rather than cosmetic. Using the initialized
development contract, this direct replay accepted `human_response` from a
pending V3 handoff, advanced state, dropped the pending handoff lifecycle, and
routed directly to `v4_elegant_continuation`:

```json
{
  "contract_accepted": true,
  "state_advanced": true,
  "result_route": "v4_elegant_continuation",
  "diagnostics": []
}
```

That violates `A-CONTRACT-SHAPE` and
`A-SOURCE-STATE-AUTHORIZATION`: the frozen matrix authorizes only acceptance,
refusal/incompleteness, preservation, redirect, or closure from pending
handoff.

The inverse adjacent mutation, removing `user_closed` from the pending-handoff
set, also initializes. It then rejects an explicit closure from that non-closed
state with `event_not_authorized`, contrary to
`A-CLOSURE-REOPEN-REDIRECT` and the frozen matrix.

Two adjacent exact-interface probes expose the same bounded cause:

- replacing `mode` with `unreviewed_mode` in the six-field floor initializes;
  the resulting runtime validates a record with `unreviewed_mode` and no
  `mode`, contrary to `A-RECORD-FLOOR`;
- moving `redirected` from `priority_events` into
  `action_events.preserve_only` initializes, then a redirected transition
  raises `AssertionError: unhandled action event: redirected`;
- removing `ask_one` from the quick-guidance route compatibility initializes,
  then rejects an accepted-V3 quick-guidance pre-question record.

These adjacent probes stay inside R3's frozen language: exact and total
priority/action partitions, exact source-state authorization, complete closed
interface values, and exact floor. They do not request a new event or policy.

The exact core consequence probe was run from the repository root as:

```sh
env PYTHONDONTWRITEBYTECODE=1 python - <<'PY'
import copy, importlib.util, json, sys
from pathlib import Path

src = Path('implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v4/implementation/src')
spec = importlib.util.spec_from_file_location('v5_v4_ux_probe', src / 'v5_runtime.py')
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)
contract = module.load_contract(src / 'v5_contract.json')
records = json.loads((src / 'tests/fixtures/v5_records.json').read_text())['records']

changed = copy.deepcopy(contract)
changed['source_state_event_matrix']['pending_handoff'].append('human_response')
runtime = module.V5Runtime(changed, verify_contract=False)
result = runtime.transition(
    records['boundary_v3_handoff_pending'],
    'human_response',
    records['boundary_response_to_v4'],
)
print(json.dumps(result.to_dict(), indent=2, sort_keys=True))
PY
```

### R4 / `A-REQUIREMENT-TRACE`: pass for the frozen contract

The reviewed contract has exactly 22 trace rows. Each frozen normative source
association is present, implementation-local replacements are explicit, every
Markdown anchor resolves, runtime rules use typed identifiers, named
functions/classes/methods/diagnostics/contract branches resolve structurally,
and all positive and negative test names exist. False method resolution,
missing normative source association, and nonexistent negative-test mutations
fail the trace test. This is evidential rather than token-presence checking.

## Requirement closure on this lens

| Frozen requirement | Result | UX / returnability evidence |
| --- | --- | --- |
| `A-RECORD-FLOOR` | **Fail through R3** | Reviewed contract passes; development shape accepts a substituted required field and validates a record without `mode` |
| `A-SOURCE-STATE-AUTHORIZATION` | **Fail through R3** | Reviewed matrix passes; malformed development matrix authorizes pending-handoff `human_response` |
| `A-CANDIDATE-HANDOFF-INGRESS` | Pass | Weaker candidate ingress remains rejected under the frozen reviewed contract |
| `A-CANDIDATE-ESCALATION-INGRESS` | Pass | Protected escalation ingress remains event-exclusive |
| `A-PENDING-OWNER-INVARIANT` | Pass | Human waiting/choice owners remain enforced |
| `A-HANDOFF-PHASE-EVIDENCE` | Pass | Accepted history survives valid exits; dropping or changing it rejects |
| `A-AUTHORITY-DISPOSITION` | Pass | All six authority-less lifecycle snapshots and both re-entry transitions reject |
| `A-QUESTION-CONSUMPTION` | Pass | Real question consumes permission; repeat rejects with authority retained |
| `A-LIGHT-STEP-CONSUMPTION` | Pass | Supplied positive and no-op-negative checks pass |
| `A-HANDOFF-POSTCONDITIONS` | Pass | Offer, acceptance, refusal, generic completion, and V3/V4 paths pass under reviewed identity |
| `A-ESCALATION-POSTCONDITIONS` | Pass | Pending review and named release behavior remain closed |
| `A-PRESERVATION-CHANGE` | Pass | Protected evidence and meaningful-change checks pass |
| `A-CLOSURE-REOPEN-REDIRECT` | **Fail through R3** | A malformed development matrix may remove closure from pending handoff; reviewed behavior passes |
| `A-PRIORITY-POSTCONDITIONS` | Pass for reviewed identity | Exact postconditions and no-op rejection pass; malformed repartition should have failed initialization |
| `A-EXECUTION-TERMINAL` | Pass | V3/V4 terminal exit and authority-less source rejection pass |
| `A-NO-IDEMPOTENT-ADVANCE` | Pass | Exact repeats reject and valid releases advance truthfully |
| `A-REJECTION-AUTHORITY` | Pass for initialized valid contracts | Tested rejections retain raw input and last-valid authority |
| `A-STRICT-JSON` | Pass | Candidate suite rejects all three non-finite tokens with deterministic status 2 |
| `A-RESULT-CLAIMS` | Pass | Development mutations report `verified: false`; event truth remains unverified |
| `A-CONTRACT-SHAPE` | **Fail** | Exact state/event sets, floor values, partitions, and compatibility contents are not fully frozen in development mode |
| `A-REQUIREMENT-TRACE` | Pass | Frozen base trace resolves structurally with complete source associations |
| `A-JUDGMENT-BOUNDARY` | Pass | No event truth, authority legitimacy, route semantics, persistence, or deployment claim is inferred |

The failed rows share one implementation cause: incomplete exact nested
interface validation in development mode. They are one bounded R3 repair
cluster, not four independent feature requests.

## Required bounded repair

Keep accepted V3, the 22-requirement oracle, and candidate V4 frozen. In a
separately recoverable successor:

1. make `_validate_contract_shape` compare the complete closed interface with
   frozen exact values, including:
   - the six required fields and all triggered fields;
   - routes, actions, owners, foreground axes;
   - route/action and action/owner compatibility maps;
   - priority events and per-action event partitions;
   - every one of the nine source-state authorized-event sets;
2. keep explicit development mode able to differ in reviewed digest and
   non-interface experimental metadata, while rejecting an interface that no
   longer implements the frozen oracle;
3. add negative development-mode library and CLI tests for:
   - added and removed pending-handoff events;
   - substituted floor fields;
   - coordinated priority/action repartition;
   - coordinated compatibility weakening;
4. retain all R1, R2, and R4 replays unchanged.

The repair needs no authentication, receiver truth, timeout, persistence,
semantic route selection, integration, deployment, or stable API work.

## Full-implementation answer

Candidate V4 does not yet fully implement all 22 frozen requirements because
the exact predecessor `pending_handoff` matrix mutation still initializes and
alters the protected return path. The reviewed contract itself behaves
strongly, and R1, R2, and R4 close, but the frozen R3 requirement explicitly
applies the interface-shape gate in development mode too.

After one bounded exact-interface repair, this lens should rerun the five
development-contract mutations above, the complete 176-check baseline, the
R1/R2 direct replays, both real CLI question transitions, and all 23 hashes.

## Non-blocking observations and limitations

- `verified: false` and `digest_matches_reviewed: false` remain truthful for
  altered development contracts; the blocker is accepted malformed interface
  shape, not misleading identity wording.
- Literal open text remains mechanically checked only for string presence and
  declared equality/change where required. Its truth is outside scope.
- No downstream application, authentication, persistence, concurrency,
  assistive-technology UI, live receiver, or deployment was tested. Those are
  nonblocking under the frozen admission rule.
- This report does not authorize integration, installation, protocol
  derivation, promotion, or repository-facing status changes.

## Consensus notes

- arguments for acceptance after bounded repair:
  - all 23 frozen identities and the canonical digest match;
  - all 176 supplied checks pass;
  - R1 authority re-entry, R2 accepted-history egress, and R4 structural trace
    repairs reproduce positively;
  - normal conformance-mode question, handoff, closure, reopening, rejection,
    and terminal paths are legible and returnable;
  - the remaining cause is one local, pre-frozen R3 validation gap.
- arguments against immediate acceptance:
  - the exact predecessor weakened-pending-matrix counterexample still
    initializes in development mode;
  - that initialized contract accepts `human_response` as a pending-handoff
    bypass;
  - adjacent exact-interface mutations can remove closure, replace the floor,
    weaken compatibility, or reach an unhandled event dispatch.
- consensus reached:
  - this independent Entry and Returnability lens returns
    `accept_after_bounded_repair`; accepted V3 and the oracle remain closed,
    and no broader reopen is warranted.
