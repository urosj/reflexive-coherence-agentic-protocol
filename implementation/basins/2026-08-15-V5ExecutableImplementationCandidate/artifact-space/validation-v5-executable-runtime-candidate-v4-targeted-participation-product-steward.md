# Validation: V5 Executable Runtime Candidate V4 Targeted — Product Lens

**Agent:** participation-product-steward
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Independent Product revalidation of frozen executable candidate V4 against accepted protocol V3, the unchanged 22-requirement oracle, and repair clusters R1–R4, emphasizing lifecycle re-entry, successive handoff returnability, bounded contract claims, and promotion separation
**Depends on:** `validation-v5-executable-runtime-candidate-v3-targeted-participation-product-steward.md`, `interpretation-v5-executable-runtime-candidate-v3-five-lens-synthesis-codex.md`, `implementation-v5-executable-runtime-candidate-v4-codex.md`, `artifact-v5-executable-runtime-candidate-v4-freeze.md`, `validation-v5-executable-runtime-candidate-v4-local-gate-codex.md`, `artifact-v5-executable-runtime-candidate-v3-acceptance-contract.md`

## Purpose

Determine whether frozen candidate V4 closes the Product counterexamples from
candidate V3 and fully realizes R1–R4 without changing accepted protocol V3,
the pre-implementation acceptance closure, or the bounded product surface.
The decisive Product question is not only whether one accepted handoff can
leave its immediate state, but whether the resulting history remains usable
through a later, separately authorized handoff lifecycle.

## Validation stance

- target artifact(s):
  - all seven files frozen under `candidate-v4/`;
  - the unchanged acceptance JSON and self-check under
    `acceptance-contract-v1/`;
  - all seven accepted V3 normative files at commit `39927d6`;
  - the frozen candidate V3 predecessor envelope;
  - the R1–R4 implementation, contract, test, CLI, and trace claims.
- validation question:
  - Is candidate V4 a complete, minimum-useful executable V5 kernel whose
    authority-bearing records can re-enter, take every authorized safety or
    return path, and begin a later handoff without contradictory phase
    evidence?
- admission rule:
  - every blocker below must reproduce against the frozen bytes and map to a
    frozen requirement. Authentication, persistence, routing policy,
    integration, deployment, and stronger semantic verification remain
    nonblocking and out of scope.

## INTENT

- tension:
  - retain accepted-transfer history strongly enough to preserve provenance,
    but not so permanently that the historical field disables a later named
    transfer lifecycle.
- target artifact or relation:
  - accepted V3 source -> frozen acceptance oracle -> R1–R4 successor contract
    -> public record validation and transition -> authoritative returnable
    state.
- success condition:
  - every candidate V3 Product counterexample has a reproducible conforming
    successor path; malformed contracts and false trace evidence reject; and a
    reachable state with historical acceptance can still consume a newly
    selected `handoff_only` action through `handoff_offered`.

## BOUNDARY

- invariants:
  - event truth, real receiver identity, real authority, semantic route fit,
    and meaningfulness remain caller/runner judgments;
  - static field evidence, label equality, source-state authorization,
    candidate lifecycle ingress, and named action consumption remain
    mechanically decidable;
  - pending and refused handoff candidates cannot carry
    `handoff_accepted_by`;
  - historical acceptance may remain through later authorized records, but it
    cannot make a newly authorized handoff impossible;
  - stable installation, derived `protocols/v5`, persistence, public status,
    and deployment remain later moves.
- hard no:
  - authorityless contextual records becoming last-valid state;
  - an accepted-history safety exit that works only when provenance is
    silently dropped;
  - a conforming, reachable `handoff_ready` state whose sole consuming event
    has no possible conforming pending candidate;
  - malformed nested development contracts or false trace symbols being
    accepted;
  - treating asserted labels as authenticated actors.
- allowed probes:
  - exact hash and canonical-digest recomputation;
  - standard-library candidate, oracle, and repository suites;
  - direct in-memory transition sequences using frozen fixtures;
  - in-memory malformed-contract mutations and read-only subprocess CLI
    invocations;
  - independent AST, Markdown-anchor, contract-branch, and test-name trace
    resolution.

