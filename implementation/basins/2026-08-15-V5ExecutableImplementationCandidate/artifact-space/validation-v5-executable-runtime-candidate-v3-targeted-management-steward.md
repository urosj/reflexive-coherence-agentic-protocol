# Validation: V5 Executable Runtime Candidate V3 Targeted

**Agent:** management-steward
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Independent Management validation of frozen executable candidate V3 against the frozen 22-requirement acceptance oracle and accepted V3 normative source
**Depends on:** `validation-v5-executable-runtime-successor-v2-targeted-management-steward.md`, `artifact-v5-executable-runtime-candidate-v3-acceptance-contract.md`, `implementation-v5-executable-runtime-candidate-v3-codex.md`, `artifact-v5-executable-runtime-candidate-v3-freeze.md`, `validation-v5-executable-runtime-candidate-v3-local-gate-codex.md`

## Purpose

Determine independently whether:

1. accepted protocol specification V3 at commit `39927d6` is correct and
   sufficient as the oracle for the bounded record-and-transition kernel; and
2. frozen executable candidate V3 fully implements all 22 requirements in the
   pre-implementation acceptance contract.

This review applies the frozen admission rule strictly. A candidate blocker is
admitted only when it names a frozen requirement id, a reproducible repository
regression, or an exact contradiction in accepted V3. No authentication,
persistence, integration, deployment, semantic-routing, or stronger-policy
concern is used to widen the gate.

## Validation stance

- target:
  - the seven candidate V3 files frozen by
    `artifact-v5-executable-runtime-candidate-v3-freeze.md`;
  - the two-file pre-candidate acceptance oracle;
  - the seven-file accepted V3 normative source at commit `39927d6`;
  - the frozen seven-file candidate V2 predecessor envelope.
- repair context:
  - the predecessor targeted Management report;
  - candidate V3 specification, contract, runtime, fixtures, tests, live-check
    records, and author-side local gate.
- strongest axes:
  - governance and authority preservation;
  - closure and protected-release decision gates;
  - handoff/escalation lifecycle integrity;
  - safe acceptance, result claims, and later-promotion separation.
- evidence mode:
  - all 23 frozen file hashes plus canonical contract digest;
  - complete source/contract/runtime/test inspection;
  - 172 authored and repository checks;
  - direct adversarial re-entry, transfer, execution, closure, protected-state,
    and development-contract probes.
- independence:
  - no same-round V3 targeted validation report was read;
  - only this assigned Management report was modified.

## INTENT

- tension:
  - preserve V5's caller-asserted judgment boundary while ensuring that the
    executable kernel cannot accept a record history that loses source
    authority or a contract shape that no longer describes the reviewed
    machine interface.
- success condition:
  - closure releases only through `explicit_reopen`;
  - protected handoff/escalation states admit only their stronger event sets;
  - pending, accepted, and refused handoff phases carry mechanically visible
    authority disposition;
  - exact receiver labels and lifecycle phases remain continuous;
  - malformed nested contracts fail initialization in both conformance and
    explicit development mode;
  - accepted implementation status cannot imply real event truth, stable
    installation, protocol derivation, or deployment readiness.

## BOUNDARY

- positive invariants:
  - all 15 events remain caller assertions, with
    `event_assertion_verified: false`;
  - silence, polling, re-entry, and elapsed time do not manufacture a refusal
    event;
  - `closed` permits only explicit reopening;
  - pending handoff and escalation use stronger authorization matrices;
  - only the named offered receiver label may be accepted;
  - rejection retains raw candidate input and last-valid authority without
    state advance;
  - canonical conformance and development mode remain distinguishable;
  - integration and promotion remain separate decisions.
- hard no:
  - no authorityless handoff record may be treated as an authoritative
    lifecycle source;
  - no receiver substitution or premature acceptance evidence;
  - no generic-response bypass of handoff, escalation, or closure;
  - no identical candidate reported as state advance;
  - no malformed nested development contract accepted as structurally valid;
  - no authentication, semantic truth inference, timeout, persistence,
    execution behavior, or promotion authority added to this gate.

