# V5 Executable Runtime Candidate Specification

**Status:** basin-local successor implementation candidate
**Version:** `0.2.0-candidate`
**Date:** 2026-08-15
**Normative predecessor:** accepted V5 V3 protocol specification in commit
`39927d6`

## Purpose

Define the repaired executable support layer for V5 without turning open
placement judgment into hidden automation. The runtime checks records,
state-aware event authorization, declared postconditions, authority-preserving
rejection, and reviewed-contract identity. A human or agent runner still
decides what the content means, whether a named event occurred, and which open
route predicate is live.

## Candidate inventory

```text
candidate-v2/implementation/
├── specifications/v5-executable-runtime.md
└── src/
    ├── v5_contract.json
    ├── v5_runtime.py
    └── tests/
        ├── fixtures/v5_records.json
        └── test_v5_runtime.py
```

The layout mirrors possible later destinations under
`implementation/specifications/` and `implementation/src/`. Nothing in this
basin is installed there yet.

## Source lock

`v5_contract.json` records:

- predecessor commit `39927d6`;
- repository-relative V3 source directory;
- SHA-256 for all seven accepted source files;
- the six-field global floor;
- all 33 triggered fields;
- route, action, owner, and foreground-axis enums;
- route/action and action/owner compatibility;
- the event vocabulary and a source-linked rule for every event;
- protected-state event matrices for closure, pending handoff, and pending
  escalation;
- a requirement-to-runtime-to-test trace.

Tests fail if the accepted source hashes or the fingerprint's closed contract
drift. A changed normative source therefore requires an explicit new contract
and review; it cannot enter through silent implementation adaptation.

The conformance runtime also embeds the canonical JSON SHA-256 of the reviewed
contract:

```text
bfa8710b9b16575c57e558272e2853d51e66977d71f378e3b4526f4453323c9b
```

An altered contract is rejected in conformance mode. Callers may opt into an
explicit development-contract mode, whose results carry `verified: false` and
cannot be represented as reviewed V3 conformance.

## Public library operations

### `validate_record(raw_record)`

Input:

- any JSON-compatible value.

Checks:

- record root is an object;
- every global field is present;
- global and present triggered values are literal non-empty strings;
- unknown top-level fields are absent;
- closed enum values are declared;
- route/action and action/owner pairs are compatible.

Output:

- `valid`;
- the unchanged conforming `record`, or `null`;
- the unchanged `raw_input` when rejected;
- deterministic diagnostics containing field, value, rule, and message;
- reviewed or development contract identity.

The operation never trims, coerces, normalizes, fills, or mutates a record.

### `transition(last_valid_record, event, candidate_record=None)`

Input:

- the authoritative conforming V5 record;
- one declared event;
- a conforming candidate record, except for terminal `execution_started`.

Output:

- whether the declared record/postcondition contract was accepted, exposed as
  `contract_accepted`;
- `event_assertion_verified: false`, because event truth remains caller
  asserted;
- whether V5 state advanced;
- whether V5 became terminal;
- the authoritative V5 record after the attempt;
- the historical source record after terminal execution entry;
- rejected raw input and diagnostics when the attempt fails;
- contract id, canonical digest, verification status, and mode.

On rejection, `state_advanced` is false and the previous record remains
authoritative. The runtime is functional: it returns copies and does not mutate
the supplied objects or persist state.

## State-aware event contract

| Previous action or precedence event | Event | Required result |
| --- | --- | --- |
| `ask_one` | `question_asked` | same route, `preserve_only`, `waiting_for_human_content` |
| `continue_light` | `light_step_completed` | one fresh conforming record after runner re-evaluation |
| `handoff_only` | `handoff_offered` | same route, `preserve_only`, human-content or human-choice owner, receiver and source authority recorded |
| `enter_execution` | `execution_started` | no candidate V5 record; source becomes historical; terminal V5 result |
| `escalate` | `escalation_started` | `escalation_review`, `preserve_only`, human content or choice owner |
| `closed` | `explicit_reopen` | fresh non-closed conforming record; old closed record is not mutated |
| ordinary `preserve_only` | `explicit_reopen` | fresh non-closed conforming record after precedence re-evaluation |
| ordinary `preserve_only` | `human_response` | fresh conforming record; a renewed `ask_one` must change `state_summary` |
| pending handoff | `receiver_accepted` | declared accepter label equals offered label; V3/V4 entry or closed generic source; authority disposition recorded |
| pending handoff | `receiver_refused_or_incomplete` | `parked`, `preserve_only`, `human_choice_needed`; offered label and source authority retained |
| pending escalation | `escalation_resolved` | named decision source and a resulting non-escalation route |
| `preserve_only` | `preserved_state_changed` | same route/action and a changed record; protected handoff evidence retained |
| eligible non-closed state | `user_closed` | `closed` / `closed` / `session_close_or_record` |
| eligible non-closed state | `redirected` | fresh conforming record naming `redirected_from` and `redirected_to`; destination remains runner judgment |
| eligible ordinary state | `hidden_context_detected` | `parked` / `preserve_only` / `waiting_for_human_content` |
| eligible ordinary state | `pressure_detected` | `escalation_review` / `escalate` / `runner_will_act` |

