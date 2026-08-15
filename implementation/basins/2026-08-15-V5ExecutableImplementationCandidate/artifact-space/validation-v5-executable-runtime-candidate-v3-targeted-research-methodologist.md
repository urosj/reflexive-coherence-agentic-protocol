# Validation: V5 Executable Runtime Candidate V3 — Targeted Research Revalidation

**Agent:** Research Methodologist  
**Actor slug:** `research-methodologist`  
**Date:** 2026-08-15  
**Status:** Complete  
**Aspect:** Validation  
**Scope:** Independent Research-lens admission test of frozen candidate V3 against the accepted V3 source and all 22 pre-frozen acceptance requirements  
**Depends on:** `artifact-v5-executable-runtime-candidate-v3-freeze.md`, `artifact-v5-executable-runtime-candidate-v3-acceptance-contract.md`, `implementation-v5-executable-runtime-candidate-v3-codex.md`, `interpretation-v5-executable-runtime-candidate-v3-freeze-readiness-codex.md`, `validation-v5-executable-runtime-candidate-v3-local-gate-codex.md`, `validation-v5-executable-runtime-successor-v2-targeted-research-methodologist.md`

## Purpose

Determine whether the accepted seven-file V3 source is a coherent,
determinate, and falsifiable oracle for the bounded record/transition kernel,
and whether frozen candidate V3 fully implements every one of the 22 closed
acceptance requirements. This review treats an unmapped improvement as
non-blocking and admits a blocker only when it names a frozen requirement,
repository regression, or exact contradiction in V3.

## Frozen review object

All hashes in
`artifact-v5-executable-runtime-candidate-v3-freeze.md` match the observed
files. No drift was found in candidate V3, the pre-candidate acceptance
oracle, the accepted V3 source, or frozen candidate V2.

| Frozen group | Files checked | Result |
| --- | ---: | --- |
| candidate V3 | 7 | all exact |
| acceptance oracle | 2 | all exact |
| accepted V3 source at `39927d6` | 7 | all exact |
| candidate V2 predecessor | 7 | all exact |

The canonical parsed candidate contract digest is
`21897c29d443563e8d0f61212640800e942b41a36c4dbf031b052440000ed9e0`,
matching the freeze and `EXPECTED_CONTRACT_SHA256`. The acceptance JSON hash
is
`35619c79680973560066c73e801c2b497eaf8bcb2d24a766e867dfe0c8990f74`.

## Validation stance

- primary Research axis: `Scale`;
- secondary axis: `Boundary`;
- adjacent axis: `Phase`;
- independence boundary:
  - the predecessor Research report, freeze, acceptance artifact and JSON,
    local implementation/readiness/gate artifacts, all seven normative files,
    and the complete candidate specification, contract, runtime, fixtures,
    and tests were read;
  - no same-round candidate V3 validation report was read;
  - no frozen candidate, normative, acceptance, graph, index, or fingerprint
    file was modified.

## INTENT

- tension:
  - close the known V2 defects without allowing a passing authored suite to
    substitute for transition-class completeness, a falsifiable contract
    shape, or a real requirement trace.
- success condition:
  - every accepted V3 example is represented exactly;
  - every closed pair and state/event complement is enforced;
  - every authorized event remains satisfiable for adjacent valid record
    subclasses;
  - all 22 requirements are implemented and negatively falsifiable;
  - open event truth, route meaning, authority, and evidence judgment remain
    outside the kernel.

## BOUNDARY

The review does not require authentication, persistence, deployment,
concurrency, autonomous routing, semantic evidence judgment, or real receiver
authority. Named events remain caller assertions. Contract acceptance remains
distinct from event truth. These are deliberate claim boundaries, not missing
candidate features.

## Methods and reproducible evidence

- re-derived the mechanically decidable floor, compatibility, timing,
  handoff, escalation, preservation, closure, redirect, precedence,
  execution-exit, and rejection rules from all seven accepted V3 files;
- compared the 22 acceptance rules with the candidate contract, runtime
  branches, and named positive/negative tests;
- ran the pre-candidate oracle self-check: 8/8 passed;
- ran the frozen candidate suite: 66/66 passed;
- ran repository implementation regressions: 98/98 passed;
- mechanically extracted every concrete full-record YAML example from the V3
  source and compared canonical multisets: 27 source records equal all 27
  JSON fixtures exactly; the separate six-null-field floor schema was
  correctly excluded as a schema block rather than an example;