## Geometry links

- incoming from:
  - accepted V3 normative source at commit `39927d6`;
  - frozen pre-implementation acceptance oracle;
  - frozen candidate V2 and predecessor Management findings;
  - frozen candidate V3 implementation and author-side local gate.
- outgoing to:
  - independent five-lens V3 synthesis;
  - one bounded executable successor repair if these counterexamples survive
    synthesis;
  - only after independent acceptance, a separate integration or promotion
    proposal.
- why these links matter:
  - the acceptance oracle prevents a reviewer from silently adding policy;
  - implementation defects remain in the executable successor lineage;
  - a V3-source omission would reopen the closure oracle explicitly rather
    than being disguised as candidate repair;
  - implementation acceptance remains non-promotional.

## Relation role

- responds to:
  - `artifact-v5-executable-runtime-candidate-v3-freeze.md`.
- relation type:
  - `validates`.
- semantic effect:
  - accepts the V3 normative specification as correct and sufficient for the
    bounded kernel;
  - confirms closure of the predecessor's event-authorization, lifecycle
    ingress, receiver continuity, advancement, and result-claim findings;
  - identifies two reproducible candidate defects mapped to
    `A-AUTHORITY-DISPOSITION` and `A-CONTRACT-SHAPE`;
  - requires bounded repair before executable acceptance;
  - authorizes neither integration nor promotion.

## Context chain followed

- predecessor targeted Management validation;
- candidate V3 freeze and its candidate, oracle, normative, and predecessor
  hash envelopes;
- acceptance-contract artifact, acceptance JSON, and its self-check;
- all seven accepted V3 source files;
- candidate V3 executable specification, JSON contract, runtime, fixtures,
  tests, and both live-check records;
- author-side candidate V3 local gate;
- acceptance, candidate, and repository test runs;
- direct adversarial probes over authority-bearing re-entry, handoff completion,
  terminal execution, nested contract mutation, closure, and protected release.

This chain was sufficient. Both blocking findings concern closed mechanical
properties already named by the acceptance oracle; neither depends on
natural-language classification, real identity authentication, persistence,
or deployment behavior.

## Derivation

- source principles:
  - the source V5 record remains authoritative until explicit receiver
    acceptance;
  - every handoff phase records `source_authority`;
  - a named event authorizes only its declared state transition;
  - closed and protected states are stronger than generic events;
  - rejection cannot mutate or displace last-valid authority;
  - development mode lowers the conformance claim but does not waive the
    promised contract-shape gate;
  - implementation review and promotion authority are separate.
- alternatives considered:
  - accept because all 172 authored and repository checks pass;
  - reopen accepted V3 over silence or receiver authentication;
  - reopen the closure oracle for a new requirement;
  - require a bounded candidate repair for two existing frozen requirements.
- chosen result:
  - `accept_after_bounded_repair`.
- why:
  - the V3 source is coherent under the explicit named-event boundary;
  - no genuine V3 requirement absent from the acceptance oracle was found;
  - two small, reproducible implementation/test gaps violate requirements
    already closed before candidate V3 existed;
  - the repairs require no enum, event, normative, acceptance-oracle, or
    promotion change.

## PH-3 axis check

- **Boundary — mixed-positive.**
  - All 14 non-reopen events reject from `closed`, preserve the closed record,
    and report no advance.
  - Pending handoff and escalation reject weaker release events.
  - Candidate-side pending handoff/escalation ingress guards close the V2
    manufactured-state defect.
  - However, `validate_record` admits mechanically identifiable pending and
    accepted handoff records with no `source_authority`.
- **Flow — mixed-positive.**
  - The intended offer -> pending -> exact-label acceptance/refusal ->
    V3/V4 entry or generic closure sequence works.
  - Receiver substitution, premature acceptance evidence, unchanged accepted
    authority text, and weak-event ingress reject.
  - An authorityless pending record can nevertheless be supplied as the
    authoritative re-entry state, accepted, and closed; an authorityless
    accepted V3 record can be supplied and executed terminally.
