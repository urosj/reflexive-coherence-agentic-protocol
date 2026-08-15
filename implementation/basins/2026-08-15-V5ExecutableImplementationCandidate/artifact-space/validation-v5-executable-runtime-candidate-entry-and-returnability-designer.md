# Validation: V5 Executable Runtime Candidate

**Agent:** entry-and-returnability-designer
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Independent UX and returnability validation of the frozen V5 executable candidate and its V3 oracle
**Depends on:** `implementation-v5-executable-runtime-candidate-codex.md`, `artifact-v5-executable-runtime-candidate-freeze.md`

## Purpose

Determine whether a runner can enter, interrupt, wait, recover, hand off, and
return through the executable candidate without losing the last authoritative
state or mistaking a mechanical check for a human judgment. This validation
also rechecks whether the accepted V3 source is sufficiently coherent to be the
oracle and whether the candidate implements every mechanically decidable
returnability rule in that source.

## Validation stance

- strongest axes: Flow, primary; Phase, secondary; selective Boundary;
- proof preference: low-context task replay plus executable negative probes;
- independence boundary: no same-round validation report was opened and no
  cross-role reconciliation was performed;
- mutation boundary: no frozen candidate, normative source, fixture, test,
  graph, index, or fingerprint file was modified; only this report was edited.

## Frozen-object check

All seven executable-candidate hashes and all seven normative-source hashes
matched `artifact-v5-executable-runtime-candidate-freeze.md` before the review.
There was no candidate drift.

The accepted V3 source was read in full in its prescribed entry order. The
implementation specification, JSON contract, runtime, fixtures, and tests were
then traced against it. The focused unit command returned `Ran 28 tests` and
`OK`. The real CLI invalid-repeat replay returned exit status `1`,
`state_advanced: false`, the unchanged waiting record in
`authoritative_record`, the attempted pre-question record in
`rejected_input`, and an `event_not_authorized` diagnostic.

## VALIDATION

- what was checked:
  - V3 entry order, one-question timing, `continue_light` consumption,
    preservation release, closure and explicit reopening, redirect, V3/V4
    execution exit, handoff offer/acceptance/refusal, escalation start/release,
    record rejection, CLI behavior, and caller-visible claim boundaries;
  - exact reproduction of the closed fields, enums, compatibility pairs, and
    mechanically decidable transition postconditions;
  - the 27 accepted-record fixtures, 28 existing tests, and focused negative
    cases aimed at technically valid but confusing, overly strict, or
    bypassable paths.
- how it was checked:
  - SHA-256 verification, full source-to-contract/code trace, unit execution,
    one real CLI rejection replay, and five direct library probes covering
    closure interruption, repeat-question recovery, whitespace strictness, and
    receiver identity labels.
- observed effect on coherence:
  - V3 is coherent and sufficiently determinate as the implementation oracle.
    The candidate reproduces its record floor, enums, compatibility tables,
    normal action consumption, invalid-input authority preservation, execution
    exit, and most release behavior. Two transition guards are broader than V3
    and one string check is narrower than V3.
- observed effect on returnability:
  - normal rejection and waiting paths are strong: diagnostics identify the
    failed field/value/rule, rejected input remains inspectable, and the last
    valid record remains visible and unchanged. Returnability is not yet closed
    because closure can be bypassed and a repeat question can be reauthorized
    without the newly recorded reason V3 requires.
- observed fit or mismatch:
  - the architecture fits V3's judgment boundary, but the current CLI/result
    word `accepted` can be misread as proof that an asserted real-world event
    occurred. This is most acute for receiver acceptance, which the runtime
    intentionally cannot authenticate.
- returnability result: bounded repairs required
- validation polarity: mixed
- verdict:
  - `accept_after_bounded_repair`

## V3 oracle result

The V3 specification does not need conceptual reopening on this lens.

Its runner-visible control model is consistent:

- `next_allowed_action` says what may happen once and is consumed;
- `action_owner` says who can release the wait;
- `preserve_only` survives time, re-entry, and meaningless re-recording;
- an unanswered question cannot authorize another question;
- closure remains historical and only explicit user reopening creates a new
  live record;
- handoff offers do not assign duty, failed handoffs retain source authority,
  and completed generic handoffs close the source;
- escalation requires a named release source;
- `enter_execution` ends V5 rather than extending it into V3 or V4 content.

The open predicates remain appropriately open. The runtime must not claim to
detect pressure, understand a response, authenticate a receiver, or qualify an
escalation decision merely because a caller supplied a named event.

One wording choice needs exact implementation fidelity: V3 says present values
must be **non-empty strings** and explicitly rejects empty strings. It does not
say “non-blank after trimming.” That rule is mechanically clear even though a
future normative revision may reasonably choose the stronger usability rule.

## Positive executable findings

1. `validate_record` preserves raw invalid input and never trims, coerces,
   fills, or normalizes a returned conforming record.
2. Missing, wrong-type, enum-invalid, route/action-invalid, and
   action/owner-invalid records fail with structured diagnostics.
3. A valid `ask_one` becomes same-route `preserve_only` /
   `waiting_for_human_content`; an unanswered repeat is rejected without state
   advance.
4. `continue_light` requires a fresh record, and `enter_execution` permits no
   successor V5 record.
5. Handoff offer, pending acceptance, generic source closure, refusal parking,
   and source-authority retention are represented without assigning receiver
   duty in advance.
6. Escalation start moves into preservation, and release requires
   `escalation_decision_source` plus a resulting route.
7. Invalid CLI transitions expose both the unchanged authoritative record and
   the rejected candidate. Exit statuses distinguish conformance rejection
   from input/contract failure.
