# Validation: V5 Executable Runtime Successor V2 Targeted — Product Lens

**Agent:** participation-product-steward
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Targeted Product revalidation of the frozen successor V2 against the accepted V3 oracle, with emphasis on authority-preserving lifecycle completeness, minimum useful interface, and promotion separation
**Depends on:** `implementation-v5-executable-runtime-successor-v2-codex.md`, `artifact-v5-executable-runtime-successor-v2-freeze.md`, `validation-v5-executable-runtime-successor-v2-local-gate-codex.md`, `validation-v5-executable-runtime-candidate-participation-product-steward.md`, `interpretation-v5-executable-runtime-five-lens-synthesis-codex.md`, `interpretation-v5-executable-runtime-qingxu-reconciliation-codex.md`

## Purpose

Determine whether frozen successor V2 closes the first Product review's
authority and returnability defects, whether the unchanged accepted V3 pocket
is a correct and sufficient executable oracle, and whether the resulting
library and CLI fully realize the mechanically decidable V3 product contract
without manufacturing lifecycle events or overstating reviewed conformance.

## Validation stance

- target artifact(s):
  - the seven frozen files under `candidate-v2/` named by
    `artifact-v5-executable-runtime-successor-v2-freeze.md`;
  - the seven accepted V3 source files under
    `specification-candidate-v3/protocols/v5/` at commit `39927d6`;
  - the successor contract, runtime, 50-test suite, and their claimed
    requirement trace.
- validation question:
  - Is successor V2 the smallest complete executable V5 conformance surface,
    with state-aware release authority, recoverable handoff and escalation
    lifecycles, truthful result provenance, and no alternate path around a
    named action-consumption event?
- why this validation matters now:
  - the predecessor's principal failure was not record shape but transition
    authority. A repaired predecessor-state matrix is insufficient if a
    flexible event can create a protected or completed lifecycle state on its
    candidate side, or if an unchanged record and a development run can carry
    stronger result claims than their evidence supports.

## INTENT

- tension:
  - provide a compact, usable conformance kernel while preserving the exact
    difference between selecting a next action, consuming that action through
    a named event, and merely asserting open-world facts the runtime cannot
    verify.
- target artifact or relation:
  - accepted V3 source -> executable candidate specification -> JSON contract
    -> runtime transition -> tests and CLI result.
- success condition:
  - every V3 closed rule is represented and enforced; every authority-sensitive
    lifecycle stage has one recoverable provenance path; contract acceptance
    never reports a state advance without a changed state; and development
    mode cannot look reviewed even when it loads byte-identical contract data.

## BOUNDARY

- invariants:
  - route placement, meaningful change, event truth, receiver reality,
    authority adequacy, and semantic evidence remain caller/runner judgments;
  - exact event, route, action, owner, evidence-field presence, receiver-label
    continuity, and state change are mechanically decidable;
  - `handoff_offered` introduces handoff-pending state,
    `receiver_accepted` introduces accepted-transfer evidence, and
    `escalation_started` introduces escalation-pending state;
  - a result in explicit development mode is unreviewed regardless of whether
    its loaded JSON happens to match the reviewed digest;
  - stable installation, protocol derivation, and repository-facing V5 status
    remain separate later moves.
- hard no:
  - generic `human_response` manufacturing receiver acceptance without a
    prior offer;
  - any flexible fresh-record event skipping directly into a protected pending
    state whose preceding action was never consumed;
  - an exact-repeat event returning `state_advanced: true`;
  - `mode: development` paired with a reviewed-looking `verified: true` flag;
  - treating caller-asserted labels as authenticated people or authority.
- allowed probes:
  - exact source and candidate hash recomputation;
  - standard-library unit and regression suites;
  - direct in-memory calls against frozen fixtures and contracts;
  - read-only CLI invocations.

## Relation role

- responds to:
  - `artifact-v5-executable-runtime-successor-v2-freeze.md`;
  - `implementation-v5-executable-runtime-successor-v2-codex.md`;
  - the Product repair group consolidated by
    `interpretation-v5-executable-runtime-five-lens-synthesis-codex.md`.
- relation type: validates
- backlink expected in:
  - the successor-V2 five-lens interpretation and any bounded successor repair.

## Context chain followed

- entry artifact:
  - `artifact-space/artifact-v5-executable-runtime-successor-v2-freeze.md`.