- **Phase — positive except for authority evidence at re-entry.**
  - Acceptance fields are phase-constrained and only
    `receiver_accepted` may introduce or change them.
  - `execution_started` is terminal, accepts only V3/V4 `enter_execution`,
    rejects a further V5 candidate, and returns the source as historical.
  - The transition producers require authority text, but static lifecycle
    validation does not preserve that invariant across re-entry.
- **Scale — positive.**
  - The runtime does not infer pressure, route fit, meaningful state change,
    evidence adequacy, event truth, receiver identity, real authority, or
    deployment safety.
  - `contract_accepted` is separated from
    `event_assertion_verified: false`.
  - No stable or public surface was changed.
- **Stability — mixed-positive.**
  - All frozen hashes and the canonical reviewed-contract digest match.
  - Conformance mode rejects altered contract digests; development mode
    reports `verified: false` and exposes digest match separately.
  - Development initialization nevertheless accepts wrong nested value types,
    undeclared nested keys, a non-string trace identifier, a non-string
    judgment-boundary item, and a sixteenth event/rule. That contradicts the
    frozen complete-shape requirement.

## PH-2 returnability check

- result:
  - `surface-sufficient-after-bounded-repair`.
- positive:
  - the specification exposes its source lock, state matrix, lifecycle guard,
    claim ceiling, diagnostics, judgment boundary, re-entry path, and later
    destination;
  - the machine contract maps all 22 ids to sources, runtime rules, and named
    positive/negative tests;
  - transition rejection retains raw input and prior authority;
  - frozen predecessors and normative inputs remain independently recoverable.
- limiting conditions:
  - a persisted/re-entered handoff-phase record can lose the very
    `source_authority` field needed to explain who retains or receives
    authority;
  - the development-contract shape gate accepts nested structures outside the
    frozen interface while claiming complete shape validation;
  - authored tests do not cover either counterexample.

## VALIDATION

### Frozen-object verification

The following exact commands were run from the repository root:

```sh
sha256sum \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/specifications/v5-executable-runtime.md \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src/v5_contract.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src/v5_runtime.py \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src/tests/fixtures/v5_records.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src/tests/test_v5_runtime.py \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/live-check/pre-question.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/live-check/post-question.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/acceptance-contract-v1/candidate-v3-acceptance.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/acceptance-contract-v1/test_acceptance_contract.py \
  experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ImplementationAuthorizationPacket/refinements/2026-08-15-V5ProtocolSpecificationCandidate/specification-candidate-v3/protocols/v5/{README.md,boundary-examples.md,promotion-evidence.md,protocol-fingerprint.json,record-floor.md,route-action-table.md,runner-card.md} \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v2/implementation/specifications/v5-executable-runtime.md \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v2/implementation/src/v5_contract.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v2/implementation/src/v5_runtime.py \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v2/implementation/src/tests/fixtures/v5_records.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v2/implementation/src/tests/test_v5_runtime.py \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v2/live-check/pre-question.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v2/live-check/post-question.json
```

