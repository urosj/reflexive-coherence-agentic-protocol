# Validation: V5 Executable Runtime Candidate — Product Lens

**Agent:** participation-product-steward
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Independent Product validation of the frozen V5 executable candidate and its accepted V3 specification oracle; stable installation, protocol derivation, and repository-facing promotion remain excluded
**Depends on:** `implementation-v5-executable-runtime-candidate-codex.md`, `artifact-v5-executable-runtime-candidate-freeze.md`

## Purpose

Determine whether the frozen candidate is the smallest useful executable V5
support layer, whether the accepted V3 specification is coherent enough to be
its product contract, and whether the code actually realizes every closed
behavior needed to preserve action, owner, handoff, escalation, recovery, and
execution-exit semantics without automating open judgment.

## Validation stance

- target artifact(s):
  - the seven frozen executable-candidate files named in
    `artifact-v5-executable-runtime-candidate-freeze.md`
  - the seven frozen V3 normative files under
    `specification-candidate-v3/protocols/v5/`
- validation question:
  - Is this a complete and usable executable conformance surface for V5's
    mechanically decidable product contract, with no hidden route judgment and
    no authority-changing bypass?
- why this validation matters now:
  - a green validator can still be product-incomplete if its event interface
    allows callers to evade the handoff, escalation, closure, or one-question
    rules that make V5 safe to resume and transfer

## INTENT

- tension:
  - enforce the smallest closed V5 contract without turning the runtime into an
    autonomous router or allowing a generic event to erase a specific boundary
- target artifact or relation:
  - V3 oracle -> JSON contract -> runtime behavior -> fixtures/tests -> later
    stable integration shape
- success condition:
  - the oracle is internally coherent, every mechanically decidable rule has a
    faithful executable representation, rejected attempts retain authority, and
    a caller can recover the one legal next move without interpreting hidden
    runtime conventions

## BOUNDARY

- invariants:
  - route choice, pressure detection, adequate evidence, meaningful change,
    genuine acceptance, and authority adequacy remain human/agent judgments
  - the runtime may check only a caller-declared event and its closed
    postconditions
  - `closed`, pending escalation, and pending handoff cannot be released through
    a weaker generic event
  - `ask_one`, `continue_light`, `handoff_only`, and `escalate` are consumed
    rather than silently retained
  - stable code, stable protocol documents, and public repository visibility
    remain later and separate moves
- hard no:
  - a priority interrupt bypassing explicit reopening of a closed session
  - a generic human-response event bypassing receiver acceptance or authorized
    escalation release
  - rejecting a V3-permitted action owner merely because one example used the
    other permitted owner
  - claiming full implementation from positive family coverage while missing
    negative state/event combinations
- allowed probes:
  - source/hash verification
  - direct specification-to-contract/code trace
  - standard-library unit tests
  - temporary in-memory transition attempts using conforming fixtures

## Relation role

- responds to:
  - `artifact-v5-executable-runtime-candidate-freeze.md`
  - `implementation-v5-executable-runtime-candidate-codex.md`
- relation type: validates
- backlink expected in:
  - the five-lens implementation validation synthesis and any bounded successor
    repair

## Context chain followed

- entry artifact:
  - `artifact-space/artifact-v5-executable-runtime-candidate-freeze.md`
- upstream artifacts read:
  - all seven accepted V3 normative files
  - executable implementation specification
  - `v5_contract.json`
  - `v5_runtime.py`
  - the fixture set and complete candidate test module
  - proposal, implementation record, local gate, and local-readiness
    interpretation as author-side context only
- neighboring validations / alternatives / counter-proposals read:
  - none; no same-round independent report was read
- why this chain was enough:
  - it contains the frozen product oracle, its machine translation, every
    exposed operation, all declared executable evidence, and the candidate's
    own scope and acceptance claims

## Tension pressure

- named tension basin:
  - lightweight executable assistance versus authority-preserving transition
    totality
- open proposals in basin:
  - accept the current record-validation surface
  - repair the transition authorization layer without expanding into routing
