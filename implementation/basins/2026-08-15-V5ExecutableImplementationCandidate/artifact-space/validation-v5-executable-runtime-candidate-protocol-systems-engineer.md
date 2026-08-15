# Validation: V5 Executable Runtime Candidate

**Agent:** protocol-systems-engineer
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Independent Engineering validation of the frozen V5 executable candidate and its V3 oracle
**Depends on:** `implementation-v5-executable-runtime-candidate-codex.md`, `artifact-v5-executable-runtime-candidate-freeze.md`

## Purpose

Determine whether the accepted seven-file V3 specification is a coherent
executable oracle and whether the frozen runtime candidate completely and
faithfully enforces every mechanically decidable requirement without silently
mechanizing open judgment.

## VALIDATION

### What was checked

- all seven frozen V3 normative files, including every closed enum,
  compatibility table, timing rule, event/postcondition statement,
  no-downgrade rule, rejection rule, and all 27 example records;
- all seven frozen candidate files, including `v5_contract.json`,
  `v5_runtime.py`, the implementation specification, fixtures, tests, and the
  two live-check inputs;
- source-to-contract, contract-to-code, and rule-to-test coverage for record
  validation, action consumption, preservation and release, handoff,
  escalation, closure/reopening, precedence interrupts, and terminal execution
  exit;
- type and exception behavior, functional non-mutation, rejected-input
  retention, last-valid authority, terminality, and CLI JSON behavior.

### How it was checked

- recomputed every candidate and normative SHA-256 value in the freeze
  artifact; all 14 hashes matched exactly;
- verified that predecessor `39927d6` resolves to commit
  `39927d66fdad7abb1735e686f548fb46c1efaebf`;
- compared the JSON contract directly with the V3 fingerprint and Markdown
  rules;
- inspected every runtime branch and all 28 authored tests without reading any
  other same-round validation report;
- reran the frozen candidate suite with bytecode writes disabled: all 28 tests
  passed;
- ran temporary adversarial probes for closed-state interrupts, escalation
  release, question repeat, explicit reopening, receiver naming, and malformed
  JSON constants. No candidate file was changed.

### V3 oracle result

The V3 behavioral contract is internally coherent and sufficiently
determinate for this mechanical scope. Its separation is sound:

- record shape, types, enums, compatibility, named action consumption,
  release evidence, terminality, and authority-preserving rejection are closed
  implementation rules;
- pressure detection, route fit, shaped-work status, evidence adequacy,
  meaningful preserved-state change, and genuine authority or acceptance
  remain runner judgments.

No contradiction requires reopening V3. The apparent tension between “no
answer” in the refused/incomplete handoff example and preservation not being
released by time is resolvable only if `receiver_refused_or_incomplete` is a
named runner-asserted event; passage of time alone is not such an event. The
seven files also retain pre-acceptance lifecycle wording such as “focused
rechecks pending.” That metadata is stale relative to the later acceptance
interpretation, but it does not alter the closed behavioral oracle and should
be refreshed only in a later derived/promoted protocol surface.

### Contract and record-validation fit

The candidate exactly reproduces the six required fields, all 33 triggered
fields, ten routes, seven actions, four owners, five foreground axes, and both
compatibility maps. Root-object enforcement, unknown-field rejection,
wrong-type rejection, enum rejection, pair rejection, raw-input retention, and
functional copying are implemented correctly. The 27 JSON fixtures faithfully
represent the 27 normative example records and all conform.

One narrow over-constraint remains: V3 says `non-empty string` and explicitly
rejects `empty strings`, while `validate_record` rejects whitespace-only
strings through `value.strip()`. The candidate tests then treat three spaces as
the empty case. Unless V3 is deliberately reopened to define “nonblank,” the
faithful executable rule is length greater than zero without trimming. This is
an implementation/test drift, not a reason to reopen the otherwise usable V3
oracle.

### Transition defects requiring bounded repair

1. **Closed authority is bypassed by priority events.**
   `transition` dispatches `redirected`, `hidden_context_detected`,
   `pressure_detected`, and `user_closed` before consulting the current
   action. From the frozen `closed` record, adversarial probes accepted and
   advanced all of `pressure_detected -> escalation_review`,
   `hidden_context_detected -> parked`, and `redirected -> handoff_only`
   without `explicit_reopen`. This violates V3's higher-precedence closure and
   its rule that a closed state cannot downgrade without an explicit new user
   reopening. Re-submitting the identical closed record through `user_closed`
   was also reported as `state_advanced: true`.

2. **Generic human response bypasses the escalation release guard.**
   From `escalation_review / preserve_only / waiting_for_human_content`, a
   `human_response` probe advanced directly to
   `v5_rcd_placement / continue_light` with no
   `escalation_decision_source`. V3 requires an authorized or qualified
   decision, or human-supplied missing boundary, and requires that source to be
   recorded before rerouting. The event-specific `escalation_resolved` branch
   enforces this, but the generic release branch bypasses it.

