# Validation: V5 Executable Runtime Candidate V3 Targeted — Product Lens

**Agent:** participation-product-steward
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Independent Product revalidation of frozen candidate V3 against the accepted V3 pocket and the 22-requirement pre-implementation closure, emphasizing usable lifecycle authority, participation protection, returnability, bounded claims, and promotion separation
**Depends on:** `implementation-v5-executable-runtime-candidate-v3-codex.md`, `artifact-v5-executable-runtime-candidate-v3-freeze.md`, `artifact-v5-executable-runtime-candidate-v3-acceptance-contract.md`, `validation-v5-executable-runtime-candidate-v3-local-gate-codex.md`, `validation-v5-executable-runtime-successor-v2-targeted-participation-product-steward.md`

## Purpose

Determine independently whether the accepted V3 specification pocket remains
correct and sufficient for the bounded record-and-transition kernel, and
whether frozen candidate V3 fully implements every requirement in the
pre-implementation acceptance closure. This Product pass focuses on whether a
minimal caller can rely on the public validator and transition result to
preserve participation boundaries and lifecycle provenance without silently
losing authority evidence or making an authorized return path unusable.

## Validation stance

- target artifact(s):
  - the seven frozen candidate files under `candidate-v3/`;
  - the two files under `acceptance-contract-v1/`;
  - the seven accepted V3 normative files under the frozen
    `specification-candidate-v3/protocols/v5/` source path at commit `39927d6`;
  - the claimed 22-requirement trace and the library/CLI behavior it supports.
- validation question:
  - Does candidate V3 provide the smallest useful and truthful conformance
    kernel, with every frozen lifecycle rule mechanically enforced and every
    V3-authorized redirect, precedence, reopening, and execution outcome still
    usable?
- admission rule:
  - a candidate blocker below is admitted only through a frozen requirement
    identifier and reproducible behavior. No authentication, persistence,
    integration, routing-policy, deployment, or stronger semantic-verification
    preference is used as a blocker.

## INTENT

- tension:
  - preserve a compact record-and-transition interface while ensuring that
    accepted transfer evidence, authority disposition, and protected waiting
    states remain recoverable across later transitions.
- target artifact or relation:
  - accepted V3 source -> frozen acceptance closure -> executable candidate
    contract -> public validation and transition results -> tests and CLI.
- success condition:
  - the normative pocket is coherent; all 22 frozen requirements have working
    positive and negative behavior; public validation cannot admit an
    impossible or authorityless contextual record; and a prior accepted
    handoff does not disable V3-authorized precedence, redirect, or reopening.

## BOUNDARY

- invariants:
  - event truth, semantic route fit, meaningfulness, real receiver identity,
    and real authority remain caller/runner judgments;
  - event vocabulary, state classes, record fields, exact label continuity,
    contextual evidence presence, candidate ingress, and state change are
    mechanically decidable;
  - acceptance evidence cannot appear before receiver acceptance, but
    historical acceptance must not make later authorized state changes
    impossible;
  - offer, pending, accepted, and refused handoff records retain a named
    `source_authority` disposition;
  - stable installation, protocol derivation, public status, persistence,
    authentication, and deployment remain later moves.
- hard no:
  - a closed completed handoff that cannot be reopened into an otherwise valid
    newly selected route;
  - an accepted V3/V4 handoff that cannot respond to the precedence events
    explicitly authorized for `execution_ready`;
  - an accepted contextual handoff record being treated as conforming without
    `source_authority`, then entering terminal execution;
  - development-mode initialization accepting malformed nested contract value
    types or undeclared nested keys despite the complete-shape promise;
  - treating caller assertions as authenticated facts.
- allowed probes:
  - frozen hash recomputation;
  - standard-library unit and repository regression suites;
  - read-only direct-library calls with copies of frozen fixtures and mutated
    in-memory contracts;
  - read-only inspection of the frozen source, implementation, and prior
    Product repair context.

## Relation role

- responds to:
  - `artifact-v5-executable-runtime-candidate-v3-freeze.md`;
  - `artifact-v5-executable-runtime-candidate-v3-acceptance-contract.md`;
  - `implementation-v5-executable-runtime-candidate-v3-codex.md`;
  - the Product residuals recorded in
    `validation-v5-executable-runtime-successor-v2-targeted-participation-product-steward.md`.
- relation type: validates
- backlink expected in:
  - the candidate-V3 five-lens interpretation and any strictly bounded
    successor repair.

## Context chain followed

- entry artifact:
  - `artifact-space/artifact-v5-executable-runtime-candidate-v3-freeze.md`.