## Relation role

- responds to:
  - `artifact-v5-executable-runtime-candidate-v4-freeze.md`;
  - R1–R4 in
    `interpretation-v5-executable-runtime-candidate-v3-five-lens-synthesis-codex.md`;
  - the Product defects in
    `validation-v5-executable-runtime-candidate-v3-targeted-participation-product-steward.md`.
- relation type: validates
- backlink expected in:
  - the candidate-V4 five-lens interpretation and any bounded successor repair.

## Context chain followed

- entry artifact:
  - `artifact-space/artifact-v5-executable-runtime-candidate-v4-freeze.md`.
- upstream artifacts read:
  - this lens's candidate V3 report;
  - the candidate V3 five-lens synthesis;
  - candidate V4 implementation record and local gate;
  - acceptance artifact, JSON, and self-check;
  - all seven accepted V3 normative sources;
  - candidate V4 specification, contract, runtime, fixtures, tests, and live
    checks.
- neighboring validations / alternatives / counter-proposals read:
  - no same-round candidate-V4 role report was read. All results below were
    reproduced directly against the frozen candidate.
- why this chain was enough:
  - it contains the immutable source and oracle, exact predecessor
    counterexamples, bounded repair authorization, candidate implementation,
    and all public executable claims without same-round convergence.

## Tension pressure

- named tension basin:
  - historical provenance versus renewable lifecycle authority.
- open proposals in basin:
  - accept V4 because R1–R4 authored tests are green;
  - apply one further bounded phase-retirement repair because R2's retained
    history blocks a subsequent handoff.
- open counter-paths in basin:
  - reopen the oracle only if the successive-handoff behavior cannot map to
    its existing source-state, ingress, phase, and handoff-postcondition rules;
  - keep public integration and protocol derivation deferred.
- pressure status: bounded

## PH-3 axis check

- active hardening mode: on
- structural axis tested here:
  - lifecycle totality across more than one authority-bearing handoff cycle.
- nearby axes not resolved by this validation:
  - authenticated identity, persistence, service/UI ownership, concurrency,
    deployment, and stable package discovery.

## PH-2 returnability check

- active returnability mode: on
- source surface tested here:
  - accepted handoff -> safety interruption -> human response -> new
    `handoff_ready` record -> `handoff_offered` -> protected pending handoff.
- returnability question tested here:
  - Can the prior accepted receiver remain historically visible without
    preventing the runner from offering a later transfer to a new receiver?
- nearby returnability questions not resolved by this validation:
  - persisted multi-session history and external receiver authentication.
- returnability result: mixed

## VALIDATION

- what was checked:
  - every hash listed in the candidate V4 freeze, including candidate V4,
    oracle, accepted V3, and frozen candidate V3 predecessor files;
  - canonical parsed machine-contract identity;
  - all candidate V3 Product counterexamples;
  - R1 static authority evidence and authorityless re-entry;
  - R2 accepted V3/V4 priority, redirect, closure, reopening, history-change,
    and successive-handoff behavior;
  - R3 old and adjacent nested-shape mutations plus deterministic CLI failure;
  - R4 frozen-source association, typed runtime-symbol, contract-branch,
    diagnostic, anchor, and test-name resolution;
  - the accepted V3/oracle correctness and all 22 requirement dispositions;
  - candidate, oracle, and repository test suites;
  - candidate V3/V4 tree delta and promotion separation.
- how it was checked:
  - recomputed SHA-256 for 23 frozen files before semantic review;
  - recomputed the canonical contract digest through candidate V4's own
    canonicalizer;
  - ran
    `PYTHONDONTWRITEBYTECODE=1 python -m unittest implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/acceptance-contract-v1/test_acceptance_contract.py`;
  - ran
    `PYTHONDONTWRITEBYTECODE=1 python -m unittest implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v4/implementation/src/tests/test_v5_runtime.py`;
  - ran
    `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s implementation/src/tests -p 'test_*.py'`;
  - replayed the exact Product V3 inputs, then the V4 history-preserving forms;
  - executed a valid seven-transition accepted-history return path and a
    separate accepted-history-to-new-handoff path;
  - independently resolved the complete requirement trace through Python AST,
    contract traversal, Markdown anchors, and test-class methods;
  - ran malformed nested data through development library initialization and
    the real CLI.
