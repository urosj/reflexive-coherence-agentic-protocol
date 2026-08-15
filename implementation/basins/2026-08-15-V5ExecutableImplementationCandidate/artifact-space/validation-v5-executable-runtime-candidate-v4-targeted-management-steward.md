# Validation: V5 Executable Runtime Candidate V4 Targeted

**Agent:** management-steward
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Independent Management revalidation of frozen executable candidate V4 against accepted protocol V3, the frozen 22-requirement closure oracle, and the four admitted repair clusters
**Depends on:** `validation-v5-executable-runtime-candidate-v3-targeted-management-steward.md`, `interpretation-v5-executable-runtime-candidate-v3-five-lens-synthesis-codex.md`, `artifact-v5-executable-runtime-candidate-v3-acceptance-contract.md`, `implementation-v5-executable-runtime-candidate-v4-codex.md`, `validation-v5-executable-runtime-candidate-v4-local-gate-codex.md`, `artifact-v5-executable-runtime-candidate-v4-freeze.md`

## Purpose

Determine independently whether:

1. accepted protocol specification V3 at commit `39927d6` remains a correct
   and sufficient normative oracle for the bounded record-and-transition
   kernel;
2. the frozen 22-requirement acceptance contract remains a sufficient closure
   oracle; and
3. frozen executable candidate V4 closes R1-R4 without introducing a new
   governance, authority, closure, handoff, result-claim, or promotion defect.

The frozen admission rule was applied strictly. A blocker is admitted only
when it maps to a frozen requirement id, a reproducible repository regression,
or an exact contradiction in accepted V3. Authentication, persistence,
semantic routing, integration, deployment, and stronger-policy preferences
remain non-blocking.

## Validation stance

- target:
  - the seven candidate V4 files identified by
    `artifact-v5-executable-runtime-candidate-v4-freeze.md`;
  - the unchanged two-file acceptance oracle;
  - the unchanged seven-file accepted V3 source at commit `39927d6`;
  - the seven-file candidate V3 predecessor envelope.
- strongest Management axes:
  - lifecycle authority disposition and receiver continuity;
  - protected-state and closure release gates;
  - governance of the fixed acceptance boundary;
  - honest result claims and separation from later integration or promotion.
- evidence mode:
  - all 23 frozen file hashes plus the canonical V4 contract digest;
  - full inspection of accepted V3, the acceptance JSON, candidate
    specification, contract, runtime, tests, and author records;
  - 176 authored and repository checks;
  - direct replay of every prior Management counterexample plus adjacent R1-R4
    probes.
- independence:
  - no same-round candidate V4 role report was read;
  - only this assigned Management report was modified.

## INTENT

- tension:
  - preserve V5's caller-asserted judgment boundary while making mechanically
    asserted authority and acceptance histories internally coherent across
    re-entry and later authorized transitions.
- success condition:
  - authorityless offer, pending, accepted, or refused records cannot re-enter;
  - accepted history can leave execution-ready state through every authorized
    safety or returnability exit without being dropped or contradicted;
  - any retained offered-receiver label remains consistent with the recorded
    accepting receiver;
  - malformed development contracts fail deterministically;
  - the requirement trace resolves all frozen sources, runtime structures, and
    named tests;
  - acceptance claims neither real event truth nor integration/promotion.

## BOUNDARY

- positive invariants:
  - all 15 events remain caller assertions with
    `event_assertion_verified: false`;
  - `closed` permits only `explicit_reopen`;
  - pending handoff and escalation use their stronger event matrices;
  - offer, pending, accepted, and refused handoff snapshots carry asserted
    `source_authority`;
  - only `receiver_accepted` introduces or changes acceptance evidence;
  - rejection retains raw candidate input and last-valid authority;
  - development mode cannot claim reviewed conformance;
  - integration and promotion remain separate decisions.
- hard no:
  - no authorityless handoff record treated as lifecycle authority;
  - no mismatched offered and accepting receiver labels in one accepted-history
    record;
  - no generic-response bypass of closure, handoff, or escalation;
  - no malformed nested contract admitted under the complete-shape claim;
  - no authentication, semantic truth inference, persistence, timeout,
    execution behavior, deployment, or promotion authority added to this gate.

## Geometry links