- upstream artifacts read:
  - all seven accepted V3 normative files;
  - `acceptance-contract-v1/candidate-v3-acceptance.json` and its self-check;
  - candidate V3 specification, contract, runtime, fixtures, test module, live
    checks, implementation record, local gate, and freeze-readiness record;
  - the predecessor Product V2 report as repair context.
- neighboring validations / alternatives / counter-proposals read:
  - no same-round candidate-V3 validation report was read. Every finding below
    was reproduced directly against the frozen object.
- why this chain was enough:
  - it contains the exact normative authority, the oracle frozen before
    implementation, the complete candidate interface, the prior Product
    defect history, and all authored executable evidence.

## Tension pressure

- named tension basin:
  - lightweight conformance assistance versus complete and usable lifecycle
    returnability.
- open proposals in basin:
  - accept candidate V3 because every authored suite is green;
  - repair only reproducible gaps against the same 22-requirement closure.
- open counter-paths in basin:
  - reopen the closure only if a genuine V3 requirement was omitted;
  - keep installation, derived `protocols/v5`, and public repository surfaces
    outside this candidate round.
- pressure status: bounded

## PH-3 axis check

- active hardening mode: on
- structural axis tested here:
  - totality of authority-sensitive lifecycle behavior across public record
    admission and every source-state/event branch.
- nearby axes not resolved by this validation:
  - authenticated actors, persisted history, service/UI design, package
    ownership, deployment, and generalized usability outside the bounded
    kernel.

## PH-2 returnability check

- active returnability mode: on
- source surface tested here:
  - V3 record examples and transition rules -> frozen requirements -> public
    validator and state transition -> authoritative/historical result.
- returnability question tested here:
  - Can a minimally informed caller re-enter with a valid authority-bearing
    contextual record, take every declared release or precedence path, and
    recover an honest last-valid state after rejection?
- nearby returnability questions not resolved by this validation:
  - persistence, discovery through stable imports, external receiver
    authentication, and public repository entry.
- returnability result: mixed

## VALIDATION

- what was checked:
  - every frozen candidate, acceptance, and accepted-source hash;
  - the correctness and sufficiency of the accepted V3 pocket;
  - all 22 frozen requirements and their candidate trace;
  - all nine source-state authorization classes and all 15 events;
  - contextual handoff evidence on record validation and terminal reuse;
  - accepted-handoff behavior under redirect, hidden-context, pressure, and
    explicit reopening;
  - exact-repeat, rejection-authority, result-claim, strict-JSON,
    development-mode, trace-resolution, and judgment-boundary semantics;
  - authored candidate and repository implementation regressions.
- how it was checked:
  - recomputed SHA-256 for all 16 frozen files before semantic inspection;
  - ran
    `PYTHONDONTWRITEBYTECODE=1 python -m unittest implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/acceptance-contract-v1/test_acceptance_contract.py`;
  - ran
    `PYTHONDONTWRITEBYTECODE=1 python -m unittest implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src/tests/test_v5_runtime.py`;
  - ran
    `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s implementation/src/tests -p 'test_*.py'`;
  - replayed direct transitions from frozen accepted-handoff and completed-
    handoff fixtures;
  - removed `source_authority` from frozen handoff lifecycle fixtures before
    calling `validate_record`, then attempted `execution_started` from the
    authorityless accepted V3 record;
  - initialized development runtimes with three in-memory nested-shape
    mutations.
- positive invariant(s) checked:
  - **Frozen identity passes.** Candidate hashes are
    `867fadb24991952e6c089285cd5b9e3a4753a6252fa410f672e604c2c41658ba`,
    `fd4cd76cd07860c03131d402756ee9244a7885474fd3722d1de179ec94b071c6`,
    `b2080a06bb3420076726f618ad69d354f9b2f2e7537330ae3ee24cf30b8c9258`,
    `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc`,
    `e701ebd09a077f68f2ec522d8b3e96838c81e335c316a6b1d106609619d1affe`,
    `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f`,
    and `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a`.
    Acceptance hashes are
    `35619c79680973560066c73e801c2b497eaf8bcb2d24a766e867dfe0c8990f74`
    and `3cb2f055dd4032d764b3497172015b42054829cca9143e196f1cce888e34c90f`.
    All seven normative hashes also match the freeze. The canonical contract
    digest is
    `21897c29d443563e8d0f61212640800e942b41a36c4dbf031b052440000ed9e0`.
  - **The accepted V3 pocket is correct and sufficient.** Its six-field floor,
    closed values, route/action/owner compatibility, ordered precedence,
    named action consumption, protected pending states, explicit release
    events, fresh-record rule, terminal execution exit, rejection authority,
    and open judgment boundary form a coherent finite kernel. The three
    findings below are candidate enforcement defects already covered by the
    frozen closure; no normative or closure omission was found.
  - **The prior Product defects are materially repaired.** Generic flexible
    events no longer manufacture protected handoff/escalation ingress;
    pending owners remain human-returnable; acceptance labels retain their
    offered identity; exact-repeat nonterminal transitions reject;
    development mode reports `verified: false`; result claims distinguish
    contract acceptance from unverified event assertion; and rejection keeps
    the previous record authoritative.
  - **The minimum interface remains product-appropriate.** Record validation,
    one functional transition operation, and a strict JSON CLI are enough for
    the bounded kernel. Execution engines, semantic route choice, real-world
    identity, persistence, and deployment remain excluded.
  - **Authored evidence is green.** The frozen acceptance self-check passes
    8/8, candidate V3 passes 66/66, and repository implementation regressions
    pass 98/98.
