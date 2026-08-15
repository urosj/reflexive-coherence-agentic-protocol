# Validation: V5 Executable Runtime Candidate

**Agent:** management-steward
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Independent Management validation of the frozen V5 executable candidate and its V3 oracle
**Depends on:** `implementation-v5-executable-runtime-candidate-codex.md`, `artifact-v5-executable-runtime-candidate-freeze.md`

## Purpose

Determine whether the accepted V3 protocol specification is coherent enough
to govern executable V5 support and whether the frozen candidate enforces its
mechanically decidable authority, ownership, handoff, escalation, closure,
reopening, rejection, auditability, and promotion-boundary requirements.

This validation distinguishes four different failure locations:

1. a contradiction or missing authority decision in the V3 oracle;
2. a faithful-contract defect in `v5_contract.json`;
3. an implementation or test defect in the executable candidate; and
4. a later integration or promotion concern.

It does not treat open placement, evidence, adequacy, or real-world authority
judgments as machine-decidable.

## Validation stance

- target:
  - the seven frozen executable-candidate files;
  - the seven frozen V3 normative-source files.
- strongest axes:
  - authority and responsibility;
  - refusal, closure, and no-downgrade boundaries;
  - handoff and escalation ownership;
  - auditability and failure containment;
  - maintenance and later-promotion boundaries.
- evidence mode:
  - direct source-to-contract-to-code trace;
  - hash verification;
  - full candidate test-suite replay;
  - targeted adversarial in-memory transition probes;
  - no same-round report was read.
- decision rule:
  - accept only if the V3 oracle is operationally determinate and every closed
    authority rule is enforced without an event-level bypass.

## INTENT

- tension:
  - provide useful executable conformance support without letting a valid
    record, caller-asserted event, alternate contract, or passing happy-path
    test silently manufacture authority or release a protected state.
- success condition:
  - exact source lock;
  - closed records reopen only through explicit reopening;
  - receiver identity and source ownership survive handoff;
  - preservation releases only through a determinate named event;
  - escalation release records its source;
  - rejection never advances authority;
  - implementation acceptance does not imply installation or public rollout.

## BOUNDARY

- positive invariants:
  - the last conforming record remains authoritative after every rejected
    transition;
  - no receiver acquires duty or execution authority before accepting the
    offer made to that receiver;
  - closure cannot be left except through an explicit user reopening and a
    new record;
  - `ask_one`, `continue_light`, `handoff_only`, `enter_execution`, and
    `escalate` are consumed by bounded declared events;
  - terminal execution entry creates no further V5 state;
  - open predicates remain runner judgments rather than hidden routing code;
  - stable installation and public-surface changes remain separate decisions.
- hard no:
  - no priority-event escape from a closed session;
  - no acceptance by an identity different from the named offer target;
  - no unanswered-question repeat without a newly recorded bounded reason;
  - no time-only or silent release of `preserve_only`;
  - no indistinguishable conformance result under an unreviewed contract;
  - no promotion inference from this basin-local validation.

## Geometry links

- incoming from:
  - accepted V3 specification candidate at commit `39927d6`;
  - implementation proposal, implementation artifact, and candidate freeze.
- outgoing to:
  - five-lens interpretation;
  - a narrowly reopened V3 handoff-release clarification;
  - a repaired executable successor and targeted revalidation;
  - only after later acceptance, a separate integration/promotion candidate.
- why these links matter:
  - a specification defect must be repaired at its source rather than hidden
    in code;
  - executable defects must not retroactively weaken the accepted intent;
  - no current artifact authorizes writes to stable implementation, protocol,
    or repository-facing surfaces.

## Relation role

- responds to:
  - `artifact:artifact-v5-executable-runtime-candidate-freeze`.
- relation type:
  - `validates`.
- semantic effect:
  - reopens one bounded normative authority seam and records separate
    implementation/test repairs;
  - does not reject the V5 design identity;
  - does not authorize repair, installation, or promotion by itself.

## Context chain followed

- freeze artifact and both SHA-256 inventories;
- all seven V3 source files, with emphasis on runner, route/action,
  record-floor, boundary, evidence, and fingerprint relations;