- open counter-paths in basin:
  - reopen V3 only if the oracle itself proves contradictory
  - defer public/stable integration until executable acceptance
- pressure status: rising

## PH-3 axis check

- active hardening mode: on
- structural axis tested here:
  - totality of action/owner/release/exit semantics at the product boundary
- nearby axes not resolved by this validation:
  - package ownership, stable API compatibility, protocol-pocket derivation,
    repository selector wording, and generalized live usability

## PH-2 returnability check

- active returnability mode: on
- source surface tested here:
  - frozen V3 record and transition rules -> contract enums/maps -> runtime
    result object and CLI
- returnability question tested here:
  - Can a caller recover which record is authoritative and which exact event can
    legally release waiting, handoff, escalation, closure, and execution states?
- nearby returnability questions not resolved by this validation:
  - discovery through future stable imports and repository-facing guidance
- returnability result: mixed

## VALIDATION

- what was checked:
  - exact frozen-candidate and normative-source identity
  - internal coherence and determinacy of the accepted V3 oracle
  - completeness of `v5_contract.json`
  - record and transition behavior of `v5_runtime.py`
  - positive and negative executable coverage
  - minimum useful API/CLI shape, owner clarity, failure recovery, handoff and
    execution exits, claim boundary, and later integration separation
- how it was checked:
  - recomputed all fourteen frozen SHA-256 values
  - traced the V3 route, action, owner, field, timing, no-downgrade, rejection,
    preservation, reopening, handoff, escalation, and execution-exit statements
    into the JSON contract and Python branches
  - ran the complete 28-test candidate suite
  - replayed eight additional conforming state/event combinations that target
    closure, preservation release, handoff ownership, repeat protection, and
    source-authority recovery
- positive invariant(s) checked:
  - **The frozen object is intact.** All seven candidate hashes and all seven V3
    hashes match the freeze artifact exactly.
  - **The V3 oracle is coherent enough for implementation.** Its closed enums,
    compatibility maps, six-field floor, 33 triggered fields, action
    consumption, named releases, no-downgrade rules, and terminal execution exit
    form a usable product contract. The remaining judgments are explicitly open
    and do not require mechanization. No V3 specification reopening is required
    by this Product review.
  - **The machine contract reproduces the closed fingerprint.** Required and
    triggered fields, ten routes, seven actions, four owners, five foreground
    axes, and both compatibility maps match the accepted V3 source without
    drift.
  - **The record validator is product-fit.** It rejects wrong roots, missing and
    unknown fields, wrong types, empty values, invalid enums, and incompatible
    pairs without coercion; successful validation returns the unchanged record,
    while rejection preserves raw input.
  - **The implementation keeps open judgment open.** No natural-language route,
    pressure, evidence, shaped-work, receiver-authority, or meaningful-change
    classifier has been introduced. Callers declare events; the runtime checks
    closed consequences.
  - **The basic transition product is useful and compact.** Functional results
    expose acceptance, state advance, terminality, authoritative state,
    historical execution input, rejected input, and structured diagnostics. The
    JSON CLI has legible exit classes and writes no state.
  - **Core happy paths work.** Question consumption, one light step, V3/V4
    execution exit, handoff offer/acceptance/refusal, escalation start/release,
    preservation re-recording, closure reopening, priority interrupts, and raw
    rejection all have executable paths.
  - **Current scope remains honest.** The code is a conformance layer rather
    than a router, workflow engine, safety oracle, V3/V4 executor, public
    protocol installation, or stable repository integration.
- negative invariant(s) checked:
  - no candidate or normative hash drift
  - no enum, compatibility, field-type, or unknown-field normalization
  - no invalid candidate replacing a known authoritative record
  - no V5 candidate surviving terminal `execution_started`
  - no open placement predicate falsely represented as a mechanical decision