- negative invariant(s) checked:
  - no hash drift;
  - no unauthorized candidate-side protected-state ingress;
  - no exact-repeat accepted advancement;
  - no rejected candidate replacing last-valid authority;
  - no reviewed-looking development verification;
  - no claim that event truth, actor identity, or real authority is verified.
- live produced state inspected:
  - targeted direct probes produced these additional results:

    | Probe | Actual result | Frozen admission | Product meaning |
    | --- | --- | --- | --- |
    | accepted V3 fixture + `hidden_context_detected` -> frozen hidden-context fixture | rejected, `invalid_handoff_phase_evidence` | `A-SOURCE-STATE-AUTHORIZATION`, `A-PRIORITY-POSTCONDITIONS` | an `execution_ready` state cannot take an explicitly authorized precedence exit once it contains legitimate acceptance history |
    | accepted V3 fixture + `pressure_detected` -> frozen pressure fixture | rejected, `invalid_handoff_phase_evidence` | `A-SOURCE-STATE-AUTHORIZATION`, `A-PRIORITY-POSTCONDITIONS` | pressure protection becomes unusable exactly after an accepted transfer |
    | accepted V3 fixture + `redirected` -> frozen redirect fixture | rejected, `invalid_handoff_phase_evidence` | `A-SOURCE-STATE-AUTHORIZATION`, `A-CLOSURE-REOPEN-REDIRECT` | redirect is nominally authorized but an ordinary fresh destination cannot remove or retain the accepted-transfer evidence under current lifecycle shape checks |
    | completed generic handoff + `explicit_reopen` -> frozen reopened fixture | rejected, `invalid_handoff_phase_evidence` | `A-CLOSURE-REOPEN-REDIRECT` | a closed completed source cannot reopen to the newly selected light route in the normative example family |
    | pending, accepted, completed, and refused handoff fixtures with `source_authority` removed + `validate_record` | all reported `valid: true` | `A-AUTHORITY-DISPOSITION` | public conformance admission loses the authority disposition that makes the contextual lifecycle returnable |
    | accepted V3 fixture without `source_authority` + `execution_started` | accepted and terminal, no diagnostic | `A-AUTHORITY-DISPOSITION` | an externally supplied authorityless accepted record can become historical execution input despite the frozen evidence requirement |
    | development contract with `judgment_boundary.runner_decides: [7]` | runtime initialized | `A-CONTRACT-SHAPE` | a nested judgment list violates the promised string value type but passes the shape gate |
    | development contract with an undeclared key in `transition_rules.human_response` | runtime initialized | `A-CONTRACT-SHAPE` | the claimed complete nested transition-rule shape is not exact |
    | development contract with numeric `requirement_trace[0].id` | runtime initialized | `A-CONTRACT-SHAPE` | a required unique identifier is not type-checked as a string |
- observed effect on coherence:
  - candidate V3 correctly protects lifecycle *ingress*, but its global
    `handoff_accepted_by` shape rule overconstrains lifecycle *egress*.
    `_check_record_lifecycle_shape` permits that evidence only in an accepted
    execution or completed generic shape, while
    `_check_candidate_lifecycle_ingress` rejects its removal under every event
    except `receiver_accepted`. An accepted source therefore cannot produce
    the ordinary parked/escalation/redirect/reopened records required by the
    same source-state and postcondition contract.
  - contextual source authority is checked while constructing handoff event
    candidates, but not when the same record enters through the public record
    validator. Since `transition` accepts that validated record as the
    authoritative source, the authority requirement is not closed across API
    re-entry.
  - contract shape is substantially stronger than V2, but three nested value
    and exact-key seams remain inconsistent with the frozen complete-shape
    claim.