- exhaustively checked all 70 route/action pairs: 27 accepted and 43 rejected
  exactly as declared;
- exhaustively checked all 28 action/owner pairs: 9 accepted and 19 rejected
  exactly as declared;
- mutated every example at the closed record boundary:
  - 162/162 required-field removals rejected;
  - 218/218 present-field empty-string mutations rejected;
  - 218/218 present-field wrong-type mutations rejected;
  - 27/27 unknown-field mutations rejected;
- independently exercised all 94 absent source-state/event pairs: every case
  rejected with `state_advanced: false`, unchanged authority, retained raw
  candidate, and `event_not_authorized`;
- replayed the direct V2 residuals for premature acceptance evidence,
  receiver-label contradiction, unchanged priority records, development
  identity, and rejection authority;
- adversarially combined accepted-handoff history with priority, redirect,
  closure, and reopening events rather than relying on the one direct V4
  execution-ready representative in the authored matrix;
- mutated nested contract sections in explicit development mode, where
  `A-CONTRACT-SHAPE` still requires shape validation;
- compared every frozen acceptance source list with its candidate trace row
  and inspected the resolver's source, runtime-rule, and test-name checks.

## V3 and closure-oracle decision

**Accepted V3 is internally coherent, sufficiently determinate, and
falsifiable for the bounded record-and-transition kernel. The 22-requirement
closure oracle contains the requirements needed to classify the findings
below. Neither `specification_reopen_required` nor
`closure_oracle_reopen_required` is warranted.**

The apparent silence/incomplete-handoff seam remains resolved at the claim
boundary: `receiver_refused_or_incomplete` is an explicit caller assertion;
silence, time, polling, and re-entry do not fire an event. Likewise, changed
open text is mechanically observable while meaningfulness and truth remain
runner judgment.

The current defects are candidate implementation and evidence defects. They
can be repaired without changing V3 identity, the event vocabulary, the
nine-class matrix, or the acceptance JSON.

## Requirement result summary

The field floor, closed pairs, ordinary action consumption, offer/acceptance/
refusal happy paths, escalation, preservation, direct closure/reopening,
terminal execution, rejection authority, strict JSON, result claims, and
judgment boundary all hold on their direct paths. Three bounded requirement
groups do not hold completely:

| Frozen requirement group | Result | Reason |
| --- | --- | --- |
| `A-HANDOFF-PHASE-EVIDENCE`, `A-SOURCE-STATE-AUTHORIZATION`, `A-CLOSURE-REOPEN-REDIRECT`, `A-PRIORITY-POSTCONDITIONS` | fail on adjacent valid subclasses | retained, historically valid acceptance evidence makes authorized priority/reopen transitions unsatisfiable |
| `A-CONTRACT-SHAPE` | fail | malformed nested development contracts pass initialization |
| `A-REQUIREMENT-TRACE` | fail | the trace resolves named tokens but omits frozen source/rule-to-test associations and its verifier can false-resolve unrelated tokens |

## Reproducible candidate blockers

### 1. Valid acceptance history blocks authorized priority and reopening paths

Candidate V3 combines two rules too strongly:

1. `_check_candidate_lifecycle_ingress` correctly prevents any event other
   than `receiver_accepted` from introducing or changing
   `handoff_accepted_by`;
2. `_check_record_lifecycle_shape` additionally permits that field only while
   the candidate remains an accepted V3/V4 execution record or a generic
   closed completion.

The second rule is stronger than the frozen acceptance requirement. V3 and
`A-HANDOFF-PHASE-EVIDENCE` forbid acceptance evidence in pending/refused
records and forbid its introduction or change outside receiver acceptance;
they do not forbid unchanged, historically valid evidence in a later record.
The stronger record-only whitelist makes frozen authorized paths impossible:

| Previous fixture | Event and candidate | Drop historical `handoff_accepted_by` | Retain it unchanged |
| --- | --- | --- | --- |
| `boundary_v3_handoff_accepted` | `hidden_context_detected` -> `boundary_hidden_context` | rejected: `invalid_handoff_phase_evidence` | rejected: `invalid_handoff_phase_evidence` |
| `boundary_v3_handoff_accepted` | `pressure_detected` -> `boundary_sponsor_pressure` | rejected: `invalid_handoff_phase_evidence` | rejected: `invalid_handoff_phase_evidence` |
| `boundary_generic_handoff_completed` | `explicit_reopen` -> `boundary_explicitly_reopened` | rejected: `invalid_handoff_phase_evidence` | rejected: `invalid_handoff_phase_evidence` |