- upstream artifacts read:
  - all seven accepted V3 source files;
  - successor executable specification, JSON contract, runtime, fixtures, and
    test module;
  - successor implementation record and local gate;
  - predecessor Product report, five-lens synthesis, Qingxu reconciliation,
    and successor-readiness interpretation as repair context.
- neighboring validations / alternatives / counter-proposals read:
  - no same-round report was used as evidence; every finding below was
    reproduced directly against the frozen object.
- why this chain was enough:
  - it contains the frozen normative oracle, the exact successor object, the
    complete Product repair history, all exposed operations, and all authored
    executable evidence without allowing same-round convergence.

## Tension pressure

- named tension basin:
  - lightweight executable assistance versus complete lifecycle provenance.
- open proposals in basin:
  - accept V2 because the predecessor-side protected-state matrix is repaired;
  - apply one more bounded successor repair for candidate-side lifecycle
    provenance and result truthfulness.
- open counter-paths in basin:
  - reopen V3 only if its action timing and named-event rules contradict each
    other;
  - defer stable integration and protocol derivation until executable
    acceptance.
- pressure status: rising but bounded

## PH-3 axis check

- active hardening mode: on
- structural axis tested here:
  - totality of authority-sensitive lifecycle transitions on both the previous
    and candidate sides of the API.
- nearby axes not resolved by this validation:
  - stable package/API ownership, persistence, service or UI design,
    authenticated actor identity, protocol-pocket derivation, selector wording,
    and generalized live usability.

## PH-2 returnability check

- active returnability mode: on
- source surface tested here:
  - V3 timing and event rules -> runtime event authorization -> result identity
    and authoritative record.
- returnability question tested here:
  - Can a caller distinguish a selected next action from a consumed action,
    recover the actual last-valid authority after failure, and tell reviewed
    conformance from explicit local development?
- nearby returnability questions not resolved by this validation:
  - discovery through stable imports, persisted history, external receiver
    authentication, and public repository entry.
- returnability result: mixed

## VALIDATION

- what was checked:
  - all successor and accepted-source hashes;
  - the complete V3 route, action, owner, record, event, timing, rejection,
    handoff, escalation, closure, reopening, and execution-exit contract;
  - every repair required by the predecessor Product report;
  - predecessor-state event authorization and candidate-state lifecycle
    provenance;
  - receiver-label and source-authority evidence continuity;
  - direct and CLI contract-identity semantics;
  - the 50 successor tests and all 98 repository implementation regressions;
  - promotion and public-surface separation.
- how it was checked:
  - recomputed the seven successor and seven V3 SHA-256 values;
  - traced each V3 closed transition into `v5_contract.json` and
    `v5_runtime.py`;
  - ran
    `PYTHONDONTWRITEBYTECODE=1 python -m unittest implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v2/implementation/src/tests/test_v5_runtime.py`;
  - ran
    `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s implementation/src/tests -p 'test_*.py'`;
  - replayed exact-repeat priority events, flexible-event lifecycle injection,
    prior-offer continuity, and canonical-contract development mode through
    direct library calls and the real CLI.
- positive invariant(s) checked:
  - **Frozen identity passes.** All seven successor hashes and all seven V3
    hashes exactly match the freeze artifact. The contract's canonical JSON
    digest is
    `bfa8710b9b16575c57e558272e2853d51e66977d71f378e3b4526f4453323c9b`.
  - **V3 remains correct and sufficient.** The six-field floor, closed enums,
    compatibility maps, action timing, named release events, no-downgrade
    rules, handoff authority, terminal execution exit, and rejection behavior
    form a coherent executable oracle. The named incomplete-handoff event is a
    caller assertion; time or silence cannot fire it. No normative reopen is
    required by this Product review.
  - **All original Product blockers are directly repaired.** Closed records
    admit only `explicit_reopen`; pending handoff and escalation reject generic
    response and unrelated priority events; ordinary preservation supports all
    three legal owners; explicit reopening works from closed and ordinary
    preserved states; both handoff waiting owners work; changed question reason
    evidence is enforced; receiver labels match exactly; offer/refusal/
    acceptance records require their named authority fields; and rejected
    candidates retain raw input plus the authoritative record.
  - **The minimum interface remains appropriately small.** The library exposes
    validation and one functional transition operation; the CLI is read-only;
    open route and event truth remain caller-side; V3/V4 execution stays out of
    scope.
  - **Closed data and wire behavior pass.** Literal `""` is rejected while
    whitespace-only open text remains non-empty; closed enum whitespace is
    rejected; all declared and absent compatibility pairs are exercised; and
    CLI input/output reject non-finite JSON.
  - **Claim language is substantially improved.** Transition results use
    `contract_accepted`, expose `event_assertion_verified: false`, and carry
    contract id, digest, mode, and a verification field.
  - **Authored and repository suites are green.** The successor suite passes
    50 of 50 tests and the stable implementation regressions pass 98 of 98.
  - **Promotion separation is honest.** The candidate remains basin-local;
    stable implementation destinations, `protocols/v5`, and repository-facing
    status surfaces are explicitly excluded from this acceptance round.