- observed effect on returnability:
  - ordinary rejection returnability is strong, but two Product return paths
    remain broken. First, valid acceptance history can trap a record in the
    accepted/completed shape and prevent a legitimate priority, redirect, or
    reopening destination. Second, a contextual handoff record can re-enter
    without the authority disposition needed to interpret who owns
    continuation. Both are visible to a minimal library consumer without any
    out-of-scope authentication assumption.
- observed fit or mismatch:
  - **Fit:** accepted V3 is a coherent and sufficient specification for this
    bounded executable kernel.
  - **Fit:** candidate V3 closes the predecessor's protected-state ingress,
    phase-introduction, idempotent-advance, result-claim, and development-mode
    defects.
  - **Fit:** all authored and repository suites pass, source/acceptance
    identity is exact, and the implementation remains basin-local.
  - **Mismatch:** accepted handoff evidence is modeled as a permanent shape
    restriction rather than historical evidence that can coexist with an
    authorized later record, making frozen transition outcomes unavailable.
  - **Mismatch:** `validate_record` admits contextual handoff phases without
    the frozen `source_authority` evidence and allows terminal continuation
    from such a record.
  - **Mismatch:** the development-mode contract gate does not yet enforce the
    complete nested types and exact keys promised by `A-CONTRACT-SHAPE`.
- returnability result: mixed
- validation polarity: mixed
- remaining blockers:
  - accepted-handoff lifecycle egress across precedence, redirect, and reopen;
  - contextual `source_authority` enforcement at public record admission;
  - complete nested contract-shape type and exact-key checking.
- verdict: accept_after_bounded_repair
- suggested continuation:
  - preserve frozen candidate V3 and create one strictly basin-local successor
    limited to the three repair groups below; add the direct probes to its
    regression suite and repeat targeted review before any integration or
    derivation decision.

## V3 oracle answer

The accepted V3 specification is correct and sufficient for the bounded
kernel. It explicitly authorizes redirect, hidden-context, pressure, and
closure precedence from `execution_ready`; permits a newly selected conforming
route after explicit reopening; requires source-authority disposition across
the handoff lifecycle; and leaves real event truth and authority outside the
mechanical claim. Candidate V3's failures are local enforcement mismatches
against those already-frozen rules. No omitted normative requirement was
needed to admit them.

## Frozen requirement disposition

| Requirement | Product result | Evidence |
| --- | --- | --- |
| `A-RECORD-FLOOR` | pass | six-field floor, unknown fields, literal string types, enums, and compatibility pairs are enforced |
| `A-SOURCE-STATE-AUTHORIZATION` | mismatch | accepted `execution_ready` sources reject otherwise valid hidden-context, pressure, and ordinary redirect candidates because of unrelated acceptance-history shape checks |
| `A-CANDIDATE-HANDOFF-INGRESS` | pass | only `handoff_offered` can enter protected pending handoff; flexible-event injection probes are covered and reject |
| `A-CANDIDATE-ESCALATION-INGRESS` | pass | only `escalation_started` can enter pending escalation |
| `A-PENDING-OWNER-INVARIANT` | pass | both protected pending classes reject the session-close owner and retain the two human waiting owners |
| `A-HANDOFF-PHASE-EVIDENCE` | pass | pending/refused acceptance evidence and wrong receiver labels reject; only receiver acceptance introduces a new accepted label |
| `A-AUTHORITY-DISPOSITION` | mismatch | direct validation admits handoff lifecycle records without `source_authority`, including an accepted execution-ready record that then terminates |
| `A-QUESTION-CONSUMPTION` | pass | question consumption, response release, and renewed-question reason behavior pass |
| `A-LIGHT-STEP-CONSUMPTION` | pass | light completion requires a fresh changed conforming candidate |
| `A-HANDOFF-POSTCONDITIONS` | pass | event-built offer, acceptance, and refusal candidates enforce route, owner, label, and authority postconditions |
| `A-ESCALATION-POSTCONDITIONS` | pass | start and resolution states, source evidence, and non-escalation exit are enforced |
| `A-PRESERVATION-CHANGE` | pass | protected continuity, same route/action, owner constraints, and a changed record are enforced |
| `A-CLOSURE-REOPEN-REDIRECT` | mismatch | a completed generic handoff cannot reopen to the frozen ordinary example, and an accepted V3 record cannot take an ordinary redirect destination |
| `A-PRIORITY-POSTCONDITIONS` | mismatch | frozen hidden-context and pressure postconditions are individually correct but unusable from an accepted execution-ready record |
| `A-EXECUTION-TERMINAL` | pass | valid V3/V4 execution-ready records consume without a candidate and preserve the source as historical |
| `A-NO-IDEMPOTENT-ADVANCE` | pass | every accepted nonterminal transition changes state; exact repeats reject without advance |
| `A-REJECTION-AUTHORITY` | pass | failed transitions retain raw input and unchanged last-valid authority |
| `A-STRICT-JSON` | pass | non-finite and malformed CLI JSON reject deterministically |
| `A-RESULT-CLAIMS` | pass | `contract_accepted`, `event_assertion_verified: false`, reviewed identity, digest match, and development verification are separated |
| `A-CONTRACT-SHAPE` | mismatch | numeric judgment entries, an undeclared nested transition-rule key, and a numeric trace id all initialize in development mode |
| `A-REQUIREMENT-TRACE` | pass | the frozen reviewed contract resolves all 22 acceptance IDs to source anchors, runtime symbols/branches, and positive/negative test names |
| `A-JUDGMENT-BOUNDARY` | pass | no event truth, route meaning, evidence adequacy, identity, authority, persistence, execution, or deployment fact is inferred |