- executable specification and JSON contract;
- runtime implementation, all fixtures, and all tests;
- clean test replay followed by adversarial transition and contract probes.

This chain was sufficient because the disputed rules are closed relations over
records, actions, owners, named events, and source identity. No natural-language
route classification was needed to expose them.

## Derivation

- source principles:
  - responsibility follows explicit acceptance;
  - refusal and closure rights outrank forward motion;
  - preservation is released by a named event, not elapsed time;
  - executable claims require source fidelity plus negative enforcement;
  - source provenance is part of operational authority;
  - a candidate remains basin-local until a separate promotion decision.
- alternatives considered:
  - accept because all 28 supplied tests pass;
  - return `accept_after_bounded_repair` for code-only repairs;
  - require narrow specification reopening because one release condition is
    not operationally determinate.
- chosen result:
  - `specification_reopen_required`, because the code defects are bounded but
    the non-response/incomplete-handoff authority seam cannot be repaired
    faithfully until the V3 source says what event, evidence, or authorized
    actor may turn non-response into an incomplete handoff.

## PH-3 axis check

- **Boundary — negative at closure enforcement.**
  - V3 clearly says a closed record cannot downgrade without explicit
    reopening.
  - `redirected`, `hidden_context_detected`, and `pressure_detected` are treated
    as priority events before action authorization, so the runtime accepts all
    three against a closed authoritative record and replaces it with a
    non-closed record.
  - The supplied closure test checks only rejection of
    `light_step_completed`; it does not exercise the priority-event bypass.
- **Flow — mixed.**
  - Ordinary action consumption, rejection containment, escalation start,
    terminal execution entry, and the tested handoff paths are functional.
  - After `human_response`, the runtime accepts a new `ask_one` when only other
    fields change and `state_summary` retains the old reason. This fails V3's
    explicit distinct-reason rule and permits mechanical question repetition.
  - V3 itself is underdeterminate where an offered receiver merely “does not
    answer”: the boundary example treats that as refusal/incompleteness, while
    the preservation rule says time does not release `preserve_only` and names
    acceptance or refusal as release events. No actor, evidence, expiry, or
    withdrawal event decides when silence becomes incompleteness.
- **Phase — mixed-positive.**
  - `execution_started` correctly requires V3/V4 plus `enter_execution`,
    rejects a candidate V5 record, and returns the prior V5 record as
    historical.
  - Explicit reopening creates a new non-closed record without mutating the
    caller's closed object.
  - The closed-state priority bypass nevertheless permits phase re-entry under
    an event other than `explicit_reopen`.
- **Scale — positive within the stated candidate scope.**
  - The code does not select routes, decide pressure, judge evidence, or claim
    to run V3/V4.
  - Stable implementation paths, `protocols/v5`, and repository-facing status
    surfaces remain untouched.
  - The implementation specification keeps public rollout and protocol-pocket
    derivation separate.
- **Stability — mixed.**
  - All frozen candidate and V3 hashes match, all 27 fixtures conform, and the
    complete supplied suite passes.
  - The public constructor and CLI accept an alternate contract without
    verifying its relationship to the frozen V3 source. An in-memory probe
    added `unreviewed_route` and the runtime accepted it with no diagnostic.
    That behavior may be useful for development, but its outputs are not
    provenance-distinguishable and therefore cannot carry stable conformance
    authority as currently shaped.

## PH-2 returnability check

- result:
  - `repair-path-visible-but-not-yet-safe`.
- positive:
  - the executable specification gives a clear entry order, API, event table,
    diagnostics, non-goals, and possible later destinations;
  - deterministic diagnostics and functional results preserve rejected raw
    input and the last valid record in the tested rejection paths;
  - source paths and hashes make the intended predecessor recoverable.
- limiting conditions:
  - a maintainer following only the green suite would miss the closure,
    receiver-identity, and repeated-question bypasses;
  - an alternate contract can produce an accepted result without an output
    marker separating reviewed V3 conformance from local experimentation;
  - the specification does not yet tell a returning steward who may declare a
    non-answer to be an incomplete handoff.

## VALIDATION

### Frozen-object and supplied-gate results