- positive invariant(s) checked:
  - **Frozen identity passes.** The seven candidate V4 hashes are
    `df4f905d4dd0495d9e65f7c6537258e15454883e6d19a0a0d234ba6cdf02270a`,
    `6ab94c9d90e72311431ee261c4ca9d908924d153b8b7023034ab2858d5d7520c`,
    `83721a9d002330677fda519e961ad53e6d2e4955766c6efb9e32da164f736d16`,
    `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc`,
    `19919decb87bb1eb23b5652be920a17855113605feaaeb3585c6d694f5def9b0`,
    `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f`,
    and `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a`.
    Both oracle hashes, all seven accepted V3 hashes, and all seven candidate
    V3 predecessor hashes also match the freeze. The canonical V4 contract
    digest is
    `bad53a3125e0b26372ed29425c22c75d4d17cfe94fb9933358a0c454e459f12f`.
  - **Accepted protocol V3 and the oracle remain correct and sufficient.** The
    existing ordered source classes, named handoff action consumption,
    candidate pending ingress, phase evidence, and postcondition requirements
    directly admit the one residual below. No new event, field, policy, or
    omitted normative requirement is needed.
  - **R1 closes the prior Product authority defect.** Removing
    `source_authority` from pending, accepted, completed, and refused frozen
    handoff records now makes `validate_record` reject with
    `missing_event_evidence`. An authorityless accepted V3 record cannot enter
    terminal execution and returns `invalid_authoritative_record` without
    state advance. The named V3 offer fixture is covered as well. The generic
    pre-offer `handoff_ready` fixture remains valid without authority because
    it carries no offered or accepted receiver evidence; this matches the
    oracle's rejected-overreach boundary.
  - **R2 closes the original immediate dead ends.** The exact old raw target
    fixtures still reject because they drop historical acceptance, but adding
    unchanged `handoff_accepted_by` and a source-authority assertion produces
    accepted, advancing hidden-context, pressure, redirect, and closure exits
    for both V3 and V4 execution routes. Generic completed handoff similarly
    reopens when history is retained. Dropped or relabeled acceptance evidence
    rejects.
  - **R3 closes the Product mutation set.** Numeric judgment entries, an
    undeclared transition-rule member, and a numeric trace id all reject in
    development mode. Adjacent non-object trace, duplicate judgment,
    required/triggered overlap, wrong transition metadata type, sixteenth
    event, and incomplete partition mutations reject. Non-object trace and
    non-object compatibility-map CLI inputs both return status 2 with an empty
    stdout and a JSON error on stderr.
  - **R4 is evidentially resolved.** Independent resolution found 22/22
    requirement rows, 58 source references, 50 typed runtime/contract rules,
    and 64 positive/negative test references with zero unresolved items. All
    frozen normative associations and candidate-local replacements resolve.
  - **The minimum interface and judgment boundary remain fit.** The runtime
    validates records and functional transitions without selecting routes,
    authenticating labels, persisting state, or claiming event truth.
  - **Authored and repository evidence is green.** The oracle passes 8/8,
    candidate V4 passes 70/70, and repository implementation regressions pass
    98/98.
  - **The repair delta is bounded.** Only the candidate specification,
    contract, runtime, and tests differ from candidate V3. Fixtures and live
    checks remain byte-identical; no stable implementation or public protocol
    surface changed.
- negative invariant(s) checked:
  - no frozen identity drift;
  - no authorityless accepted or pending re-entry;
  - no accepted-history safety exit that drops or relabels the accepted
    receiver;
  - no malformed nested contract accepted by the probed library/CLI paths;
  - no false source, runtime symbol, contract branch, or test name in the
    reviewed trace;
  - no event-truth or real-authority verification claim.