- negative invariant(s) checked:
  - no candidate or V3 source hash drift;
  - no closed, pending-handoff, or pending-escalation release through an
    unauthorized predecessor-side event;
  - no receiver-label mismatch accepted through `receiver_accepted`;
  - no invalid candidate replacing last-valid authority;
  - no claim that event assertions or real receiver authority were verified.
- live produced state inspected:
  - the authored suites produced 50/50 and 98/98 passes;
  - targeted probes produced these additional results:

    | Probe | Actual result | Product meaning |
    | --- | --- | --- |
    | parked hidden-context record + exact same record under `hidden_context_detected` | `contract_accepted: true`, `state_advanced: true`, no diagnostic | unchanged preservation is represented as an advance despite V3's changed-preserved-state rule |
    | escalation candidate + exact same record under `pressure_detected` | `contract_accepted: true`, `state_advanced: true`, no diagnostic | an already-open `escalate` action can be re-reported as consumed advancement without any new state |
    | ordinary question-waiting + `human_response` -> `handoff_only` / `preserve_only` carrying a newly offered receiver | accepted | generic response injects handoff-pending state without `handoff_offered` consuming `handoff_only` |
    | ordinary question-waiting + `human_response` -> `escalation_review` / `preserve_only` | accepted | generic response injects decision-pending state without `escalation_started` consuming `escalate` |
    | ordinary question-waiting + `human_response` -> accepted V3 handoff fixture | accepted | `handoff_accepted_by` can be introduced without any prior `handoff_offered_to`, bypassing the claimed cross-record continuity rule |
    | ordinary question-waiting + `human_response` -> completed generic handoff fixture | accepted | a completed/closed transfer can be manufactured without the named offer and acceptance lifecycle |
    | reviewed contract loaded with explicit `--development-contract` | `mode: development`, `verified: true` | the mode is unreviewed but the adjacent boolean contradicts the executable specification and can be mistaken for reviewed conformance |
- observed effect on coherence:
  - successor V2 coherently protects the *previous* authoritative state, but
    flexible event branches validate only a fresh record's shape. They do not
    prevent that candidate from introducing protected handoff/escalation
    lifecycle stages or acceptance evidence that belong to other named events.
    Separately, the shared success constructor marks every accepted
    nonterminal result as advanced even when the record is byte-for-byte
    unchanged.
- observed effect on returnability:
  - rejection and ordinary recovery are strong, but lifecycle provenance is
    still not fully returnable: a future caller cannot tell whether a recorded
    offer, acceptance, completion, or pending decision actually passed through
    the named transition that establishes its mechanical continuity. The
    `development`/`verified` combination also leaves reviewed status ambiguous
    to a minimally careful consumer.
- observed fit or mismatch:
  - **Fit:** the architecture, scope boundary, functional result, strict record
    validator, protected predecessor-state matrix, and later-integration
    separation remain the right minimum product.
  - **Fit:** V3's timing rule makes the residual lifecycle seam mechanically
    decidable: `next_allowed_action` selects a runner move, and
    `handoff_offered` or `escalation_started` consumes that move before the
    corresponding pending state exists.
  - **Mismatch — candidate-side lifecycle provenance:** `human_response`, and
    by the same branch structure other flexible fresh-record events, can create
    a protected pending or completed handoff/escalation state without the named
    action-consumption event. This defeats the exact receiver continuity the
    repair claims to enforce.
  - **Mismatch — advance truthfulness:** `hidden_context_detected` and
    `pressure_detected` do not require a changed record, while the common
    accepted-result path unconditionally returns `state_advanced: true`.
  - **Mismatch — contract mode truthfulness:** `verified` currently means only
    digest equality, even though the successor specification says explicit
    development results carry `verified: false` and cannot be represented as
    reviewed V3 conformance.
  - **Mismatch — negative oracle:** the 50 tests exhaust predecessor-side
    event authorization but do not test candidate-side protected-state
    introduction, exact-repeat priority events, or the reviewed contract under
    an explicit development-mode request.
