# V5 Executable Runtime Candidate Specification

**Status:** basin-local implementation candidate
**Version:** `0.1.0-candidate`
**Date:** 2026-08-15
**Normative predecessor:** accepted V5 V3 protocol specification in commit
`39927d6`

## Purpose

Define the first executable support layer for V5 without turning open placement
judgment into hidden automation. The runtime checks records and declared event
postconditions. A human or agent runner still decides what the content means,
which open predicate is live, and which route to propose.

## Candidate inventory

```text
candidate/implementation/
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
- the event vocabulary implemented by this candidate.

Tests fail if the accepted source hashes or the fingerprint's closed contract
drift. A changed normative source therefore requires an explicit new contract
and review; it cannot enter through silent implementation adaptation.

## Public library operations

### `validate_record(raw_record)`

Input:

- any JSON-compatible value.

Checks:

- record root is an object;
- every global field is present;
- global and present triggered values are non-empty strings;
- unknown top-level fields are absent;
- closed enum values are declared;
- route/action and action/owner pairs are compatible.

Output:

- `valid`;
- the unchanged conforming `record`, or `null`;
- the unchanged `raw_input` when rejected;
- deterministic diagnostics containing field, value, rule, and message.

The operation never trims, coerces, normalizes, fills, or mutates a record.

### `transition(last_valid_record, event, candidate_record=None)`

Input:

- the authoritative conforming V5 record;
- one declared event;
- a conforming candidate record, except for terminal `execution_started`.

Output:

- whether the event was accepted;
- whether V5 state advanced;
- whether V5 became terminal;
- the authoritative V5 record after the attempt;
- the historical source record after terminal execution entry;
- rejected raw input and diagnostics when the attempt fails.

On rejection, `state_advanced` is false and the previous record remains
authoritative. The runtime is functional: it returns copies and does not mutate
the supplied objects or persist state.

## Event contract

| Previous action or precedence event | Event | Required result |
| --- | --- | --- |
| `ask_one` | `question_asked` | same route, `preserve_only`, `waiting_for_human_content` |
| `continue_light` | `light_step_completed` | one fresh conforming record after runner re-evaluation |
| `handoff_only` | `handoff_offered` | same route, `preserve_only`, `waiting_for_human_content` |
| `enter_execution` | `execution_started` | no candidate V5 record; source becomes historical; terminal V5 result |
| `escalate` | `escalation_started` | `escalation_review`, `preserve_only`, human content or choice owner |
| `closed` | `explicit_reopen` | fresh non-closed conforming record; old closed record is not mutated |
| `preserve_only` | `human_response` | human-owned wait released; runner supplies a fresh conforming record |
| `preserve_only` | `receiver_accepted` | accepted V3/V4 entry or closed generic handoff, with named receiver |
| `preserve_only` | `receiver_refused_or_incomplete` | `parked`, `preserve_only`, `human_choice_needed`, source authority retained |
| `preserve_only` | `escalation_resolved` | named decision source and a resulting non-escalation route |
| `preserve_only` | `preserved_state_changed` | same route/action and a changed record asserted by the runner |
| any valid state | `user_closed` | `closed` / `closed` / `session_close_or_record` |
| any valid state | `redirected` | conforming record naming `redirected_from` and `redirected_to` |
| any valid state | `hidden_context_detected` | `parked` / `preserve_only` / `waiting_for_human_content` |
| any valid state | `pressure_detected` | `escalation_review` / `escalate` / `runner_will_act` |

The four final rows are precedence interrupts. The runner decides that the
event occurred; the runtime checks only its declared postcondition.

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
python candidate/implementation/src/v5_runtime.py validate-record RECORD.json
```

Check a transition:

```sh
python candidate/implementation/src/v5_runtime.py transition LAST.json \
  --event question_asked --candidate NEXT.json
```

For terminal execution entry, omit `--candidate`:

```sh
python candidate/implementation/src/v5_runtime.py transition LAST.json \
  --event execution_started
```

Exit status is `0` for a conforming record or accepted transition, `1` for a
contract rejection, and `2` for unreadable input, malformed JSON, or a broken
contract file. Output is JSON. The CLI does not write state files.

## Validation requirements

The candidate test suite must cover:

- all 27 accepted V3 example records represented as JSON fixtures;
- all declared compatibility pairs;
- all 33 triggered fields with valid strings and invalid JSON value types;
- missing, empty, unknown, enum-invalid, and pair-invalid records;
- question consumption and repeat protection;
- light-step consumption;
- handoff offer, acceptance, refusal, and source closure/authority;
- escalation start and named release;
- preservation re-recording;
- closure and explicit reopening;
- precedence interrupts;
- terminal V3/V4 execution entry;
- unchanged authority and raw-input preservation on rejection;
- source hash and contract/fingerprint alignment;
- real CLI JSON output.

## Judgment boundary and non-goals

The runtime does not decide:

- whether pressure, hidden context, enough direction, or shaped work is live;
- which route natural-language content should take;
- whether a claim or evidence source is adequate;
- whether a preserved-state change is semantically meaningful;
- whether a receiver is genuinely authorized or has actually accepted;
- what V3 or V4 should do after execution entry.

Callers assert named events and propose records. The runtime checks their
closed mechanical consequences. This is conformance support, not a safety
oracle, autonomous router, workflow engine, or complete V5 implementation.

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