```sh
python3 - <<'PY'
import hashlib, json
p = 'implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src/v5_contract.json'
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
| Candidate V3 | Pass, 7/7 | Every digest equals the candidate V3 freeze |
| Acceptance oracle | Pass, 2/2 | JSON `35619c...0f74`; test `3cb2f0...c90f` |
| Accepted V3 source | Pass, 7/7 | Every digest equals the normative envelope |
| Candidate V2 predecessor | Pass, 7/7 | Every digest equals the frozen predecessor envelope |
| Canonical candidate contract | Pass | `21897c29d443563e8d0f61212640800e942b41a36c4dbf031b052440000ed9e0` |
| Normative commit object | Pass | `39927d66fdad7abb1735e686f548fb46c1efaebf`, type `commit` |

No frozen identity mismatch was found.

### Authored and repository gates

Exact commands:

```sh
python3 implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/acceptance-contract-v1/test_acceptance_contract.py
python3 implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src/tests/test_v5_runtime.py
python3 -m unittest discover -s implementation/src/tests -p 'test_*.py'
```

| Suite | Result |
| --- | --- |
| Pre-candidate acceptance self-check | Pass, 8/8 |
| Candidate V3 runtime suite | Pass, 66/66 |
| Repository implementation regressions | Pass, 98/98 |
| Total | Pass, 172/172 |

Passing authored suites do not erase the independent counterexamples below;
they demonstrate that the repairs are outside current test coverage rather
than broad regressions.

### All 22 frozen acceptance requirements

| Requirement | Result | Management evidence |
| --- | --- | --- |
| `A-RECORD-FLOOR` | Pass | Exact six fields, strings, enums, unknown-field rejection, and complete compatibility matrices pass |
| `A-SOURCE-STATE-AUTHORIZATION` | Pass | Ordered nine-class authorization matches the oracle; closed/protected matrices pass |
| `A-CANDIDATE-HANDOFF-INGRESS` | Pass | Only `handoff_offered` enters pending from non-pending; preservation/redirect retention is bounded |
| `A-CANDIDATE-ESCALATION-INGRESS` | Pass | Only `escalation_started` enters pending escalation; only preservation retains it |
| `A-PENDING-OWNER-INVARIANT` | Pass | Both human waiting owners pass; session-close owner rejects for protected pending records |
| `A-HANDOFF-PHASE-EVIDENCE` | Pass | Pending/refused acceptance evidence rejects; accepter and retained offer labels match exactly |
| `A-AUTHORITY-DISPOSITION` | **Fail** | Static pending/accepted handoff records may omit `source_authority`, then transfer or execute |
| `A-QUESTION-CONSUMPTION` | Pass | Question consumes to waiting; repeat blocks; renewed question needs changed summary |
| `A-LIGHT-STEP-CONSUMPTION` | Pass | Only the declared event consumes the action and requires a changed candidate |
| `A-HANDOFF-POSTCONDITIONS` | Pass | Offer, exact-label acceptance, generic closure, and refusal postconditions pass when entered through transition API |
| `A-ESCALATION-POSTCONDITIONS` | Pass | Start creates pending review; release requires named source and leaves review route |
| `A-PRESERVATION-CHANGE` | Pass | Same route/action, changed record, pending evidence, and protected owner constraints hold |
| `A-CLOSURE-REOPEN-REDIRECT` | Pass | All 14 non-reopen events reject from closure; reopen/redirect evidence rules pass |
| `A-PRIORITY-POSTCONDITIONS` | Pass | Hidden context and pressure exact outputs and changed-record rule pass |
| `A-EXECUTION-TERMINAL` | Pass | Only V3/V4 `enter_execution`; no candidate V5 record; source returns historical |
| `A-NO-IDEMPOTENT-ADVANCE` | Pass | Every identical non-terminal candidate rejects without advancement |
| `A-REJECTION-AUTHORITY` | Pass | Universal matrix retains raw candidate and unchanged last-valid record |
| `A-STRICT-JSON` | Pass | CLI rejects `NaN`, `Infinity`, and `-Infinity` with status 2 |
| `A-RESULT-CLAIMS` | Pass | Conformance/development verification and digest-match fields are separated correctly |
| `A-CONTRACT-SHAPE` | **Fail** | Development mode accepts five malformed nested/totality mutations |
| `A-REQUIREMENT-TRACE` | Pass | Exactly 22 traces; canonical sources, anchors, runtime tokens, and named tests resolve |
| `A-JUDGMENT-BOUNDARY` | Pass | Runtime exposes caller assertion and does not claim semantic or real-world verification |

Candidate V3 therefore implements 20 of 22 frozen requirements completely and
only partially implements the other two.

### M1 — authorityless handoff lifecycle re-entry is accepted

**Blocking requirement:** `A-AUTHORITY-DISPOSITION`.

The frozen rule says offer, pending, acceptance, and refusal records carry
`source_authority`. Candidate transition producers check the field, but static
record validation does not. Because `transition()` first uses
`validate_record()` on the alleged authoritative record, the missing invariant
survives re-entry and can reach a completed transfer or terminal execution.

Exact standalone adversarial command for M1 and M2:

```sh
python3 - <<'PY'
import copy, importlib.util, json, sys
from pathlib import Path