- live produced state inspected:
  - direct probes produced these results:

    | Probe | Actual result | Frozen admission | Product meaning |
    | --- | --- | --- | --- |
    | pending, accepted, completed, or refused handoff record without `source_authority` -> `validate_record` | each rejects with `missing_event_evidence` | `A-AUTHORITY-DISPOSITION` | authority disposition now survives public record re-entry |
    | authorityless accepted V3 -> `execution_started` | rejects, no advance, `invalid_authoritative_record` plus `missing_event_evidence` | `A-AUTHORITY-DISPOSITION`, `A-EXECUTION-TERMINAL` | terminal entry cannot launder an authorityless snapshot |
    | accepted V3/V4 -> hidden context, pressure, redirect, or closure with retained history | all eight route/event combinations accept and advance | R2; `A-SOURCE-STATE-AUTHORIZATION`, `A-PRIORITY-POSTCONDITIONS`, `A-CLOSURE-REOPEN-REDIRECT` | the original immediate lifecycle-egress dead ends are repaired |
    | completed generic handoff -> explicit reopen with retained history | accepts and advances | `A-CLOSURE-REOPEN-REDIRECT` | generic source closure can return to a newly selected route |
    | accepted history -> hidden context -> human response -> pressure -> escalation start -> escalation resolution -> closure -> explicit reopen | all seven transitions accept and advance | R1–R2 | retained history remains usable through an extended safety and return path |
    | old Product shape mutations: numeric judgment, extra transition member, numeric trace id | all reject during development initialization | `A-CONTRACT-SHAPE` | the three Product R3 gaps are closed |
    | independent trace resolution | 22 rows, 58 sources, 50 rules, 64 tests, zero errors | `A-REQUIREMENT-TRACE` | trace relations are structural rather than coincidental token presence |
    | accepted history -> hidden context -> `human_response` selecting a fresh `handoff_only` record with retained history | accepts and advances; resulting record validates and classifies as `handoff_ready` | `A-SOURCE-STATE-AUTHORIZATION` | the new transfer is reachable through declared events, not a synthetic invalid source |
    | that reachable historical `handoff_ready` -> `handoff_offered` -> pending candidate with old `handoff_accepted_by` removed | rejects, no advance, `invalid_handoff_phase_evidence` | `A-SOURCE-STATE-AUTHORIZATION`, `A-CANDIDATE-HANDOFF-INGRESS`, `A-HANDOFF-PHASE-EVIDENCE`, `A-HANDOFF-POSTCONDITIONS` | the runtime treats retirement of obsolete history as a forbidden acceptance change |
    | same `handoff_offered` candidate retaining old `handoff_accepted_by` | rejects, no advance, `invalid_handoff_phase_evidence` | `A-HANDOFF-PHASE-EVIDENCE` | pending correctly forbids accepted evidence, so no alternate conforming candidate exists |
- observed effect on coherence:
  - candidate V4 coherently repairs static authority, one-step accepted-history
    egress, contract shape, and trace evidence. The remaining mismatch appears
    only when those repairs interact across a second handoff: R2 requires old
    acceptance to remain through the path into `handoff_ready`, but the
    candidate-side comparison treats removal at `handoff_offered` as if an
    unrelated event changed the asserted receiver. Keeping the field is also
    invalid because the newly pending handoff cannot claim acceptance.
- observed effect on returnability:
  - first-order returnability is strong and the extended safety/reopen path is
    functional. Successive transfer returnability is not: a reachable,
    conforming, action-ready record advertises `handoff_offered` as its sole
    consuming action event, yet neither possible treatment of old acceptance
    evidence can produce a conforming pending record. The prior record remains
    authoritative after rejection, but the requested next move cannot occur.
- observed fit or mismatch:
  - **Fit:** R1, immediate R2 exits, R3, and R4 are substantively repaired.
  - **Fit:** accepted V3 and the 22-requirement oracle remain the right bounded
    product specification; no scope expansion is required.
  - **Fit:** the runtime remains small, functional, strict at the wire, honest
    about caller assertions, and basin-local.
  - **Mismatch:** historical `handoff_accepted_by` has no bounded retirement
    rule when `handoff_offered` explicitly starts a later lifecycle. The
    source-state matrix authorizes the event and the candidate-ingress rule
    requires pending state, but the phase-evidence comparison makes that
    conjunction unrealizable.