The first previous record is a normative example, conforms, and classifies as
`execution_ready`; the frozen matrix authorizes both priority events from that
class. Their exact required postconditions change the route, so there is no
candidate that both satisfies the priority postcondition and the current
acceptance-field whitelist. The completed generic handoff is a conforming
`closed` record; the frozen closed class authorizes `explicit_reopen`, yet the
same two-sided trap prevents the ordinary reopened example.

This is not a request to authenticate acceptance or infer history. The runtime
already receives the last authoritative record. It only needs to distinguish
forbidden introduction/change from unchanged historical retention.

Classification: bounded implementation and missing adjacent-matrix tests,
mapped to `A-HANDOFF-PHASE-EVIDENCE`, `A-SOURCE-STATE-AUTHORIZATION`,
`A-CLOSURE-REOPEN-REDIRECT`, and `A-PRIORITY-POSTCONDITIONS`.

### 2. The claimed complete nested shape gate accepts malformed contracts

`A-CONTRACT-SHAPE` applies in both conformance and explicit development mode.
Conformance digest locking protects the reviewed bytes, but it does not make
development-mode shape acceptance correct. Each of these independent
mutations passed `V5Runtime(mutated, verify_contract=False)`:

- remove the declared `previous_action` member from the `question_asked`
  transition rule;
- add an unrecognized nested member to that transition rule;
- replace a trace `id` with integer `7`;
- replace `judgment_boundary.runner_decides` with `[7]`;
- duplicate a judgment-boundary item;
- replace `action_events.ask_one` with `redirected`, thereby losing
  `question_asked` from the priority/action event partition;
- overlap the required and triggered field lists.

These are shape and referential-integrity mutations, not experimental changes
to open policy. Several can leave declared metadata inconsistent with runtime
dispatch while still producing a development runtime. The authored mutation
test checks twelve useful missing/duplicate cases but does not cover these
adjacent nested failures.

Classification: bounded runtime/negative-oracle defect mapped to
`A-CONTRACT-SHAPE`.

### 3. The requirement trace is resolvable but not complete

Every trace row has an acceptance id, at least one resolving source, runtime
tokens, and existing test names. That closes the V2 broken-anchor defect, but
it does not support the stronger frozen claim of a complete
requirement-to-source-to-runtime-to-test trace.

Across eleven normative requirement rows, 13 source associations present in
the frozen acceptance JSON are absent from the candidate trace:

- `A-RECORD-FLOOR` omits `record-floor.md#field-rules` and
  `record-floor.md#triggered-value-rule`;
- `A-CANDIDATE-HANDOFF-INGRESS` omits the no-downgrade and generic-completion
  anchors;
- `A-CANDIDATE-ESCALATION-INGRESS`, `A-PENDING-OWNER-INVARIANT`,
  `A-HANDOFF-PHASE-EVIDENCE`, `A-QUESTION-CONSUMPTION`,
  `A-HANDOFF-POSTCONDITIONS`, `A-ESCALATION-POSTCONDITIONS`,
  `A-CLOSURE-REOPEN-REDIRECT`, `A-EXECUTION-TERMINAL`, and
  `A-NO-IDEMPOTENT-ADVANCE` each omit at least one frozen normative anchor.

The omission is material in the first row: its named negative tests cover
global fields and pairs but do not name the existing triggered-field type,
empty, enum, or unknown-field tests that establish the omitted clauses.

The resolver also splits a runtime rule on `.` and accepts it when each token
appears anywhere in either runtime or contract text. It does not establish
that `TransitionResult.to_dict`, for example, is the named method relation, or
that a named branch implements the traced requirement. This is a
false-positive-capable token-presence test, not structural rule resolution.

Candidate-local source replacements for the acceptance oracle's V2-local
anchors are appropriate; the defect is the unrecorded normative associations
and incomplete rule/test evidence, not the path update from candidate V2 to
candidate V3.

Classification: bounded contract/test/evidence defect mapped to
`A-REQUIREMENT-TRACE`.

## Falsifiability and claim discipline

Candidate V3 is otherwise strongly falsifiable:

- all closed compatibility complements and all 94 unauthorized source/event
  pairs have explicit negative consequences;
- all direct V2 behavioral counterexamples are closed;
- every rejection probe retained raw input and prior authority without
  advancement;
- canonical and altered development identity are distinct from reviewed
  conformance;
- exact fixture parity proves faithful transcription at the example scale.

