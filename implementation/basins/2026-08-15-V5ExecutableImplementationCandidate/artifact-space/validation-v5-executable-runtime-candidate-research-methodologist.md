# Validation: V5 Executable Runtime Candidate — Research Methodologist

**Agent:** Research Methodologist  
**Actor slug:** `research-methodologist`  
**Date:** 2026-08-15  
**Status:** Complete  
**Aspect:** Validation  
**Scope:** Independent Research validation of the frozen V5 executable candidate and its accepted V3 oracle  
**Depends on:** `implementation-v5-executable-runtime-candidate-codex.md`, `artifact-v5-executable-runtime-candidate-freeze.md`

## Purpose

Determine independently whether the accepted seven-file V3 specification is a
coherent, determinate, and falsifiable oracle for the proposed executable
record/transition kernel, and whether the frozen contract, runtime, fixtures,
and tests fully implement that mechanically decidable scope without claiming
to automate open placement judgment.

This validation treats a green author-side suite as evidence to inspect, not as
proof of completeness. The requirements below were re-derived from all seven
accepted V3 files before the contract and code were evaluated.

## Frozen targets

All fourteen observed SHA-256 values match the freeze artifact.

### Executable candidate

| File | Observed SHA-256 | Freeze match |
| --- | --- | --- |
| `candidate/implementation/specifications/v5-executable-runtime.md` | `848f0f0de42109d2f8401bd3ec6109cb51ddbc1c15ba5d7d6cbd7a9df7fcc560` | Yes |
| `candidate/implementation/src/v5_contract.json` | `e1759f37834219829bfd80301f7d22de7bc1895bb5b99594a53a739a05b998f2` | Yes |
| `candidate/implementation/src/v5_runtime.py` | `12f917b3602886ead49de0019cecc46ccd8a82b706f8f7dc7197e37f62fe7b3c` | Yes |
| `candidate/implementation/src/tests/fixtures/v5_records.json` | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` | Yes |
| `candidate/implementation/src/tests/test_v5_runtime.py` | `b466866adbe2e051072683677cae36cb4c6850d863242972d789d1d41fa4ffec` | Yes |
| `candidate/live-check/pre-question.json` | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` | Yes |
| `candidate/live-check/post-question.json` | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` | Yes |

### Accepted V3 normative source

| File | Observed SHA-256 | Freeze match |
| --- | --- | --- |
| `README.md` | `d80400e8bd07d346f07583ca426ebc1e8a4a08f891fe14c1bdea5b6e6dd0b9a3` | Yes |
| `runner-card.md` | `a1013829bf08abc8867d26fb7e5fe79f400bc357de937dc51e1647a967de6557` | Yes |
| `route-action-table.md` | `0b77aec92bdf2509b457643a95dedbd43c1310dc3420559786bbaf9b8b2aafd5` | Yes |
| `record-floor.md` | `93e4a2f2619400a5bb937185cf179981d280ef823770b73c977eab981584a250` | Yes |
| `boundary-examples.md` | `0125839e5b43dc7e27f4c1365452864922bb63ee9111c680e80e71d3c9c81548` | Yes |
| `promotion-evidence.md` | `471ac133eada068cc1fc66cd2eb1a564cc8259d16167a0d90e051a6098a0c26c` | Yes |
| `protocol-fingerprint.json` | `cab597af2d6efdaa40119a07deba4c4bab166ca68a62464fa678bc773044436e` | Yes |

`39927d6` resolves to commit
`39927d66fdad7abb1735e686f548fb46c1efaebf`, and the seven working-tree
source files have no diff from that commit. Candidate drift is therefore not a
confound in the results below.

## Validation stance

- primary axis: `Scale`;
- secondary axis: `Boundary`;
- adjacent axis: `Phase`;
- independence boundary:
  - all seven frozen V3 files, all seven frozen candidate/live-check files,
    and the freeze artifact were inspected;
  - requirements were reconstructed from V3 rather than inferred from
    `v5_contract.json`;
  - no same-round five-lens validation report was read;
  - candidate and normative files were not modified.

## Methods and observations

- read and cross-compared all seven accepted V3 surfaces;
- compared the V3 fingerprint's closed values and compatibility maps with
  `v5_contract.json`;
- traced those requirements through `v5_runtime.py` and the named tests;
- mechanically extracted the full-record YAML examples from
  `record-floor.md`, `runner-card.md`, and `boundary-examples.md` and compared
  their JSON-normalized multiset with `v5_records.json`;
- ran the 28 candidate tests: all passed;
- ran the repository implementation regression suite: 98 tests passed;
- exhaustively probed all 70 route/action combinations and all 28
  action/owner combinations:
  - all 27 declared route/action pairs were accepted;
  - all 43 absent route/action pairs were rejected;
  - all 9 declared action/owner pairs were accepted;
  - all 19 absent action/owner pairs were rejected;
- probed all 33 triggered fields with whitespace-only strings: all were
  rejected;
- constructed transition counterexamples outside the candidate suite.

Passing local tests and exhaustive closed-pair probes establish bounded
mechanical behavior. They do not establish empirical effectiveness,
generalized safety, genuine receiver authority, adequate evidence, or correct
natural-language route choice.

## Accepted V3 oracle assessment

### Internal coherence and determinacy

**Result: sufficient for the bounded record/transition kernel.**

The V3 source gives a consistent executable floor for:

- six globally required non-empty strings;
- 33 optional triggered non-empty strings;
- ten routes, seven actions, four owners, and five foreground axes;
- route/action and action/owner compatibility;
- rejection without normalization or state advance;
- single-question and single-light-step consumption;
- preservation and named release;
- handoff offer, acceptance, refusal/incompleteness, and source closure;
- escalation start and release;
- explicit closure and reopening;
- V3/V4 terminal execution exit;
- four precedence interrupts.

The route-selection predicates themselves remain intentionally open. Pressure,
enough direction, already-shaped work, route fit, meaningful preservation,
adequate evidence, actual acceptance, and qualified authority cannot be made
true merely by passing this validator. V3 is therefore a valid oracle for a
conformance kernel, not for an autonomous router or a complete conversational
runner.

The V3 README, promotion ledger, and fingerprint retain historical text saying
focused checks are pending or executable support is absent. Those statements
describe the frozen candidate's phase at authorship and are now stale as
current repository-status descriptions. They do not contradict the closed
record/transition rules and do not require a specification reopen here. They
must not be copied as current evidence or installation status during later
integration; the accepted closure interpretation and this implementation
round must supply the current phase record.

### Falsifiability

**Result: positive.**

The source makes the core negative invariants testable: a conforming record
can be distinguished from an invalid one; an allowed pair can be distinguished
from an absent pair; action consumption and terminality have observable
postconditions; rejected attempts expose raw input and retain the prior record.
The counterexamples below show that source-to-code drift is detectable rather
than interpretively hidden.

## Requirement-to-contract-to-code-to-test trace

| V3 requirement and source | Contract representation | Runtime enforcement | Candidate evidence | Result |
| --- | --- | --- | --- | --- |
| Six-field floor; non-empty strings; unknown-field rejection — `record-floor.md` §§ Global Floor, Field Rules, Triggered Value Rule | `required_fields`, `triggered_fields` | `validate_record` | global-field, triggered-type, unknown-field tests | Implemented; triggered empty-string coverage is absent from the committed suite, although an independent probe passed. |
| Closed routes, actions, owners, foreground axes — `route-action-table.md` §§ Closed enums and Foreground Axis; `record-floor.md` | `routes`, `actions`, `owners`, `foreground_axes` | `_check_enum` | fingerprint-alignment and invalid-enum tests | Implemented. |
| All route/action and action/owner pairs — `route-action-table.md` §§ compatibility | both compatibility maps | `validate_record` pair checks | declared-pair tests plus one negative example per map | Code is complete; candidate negative matrix coverage is incomplete. Independent exhaustive probes passed 43 and 19 rejections. |
| Preserve raw invalid input; diagnose; do not advance; retain authority — `route-action-table.md` § Rejection Behavior | judgment-boundary entry plus closed fields | `validate_record`, `transition`, `_reject_transition` | invalid-candidate and unanswered-repeat tests | Implemented for each call; durable authority across calls remains a caller responsibility because the runtime is functional and stateless. |
| Consume `ask_one`; same-route waiting; no silent repeat; new reason after response — `runner-card.md` § One Question Rule; `route-action-table.md` § Event And Postcondition Rules; `record-floor.md` § Timing Rule | `action_events.ask_one`, `question_asked`, `human_response` | `_check_action_event` | question-consumption and unanswered-repeat tests | Partial: a response can reauthorize `ask_one` while retaining the stale `state_summary`; the mechanically testable new-reason floor is not enforced. |
| Consume one `continue_light` step and require a fresh record — `route-action-table.md` § Event And Postcondition Rules | `light_step_completed` | `_require_changed_record` | light-step test | Implemented at the mechanical ceiling; semantic boundedness remains runner judgment. |
| `preserve_only` remains authoritative until a named release — `route-action-table.md` §§ Event And Postcondition Rules, No-Downgrade Rules | preserve action events and priority events | `_check_action_event`, `_check_priority_event` | human-response, preservation-change, handoff, escalation, closure tests | Partial: `human_response` is wrongly limited by owner, and a closed record can be displaced by non-reopen priority events. |
| Pending handoff may wait on human content **or human choice** — `runner-card.md` § Action Owner Before Waiting Or Handoff; `route-action-table.md` § Action Owner Compatibility | compatibility map permits both | `handoff_offered` hard-codes `waiting_for_human_content` | only waiting-owner path tested | Drift: a V3-valid `preserve_only` / `human_choice_needed` pending record is rejected. |
| Named receiver accepts the recorded offer before authority transfer — `runner-card.md` § Execution Exit; `route-action-table.md` §§ Event And Postcondition Rules, No-Downgrade Rules; `boundary-examples.md` §§ V3 Execution Exit, Generic Handoff Completion | receiver events and handoff fields are listed, but identity continuity is not represented | `_check_receiver_accepted` checks presence only | positive V3 and generic acceptance tests | Partial: `handoff_accepted_by` may name a different receiver from `handoff_offered_to` and still close or authorize execution. |
| Refused/incomplete handoff parks and retains source authority — `route-action-table.md` event table; `boundary-examples.md` § Refused Or Incomplete Handoff | refusal event | `_check_receiver_refused` | refusal test | Implemented at the closed postcondition floor; truth of refusal remains asserted by caller. |
| Escalation starts once, waits, and requires a named release source — `route-action-table.md` §§ Event And Postcondition Rules, No-Downgrade Rules; `boundary-examples.md` § Escalation Release | escalation events | escalation branches in `_check_action_event` | positive and missing-source tests | Implemented at the mechanical ceiling; adequacy of the authority remains open judgment. |
| Closure blocks continuation until explicit reopening and preserves the closed record — `runner-card.md` § Execution Exit/Stop Conditions; `route-action-table.md` §§ Action Meanings, Event And Postcondition Rules, No-Downgrade Rules; `boundary-examples.md` §§ Refusal Or Closure, Explicit Reopening | `closed -> explicit_reopen`; priority events separately global | `_check_priority_event`, `explicit_reopen` branch | ordinary closed/reopen path tested | Drift: `pressure_detected`, `hidden_context_detected`, or `redirected` bypasses the closed action without `explicit_reopen`. |
| `enter_execution` is terminal and permits no V5 successor — `runner-card.md` § Execution Exit; `route-action-table.md` § Event And Postcondition Rules | `execution_started` | `_execution_started` | terminal V4 test | Implemented for V3 and V4 routes. |
| Redirect, hidden-context, pressure, and closure precedence — `route-action-table.md` §§ Route Precedence, Event And Postcondition Rules; `boundary-examples.md` | `priority_events` | `_check_priority_event` | one positive case each and one bad pressure postcondition | Implemented except for the closed-state bypass above; negative postconditions are not systematically covered. |
| All normative record examples — `record-floor.md`, `runner-card.md`, `boundary-examples.md` | fixture file, not contract | `validate_record` | one aggregate conformance test | All 27 full record examples match the source exactly as a multiset and conform. Six YAML schema/key-list snippets were correctly excluded. Event and runner-behavior coverage is not equivalent to record conformance and remains partial. |
| Preserve judgment and claim boundary — all seven V3 files, especially `README.md` § Normative Status and `promotion-evidence.md` | `judgment_boundary` | no natural-language classifier/router exists | non-goals plus source lock | Preserved. No false mechanization was found. |

## Reproducible specification-versus-implementation defects

The following probes used conforming frozen fixtures with only the stated
bounded change.

### 1. V3-valid pending-handoff owner is rejected

From `boundary_handoff_offer`, the candidate pending record used:

```text
execution_route: handoff_only
next_allowed_action: preserve_only
action_owner: human_choice_needed
```

The record conforms to both compatibility tables and to `runner-card.md`,
which explicitly permits `waiting_for_human_content` **or**
`human_choice_needed` as appropriate. `handoff_offered` rejected it with
`invalid_event_postcondition` because the implementation hard-codes only the
first owner.

Classification: implementation specification and code are narrower than V3.

### 2. A different receiver can complete an offer

Starting from the generic pending-handoff fixture, changing only
`handoff_accepted_by` from the offered receiver to `different receiver` was
accepted with no diagnostic and closed the source session.

Presence of an acceptance string is not identity continuity. Exact string
continuity is mechanically decidable even though genuine acceptance and
authorization remain open assertions.

Classification: missing contract/code invariant and missing negative test.

### 3. `ask_one` can be reauthorized with a stale reason

Starting from the question-waiting fixture, a `human_response` candidate
changed `mode`, action, and owner but retained the old `state_summary` and set
`next_allowed_action: ask_one`. The transition was accepted with no
diagnostic.

V3 requires a new bounded reason to be recorded in `state_summary`. The
runtime cannot judge the semantic adequacy of prose, but it can reject an
unchanged prior summary when `ask_one` is reauthorized.

Classification: missing mechanically decidable floor and negative test.

### 4. Closed authority can be displaced without reopening

From the frozen refusal/closure record, `pressure_detected` plus the frozen
sponsor-pressure record was accepted with no diagnostic. The same dispatch
shape permits other priority events to bypass the closed action.

V3 defines `closed` as stop-until-explicit-reopen and says reopening creates a
new record without mutating the closed one. A precedence interrupt can stop
forward motion before closure, but it cannot itself reopen a closed session.

Classification: implementation specification and priority dispatch are
broader than V3.

### 5. A named human response is rejected for one valid preserve owner

A conforming `preserve_only` record with
`action_owner: session_close_or_record` rejected `human_response` with
`invalid_release_source`. V3 names human response as a release event for
`preserve_only`; action ownership states who acts next, not whether an external
human event is allowed to arrive.

Classification: code is narrower than V3 and inconsistent with the contract's
unqualified `preserve_only -> human_response` mapping.

## Contract completeness

`v5_contract.json` exactly reproduces the fingerprint's closed record values,
field lists, and compatibility maps. It does **not** reproduce the full closed
transition contract: it records event vocabulary and action/event
authorization, while postconditions and evidence requirements exist only in
the candidate Markdown and hard-coded branches.

That split is permitted by the freeze's “contract representation or explicit
code rule” definition, but the present artifact does not yet supply full
requirement-level traceability. File hashes prove source identity; they do not
show which source sentence each event branch implements, and they cannot make
the five counterexamples above visible to the ordinary source-lock test.

## Evidence and claim discipline

- The 28 passing candidate tests are local engineered verification, not
  independent empirical conformance evidence.
- The 98 passing repository tests establish no detected regression in the
  existing implementation suite; they do not validate V5 semantics.
- This report is an independent same-repository role-lens decision, not an
  independently governed deployment observation.
- The exact 27-record source/fixture match establishes transcription accuracy,
  not transition completeness or human learnability.
- The code correctly refuses to choose routes, infer pressure, assess evidence,
  or certify authority. No open judgment was falsely mechanized.
- Evidence-label governance in `promotion-evidence.md`, public wording, and
  repository installation are outside this record/transition kernel. The
  candidate must continue to be described as a conformance-support kernel,
  not as a complete autonomous V5 runner or mature safety mechanism.

## Required bounded repair

No V3 specification reopen is required. A successor executable candidate
should make only these traceable repairs:

1. In the candidate implementation specification and
   `V5Runtime._check_action_event`, permit both
   `waiting_for_human_content` and `human_choice_needed` after
   `handoff_offered`, matching `runner-card.md` § Action Owner Before Waiting
   Or Handoff. Add positive tests for both owners on generic and V3/V4 handoff
   routes.
2. In `_check_receiver_accepted`, require
   `candidate.handoff_accepted_by == previous.handoff_offered_to`; reject a
   mismatch without state advance. Where a pre-offer record already names
   `handoff_offered_to`, require the pending record to preserve that identity.
   Add mismatch tests for both generic closure and V3/V4 execution entry.
3. On `human_response`, allow release from every conforming `preserve_only`
   owner. When the resulting action is `ask_one`, require at minimum a changed
   `state_summary`; leave the semantic quality and distinctness of that reason
   to the runner. Add stale-summary rejection and changed-reason acceptance
   tests.
4. Before priority-event dispatch, preserve `closed` authority: only
   `explicit_reopen` may create a non-closed successor. Reject pressure,
   hidden-context, or redirect transitions from closed unless the caller uses
   the explicit reopening event and a fresh record. Test every priority event
   against a closed predecessor.
5. Add a requirement matrix, in `v5_contract.json` or the implementation
   specification, mapping each event/postcondition invariant to the exact V3
   file and section, runtime rule, and test. Extend the suite over all absent
   compatibility pairs, all 33 empty triggered-field cases, and the negative
   postconditions above. The current independent exhaustive probes can be
   translated directly into deterministic tests.
6. Freeze the repaired candidate with new hashes and rerun targeted Research,
   Engineering, and UX checks. Do not alter the frozen V3 source unless a
   later integration pass separately refreshes its historical status/evidence
   metadata.

These repairs are local to the candidate event contract, runtime, tests, and
trace documentation. They do not change V5's identity, route model, record
floor, open-judgment boundary, or seven-file normative source.

## VALIDATION

- what was checked:
  - frozen identity; V3 oracle coherence; full closed record contract;
    event/postcondition fidelity; normative fixtures; negative invariants;
    rejection authority; executable coverage; evidence classification; and
    the open-judgment boundary.
- how it was checked:
  - independent seven-file requirement derivation, hash and commit checks,
    source/fixture multiset comparison, source-to-contract-to-code-to-test
    tracing, 28 candidate tests, 98 repository regression tests, exhaustive
    compatibility probes, triggered-empty probes, and focused adversarial
    transition probes.
- observed effect on coherence:
  - V3 supplies a coherent bounded oracle, and most record/transition behavior
    is implemented; five reproducible event-boundary drifts prevent a full
    mechanical-conformance claim for the frozen executable candidate.
- observed effect on returnability:
  - rejection paths generally retain the authoritative record and raw input,
    but closed-state bypass and receiver-identity discontinuity can move
    authority contrary to the V3 returnability contract.
- observed fit or mismatch:
  - the record validator, enum maps, compatibility logic, terminal execution
    exit, fixtures, and judgment ceiling fit; handoff ownership, receiver
    identity, repeat-question reason, closed precedence, human-response release,
    and requirement-level traceability need bounded repair.
- returnability result: mixed
- validation polarity: mixed
- verdict: `accept_after_bounded_repair`

## What this validation does not establish

- acceptance by the other four lenses or a five-lens synthesis;
- correctness of open route or pressure judgments;
- genuine receiver acceptance or qualified authority;
- live usability, generalized safety, or empirical effectiveness;
- a persistent state store or end-to-end workflow integration;
- stable installation, protocol-pocket derivation, public wording, or
  promotion readiness.

## Consensus notes

- arguments for continuation:
  - the normative oracle is coherent within the declared kernel scope;
  - hashes, closed values, compatibility maps, and all 27 full record examples
    are exact;
  - the implementation preserves the open-judgment and claim ceilings;
  - the observed defects are local, reproducible, and repairable without V3
    redesign.
- arguments against accepting the frozen candidate as-is:
  - it rejects one V3-valid handoff waiting state;
  - it can transfer/close on a receiver-name mismatch;
  - it can reauthorize a question without a new recorded reason;
  - it can displace a closed record without explicit reopening;
  - it rejects one source-permitted human-response release;
  - its suite and trace surface do not expose these gaps.
- consensus reached:
  - none; this is one independent Research Methodologist judgment.
- suggested continuation:
  - perform the bounded successor repair above, freeze it, and conduct focused
    revalidation before any implementation acceptance or integration move.