- returnability result: mixed
- validation polarity: mixed
- remaining blockers:
  - phase-safe retirement of prior acceptance evidence when a new
    `handoff_offered` event consumes a reachable historical `handoff_ready`
    record.
- verdict: accept_after_bounded_repair
- suggested continuation:
  - preserve frozen candidate V4 and make one strictly bounded successor that
    adds the new-handoff-after-history counterexample to the oracle-mapped
    regression suite and permits exactly the phase retirement needed at the
    named new-offer boundary; revalidate that hash before integration.

## V3 and oracle answer

Accepted protocol V3 and the frozen acceptance oracle remain correct and
sufficient. The counterexample already maps to four frozen rules:

1. `A-SOURCE-STATE-AUTHORIZATION` classifies the reachable source as
   `handoff_ready` and authorizes `handoff_offered`;
2. `A-CANDIDATE-HANDOFF-INGRESS` says that event consumes `handoff_only` and is
   the exclusive legal entrance into pending handoff;
3. `A-HANDOFF-PHASE-EVIDENCE` forbids acceptance evidence in the new pending
   candidate;
4. `A-HANDOFF-POSTCONDITIONS` requires a same-route pending record with the
   new offered label and source authority.

The implementation must distinguish retiring obsolete historical acceptance
at this explicit new-lifecycle boundary from introducing or relabeling a
claimed accepter through a weaker event. That is a bounded reconciliation of
existing requirements, not a new event, field, policy, or oracle requirement.

## Frozen requirement disposition

| Requirement | Product result | Evidence |
| --- | --- | --- |
| `A-RECORD-FLOOR` | pass | global fields, triggered literal strings, enums, unknown fields, and compatibility pairs remain enforced |
| `A-SOURCE-STATE-AUTHORIZATION` | mismatch | a reachable historical `handoff_ready` source authorizes `handoff_offered`, but the event has no conforming pending candidate |
| `A-CANDIDATE-HANDOFF-INGRESS` | mismatch | the named event is correctly exclusive to pending ingress but cannot perform that ingress after retained history |
| `A-CANDIDATE-ESCALATION-INGRESS` | pass | escalation ingress and retained-history escalation paths accept only through `escalation_started` |
| `A-PENDING-OWNER-INVARIANT` | pass | both protected pending classes retain human-content or human-choice ownership |
| `A-HANDOFF-PHASE-EVIDENCE` | mismatch | pending correctly forbids old acceptance, but the runtime also forbids retiring it at the explicit new-offer boundary |
| `A-AUTHORITY-DISPOSITION` | pass | static presence, accepted transfer change, refusal/continuity, direct re-entry, CLI, and terminal negatives pass |
| `A-QUESTION-CONSUMPTION` | pass | question consumption and renewed-question reason remain closed |
| `A-LIGHT-STEP-CONSUMPTION` | pass | one fresh changed light step is required |
| `A-HANDOFF-POSTCONDITIONS` | mismatch | `handoff_offered` cannot produce the required pending result from one conforming reachable handoff-ready subclass |
| `A-ESCALATION-POSTCONDITIONS` | pass | escalation start, waiting, named resolution, and exit pass with retained history |
| `A-PRESERVATION-CHANGE` | pass | changed-record, route/action, protected owner, and evidence rules pass |
| `A-CLOSURE-REOPEN-REDIRECT` | pass | accepted-history redirect/closure and completed-history reopening now accept; dropped history rejects |
| `A-PRIORITY-POSTCONDITIONS` | pass | V3/V4 hidden-context and pressure exits accept with retained history and reject dropped/relabelled history |
| `A-EXECUTION-TERMINAL` | pass | valid V3/V4 execution entry is terminal; authorityless entry rejects |
| `A-NO-IDEMPOTENT-ADVANCE` | pass | exact-repeat nonterminal candidates reject without advance |
| `A-REJECTION-AUTHORITY` | pass | every probed failure retains raw input and last-valid authority without advance |
| `A-STRICT-JSON` | pass | malformed and non-finite CLI inputs reject deterministically |
| `A-RESULT-CLAIMS` | pass | contract acceptance, caller-asserted event truth, mode, reviewed identity, and digest match remain separated |
| `A-CONTRACT-SHAPE` | pass | old and adjacent R3 malformed nested structures reject; probed CLI failures are deterministic |
| `A-REQUIREMENT-TRACE` | pass | 22 requirements, 58 sources, 50 typed rules, and 64 test references resolve independently |
| `A-JUDGMENT-BOUNDARY` | pass | no real event, identity, authority, meaning, persistence, integration, or deployment fact is inferred |