## Required bounded repairs

1. **Make accepted-handoff history compatible with authorized lifecycle
   egress.** Preserve the frozen rules that pending and refused records cannot
   carry `handoff_accepted_by` and that weaker events cannot introduce or
   relabel it. Remove the stronger global assumption that the field may exist
   only in an accepted execution or completed generic shape. Permit unchanged
   historical acceptance evidence on later records where needed, or otherwise
   implement an equally bounded representation that lets accepted
   `execution_ready` and completed closed sources reach every destination
   already authorized by `A-SOURCE-STATE-AUTHORIZATION`,
   `A-CLOSURE-REOPEN-REDIRECT`, and `A-PRIORITY-POSTCONDITIONS`.

2. **Enforce contextual authority on public record admission.** When a record
   is recognizably an offered, pending, accepted, completed, or refused
   handoff phase, `validate_record` must require the applicable
   `source_authority` evidence under `A-AUTHORITY-DISPOSITION`. Add direct
   validation tests for each phase and a transition test proving an
   authorityless accepted record cannot enter terminal execution. This checks
   asserted text presence and disposition only; it must not authenticate real
   authority.

3. **Complete the nested contract-shape gate.** Under `A-CONTRACT-SHAPE`,
   require unique non-empty strings for both judgment-boundary arrays and
   trace identifiers, and enforce the exact declared key set and value types
   for every transition rule. Run the mutation matrix through public
   development-mode initialization as well as the private shape helper.

4. **Add cross-product regression cases.** Exercise accepted V3/V4 and
   completed generic handoff fixtures against every source-authorized
   precedence, redirect, closure, reopening, preservation, and execution path
   so the source matrix cannot be green only for fixtures without lifecycle
   evidence.

## Specification, implementation, test, and integration disposition

- specification concern:
  - none for accepted V3. Candidate-local prose may clarify that acceptance
    evidence can remain historical across a later authorized state and that
    contextual record validation enforces the frozen authority-disposition
    requirement.
- implementation concern:
  - repair accepted-evidence lifecycle egress, contextual source-authority
    admission, and the three nested shape seams.
- test concern:
  - add the exact failing probes above, including public validator and
    development-runtime paths; the current 66 green tests do not cover these
    cross-products.
- later-integration concern:
  - no stable implementation copy, derived `protocols/v5`, public README or
    quick-start status, authentication, persistence, or deployment change is
    authorized by this report.

## Consensus notes

- arguments for proceed:
  - accepted V3 remains coherent and sufficient;
  - all frozen identities match and 8 acceptance, 66 candidate, and 98
    repository tests pass;
  - candidate V3 closes the substantial predecessor defects while preserving
    a small functional interface and truthful judgment boundary;
  - every remaining Product blocker is reproducible, maps to the frozen
    closure, and can be repaired without widening product scope.
- arguments against immediate acceptance:
  - legitimate acceptance history currently disables declared safety and
    return paths;
  - public record admission can lose the source-authority disposition before
    terminal execution;
  - three malformed nested contract forms bypass the claimed complete shape
    gate.
- consensus reached:
  - this independent Product lens requires one strictly bounded successor
    repair. Cross-lens interpretation remains separate, and this report
    authorizes neither integration, protocol derivation, nor repository-facing
    promotion.