- live produced state inspected:
  - the complete suite passed: 28 tests, including 27 conforming V3 example
    records
  - additional probes produced these results:

    | Probe | Runtime result | Product meaning |
    | --- | --- | --- |
    | pending escalation + generic `human_response` -> light route with no `escalation_decision_source` | accepted | authorized-release rule can be bypassed |
    | pending V3 handoff + generic `human_response` -> V4 `enter_execution` with no receiver acceptance | accepted | pending transfer can be bypassed through a weaker event |
    | closed record + `pressure_detected` -> escalation | accepted | priority events override the explicit-reopen boundary |
    | parked hidden-context record + `explicit_reopen` -> fresh light route | rejected (`event_not_authorized`) | a V3-named preservation release is absent from the event map |
    | handoff offer -> `preserve_only` / `human_choice_needed` | rejected (`invalid_event_postcondition`) | runtime narrows the two V3-permitted waiting owners to one |
    | response -> new `ask_one` while retaining the prior `state_summary` reason | accepted | the new-bounded-reason condition has no mechanical floor or declared judgment boundary |
    | generic handoff completion without `source_authority` | accepted | the persisted completion record can omit the authority transfer stated by the normative example |
    | failed handoff record dropping `handoff_offered_to` | accepted | returnable failure state can lose which transfer failed |
- observed effect on coherence:
  - record conformance and basic transitions are coherent, but the flat
    `preserve_only` event map and unconditional priority-event bypass erase
    distinctions the V3 product contract deliberately keeps stronger than
    ordinary continuation
- observed effect on returnability:
  - diagnostics and authority-preserving rejection are strong; recovery is
    mixed because a caller can currently escape a protected state through the
    wrong event, while one legitimate explicit-reopen path and one legitimate
    handoff owner are rejected
- observed fit or mismatch:
  - **Fit:** This is the right minimum executable product surface. A validator
    plus transition guard closes more useful risk than a validator alone, while
    natural-language routing, persistence, service/UI work, and V3/V4 execution
    remain out of scope.
  - **Fit:** The stable target layout under `implementation/src/` and
    `implementation/specifications/` is plausible, source-locked, and separate
    from the later `protocols/v5/` derivation.
  - **Mismatch — implementation authorization:** `priority_events` are checked
    before the current action, so a closed record can advance on pressure,
    hidden-context, or redirect events without `explicit_reopen`. This is
    broader than V3's “stop until explicitly reopened” rule and broader than
    the candidate needs.
  - **Mismatch — release specificity:** every human-owned `preserve_only` state
    accepts generic `human_response`. That lets pending escalation avoid the
    named decision source and lets pending handoff avoid receiver acceptance or
    refusal. The owner enum is not sufficient to distinguish those states;
    route and handoff evidence must also constrain the release event.
  - **Mismatch — recovery completeness:** V3 names explicit reopening as a
    `preserve_only` release, including the hidden-context recovery path, but the
    contract authorizes `explicit_reopen` only from `closed`.
  - **Mismatch — handoff owner:** V3 explicitly permits either
    `waiting_for_human_content` or `human_choice_needed` after a handoff offer;
    the code requires only the former.
  - **Mismatch — repeat reason:** V3 requires a distinct bounded reason in
    `state_summary` before `ask_one` is reauthorized after a response. Semantic
    distinctness remains judgment, but the runtime neither checks the
    mechanically visible floor (a changed reason string) nor declares the
    residual judgment boundary.
  - **Mismatch — handoff returnability:** the lifecycle checks require a named
    offer and named acceptance but do not consistently retain the
    `source_authority` and failed-receiver information carried by the normative
    states. This leaves a persisted record less informative than the Product
    contract even though the in-memory result is authoritative.
  - **Mismatch — coverage claim:** testing each event family once is not enough
    for a stateful authorization product. The omitted negative state/event
    combinations are exactly where the observed bypasses occur.
- returnability result: mixed
- validation polarity: mixed
- remaining blockers:
  - bounded implementation-specification, contract, runtime, fixture, and test
    repairs listed below
- verdict: accept_after_bounded_repair
- suggested continuation:
  - create a frozen successor candidate containing only the bounded repairs,
    then target revalidation at Product plus any other lenses whose reports
    identify overlapping transition concerns