| Check | Result | Observation |
| --- | --- | --- |
| Seven executable candidate hashes | Pass | All match the freeze artifact exactly |
| Seven V3 normative hashes | Pass | All match the freeze artifact exactly |
| V3 closed contract copied into JSON | Pass for enums and compatibility | Routes, actions, owners, six fields, 33 triggered fields, foreground axes, and compatibility tables align |
| Accepted example fixtures | Pass | All 27 fixture records conform |
| Supplied candidate suite | Pass | 28 of 28 tests pass |
| Rejection authority | Pass in exercised invalid-input paths | Raw candidate is returned and prior valid record remains authoritative |
| Stable-path isolation | Pass | Candidate remains under the implementation basin |
| Same-round independence | Pass | No same-round report was read |

Passing this gate is useful evidence, but it is not sufficient because its
negative space omits the authority combinations below.

### Specification-oracle finding

#### S1 — silence versus incomplete handoff is not operationally determinate

`route-action-table.md` states that `preserve_only` is not released by time and
names receiver acceptance or refusal among its release events. The refused or
incomplete boundary example also classifies “does not answer” with refusal and
incompleteness. Silence alone is neither acceptance nor refusal, and the source
does not name an expiry, offer-withdrawal, authorized cancellation,
receiver-unavailability declaration, or evidence field that turns silence into
a release event.

This is an authority defect, not merely a missing test: a runtime should not
invent who can end a receiver's pending opportunity or when. The V3 source
must first distinguish:

- pending non-response, which remains `preserve_only` and authoritative;
- explicit refusal;
- objectively or authoritatively declared inability to accept; and
- offer withdrawal or expiry, if V5 intends either to be a release event.

The correction may remain small, but it belongs in the normative candidate
and its boundary example, transition table, and fingerprint before the runtime
event can be accepted as faithful.

### Implementation and test findings

#### I1 — priority events bypass explicit reopening

Observed probes from `boundary_refusal`:

| Event | Runtime result | New route |
| --- | --- | --- |
| `redirected` | accepted | `handoff_only` |
| `hidden_context_detected` | accepted | `parked` |
| `pressure_detected` | accepted | `escalation_review` |

`transition()` checks priority events before the closed action's allowed-event
set. V3 requires a closed record to remain authoritative until explicit user
reopening creates a new record. The runtime must reject every event from
`closed` except `explicit_reopen` (a repeated close may be a no-op, but must not
be reported as state advance), and tests must cover every declared event from
a closed record.

#### I2 — receiver acceptance does not bind to the offered identity

A pending record offered to `named receiving runner` was accepted with
`handoff_accepted_by: different receiving runner`. The runtime checks only
that both strings exist. This violates the closed cross-record relation that
the named receiver accepts the named offer and can transfer execution or close
the source under a different identity.

The repair must require
`candidate.handoff_accepted_by == previous.handoff_offered_to` for V3, V4, and
generic handoffs. Refusal/incomplete records must likewise retain the offered
identity. Add mismatch, missing-identity, and no-pending-offer tests for all
three route families. Require an explicit source-authority assertion at offer,
acceptance, and refusal postconditions where the V3 examples make authority
movement material.

#### I3 — repeat protection does not enforce a newly recorded reason

From `boundary_question_waiting`, a `human_response` transition to `ask_one`
was accepted while `state_summary` remained `one bounded question has been
asked`. V3 says renewed `ask_one` requires a distinct bounded reason recorded
in `state_summary`.

When `human_response` yields `ask_one`, require `state_summary` to differ from
the prior record. Semantic distinctness remains a runner judgment, but the
mechanical evidence field cannot remain unchanged. Add negative tests for a
new `ask_one` with unchanged or recycled state-summary evidence.

#### I4 — conformance authority is not bound to a reviewed contract

`V5Runtime(contract)` and CLI `--contract` allow an altered contract to accept
values absent from V3; the result carries no contract digest, source commit, or
review status. This is not a V3 semantic defect, but it is an implementation
and later-integration governance gap.

Before promotion, either:

- make frozen-contract verification mandatory for conformance mode and expose
  a separately named development mode; or