- incoming from:
  - accepted V3 normative source at commit `39927d6`;
  - frozen pre-implementation acceptance oracle;
  - frozen candidate V3 and its five-lens synthesis;
  - candidate V4 implementation, local gate, and exact freeze.
- outgoing to:
  - five-lens candidate V4 synthesis;
  - one minimal candidate-local repair if this counterexample survives;
  - only after independent acceptance, a separate integration decision.
- why these links matter:
  - the acceptance oracle prevents review-time policy expansion;
  - a V3 omission would be named as an oracle-reopen result rather than hidden
    inside an executable repair;
  - preserving the rejected candidate makes the remaining defect inspectable;
  - implementation acceptance remains non-promotional.

## Relation role

- responds to:
  - `artifact-v5-executable-runtime-candidate-v4-freeze.md`.
- relation type:
  - `validates`.
- semantic effect:
  - accepts accepted V3 and the 22-requirement oracle as correct and
    sufficient;
  - confirms candidate V4 closes the prior Management R1, R3, and R4 paths and
    the intended R2 historical-egress paths;
  - identifies one adjacent R2 counterexample mapped directly to
    `A-HANDOFF-PHASE-EVIDENCE`;
  - requires one bounded executable repair before acceptance;
  - authorizes neither integration nor promotion.

## Context chain followed

- prior targeted Management report;
- candidate V3 five-lens synthesis and its R1-R4 closure;
- candidate V4 implementation, local gate, and freeze;
- acceptance-contract artifact, JSON, and self-check;
- all seven accepted V3 files;
- candidate V4 specification, contract, runtime, fixtures, tests, and both
  live-check records;
- acceptance, candidate, and repository test runs;
- direct authority, accepted-history, closure, protected-release, malformed-
  contract, CLI, and trace probes.

This chain was sufficient. The sole remaining blocker is a closed mechanical
equality rule already present in the frozen oracle. It does not depend on real
receiver authentication, natural-language classification, persistence, or
deployment behavior.

## Derivation

- source principles:
  - the source V5 record remains authoritative until receiver acceptance;
  - handoff phases carry explicit source-authority disposition;
  - accepted and offered receiver labels cannot contradict each other;
  - a named event authorizes only its declared transition;
  - closed and protected states are stronger than generic events;
  - development mode lowers the conformance claim but does not waive the
    declared shape gate;
  - implementation review and promotion authority are separate.
- alternatives considered:
  - accept because all 176 authored/repository checks pass and the prior
    Management counterexamples replay positively;
  - reopen accepted V3 or the acceptance oracle;
  - require a bounded candidate repair for the reproducible same-record
    receiver contradiction.
- chosen result:
  - `accept_after_bounded_repair`.
- why:
  - accepted V3 is coherent and no omitted V3 requirement was found;
  - the frozen oracle explicitly requires any retained
    `handoff_offered_to` label to equal `handoff_accepted_by`;
  - candidate V4 enforces that equality during `receiver_accepted`, but not on
    static re-entry or later authorized egress;
  - the repair is one candidate-local invariant plus focused tests and changes
    no enum, event, normative source, oracle, or promotion surface.

## PH-3 axis check

- **Boundary — positive except for one accepted-history equality seam.**
  - All 14 non-reopen events reject from `closed` while preserving authority.
  - All ten events absent from the pending-handoff matrix reject.
  - Authorityless handoff snapshots and transitions reject.
  - A record carrying both accepted and offered labels can nevertheless carry
    unequal values and remain authoritative.
- **Flow — mixed-positive.**
  - Accepted V3 and V4 histories pass hidden-context, pressure, redirect, and
    closure exits; generic completed handoff reopens successfully.
  - Dropping acceptance history rejects and preserves the previous record.
  - A later redirect can introduce a contradictory offered label while
    retaining the accepted label and still advance.
- **Phase — mixed-positive.**
  - Pending/refused acceptance evidence rejects on the transition paths.
  - `receiver_accepted` requires the exact offered receiver and a changed
    authority disposition.
  - Static accepted-history validation does not enforce equality between two
    simultaneously present receiver labels.
- **Scale — positive.**
  - The runtime does not infer pressure, route fit, event truth, receiver
    identity, real authority, or deployment safety.
  - No stable or public repository surface changed.