base = Path('implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src')
spec = importlib.util.spec_from_file_location('v5_probe_runtime', base / 'v5_runtime.py')
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)
contract = module.load_contract(base / 'v5_contract.json')
runtime = module.V5Runtime(contract)
records = json.loads((base / 'tests/fixtures/v5_records.json').read_text())['records']

pending = copy.deepcopy(records['boundary_generic_handoff_pending'])
pending.pop('source_authority')
checked = runtime.validate_record(pending)
print('pending_without_source_authority_validates', checked.valid,
      [d.code for d in checked.diagnostics])

completed = copy.deepcopy(records['boundary_generic_handoff_completed'])
out = runtime.transition(pending, 'receiver_accepted', completed)
print('authorityless_pending_can_transfer_and_close',
      out.contract_accepted, out.state_advanced,
      out.authoritative_record and out.authoritative_record['execution_route'])

accepted = copy.deepcopy(records['boundary_v3_handoff_accepted'])
accepted.pop('source_authority')
checked = runtime.validate_record(accepted)
out = runtime.transition(accepted, 'execution_started')
print('accepted_handoff_without_source_authority_executes',
      checked.valid, out.contract_accepted, out.terminal)

mutations = []
altered = copy.deepcopy(contract)
altered['transition_rules']['human_response']['previous_action'] = 7
mutations.append(('transition_rule_wrong_nested_type', altered))
altered = copy.deepcopy(contract)
altered['transition_rules']['human_response']['undeclared_nested_key'] = 'x'
mutations.append(('transition_rule_unknown_nested_key', altered))
altered = copy.deepcopy(contract)
altered['requirement_trace'][0]['id'] = 7
mutations.append(('trace_identifier_wrong_type', altered))
altered = copy.deepcopy(contract)
altered['judgment_boundary']['runner_decides'] = [None]
mutations.append(('judgment_boundary_wrong_item_type', altered))
altered = copy.deepcopy(contract)
altered['events'].append('undeclared_sixteenth_event')
altered['transition_rules']['undeclared_sixteenth_event'] = {
    'source': 'x', 'postcondition': 'y'
}
mutations.append(('sixteenth_event_accepted', altered))
for name, altered in mutations:
    try:
        development = module.V5Runtime(altered, verify_contract=False)
    except Exception as exc:
        print(name, 'rejected', str(exc))
    else:
        print(name, 'accepted', development.contract_identity.mode,
              development.contract_identity.verified)
PY
```

Observed machine output:

```text
pending_without_source_authority_validates: valid=true, diagnostics=[]
authorityless_pending_can_transfer_and_close: contract_accepted=true, state_advanced=true, route=closed
accepted_handoff_without_source_authority_executes: valid=true, terminal_contract_accepted=true, terminal=true
```

This is not a request to authenticate real authority. It is the closed,
mechanical presence invariant already frozen in `A-AUTHORITY-DISPOSITION`.

Bounded repair:

- extend record lifecycle validation so every mechanically identifiable offer,
  pending, accepted, or refused handoff phase requires non-empty
  `source_authority`;
- at minimum, reject a record carrying `handoff_offered_to` or
  `handoff_accepted_by` without `source_authority`;
- add direct `validate_record` negatives and re-entry transition negatives for
  pending, V3/V4 accepted, generic completed, and refused shapes;
- retain the current claim ceiling: field presence/text is an assertion, not
  proof of genuine authority.

### M2 — the promised complete nested contract-shape gate is incomplete

**Blocking requirement:** `A-CONTRACT-SHAPE`.

The frozen requirement applies complete nested shape, exact event/source-state
totality, value types, unique identifiers, references, and result fields in
both conformance and development modes. The candidate specification repeats
that promise under `#machine-contract-shape`. Conformance digest locking is
correct, but explicit development mode accepts structurally malformed
contracts.