### Required bounded repairs

1. **Make release authorization state-aware.** Before applying a priority or
   generic `preserve_only` event, enforce the stronger current state:
   - `closed` permits only explicit reopening into a fresh non-closed record;
   - pending `escalation_review` preservation releases only through
     `escalation_resolved` with `escalation_decision_source` (or a precedence
     event that remains stronger, such as closure);
   - a pending handoff carrying `handoff_offered_to` releases only through
     receiver acceptance, refusal/incompleteness, explicit redirect/closure, or
     preservation re-recording; a generic response must not silently become
     execution acceptance.

2. **Complete legitimate preservation recovery.** Add `explicit_reopen` to the
   compatible `preserve_only` release surface and retain the existing fresh,
   non-closed, conforming-record requirement. Add a parked hidden-context
   recovery test and unchanged-authority negative cases.

3. **Restore both handoff waiting owners.** `handoff_offered` must accept
   `preserve_only` with either `waiting_for_human_content` or
   `human_choice_needed`, while continuing to require a named offered receiver
   and the same route.

4. **Close the post-response question seam.** When `human_response` produces a
   new `ask_one`, require at least a changed `state_summary` as the mechanical
   evidence of a new reason, and document that substantive distinctness remains
   runner judgment. Add positive and negative reauthorization cases.

5. **Preserve handoff returnability through the lifecycle.** Require the
   pending, completed/accepted, and refused/incomplete records to carry the
   authority/receiver fields used by the corresponding V3 normative states.
   At minimum, pending and terminal handoff results must make source authority
   explicit, and a failed handoff must retain `handoff_offered_to`. Do not
   attempt to mechanically decide whether the named receiver is genuine or
   authorized.

6. **Replace family-only tests with a bounded state/event matrix.** Add the
   observed probes as regressions and cover allowed plus forbidden release
   events for closed, question-waiting, parked, pending-handoff, and
   pending-escalation states. Every rejection must assert `state_advanced=false`,
   unchanged authority, and retained raw candidate input. Synchronize the
   executable specification and contract event maps with the repaired behavior.

7. **Clarify incomplete handoff semantics without reopening V3.** State that
   `receiver_refused_or_incomplete` is a caller-asserted explicit determination
   that acceptance cannot complete; mere elapsed time or silence does not fire
   it. This preserves V3's rule that `preserve_only` is not released by time.

### Specification, implementation, test, and integration disposition

- specification concern:
  - no normative V3 repair is required by this review. The no-downgrade,
    handoff-owner, explicit-reopen, and question-reason rules are sufficiently
    determinate. The silence/incompleteness seam can be closed by an
    implementation-interface clarification consistent with both V3 passages.
- implementation concern:
  - repairs 1-5 and 7 are required before the runtime can claim full mechanical
    realization of the accepted V3 product contract.
- test concern:
  - repair 6 is required because the current 28 tests establish happy-family
    coverage but not the protected state/event cross-product.
- later-integration concern:
  - decide which result fields and diagnostic codes become compatibility-stable,
    preserve the historical source lock, and review import/package ownership at
    promotion time. Reconcile the frozen candidate-status metadata when deriving
    `protocols/v5/`, and do not change repository-facing status surfaces until
    implementation and the final protocol derivation are accepted.

## Consensus notes

- arguments for proceed:
  - V3 has a coherent minimum product identity and executable boundary
  - exact source lock and closed contract translation are strong
  - record validation, result shape, CLI, execution terminality, and judgment
    separation are all appropriately bounded
  - the defects are localized to transition authorization and its tests
- arguments against proceed:
  - authority-sensitive states can currently be bypassed using weaker events
  - a legitimate preservation reopening and handoff-owner choice are rejected
  - family coverage overstates stateful conformance
- consensus reached:
  - single-lens Product validation finds a viable minimum executable product
    that requires one bounded successor repair; cross-role synthesis remains
    separate
- consensus notes:
  - this result does not reopen the V3 specification, authorize stable code,
    derive `protocols/v5/`, or approve public repository visibility
