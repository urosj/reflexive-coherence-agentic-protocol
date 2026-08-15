# V5 Executable Runtime Specification

**Status:** independently accepted implementation support layer against accepted protocol V3
**Reviewed contract version:** `0.4.0-candidate` (immutable accepted-lineage identity)
**Date:** 2026-08-15
**Normative predecessor:** accepted V5 V3 protocol specification in commit
`39927d6`

## Purpose

Define the repaired closure-gated executable support layer for V5 without turning open
placement judgment into hidden automation. The runtime checks records,
state-aware event authorization, declared postconditions, authority-preserving
rejection, and reviewed-contract identity. A human or agent runner still
decides what the content means, whether a named event occurred, and which open
route predicate is live.

## Installed inventory

```text
implementation/
├── specifications/v5-executable-runtime.md
└── src/
    ├── v5_contract.json
    ├── v5_runtime.py
    └── tests/
        ├── fixtures/v5_records.json
        └── test_v5_runtime.py
```

The specification, runtime, reviewed contract, fixture, and test module are
installed together. The accepted basin remains the immutable provenance and
counterexample record; it is not a runtime dependency except where the
contract explicitly names frozen source and acceptance evidence.

## Acceptance contract

Implementation began only after the finite acceptance oracle was recorded at:

```text
acceptance-contract-v1/candidate-v3-acceptance.json
```

Its frozen SHA-256 is:

```text
35619c79680973560066c73e801c2b497eaf8bcb2d24a766e867dfe0c8990f74
```

The oracle closes 22 requirement identifiers, all 15 events, nine ordered
source-state classes, candidate-side lifecycle ingress, phase evidence,
state-advance semantics, result claims, contract shape, trace evidence, and
the review admission rule. A later validator must map a blocker to one of
those requirements, a reproducible V3 contradiction, or a repository
regression. Unmapped improvements do not silently widen this implementation.

The oracle explicitly rejects one overreach from the V2 review: a named
`handoff_offered_to` may appear while `handoff_only` is still the next action.
Only entry into protected pending handoff is exclusive to the
`handoff_offered` event.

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
- a complete source-state/event matrix covering protected and action-ready
  states;
- a complete acceptance-requirement-to-source-to-runtime-to-positive/negative-
  test trace.

Tests fail if the accepted source hashes or the fingerprint's closed contract
drift. A changed normative source therefore requires an explicit new contract
and review; it cannot enter through silent implementation adaptation.

## Reviewed contract identity

The conformance runtime embeds the canonical JSON SHA-256 of the reviewed
accepted V5 contract:

```text
c0635f09d650200e73cbfcdf39c07606f8058a8a38f28f314ea66026b696f68b
```

An altered contract is rejected in conformance mode. Callers may opt into an
explicit development-contract mode, whose results always carry
`verified: false` and cannot be represented as reviewed V3 conformance.
`digest_matches_reviewed` separately reports whether the bytes happen to match
the reviewed contract, so canonical development mode remains distinguishable
from conformance.

## Machine contract shape

Runtime initialization validates the exact top-level contract keys and the
full nested shape of result claims, normative and acceptance identities,
closed arrays, compatibility maps, all nine source-state event sets, all 15
transition-rule variants, all 22 trace entries, and the judgment boundary.
Arrays must contain unique non-empty strings; required and triggered fields
must be disjoint; referenced events and map keys must be total; priority and
action-event categories must cover the event vocabulary without overlap.
The complete consumed interface—field identities, enums, compatibility maps,
event partitions, and source-state authorization sets—must also match its
frozen interface SHA-256. Development mode may vary reviewed identity and
non-interface experimental metadata, but it cannot redefine values consumed by
the runtime.
Trace rules use typed structural identifiers. Both conformance and explicit
development mode apply this shape gate, and malformed nested input produces a
deterministic contract error rather than an uncaught exception.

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
- route/action and action/owner pairs are compatible;
- every record carrying handoff offer or acceptance evidence also carries a
  literal non-empty `source_authority` assertion.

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
- contract id, canonical digest, reviewed-conformance verification status,
  digest-match status, and mode.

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

Authorization is resolved from a complete ordered source-state matrix before
event dispatch:

- a closed record permits only `explicit_reopen`;
- pending handoff permits receiver acceptance, refusal/incompleteness,
  preservation re-recording, explicit redirect, or closure;
- pending escalation permits resolution, preservation re-recording, or
  closure;
- ordinary preservation permits response, meaningful preservation change,
  reopening, redirect, hidden-context and pressure precedence, or closure;
- each of `ask_one`, `continue_light`, `handoff_only`, `enter_execution`, and
  `escalate` permits its one consuming event plus redirect, hidden-context,
  pressure, or closure precedence.

This prevents a generic `human_response` or priority event from bypassing a
stronger handoff, escalation, or closure boundary.

Source authorization is necessary but not sufficient. The runtime also
checks the candidate side of every transition:

- only `handoff_offered` may move a non-pending source into protected pending
  handoff;
- only `escalation_started` may move a non-pending source into protected
  pending escalation;
- preservation and permitted redirect may retain an already pending handoff;
  preservation may retain an already pending escalation;
- every retained pending record uses `waiting_for_human_content` or
  `human_choice_needed`;