- **Stability — positive.**
  - All freeze identities and the canonical digest match before and after the
    probes.
  - Conformance/development result identity is separated.
  - All tested malformed nested contracts fail in library and CLI paths.

## PH-2 returnability check

- result:
  - `surface-sufficient-after-one-bounded-repair`.
- positive:
  - authorityless handoff history cannot become a last-valid source;
  - valid acceptance history can traverse the intended authorized exits;
  - malformed development contracts fail deterministically;
  - the 22 trace rows carry every frozen normative source association;
  - every predecessor and oracle remains recoverable.
- limiting condition:
  - a re-entered accepted snapshot or a later redirect may carry a retained
    offer label naming a different receiver from `handoff_accepted_by`, making
    the record internally self-contradictory at its returnability seam.

## VALIDATION

### Frozen-object verification

Exact command families run from the repository root:

```sh
sha256sum \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v4/implementation/specifications/v5-executable-runtime.md \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v4/implementation/src/v5_contract.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v4/implementation/src/v5_runtime.py \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v4/implementation/src/tests/fixtures/v5_records.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v4/implementation/src/tests/test_v5_runtime.py \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v4/live-check/pre-question.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v4/live-check/post-question.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/acceptance-contract-v1/candidate-v3-acceptance.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/acceptance-contract-v1/test_acceptance_contract.py \
  experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ImplementationAuthorizationPacket/refinements/2026-08-15-V5ProtocolSpecificationCandidate/specification-candidate-v3/protocols/v5/{README.md,boundary-examples.md,promotion-evidence.md,protocol-fingerprint.json,record-floor.md,route-action-table.md,runner-card.md} \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/specifications/v5-executable-runtime.md \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src/v5_contract.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src/v5_runtime.py \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src/tests/fixtures/v5_records.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src/tests/test_v5_runtime.py \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/live-check/pre-question.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/live-check/post-question.json
```

```sh
PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY'
import hashlib, json
p = 'implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v4/implementation/src/v5_contract.json'
with open(p, encoding='utf-8') as f:
    value = json.load(f)
payload = json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()
print(hashlib.sha256(payload).hexdigest())
PY
git rev-parse 39927d6
git cat-file -t 39927d6
```

| Frozen group | Result | Exact evidence |
| --- | --- | --- |
| Candidate V4 | Pass, 7/7 | `df4f905...270a`, `6ab94c9...520c`, `83721a9...d16`, `e82cf86...edc`, `19919de...9b0`, `28889d0...b9f`, `3a3ce71...456a` |
| Acceptance oracle | Pass, 2/2 | JSON `35619c...0f74`; self-check `3cb2f0...c90f` |
| Accepted V3 source | Pass, 7/7 | Every digest equals the normative envelope |
| Candidate V3 predecessor | Pass, 7/7 | Every digest equals the frozen predecessor envelope |
| Canonical V4 contract | Pass | `bad53a3125e0b26372ed29425c22c75d4d17cfe94fb9933358a0c454e459f12f` |
| Normative commit | Pass | `39927d66fdad7abb1735e686f548fb46c1efaebf`, type `commit` |

Exact verified SHA-256 values, in freeze order:

```text
candidate-v4 specification  df4f905d4dd0495d9e65f7c6537258e15454883e6d19a0a0d234ba6cdf02270a
candidate-v4 contract       6ab94c9d90e72311431ee261c4ca9d908924d153b8b7023034ab2858d5d7520c
candidate-v4 runtime        83721a9d002330677fda519e961ad53e6d2e4955766c6efb9e32da164f736d16
candidate-v4 fixtures       e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc
candidate-v4 tests          19919decb87bb1eb23b5652be920a17855113605feaaeb3585c6d694f5def9b0
candidate-v4 pre live       28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f
candidate-v4 post live      3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a
acceptance JSON             35619c79680973560066c73e801c2b497eaf8bcb2d24a766e867dfe0c8990f74
acceptance self-check       3cb2f055dd4032d764b3497172015b42054829cca9143e196f1cce888e34c90f
accepted V3 README          d80400e8bd07d346f07583ca426ebc1e8a4a08f891fe14c1bdea5b6e6dd0b9a3
accepted V3 boundaries      0125839e5b43dc7e27f4c1365452864922bb63ee9111c680e80e71d3c9c81548
accepted V3 evidence        471ac133eada068cc1fc66cd2eb1a564cc8259d16167a0d90e051a6098a0c26c
accepted V3 fingerprint     cab597af2d6efdaa40119a07deba4c4bab166ca68a62464fa678bc773044436e
accepted V3 record floor    93e4a2f2619400a5bb937185cf179981d280ef823770b73c977eab981584a250
accepted V3 route/action    0b77aec92bdf2509b457643a95dedbd43c1310dc3420559786bbaf9b8b2aafd5
accepted V3 runner card     a1013829bf08abc8867d26fb7e5fe79f400bc357de937dc51e1647a967de6557
candidate-v3 specification  867fadb24991952e6c089285cd5b9e3a4753a6252fa410f672e604c2c41658ba
candidate-v3 contract       fd4cd76cd07860c03131d402756ee9244a7885474fd3722d1de179ec94b071c6
candidate-v3 runtime        b2080a06bb3420076726f618ad69d354f9b2f2e7537330ae3ee24cf30b8c9258
candidate-v3 fixtures       e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc
candidate-v3 tests          e701ebd09a077f68f2ec522d8b3e96838c81e335c316a6b1d106609619d1affe
candidate-v3 pre live       28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f
candidate-v3 post live      3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a
```

The seven candidate V4 hashes were rerun after all probes and remained
identical.

### Authored and repository gates

```sh
PYTHONDONTWRITEBYTECODE=1 python3 implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/acceptance-contract-v1/test_acceptance_contract.py
PYTHONDONTWRITEBYTECODE=1 python3 implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v4/implementation/src/tests/test_v5_runtime.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s implementation/src/tests -p 'test_*.py'
```

| Suite | Result |
| --- | --- |
| Pre-candidate acceptance self-check | Pass, 8/8 |
| Candidate V4 runtime suite | Pass, 70/70 |
| Repository implementation regressions | Pass, 98/98 |
| Total | Pass, 176/176 |

The independent counterexample below is outside authored test coverage; the
passing suites establish that it is narrow rather than erasing it.

### All 22 frozen acceptance requirements

| Requirement | Result | Management evidence |
| --- | --- | --- |
| `A-RECORD-FLOOR` | Pass | Floor, strings, enums, unknown fields, and compatibility checks pass |
| `A-SOURCE-STATE-AUTHORIZATION` | Pass | Ordered matrix passes; closed/protected direct probes preserve authority |
| `A-CANDIDATE-HANDOFF-INGRESS` | Pass | Only offer enters pending; preservation/redirect retention is bounded |
| `A-CANDIDATE-ESCALATION-INGRESS` | Pass | Only escalation start enters pending; preservation alone retains it |
| `A-PENDING-OWNER-INVARIANT` | Pass | Human waiting owners pass; session-close owner rejects |
| `A-HANDOFF-PHASE-EVIDENCE` | **Fail** | Static and later accepted-history records may carry unequal offered and accepted receiver labels |
| `A-AUTHORITY-DISPOSITION` | Pass | Six phase fixtures reject without authority; authorityless re-entry cannot transfer or execute |
| `A-QUESTION-CONSUMPTION` | Pass | Consumption, repeat block, and renewed reason pass |
| `A-LIGHT-STEP-CONSUMPTION` | Pass | One declared event consumes a changed candidate |
| `A-HANDOFF-POSTCONDITIONS` | Pass | Offer, exact acceptance, closure, and refusal paths pass |
| `A-ESCALATION-POSTCONDITIONS` | Pass | Start and named release source remain bounded |
| `A-PRESERVATION-CHANGE` | Pass | Same route/action, changed record, evidence, and owner constraints hold |
| `A-CLOSURE-REOPEN-REDIRECT` | Pass | Fourteen non-reopen events reject; reopen/redirect paths pass |
| `A-PRIORITY-POSTCONDITIONS` | Pass | Exact outputs and accepted-history exits pass |
| `A-EXECUTION-TERMINAL` | Pass | Only V3/V4 execution-ready records exit; source becomes historical |
| `A-NO-IDEMPOTENT-ADVANCE` | Pass | Exact repeats reject without advancement |
| `A-REJECTION-AUTHORITY` | Pass | Rejections preserve raw input and last-valid record |
| `A-STRICT-JSON` | Pass | Non-finite JSON rejects with status 2 |
| `A-RESULT-CLAIMS` | Pass | Conformance/development identity remains separate |
| `A-CONTRACT-SHAPE` | Pass | Nested type/key/partition cases reject; malformed CLI is deterministic |
| `A-REQUIREMENT-TRACE` | Pass | 22/22 rows, frozen sources, structural symbols, anchors, and tests resolve |
| `A-JUDGMENT-BOUNDARY` | Pass | Event truth, identity/authority, and routing judgment remain caller-side |