3. **A new question reason is not enforced.**
   After a human response, the runtime accepts a fresh record that changes
   action and owner back to `ask_one` while retaining the previous
   `state_summary` verbatim. V3 requires a new bounded reason in
   `state_summary`; whole-record inequality is insufficient because the
   action/owner changes already make the record unequal.

4. **Explicit reopening is narrower than V3 preservation semantics.**
   V3 says a post-question `preserve_only` state lasts until the human responds
   or reopens the route, and names explicit reopening as a preservation release
   event. The contract maps `explicit_reopen` only from `closed`; a probe from
   the normative waiting record returns `event_not_authorized`. A caller can
   currently disguise reopening as `human_response`, but the public event
   contract should represent the V3 distinction directly.

These are implementation-contract defects. They do not arise from an
incoherent V3 specification.

### Representation, totality, and test gaps

`v5_contract.json` accurately carries the closed record vocabulary and event
names, but it does not encode event postconditions, route-specific release
guards, terminal rules, or required evidence fields. Those rules exist only as
hard-coded branches. This satisfies the minimum “explicit code rule” criterion
for many paths, but does not substantiate the stronger statement that the JSON
file reproduces the *full* closed contract, and it leaves transition drift
outside the existing fingerprint-alignment test.

The CLI also accepts Python JSON extensions `NaN`, `Infinity`, and
`-Infinity`. A temporary input containing `NaN` returned status `1` and emitted
the same non-standard token in purported JSON output. Under the candidate
specification, malformed JSON must return status `2`, and output must be JSON.
Strict parsing and serialization are therefore required at the wire boundary.

The current green suite does not exercise the defects above. Its negative
matrix is also thinner than the stated conformance ambition: it checks only one
invalid route/action pair and one invalid action/owner pair, does not apply an
empty string to each triggered field, and does not test strict malformed-JSON
constants, closed state against every declared event, escalation against every
possible release event, or the new-reason condition. These are test defects;
the generic validator implementation itself correctly handles the ordinary
pair and type matrices.

### Bounded repair required

Repair the successor candidate without changing V3:

1. guard a `closed / closed` authoritative record before priority dispatch;
   permit only `explicit_reopen` to create a new non-closed record, while an
   idempotent close either rejects or returns accepted with
   `state_advanced: false`; reject all other events without changing authority;
2. make every departure from pending `escalation_review` require a recorded
   `escalation_decision_source`; either reserve departure for
   `escalation_resolved` or apply the same guard when a human response supplies
   the missing boundary;
3. when `human_response` yields `ask_one`, require a changed
   `state_summary` and diagnose the missing new reason;
4. add `explicit_reopen` as a declared `preserve_only` release and enforce a
   fresh, precedence-re-evaluated conforming record; keep the stronger
   non-closed postcondition for reopening `closed`;
5. either enforce literal non-empty strings (`value != ""`) or reopen V3
   explicitly before enforcing a nonblank-after-trimming rule;
6. reject non-finite JSON constants during CLI parsing and disallow them during
   serialization;
7. make the transition contract auditable in `v5_contract.json` or an
   equivalent source-locked traceability table, then add negative tests for
   every repair above plus exhaustive incompatible pairs, every triggered
   empty value, strict JSON failures, and route-specific handoff/escalation
   branches.

### Observed effect on coherence

The implementation architecture and judgment boundary fit V3, and record
validation is substantially correct. Coherence is nevertheless mixed because
the runtime presently accepts state advances that V3 explicitly forbids,
including two authority-sensitive no-downgrade failures.

### Observed effect on returnability

Rejected ordinary records and transitions preserve the last valid record and
raw candidate correctly, and terminal execution produces a historical source
record as designed. Returnability is not yet sufficient for acceptance because
closed and escalation authority can be advanced through alternate event paths.

- observed fit or mismatch:
  - strong fit on frozen-source integrity, record shape, compatibility,
    functional rejection, ordinary action consumption, handoff postconditions,
    and V3/V4 terminal exit;
  - bounded but material mismatch on closed-state precedence, escalation
    release, repeat-question reason, explicit preservation reopening, strict
    wire JSON, and transition traceability/negative coverage.
- returnability result: bounded repair required before the candidate can be
  accepted as a full implementation of the mechanically decidable V3 scope
- validation polarity: mixed
- verdict: `accept_after_bounded_repair`

## Consensus notes

- arguments for continuation:
  - the V3 oracle is coherent for the mechanical scope;
  - source identity, record validation, compatibility, terminal exit, and
    functional rejection are substantially correct;
  - the observed failures are reproducible and locally repairable.
- arguments against accepting the frozen candidate:
  - closed and escalation authority have alternate-event bypasses;
  - repeat-question, explicit-reopen, strict-JSON, traceability, and negative
    coverage requirements are incomplete.
- consensus reached:
  - none; this is one independent Engineering lens and no same-round report
    was read.