8. The test suite locks all seven V3 hashes, the fingerprint's closed contract,
   every declared compatibility pair, all 33 triggered fields by type, and all
   27 accepted example records.

## Blocking bounded repairs

### 1. Closed-state priority bypass

V3 permits no continuation from `closed` until explicit user reopening creates
a new record. The candidate instead checks `priority_events` before action
authorization and describes those events as applying to “any valid state.”

Direct probes from the accepted closed fixture returned `accepted: true` and
`state_advanced: true` for all of:

- `hidden_context_detected` -> `parked` / `preserve_only`;
- `pressure_detected` -> `escalation_review` / `escalate`;
- `redirected` -> `handoff_only` / `handoff_only`.

This is an implementation-specification, contract, code, and test defect. It
is broader than V3, not a V3 ambiguity.

Required repair:

- make a conforming `closed` record authorize only `explicit_reopen`;
- reject every other declared event from `closed` with no state advance and
  the closed record still authoritative;
- narrow “any valid state” in the implementation event table accordingly;
- add a matrix test over all non-reopen events from the closed fixture.

### 2. New-question reason bypass

V3 says that after a human response, a new `ask_one` requires a new reason in
`state_summary`. The runtime currently requires only that the whole candidate
record differ from the waiting record.

A focused probe changed `mode`, added `human_content`, selected `ask_one`, and
left the previous `state_summary` unchanged. `human_response` returned
`accepted: true` and advanced state. This makes the question limit bypassable
while appearing mechanically valid.

Required repair:

- when `human_response` yields `next_allowed_action: ask_one`, require
  `candidate.state_summary != previous.state_summary`;
- reject an unchanged reason without state advance;
- add positive and negative tests. The runtime need not judge whether the new
  prose is semantically distinct beyond this mechanically decidable floor.

### 3. Non-empty versus non-blank drift

The runtime uses `not value.strip()` and the tests use three spaces as the
“empty” case. A whitespace-only string is non-empty under the accepted V3
wording, but the candidate rejects it with the inaccurate message “must not be
empty.” This silently narrows the oracle.

Required repair for this candidate:

- reject the exact empty string rather than trimming for emptiness;
- test `""` as the normative invalid case and a whitespace-only open-vocabulary
  value as conforming;
- keep exact closed-enum matching unchanged, so whitespace-padded enum values
  still fail enum membership without normalization.

If blank-text rejection is desired for returnability, make that an explicit
future V3 normative clarification and source-lock a successor. Do not retain
the stricter rule silently in this implementation.

### 4. Caller assertion versus verified acceptance

The runtime correctly leaves genuine receiver identity, acceptance, pressure,
and authority as caller judgments. A probe changed
`handoff_accepted_by` to a label different from the prior
`handoff_offered_to`; `receiver_accepted` still returned `accepted: true`.
That is within the declared judgment boundary, because the two open text labels
do not mechanically prove identity. The result vocabulary is nevertheless
easy for a runner or integrator to overread as event verification.

Required interface repair:

- make the machine result name explicitly mean **contract/postcondition
  accepted**, not real-world event verified (for example,
  `contract_accepted` rather than bare `accepted`);
- expose in CLI help/output that named events are caller assertions and that
  receiver identity/authority is not authenticated;
- add a test fixing the intended mismatch behavior and claim ceiling;
- if exact receiver-label equality is desired, specify that relation in a
  normative successor rather than inventing it only in code.

## Diagnostic and recovery assessment

Except for the overloaded `accepted` label and whitespace message, the
diagnostic surface is returnable. Failure results expose the event, failed
rule, offending value, candidate input, `state_advanced: false`, and the record
from which a caller may safely recover. There is no hidden default or silent
state replacement.

The implementation specification properly warns that diagnostic strings are
not yet compatibility-stable. Codes and result-field names should be frozen
only after the bounded interface repair; doing so now would stabilize the most
misleading label.

## Test repair floor

The green 28-test suite is valuable but does not close the four findings above.
The successor should add at minimum:

1. every non-`explicit_reopen` event rejected from `closed`;
2. same `state_summary` rejected when a response proposes another `ask_one`;
3. new state-summary reason accepted when the resulting route/action/owner is
   otherwise conforming;
4. exact-empty versus whitespace-only string behavior;
5. receiver-label mismatch behavior with the caller-assertion claim boundary;
6. real CLI rejection assertions for exit status, unchanged authority, and the
   repaired machine-result vocabulary.

## Limitations

- This is same-repository agent validation, not an unbriefed human usability
  session or independently governed deployment.
- Natural-language route choice, meaningful preservation, actual receiver
  identity, authority, and qualified judgment were not and cannot be proven by
  these mechanical probes.
- The CLI was exercised locally, not through a downstream integration.
- This lens does not establish maintainability, security, empirical safety,
  public readiness, or agreement by the other four validators.

## Suggested next move

Interpret all five independent reports. If the other lenses do not expose a
V3 contradiction, produce one bounded executable successor that closes the
four repairs above, freeze it, and target revalidation to UX for closure,
repeat-question recovery, diagnostic semantics, and exact string behavior.

## Consensus notes

- arguments for continuation:
  - the source lock, record validator, rejection recovery, terminal exit, and
    judgment boundary provide a usable core;
  - all UX findings have bounded, observable repair conditions.
- arguments against accepting the frozen candidate:
  - closed authority and repeated-question recovery can be bypassed;
  - exact string behavior and result vocabulary currently overstate or narrow
    the interface contract.
- consensus reached:
  - none; this is one independent UX lens and no same-round report was read.