Candidate V4 fully implements 21 frozen requirements and partially implements
the remaining phase-evidence requirement.

### Replay of prior Management counterexamples

The direct read-only probe loaded the runtime under
`PYTHONDONTWRITEBYTECODE=1` and used the frozen fixtures.

```text
R1:
six phase records without source_authority -> invalid [missing_event_evidence]
authorityless pending transfer -> false, no advance [invalid_authoritative_record]
authorityless accepted execution -> false, nonterminal [invalid_authoritative_record]

R2:
V3 accepted history: hidden context, pressure, redirect, close -> 4/4 accepted
V4 accepted history: hidden context, pressure, redirect, close -> 4/4 accepted
dropped history -> 2/2 rejected with previous record authoritative
generic completed handoff explicit reopen -> accepted and advanced

closure/protection:
closed non-reopen matrix -> 14/14 rejected and preserved
pending-handoff absent-event matrix -> 10/10 rejected

R3:
wrong nested type, unknown nested key, numeric/non-object trace,
numeric/duplicate judgment item, overlapping fields, incomplete event
partition, and sixteenth event -> 9/9 ValueError
malformed nested CLI -> status 2, empty stdout, deterministic JSON stderr

R4:
requirements=22, trace_rows=22, missing_frozen_normative_associations=[]
false method, missing source, and nonexistent test mutations reject
```

### M1 — contradictory receiver labels survive re-entry and later egress

**Blocking requirement:** `A-HANDOFF-PHASE-EVIDENCE`.

The frozen rule states that the accepted receiver label equals the pending
offered label and that any retained `handoff_offered_to` also equals it.
Candidate V4 enforces this while processing `receiver_accepted`, but static
lifecycle validation checks only `source_authority` presence. It does not
reject a record carrying unequal `handoff_offered_to` and
`handoff_accepted_by` values.

Exact adjacent probe:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY'
import copy, importlib.util, json, sys
from pathlib import Path
base = Path('implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v4/implementation/src')
spec = importlib.util.spec_from_file_location('v5_mgmt_adjacent', base / 'v5_runtime.py')
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)
runtime = module.V5Runtime(module.load_contract(base / 'v5_contract.json'))
records = json.loads((base / 'tests/fixtures/v5_records.json').read_text())['records']
accepted = copy.deepcopy(records['boundary_v3_handoff_accepted'])
accepted['handoff_offered_to'] = 'different runner than accepted receiver'
checked = runtime.validate_record(accepted)
terminal = runtime.transition(accepted, 'execution_started')
print(checked.valid, [d.code for d in checked.diagnostics])
print(terminal.contract_accepted, terminal.terminal, [d.code for d in terminal.diagnostics])
previous = copy.deepcopy(records['boundary_v3_handoff_accepted'])
redirected = copy.deepcopy(records['boundary_redirect'])
redirected['handoff_accepted_by'] = previous['handoff_accepted_by']
redirected['source_authority'] = previous['source_authority']
redirected['handoff_offered_to'] = 'different runner than accepted receiver'
later = runtime.transition(previous, 'redirected', redirected)
print(later.contract_accepted, later.state_advanced, [d.code for d in later.diagnostics])
PY
```

Observed output:

```text
true []
true true []
true true []
```

Thus an internally contradictory accepted-history record validates, can enter
terminal V3 execution, and can be created by a later authorized redirect. This
does not ask the runtime to authenticate a receiver. It is exact equality
between two literal labels already present in the same record.

Bounded repair:

- whenever both `handoff_offered_to` and `handoff_accepted_by` are present,
  require literal equality during static lifecycle validation;
- reuse `handoff_identity_mismatch` and existing rejection-authority behavior;
- add direct validation and terminal re-entry negatives;
- add later priority, redirect, closure, and reopen cases rejecting mismatched
  retained offer labels while accepting absent or exactly matching optional
  offered history;
- do not authenticate identities, require the optional offer field to remain,
  or alter the accepted-history authorization matrix.

### Accepted V3 and closure-oracle result

Accepted V3 and the frozen oracle are correct and sufficient.

- `runner-card.md` keeps the source record authoritative until acceptance.
- `route-action-table.md#event-and-postcondition-rules` supplies the explicit
  consume/release model.