The evidence remains local engineered verification. The 66 candidate tests do
not establish real event truth, semantic route correctness, generalized
safety, empirical usability, or deployment readiness. The 98 repository tests
establish no detected regression in existing implementation tooling, not V5
validity. This report is one independent same-repository role judgment, not an
empirical field study.

## Required bounded repair

No change to accepted V3 or the frozen acceptance oracle is required. A
candidate-local successor repair should:

1. Repair acceptance-evidence phase handling:
   - continue rejecting `handoff_accepted_by` in pending and refused results;
   - continue allowing only `receiver_accepted` to introduce or change it;
   - allow unchanged, historically valid acceptance evidence to survive later
     authorized priority, redirect, closure, or reopen records without making
     `validate_record` claim authenticated history;
   - add accepted V3 and V4 execution-ready subclasses to every authorized
     priority-event matrix, and add generic completed-handoff closure to the
     reopening matrix.
2. Complete `_validate_contract_shape`:
   - define and enforce the exact allowed/required nested keys for each
     transition-rule variant;
   - require trace ids and judgment-boundary entries to be unique non-empty
     strings;
   - require required and triggered fields to be disjoint;
   - require the priority/action event partition to cover every declared event
     without an undeclared loss or overlap;
   - add the seven mutations above to the negative matrix.
3. Complete the 22-row trace:
   - carry every frozen normative source association, with explicit
     candidate-local replacements only for implementation-local V2 anchors;
   - name positive and negative tests for each material clause, including the
     adjacent acceptance-history paths above;
   - resolve runtime classes, methods, and named contract branches
     structurally rather than by unrelated token presence.
4. Freeze successor hashes and rerun focused Research and Engineering checks
   before integration or promotion.

These repairs stay inside the frozen kernel. They add no routing judgment,
event authentication, persistence, integration, or deployment behavior.

## VALIDATION

- what was checked:
  - frozen identity; V3 and closure-oracle correctness; all 22 requirements;
    example fidelity; pair and mutation completeness; state/event
    authorization; lifecycle phase evidence; priority and reopening paths;
    nested contract shape; trace completeness; rejection authority;
    falsifiability; and claim ceiling.
- how it was checked:
  - complete source/candidate inspection, hash and canonical-digest checks,
    8 acceptance tests, 66 candidate tests, 98 regressions, exact 27-record
    source/fixture comparison, exhaustive 70 and 28 pair matrices, 625
    record mutations, 94 unauthorized transition probes, nested-contract
    mutations, trace-set comparison, and adjacent acceptance-history probes.
- observed effect on coherence:
  - V3 and the frozen closure oracle remain coherent; candidate V3 closes the
    direct V2 defects but overconstrains historical acceptance evidence and
    overstates nested-shape and trace completeness.
- observed effect on returnability:
  - ordinary rejection and authority retention are strong, but a completed
    handoff cannot ordinarily reopen and an accepted execution handoff cannot
    take required hidden-context or pressure exits, creating non-returnable
    valid states.
- observed fit or mismatch:
  - the runtime fits the bounded mechanical claim and preserves open judgment;
    the residuals are exact candidate implementation/evidence mismatches, not
    requests for wider functionality.
- returnability result: mixed
- validation polarity: mixed
- verdict: `accept_after_bounded_repair`

## What this validation does not establish

- agreement by the other four same-round lenses or a five-lens synthesis;
- real event truth, receiver identity, authority, or semantic meaningfulness;
- correct natural-language route choice or evidence adequacy;
- persistence, authentication, concurrency, deployment, or integration;
- stable implementation promotion, derivation of `protocols/v5`, or public
  repository-surface readiness;
- generalized usability, safety, or empirical effectiveness.

## Consensus notes

- arguments for continuation:
  - V3 and the closure oracle are sufficient and unchanged;
  - 172 authored checks and all independent closed-pair/rejection probes pass;
  - exact source/fixture parity and the open-judgment boundary hold;
  - every blocker is reproducible, requirement-mapped, and candidate-local.
- arguments against accepting candidate V3 as-is:
  - legitimate acceptance history makes frozen priority and reopening paths
    unsatisfiable;
  - malformed nested contracts pass the claimed shape gate;
  - the 22-row trace resolves but does not completely substantiate its source,
    runtime, and test associations.
- consensus reached:
  - none; this is one independent Research Methodologist judgment.
- suggested continuation:
  - apply the bounded successor repair, freeze it separately, and recheck the
    lifecycle adjacency, contract mutation, and trace closure before any
    implementation integration or protocol promotion.