- returnability result: mixed
- validation polarity: mixed
- remaining blockers:
  - candidate-side lifecycle provenance guard;
  - changed-record or explicit idempotent-no-op semantics for every accepted
    nonterminal transition;
  - mode-dependent contract verification semantics and adjacent regressions.
- verdict: accept_after_bounded_repair
- suggested continuation:
  - preserve frozen successor V2 and create one basin-local successor containing
    only the three bounded repair groups below, then target revalidate the exact
    new hashes before any integration decision.

## V3 oracle answer

The accepted V3 specification is correct and sufficient for this executable
kernel. Its action timing and event table distinguish:

1. selecting `handoff_only` or `escalate` as the next runner move;
2. consuming that move through `handoff_offered` or `escalation_started`;
3. preserving the resulting pending state until its stronger named release.

The current lifecycle-injection paths skip step 2. That is an executable
authorization defect, not a contradiction in V3. Event occurrence, semantic
adequacy of authority text, and real receiver identity remain outside the
mechanical claim.

## Required bounded repairs

1. **Enforce lifecycle-stage provenance on the candidate side.** A transition
   may introduce handoff-pending state or a new `handoff_offered_to` only
   through `handoff_offered`; it may introduce or change
   `handoff_accepted_by` only through `receiver_accepted` from a pending record
   whose exact offered label matches; and it may introduce
   escalation-pending state only through `escalation_started`. Existing
   protected states may retain their evidence through the already-authorized
   preservation, redirect, acceptance, refusal, resolution, or closure paths.
   Apply the guard to all flexible candidate-producing events, not only
   `human_response`.

2. **Make advancement truthful.** Before returning an accepted nonterminal
   result with `state_advanced: true`, require `candidate != previous`.
   Otherwise reject with a deterministic unchanged-record diagnostic, or
   explicitly represent an accepted idempotent no-op with
   `state_advanced: false`. Add exact-repeat checks for every event whose
   structural postconditions can already match the previous record, including
   hidden-context and pressure events.

3. **Separate mode from digest match.** In explicit development-contract mode,
   set `verified: false` even when the loaded JSON matches the reviewed digest.
   If digest equality remains useful, expose it separately as `digest_match`.
   Test direct-library and CLI behavior for both the canonical and altered
   contract in development mode.

4. **Extend the negative matrix across candidate construction.** For
   `human_response`, `light_step_completed`, `explicit_reopen`, `redirected`,
   and `preserved_state_changed`, test that they cannot introduce protected
   pending stages or handoff acceptance/completion evidence belonging to a
   different named event. Every rejection must keep the previous record
   authoritative, retain the rejected candidate, and report no state advance.

## Specification, implementation, test, and integration disposition

- specification concern:
  - no accepted V3 repair is required. The successor executable specification
    needs only to make its already-implied candidate-side lifecycle provenance
    rule explicit and align development verification wording with output.
- implementation concern:
  - the runtime needs the candidate-side provenance guard, truthful unchanged
    result handling, and mode-dependent verification boolean.
- test concern:
  - add the four adjacent regression groups above; the existing 50 green tests
    do not exercise them.
- later-integration concern:
  - no stable implementation copy, `protocols/v5` derivation, or public status
    update is authorized by this report. Review result-field compatibility and
    stable import ownership only after a successor converges.

## Consensus notes

- arguments for proceed:
  - V3 is a coherent implementation oracle;
  - all frozen identities match;
  - every original Product predecessor-state blocker is repaired;
  - the implementation remains small, functional, strict at the wire, and
    honest about open judgment;
  - all residuals are reproducible and local to transition/result enforcement.
- arguments against immediate acceptance:
  - named handoff and escalation stages can still be injected through weaker
    fresh-record events;
  - two priority-event repeats falsely report advancement;
  - explicit development mode can expose a reviewed-looking verification flag;
  - the current negative matrix does not cover those seams.
- consensus reached:
  - this single Product lens returns `accept_after_bounded_repair`; cross-lens
    interpretation remains separate, and this report authorizes neither
    integration nor promotion.