## Required bounded repair

1. **Retire old acceptance evidence only at an explicit new-handoff
   boundary.** When a conforming non-pending `handoff_ready` source carries
   historical `handoff_accepted_by`, permit `handoff_offered` to clear that
   obsolete field while producing the required protected pending candidate.
   Continue to reject its removal, introduction, or relabeling through weaker
   events, and continue to forbid it on every pending or refused result.

2. **Preserve the new lifecycle's own continuity.** The pending candidate must
   carry the newly offered receiver label and a literal non-empty
   `source_authority`; later acceptance must equal that new label and change
   its authority disposition. Do not reuse the old accepted receiver as the
   new offer by default.

3. **Add an end-to-end regression, not only a synthetic source.** Start from a
   frozen accepted V3 or V4 record, take a valid interruption, process a human
   response into a fresh `handoff_only` state with history retained, consume
   `handoff_offered`, and verify the new pending state. Add negative neighbors
   for clearing history under `human_response` or a priority event and for
   retaining old acceptance in the pending candidate.

## Nonblocking observations

- A raw record carrying historical acceptance remains a caller assertion; the
  runtime does not and should not authenticate the original event.
- Candidate V4 prose describes later source-authority evidence as unchanged,
  while the runtime guarantees presence rather than immutable text outside
  receiver acceptance. The frozen authority requirement does not prohibit a
  later record from restating its current disposition, so this is not admitted
  as a Product blocker. A successor can narrow that wording to evidence
  continuity unless immutability is separately justified by a frozen rule.
- A generic pre-offer `handoff_ready` record without `handoff_offered_to` does
  not yet carry mechanically identifiable offer evidence and therefore need
  not contain `source_authority`; this is distinct from the V3 named-receiver
  offer and the protected pending state.

## Specification, implementation, test, and integration disposition

- specification concern:
  - accepted V3 needs no repair. Candidate-local prose should name retirement
    of obsolete acceptance evidence at a later explicit `handoff_offered`
    boundary and avoid overclaiming source-authority text immutability.
- implementation concern:
  - refine `_check_candidate_lifecycle_ingress` so phase retirement for this
    one new-offer transition is distinct from unauthorized receiver-evidence
    introduction or relabeling.
- test concern:
  - add the reachable multi-hop successor-handoff flow and its negative
    neighbors; the current 70 tests cover only immediate accepted-history
    exits.
- later-integration concern:
  - no stable implementation copy, protocol derivation, repository-facing
    documentation, persistence, authentication, or deployment work is
    authorized by this report.

## Consensus notes

- arguments for proceed:
  - all 23 frozen hashes and the canonical contract digest match;
  - 8 oracle, 70 candidate, and 98 repository tests pass;
  - R1, first-order R2, R3, and R4 are independently reproduced as repaired;
  - the remaining counterexample is one deterministic lifecycle interaction
    already covered by four frozen requirements;
  - accepted V3, the oracle, the small interface, and promotion separation all
    remain fit.
- arguments against immediate acceptance:
  - a reachable source advertises `handoff_offered` but cannot produce either
    form of pending candidate;
  - the defect appears precisely after legitimate history retention, so it is
    a product returnability failure rather than an artificial malformed input;
  - the authored suite has no successive-handoff-after-history case.
- consensus reached:
  - this Product lens requires one narrowly scoped lifecycle successor repair.
    Cross-lens interpretation remains separate, and this report authorizes
    neither integration, protocol derivation, nor repository-facing
    promotion.