- pending and refused records cannot carry `handoff_accepted_by`;
- only `receiver_accepted` from a pending offer may introduce or relabel
  acceptance evidence;
- `handoff_offered` may retire obsolete acceptance evidence only when it
  consumes a conforming non-pending `handoff_ready` record to start a new
  protected handoff;
- unchanged historical acceptance evidence may remain visible through a later
  authorized priority, redirect, closure, or reopening transition;
- whenever offered and accepted labels coexist in one record, they must be
  literally equal; the same invariant applies on validation and re-entry;
- every mechanically identifiable offer, pending, accepted, or refused
  handoff snapshot carries asserted `source_authority` at validation and
  re-entry;
- accepted transfer changes the asserted `source_authority` disposition;
- refusal retains the offered label and continuing source authority.

These checks constrain record history without authenticating the caller's
event assertion or the real receiver.

## State advance contract

Every accepted non-terminal transition writes a candidate record that differs
from the authoritative record and returns `state_advanced: true`. The runtime
has no accepted idempotent no-op. A byte-identical candidate rejects with
`unchanged_transition_record`, `state_advanced: false`, retained raw input, and
unchanged last-valid authority. This includes repeated hidden-context and
pressure events whose structural postconditions already match the current
record.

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
missing_event_evidence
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
invalid_pending_owner
invalid_lifecycle_ingress
invalid_handoff_phase_evidence
unchanged_authority_disposition
missing_new_question_reason
unchanged_transition_record
invalid_execution_route
v5_candidate_after_execution
```

Diagnostic strings remain inspection surfaces rather than compatibility-stable
API text. Diagnostic-code or result-field changes require a new reviewed
contract identity.

## CLI

Validate a JSON record:

```sh
python implementation/src/v5_runtime.py validate-record RECORD.json
```

Check a transition:

```sh
python implementation/src/v5_runtime.py transition LAST.json \
  --event question_asked --candidate NEXT.json
```

For terminal execution entry, omit `--candidate`:

```sh
python implementation/src/v5_runtime.py transition LAST.json \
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
python implementation/src/v5_runtime.py \
  --contract LOCAL.json --development-contract validate-record RECORD.json
```

## Validation requirements

The installed test suite must cover:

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
- the complete nine-class source-state/event authorization matrix;
- candidate-side pending-handoff and pending-escalation ingress across every
  event branch;
- both handoff waiting owners, exact receiver-label continuity, and authority
  evidence through offer, acceptance, and refusal;
- protected waiting-owner retention, phase-consistent handoff evidence, and
  changed authority disposition on acceptance;
- static authority evidence across handoff offer, pending, accepted, refused,
  re-entry, CLI, completion, and terminal paths;
- unchanged historical acceptance evidence across accepted V3/V4 priority,
  redirect, closure, and generic-completion reopening paths;
- same-record offered/accepted receiver equality through validation, re-entry,
  terminal entry, and later authorized egress;
- an accepted-history return path into a later named handoff, including
  phase-safe retirement of obsolete acceptance only at `handoff_offered`;
- precedence interrupts and their evidence fields;
- exact-repeat rejection and truthful advancement for every non-terminal
  event;
- terminal V3/V4 execution entry;
- unchanged authority and raw-input preservation on rejection;
- source and acceptance-contract hashes, contract/fingerprint alignment, full
  nested contract-shape mutation checks, exact frozen interface-value checks,
  deterministic malformed-contract CLI rejection, and a structurally
  resolvable 22-requirement trace carrying all frozen normative source
  associations;
- reviewed conformance, canonical development, and altered development
  contract identity;
- strict real CLI JSON input and output.

Every rejection matrix checks no state advance, unchanged last-valid authority,
retained raw input, and deterministic diagnostics where applicable.

The installed V5 suite contains 72 tests, expanded from candidate V4's 70.

## Requirement trace

The machine contract contains exactly one trace entry for each of the 22 frozen
acceptance requirement ids. Each entry names:

- the acceptance requirement;
- one or more resolvable normative or implementation-local source anchors;
- one or more runtime symbols or named rules;
- concrete positive tests;
- concrete negative tests.

The suite resolves every Markdown anchor, typed function, class, method,
diagnostic, named contract branch, and collected test method. It requires
every frozen normative source association and rejects missing associations,
false symbols, nonexistent tests, helpers, and lifecycle hooks presented as
tests. Unrelated token or attribute presence is not treated as trace
completeness.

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

Re-enter through the frozen acceptance contract, then this file,
`v5_contract.json`, `v5_runtime.py`, and the tests. Reopen the acceptance oracle
only when a reviewer supplies an exact omitted V3 source requirement. Reopen
the protocol specification only for a reproducible contradiction in the frozen
V3 source. Unmapped improvements remain non-blocking follow-on work.

The independently accepted executable bundle is installed at:

```text
implementation/specifications/v5-executable-runtime.md
implementation/src/v5_contract.json
implementation/src/v5_runtime.py
implementation/src/tests/test_v5_runtime.py
implementation/src/tests/fixtures/v5_records.json
```

Any successor change to this installed bundle must again be proposed, frozen,
validated, and promoted atomically. Installation here remains separate from
deriving and installing `protocols/v5/` and from changing repository-facing
status surfaces.