The following mutations all initialized successfully with
`V5Runtime(altered, verify_contract=False)` and returned development mode with
`verified: false`:

```python
altered['transition_rules']['human_response']['previous_action'] = 7
altered['transition_rules']['human_response']['undeclared_nested_key'] = 'x'
altered['requirement_trace'][0]['id'] = 7
altered['judgment_boundary']['runner_decides'] = [None]
altered['events'].append('undeclared_sixteenth_event')
altered['transition_rules']['undeclared_sixteenth_event'] = {
    'source': 'x', 'postcondition': 'y'
}
```

Observed output for each case:

```text
development_initialization=accepted mode=development verified=false
```

This does not inflate a development result into reviewed conformance, so
`A-RESULT-CLAIMS` passes. It does violate the separately frozen structural gate
and the required complete nested mutation test family.

Bounded repair:

- reject unknown and missing nested transition-rule keys and enforce non-empty
  string types for every declared nested value;
- require string identifiers in every trace entry and non-empty string arrays
  in both judgment-boundary lists;
- enforce the exact 15-event vocabulary and its total rule/state references in
  both modes, or otherwise reject any development contract the hard-coded
  runtime cannot execute safely;
- expand `test_contract_shape_mutation_matrix` with each reproduced mutation
  and adjacent missing/wrong-type/unknown-key cases.

### Closure and protected-release adversarial evidence

Direct replay produced:

```text
closed_matrix: non_reopen_rejections=14 expected=14
pending_handoff_stronger_release:
  blocked=[human_response, explicit_reopen, hidden_context_detected,
           pressure_detected, handoff_offered, execution_started,
           escalation_started, escalation_resolved, question_asked,
           light_step_completed]
```

For every rejection above, `state_advanced` was false and the supplied pending
or closed record remained authoritative. Authored exhaustive tests additionally
cover all absent pending-handoff and pending-escalation event pairs.

### Predecessor Management repair closure

| Prior concern | Candidate V3 result |
| --- | --- |
| Manufactured pending handoff/escalation ingress | Closed |
| Protected waiting-owner downgrade | Closed |
| Premature/contradictory handoff acceptance fields | Closed |
| Unchanged accepted authority-disposition text | Closed for transition-produced acceptance |
| Exact-repeat priority advancement | Closed |
| Development mode claiming reviewed verification | Closed |
| Incomplete nested contract shape | **Not fully closed; M2** |
| Authority evidence through re-entry | **Residual adjacent gap; M1** |
| Stable/public promotion separation | Closed |

### Accepted V3 oracle result

Accepted V3 is correct and sufficient for this bounded kernel.

- `record-floor.md#timing-rule` and
  `route-action-table.md#event-and-postcondition-rules` provide a coherent
  consume/release model.
- `route-action-table.md#no-downgrade-rules` and
  `route-action-table.md#rejection-behavior` preserve protected and last-valid
  authority.
- `boundary-examples.md#v3-execution-exit-with-receiver-acceptance`,
  `#generic-handoff-completion`, and `#refused-or-incomplete-handoff` provide
  sufficient authority-disposition anchors.
- `preserve_only` is not released by time, polling, or re-entry. The phrase
  “does not answer” in the refusal example is coherently executable only as a
  caller-asserted `receiver_refused_or_incomplete` determination, not as an
  automatic timeout; candidate V3 makes that boundary explicit.
- Open route predicates, semantic meaningfulness, evidence adequacy, real
  identity, and real authority remain runner judgments by design.

No exact V3 contradiction and no genuine V3 requirement omitted from the
acceptance oracle was found. Therefore neither
`specification_reopen_required` nor `closure_oracle_reopen_required` applies.

### Non-blocking observations