- `route-action-table.md#no-downgrade-rules` preserves protected phases.
- `boundary-examples.md#v3-execution-exit-with-receiver-acceptance`,
  `#generic-handoff-completion`, and `#refused-or-incomplete-handoff` provide
  sufficient phase and authority anchors.
- `A-HANDOFF-PHASE-EVIDENCE` closes the retained-label equality mechanically.
- open predicates, semantic meaningfulness, real identity, and real authority
  remain runner judgments.

No V3 contradiction and no genuine V3 requirement omitted from the acceptance
oracle was found. Neither `specification_reopen_required` nor
`closure_oracle_reopen_required` applies.

### Non-blocking observations

- Authentication, persistence, concurrency, downstream APIs, integration, and
  deployment safety remain outside the frozen gate.
- Accepted V3 remains a non-installed normative pocket and candidate V4
  remains basin-local.
- Public wording, stable installation, selector changes, protocol derivation,
  and repository-facing status changes require later governance.

### Exact bounded repair sequence

1. Add one static same-record equality invariant for the receiver labels.
2. Add validation, terminal re-entry, and later-egress regression cases while
   preserving valid absent/exactly-equal forms.
3. Rerun 8 acceptance, 70 candidate, and 98 repository checks plus M1.
4. Freeze a separately recoverable successor without changing candidate V4,
   accepted V3, the oracle, or stable repository surfaces.
5. Use five-lens synthesis to determine focused revalidation; do not integrate
   or promote first.

### Observed effects

- what was checked:
  - every frozen identity; all 22 requirements; V3/oracle sufficiency; R1-R4;
    closure; protected release; receiver continuity; terminal execution;
    rejection; claims; contract shape; trace; and promotion separation.
- how it was checked:
  - source-to-contract-to-code inspection, SHA-256 and canonical digest,
    176 existing checks, 56 direct replay/adjacent cases, and 22 trace rows.
- observed effect on coherence:
  - prior defects close, but one literal receiver-label contradiction remains
    possible after acceptance becomes history.
- observed effect on returnability:
  - authority presence and intended egress are strong; receiver evidence is
    not self-consistent when both labels are retained unequally.
- observed fit or mismatch:
  - the oracle fits; the candidate-local mismatch maps exactly to
    `A-HANDOFF-PHASE-EVIDENCE`.
- returnability result:
  - `surface-sufficient-after-one-bounded-repair`.
- validation polarity:
  - `mixed-positive`.
- verdict:
  - `accept_after_bounded_repair`.
- suggested continuation:
  - synthesize all five reports, repair this equality invariant if it survives,
    and do not integrate or promote before successor acceptance.
- spark recommendation:
  - none; remain in this implementation basin and acceptance lineage.

## Consensus notes

- arguments for acceptance after repair:
  - every frozen identity matches before and after probing;
  - accepted V3 and the closure oracle are sufficient;
  - all 176 authored/repository checks pass;
  - R1 authority re-entry, R2 intended egress, R3 shape, and R4 trace replay
    positively;
  - the only counterexample has one exact requirement and small local repair;
  - no public or stable scope expansion occurred.
- arguments against immediate acceptance:
  - a static accepted record can name different offered and accepting
    receivers and still validate and execute terminally;
  - a later redirect can introduce the same contradiction and advance;
  - tests cover equality at immediate acceptance but not re-entry or historical
    egress.
- consensus reached:
  - none; this is one independent Management validation for later
    counterexample-based synthesis.

## Activity trace

- verified every frozen hash before semantic review;
- replayed every prior Management counterexample;
- ran only adjacent probes mapped to R1-R4 or another frozen requirement;
- reran candidate hashes after probing;
- left candidate, oracle, source, graph, index, fingerprint, iterations, and
  all other reports unchanged.