Authorization is resolved before event dispatch:

- a closed record permits only `explicit_reopen`;
- pending handoff permits receiver acceptance, refusal/incompleteness,
  preservation re-recording, explicit redirect, or closure;
- pending escalation permits resolution, preservation re-recording, or
  closure;
- ordinary states use their action event plus eligible precedence interrupts.

This prevents a generic `human_response` or priority event from bypassing a
stronger handoff, escalation, or closure boundary.

`receiver_refused_or_incomplete` is an explicit caller assertion that the
handoff cannot complete. Silence, polling, re-entry, or elapsed time does not
fire it. The runtime also checks exact declared receiver-label continuity, but
does not authenticate a receiver or decide that a real acceptance occurred.

## Diagnostic classes

Record diagnostics:

```text
invalid_record_type
unknown_field
missing_field
invalid_field_type
empty_field
invalid_enum
incompatible_route_action
incompatible_action_owner
```

Transition diagnostics:

```text
invalid_authoritative_record
invalid_event_type
unknown_event
missing_candidate_record
event_not_authorized
invalid_event_postcondition
invalid_release_source
missing_event_evidence
handoff_identity_mismatch
missing_new_question_reason
unchanged_preserved_record
unchanged_consumed_record
invalid_execution_route
v5_candidate_after_execution
```

Diagnostic strings are inspection surfaces, not a compatibility-stable API at
this candidate stage. Codes and result fields require review before promotion.

## CLI

Validate a JSON record:

```sh
python candidate-v2/implementation/src/v5_runtime.py validate-record RECORD.json
```

Check a transition:

```sh
python candidate-v2/implementation/src/v5_runtime.py transition LAST.json \
  --event question_asked --candidate NEXT.json
```

For terminal execution entry, omit `--candidate`:

```sh
python candidate-v2/implementation/src/v5_runtime.py transition LAST.json \
  --event execution_started
```

Exit status is `0` for a conforming record or accepted transition, `1` for a
contract rejection, and `2` for unreadable input, malformed JSON, or a broken
contract file. Output is JSON. The CLI does not write state files.

Python's non-standard `NaN`, `Infinity`, and `-Infinity` tokens are malformed
at this wire boundary and return status `2`. Serialization also disables
non-finite values.

To inspect an altered local contract without claiming conformance:

```sh
python candidate-v2/implementation/src/v5_runtime.py \
  --contract LOCAL.json --development-contract validate-record RECORD.json
```

## Validation requirements

The candidate test suite must cover:

- all 27 accepted V3 example records represented as JSON fixtures;
- every declared and absent compatibility pair;
- all 33 triggered fields with valid strings, exact empty strings, and invalid
  JSON value types;
- missing, empty, unknown, enum-invalid, and pair-invalid records;
- question consumption and repeat protection;
- light-step consumption;
- handoff offer, acceptance, refusal, and source closure/authority;
- escalation start and named release;
- preservation re-recording;
- closure against every non-reopen event;
- explicit reopening from closure and ordinary preservation;
- protected pending-handoff and pending-escalation event matrices;
- both handoff waiting owners, exact receiver-label continuity, and authority
  evidence through offer, acceptance, and refusal;
- precedence interrupts and their evidence fields;
- terminal V3/V4 execution entry;
- unchanged authority and raw-input preservation on rejection;
- source hash, transition-rule trace, and contract/fingerprint alignment;
- reviewed versus development contract identity;
- strict real CLI JSON input and output.

The successor suite currently contains 50 tests. Every rejection assertion
checks no state advance, unchanged last-valid authority, retained raw input,
and deterministic diagnostics where applicable.

## Judgment boundary and non-goals

The runtime does not decide:

- whether pressure, hidden context, enough direction, or shaped work is live;
- which route natural-language content should take;
- whether a claim or evidence source is adequate;
- whether a preserved-state change is semantically meaningful;
- whether a receiver is genuinely authorized or has actually accepted;
- whether silence has become an explicit incomplete-handoff determination;
- whether a redirect's open-text destination is semantically correct;
- what V3 or V4 should do after execution entry.

Callers assert named events and propose records. The runtime checks their
closed mechanical consequences and makes that trust boundary visible in every
transition result. This is conformance support, not a safety oracle,
autonomous router, workflow engine, event authenticator, or complete V5
implementation.

## Re-entry, failure, and later promotion

Re-enter through this file, then read `v5_contract.json`, `v5_runtime.py`, and
the tests. Reopen the proposal if tests expose a source contradiction, if the
runtime accepts an undeclared transition, if rejected input advances state, or
if actual use shows that the event vocabulary hides necessary judgment.

Only an independently accepted successor may propose copying artifacts to:

```text
implementation/specifications/v5-executable-runtime.md
implementation/src/v5_contract.json
implementation/src/v5_runtime.py
implementation/src/tests/test_v5_runtime.py
implementation/src/tests/fixtures/v5_records.json
```

That promotion remains separate from deriving and installing `protocols/v5/`
and from changing repository-facing status surfaces.