- Real receiver authentication, authority verification, event provenance,
  persistence, crash recovery, concurrent writers, downstream API behavior,
  and deployment safety remain out of scope under `A-JUDGMENT-BOUNDARY`.
- The accepted V3 source still describes a non-installed normative pocket; the
  executable candidate remains basin-local.
- Public wording, stable installation, selector changes, protocol derivation,
  and repository status updates require separate governance and are not
  inferred from this verdict.

### Exact bounded repair sequence

1. Enforce `source_authority` at static validation for all mechanically
   identifiable handoff phases and add re-entry lifecycle negatives.
2. Complete nested development-contract shape/type/totality validation and its
   mutation matrix.
3. Rerun the 8 acceptance, 66 candidate, and 98 repository checks plus the
   exact M1/M2 probes.
4. Freeze a successor without modifying candidate V3, the acceptance oracle,
   accepted V3 source, predecessor, graph, index, or fingerprint.
5. Revalidate only the affected Management, Engineering, and Research paths
   before any integration decision.

### Observed effects

- what was checked:
  - every frozen identity; all 22 requirements; accepted V3 sufficiency;
    closure; handoff/escalation authorization and ingress; receiver and
    authority continuity; terminal execution; rejection; claim identity;
    nested contract validation; trace resolution; promotion separation.
- how it was checked:
  - direct source-to-contract-to-code inspection, SHA-256 and canonical digest
    verification, 172 existing checks, and focused adversarial probes.
- observed effect on coherence:
  - candidate V3 closes the major V2 lifecycle and audit defects, but one
    authority invariant is producer-only rather than record-global and one
    advertised structural gate remains partial.
- observed effect on returnability:
  - ordinary re-entry and rejection are strong; handoff re-entry is not yet
    self-explaining when `source_authority` is absent.
- observed fit or mismatch:
  - the normative oracle fits the bounded kernel; both mismatches are local to
    candidate runtime/test enforcement and map to frozen requirements.
- returnability result:
  - `surface-sufficient-after-bounded-repair`.
- validation polarity:
  - `mixed-positive`.
- verdict:
  - `accept_after_bounded_repair`.
- suggested continuation:
  - synthesize all independent V3 reports, make one bounded successor repair
    if M1/M2 survive synthesis, and do not integrate or promote before the
    successor passes the frozen gate.
- spark recommendation:
  - none; remain in the current implementation basin and frozen acceptance
    lineage.

## Consensus notes

- arguments for acceptance after repair:
  - all 23 frozen hashes and canonical identity match;
  - accepted V3 is coherent and sufficient;
  - 172 authored/repository checks pass;
  - closed, protected-release, lifecycle-ingress, receiver-label,
    non-idempotence, rejection-authority, and result-claim gates are strong;
  - both findings map exactly to pre-frozen requirements and have small local
    repairs;
  - no public or stable scope expansion occurred.
- arguments against immediate acceptance:
  - an authorityless pending handoff can be accepted and close the source;
  - an authorityless accepted V3 handoff can enter terminal execution;
  - malformed nested contracts initialize in the mode where complete shape
    validation is explicitly required;
  - current tests assert neither failure.
- consensus reached:
  - none; this is one independent targeted Management validation for later
    synthesis.

## Activity trace

- actor:
  - management-steward.
- purpose:
  - independent Management review of frozen candidate V3 against accepted V3
    and all 22 frozen acceptance requirements.
- local basin:
  - `2026-08-15-V5ExecutableImplementationCandidate`.
- entry surface:
  - `artifact-v5-executable-runtime-candidate-v3-freeze.md`.
- candidate mutation:
  - none.
- acceptance/normative/predecessor/graph/index/fingerprint mutation:
  - none.
- same-round V3 targeted reports read:
  - none.
- assigned report modified:
  - `validation-v5-executable-runtime-candidate-v3-targeted-management-steward.md` only.
- result:
  - accepted V3 oracle is sufficient; candidate V3 requires bounded authority
    re-entry and nested contract-shape repairs before executable acceptance.