- include verified contract identity in every result and refuse a conformance
  claim when source hashes/closed contract do not match the reviewed lock.

Validate the contract's own schema and add tampered-contract, source-drift,
and result-provenance tests.

### Failure containment and auditability

- positive:
  - invalid records are not normalized or defaulted;
  - raw input and deterministic field/rule diagnostics are returned;
  - candidate and previous objects are copied rather than mutated;
  - terminal V5 exit is explicit;
  - escalation release requires a non-empty decision-source field.
- incomplete:
  - accepted event postconditions can still misstate closure, receiver, and
    renewed-question authority;
  - the stateless library relies on its caller to persist history, so later
    integration must preserve accepted/rejected event results and contract
    identity rather than treating the returned record alone as an audit log.

### Exact bounded repair sequence

1. Reopen only the V3 handoff release rule and clarify non-response,
   incompleteness, withdrawal/expiry if allowed, declaration authority, and
   required recorded evidence.
2. Produce a successor contract/runtime candidate locked to that repaired
   source; do not modify the frozen candidate.
3. Block every non-reopen transition from a closed authoritative record.
4. Bind acceptance/refusal identities to the previous named offer and require
   the authority evidence selected by the repaired specification.
5. Enforce changed `state_summary` evidence when a human response authorizes a
   renewed `ask_one`.
6. Bind conformance results to a verified contract identity or clearly
   separate non-conformance development mode.
7. Add exhaustive closed-state/event, handoff identity, renewed-question,
   incomplete-handoff, and tampered-contract negative tests; rerun the full
   implementation regression suite.

### Observed effects

- what was checked:
  - frozen identity, V3 oracle coherence, full closed contract, runtime event
    enforcement, test coverage, source authority, handoff and escalation,
    closure/reopening, failure containment, and promotion boundaries.
- how it was checked:
  - direct seven-file V3 review; contract and source comparison; source-level
    inspection; 28-test replay; adversarial event and altered-contract probes.
- observed effect on coherence:
  - the overall V5 model remains coherent, but one normative handoff-release
    authority seam and four executable/governance enforcement seams prevent a
    conformance claim.
- observed effect on returnability:
  - the repair path is bounded and recoverable, but the current green suite
    overstates operational closure.
- observed fit or mismatch:
  - record validation and most transition families fit V3; closed-state
    precedence, named-receiver continuity, renewed-question evidence, and
    reviewed-contract authority do not.
- returnability result:
  - `repair-path-visible-but-not-yet-safe`.
- validation polarity:
  - `mixed`.
- verdict:
  - `specification_reopen_required`.
- suggested continuation:
  - synthesize all five independent reports, reopen the single V3 handoff
    authority seam if confirmed, then create one bounded executable successor
    covering the separate implementation findings and target-revalidate the
    affected lenses.
- spark recommendation:
  - none; keep the repair inside the existing specification/implementation
    lineage rather than widening scope.

## Consensus notes

- arguments for proceed after repair:
  - frozen provenance is exact;
  - the closed enums and compatibility matrices align;
  - validation, diagnostics, raw-input preservation, ordinary action
    consumption, escalation start/release recording, and terminal execution
    exit are materially implemented;
  - all findings have bounded local repairs and do not reopen V5's identity.
- arguments against accepting this candidate:
  - a closed record can currently be replaced without explicit reopening;
  - authority can transfer to a receiver other than the one offered;
  - the one-question rule can be mechanically reauthorized without new reason
    evidence;
  - silence can be declared incomplete without a normative authority rule;
  - an unreviewed contract can produce an indistinguishable accepted result.
- consensus reached:
  - none; this is one independent lens and no same-round report was read.

## Activity trace

- actor:
  - management-steward.
- purpose:
  - independent governance and operational validation of the frozen V5
    executable candidate against the frozen accepted V3 source.
- local basin:
  - `2026-08-15-V5ExecutableImplementationCandidate`.
- entry surface:
  - `artifact-v5-executable-runtime-candidate-freeze.md`.
- candidate mutation:
  - none.
- same-round peer reports read:
  - none.
- result:
  - narrow specification reopening required before the executable repairs can
    make a faithful conformance claim.
