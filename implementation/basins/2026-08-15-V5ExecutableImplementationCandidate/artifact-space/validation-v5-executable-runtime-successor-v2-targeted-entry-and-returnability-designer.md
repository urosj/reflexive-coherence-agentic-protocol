# Validation: V5 Executable Runtime Successor V2 Targeted

**Agent:** entry-and-returnability-designer
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Targeted UX, diagnostic, authority-preservation, and returnability revalidation of frozen successor V2 against accepted V3
**Depends on:** `implementation-v5-executable-runtime-successor-v2-codex.md`, `artifact-v5-executable-runtime-successor-v2-freeze.md`, `validation-v5-executable-runtime-candidate-entry-and-returnability-designer.md`, `interpretation-v5-executable-runtime-five-lens-synthesis-codex.md`, `interpretation-v5-executable-runtime-qingxu-reconciliation-codex.md`, `interpretation-v5-executable-runtime-successor-v2-readiness-codex.md`

## Purpose

Determine whether successor V2 closes the predecessor's four UX blockers,
protects adjacent waiting and authority states without trapping legitimate
re-entry, and presents mechanical conformance without implying that asserted
events or actors were verified. Re-answer separately whether accepted V3 is a
correct implementation oracle and whether this successor fully implements its
mechanically decidable scope.

## Validation stance

- strongest axes: Flow, primary; Phase, secondary; selective Boundary;
- method bias: state-recovery replay and adversarial negative transitions;
- independence boundary: no same-round successor validation report was read
  and no cross-role reconciliation was performed;
- mutation boundary: no candidate, normative source, fixture, test, graph,
  index, fingerprint, or other report was edited; only this report was filled.

## Frozen-object and execution check

All seven successor V2 hashes matched
`artifact-v5-executable-runtime-successor-v2-freeze.md`. The embedded canonical
contract digest matched
`bfa8710b9b16575c57e558272e2853d51e66977d71f378e3b4526f4453323c9b`.
All seven predecessor-candidate hashes still matched the first freeze, and all
seven accepted V3 hashes still matched commit `39927d6`. No reviewed object
drifted.

The accepted V3 runner, route/action, record, boundary, evidence, and
fingerprint surfaces were rechecked with the earlier UX report and the
five-lens/Qingxu interpretations as repair context. Successor specification,
contract, runtime, fixtures, and tests were inspected directly.

Execution evidence:

- successor focused suite: `Ran 50 tests` / `OK`;
- repository implementation regression suite: `Ran 98 tests` / `OK`;
- real CLI unanswered-question replay: exit `1`,
  `contract_accepted: false`, `event_assertion_verified: false`,
  `state_advanced: false`, unchanged `authoritative_record`, retained
  `rejected_input`, reviewed contract identity, and an
  `event_not_authorized` diagnostic;
- focused direct probes covered closure, ordinary preservation, pending
  handoff, renewed questions, literal non-empty behavior, receiver-label
  continuity, repeated priority assertions, and development-contract mode.

## VALIDATION

- what was checked:
  - the four predecessor UX repairs: closed-state recovery, renewed-question
    reason evidence, literal non-empty strings, and mechanical-acceptance
    language;
  - explicit reopening from closure and ordinary preservation;
  - pending-handoff and pending-escalation release matrices, both handoff
    waiting owners, receiver/source continuity, and incomplete-handoff claim
    boundaries;
  - diagnostic legibility, raw rejected-input retention, last-valid authority,
    strict CLI JSON, reviewed/development contract identity, and nearby
    idempotent or repeat-event paths.
- how it was checked:
  - exact hash/digest comparison, V3-to-contract-to-code trace, all 50
    successor tests, all 98 repository implementation tests, real CLI replay,
    and direct counterexample probes not present in the authored suite.
- observed effect on coherence:
  - V3 remains coherent and sufficiently determinate. Successor V2 faithfully
    implements the earlier four repairs and the protected-state interpretation.
    Two small implementation/interface contradictions remain outside the
    authored suite: unchanged priority events report a false advance, and an
    explicitly selected development mode can still report `verified: true`.
- observed effect on returnability:
  - closure, question waiting, handoff waiting, escalation waiting, rejected
    input, and explicit reopening are now strongly returnable. The remaining
    repeated-event advance can make an unchanged preserved state appear newly
    authoritative, while development-mode verification wording can overstate
    the review status of a result.
- observed fit or mismatch:
  - the architecture and repair direction fit V3; the residuals require a
    small successor adjustment to result truthfulness and state-advance
    semantics, not a normative specification reopen.
- returnability result: original blockers repaired; two bounded residuals
- validation polarity: mixed
- verdict:
  - `accept_after_bounded_repair`

## V3 oracle answer

Accepted V3 is correct and sufficient for this executable kernel.

Its closed values, compatibility pairs, action consumption, one-question
rule, preservation releases, refusal and closure priority, handoff lifecycle,
escalation release, and V3/V4 execution exit form a consistent oracle. The
recorded interpretation also resolves the apparent silence/incomplete-handoff
tension correctly: silence and time do not generate an event; an explicitly
asserted `receiver_refused_or_incomplete` event can be checked for its closed
postconditions.

Nothing in this revalidation requires V3 to authenticate an event, receiver,
authority, or semantic route judgment. Exact receiver-label equality is a
mechanical continuity check only. Literal non-empty open strings remain
deliberately distinct from normalized or trimmed strings.

## Closed predecessor findings

| Earlier UX finding | Successor result | Returnability evidence |
| --- | --- | --- |
| Closed-state priority bypass | Pass | Every non-`explicit_reopen` event is rejected from the closed fixture; the closed record stays authoritative and raw candidates remain visible |
| Reauthorized `ask_one` with stale reason | Pass | Same `state_summary` yields `missing_new_question_reason`; a changed reason succeeds |
| Non-empty/non-blank drift | Pass | `""` is rejected; whitespace-only open text conforms; whitespace-only closed-enum text fails exact membership |
| Bare `accepted` overclaims event truth | Pass in conformance mode | Transition output uses `contract_accepted`, removes bare `accepted`, and always exposes `event_assertion_verified: false` |

The receiver mismatch probe that previously advanced now returns
`handoff_identity_mismatch`, `contract_accepted: false`, and unchanged pending
authority. Handoff offer permits both human-content and human-choice owners.
Pending handoff blocks generic `human_response`, pressure, hidden-context, and
reopening escapes while permitting acceptance, explicit
refusal/incompleteness, meaningful preservation, redirect with continuity, or
closure. Pending escalation similarly permits only resolution, meaningful
preservation, or closure. These boundaries are legible in both diagnostics and
the contract matrix.

Explicit reopening succeeds from `closed`, question waiting, and parked
ordinary preservation; it fails from unrelated actionable and protected
pending states. The runtime is functional, so the old closed input is not
mutated, and the new conforming record becomes authoritative.

## Residual bounded repairs

### 1. Unchanged priority records falsely advance

Two direct probes supplied an authoritative record again as its own candidate:

- `boundary_hidden_context` + `hidden_context_detected`;
- `boundary_sponsor_pressure` + `pressure_detected`.

Both returned:

```text
contract_accepted: true
state_advanced: true
diagnostics: []
```

No state changed. The hidden-context case additionally re-records an identical
`preserve_only` state, despite V3 allowing preservation re-recording only when
meaningful state, owner, or release conditions change. The pressure case makes
the result field objectively inaccurate even if an idempotent event check is
considered useful.

Required repair:

- either reject identical `hidden_context_detected` and `pressure_detected`
  candidates with an unchanged-priority diagnostic and no state advance, or
  model intentional idempotence as `contract_accepted: true` with
  `state_advanced: false`;
- for the preserved hidden-context case, do not represent an identical record
  as a new preservation state;
- state the chosen postcondition in `transition_rules`, the implementation
  specification, and focused positive/negative tests;
- assert unchanged last-valid authority and retained raw candidate on any
  rejection.

The smaller and more uniform repair is to require a changed conforming record
for these two precedence events, as redirect already does.

### 2. Development mode can still claim verification

The successor specification says explicit development-contract results carry
`verified: false` and cannot be represented as reviewed V3 conformance. This
holds for the authored tampered-contract test. It does not hold when a caller
passes the exact reviewed contract with `verify_contract=False` or CLI
`--development-contract`.

That direct probe returned:

```json
{
  "mode": "development",
  "verified": true,
  "sha256": "bfa8710b9b16575c57e558272e2853d51e66977d71f378e3b4526f4453323c9b"
}
```

The digest match is real, but `verified: true` conflicts with the selected
mode and the documented claim ceiling. A downstream caller could read the
boolean without honoring `mode`.

Required repair:

- define `verified` as reviewed-conformance verification, so it is true only
  when conformance mode is active **and** the digest matches;
- keep the actual digest visible; if digest equality is useful in development
  mode, expose it under a separate unambiguous field such as
  `matches_reviewed_digest`;
- add direct-library and CLI tests using the unmodified reviewed contract with
  development mode explicitly selected;
- retain the existing rejection of a changed contract in conformance mode and
  `verified: false` for altered development contracts.

This is a runtime/test/interface defect relative to the successor's own
specification. It is not a V3 defect.

## Diagnostic and authority result

Outside the two residuals, diagnostics are materially improved and usable for
safe return:

- protected-state rejections say which events the authoritative state permits;
- postcondition failures name the field, value, rule, and bounded correction;
- handoff identity, missing evidence, and renewed-question failures have
  distinct codes;
- every tested rejection returns `state_advanced: false`, the unchanged last
  valid record, and raw rejected input;
- reviewed conformance results expose contract id, digest, mode, and verified
  status;
- `event_assertion_verified: false` prevents mechanical transition acceptance
  from masquerading as real-world event proof.

The CLI remains stateless and does not modify input files. Exit status `1`
means contract rejection; status `2` covers unreadable, malformed, non-finite,
or contract failures. This provides a clear recovery distinction.

## Full-implementation answer

Successor V2 is not yet a full implementation of the stated mechanical scope
because its own state-advance and development-verification result contracts
have the two reproducible counterexamples above. It otherwise covers the V3
mechanical kernel examined on this lens: records, closed enums, compatibility,
action consumption, protected releases, handoff continuity, closure/reopening,
strict wire JSON, terminal execution exit, diagnostic rejection, and open-
judgment limits.

No source/specification candidate repair is required. A narrowly repaired
executable successor plus targeted recheck of these two probes is sufficient.

## Limitations

- This is same-repository agent evidence, not an unbriefed human trial or
  independently governed deployment.
- The runtime cannot establish that an asserted event occurred, that a
  receiver is genuine or authorized, that a preserved-state change is
  meaningful, or that an open route judgment is correct.
- No downstream application, persistence layer, concurrent caller, or live
  assistive-technology surface was tested.
- This lens does not independently establish maintainability, security,
  empirical safety, stable API compatibility, or agreement by other
  validators.

## Suggested next move

Interpret all five targeted reports. If no V3 contradiction appears, apply
one very small successor repair for unchanged priority-event advance and
development-mode verification semantics, add the four direct/CLI regression
cases described above, freeze the new hashes, and target recheck the affected
UX and engineering result paths before acceptance.

## Consensus notes

- arguments for acceptance after bounded repair:
  - the accepted V3 oracle is sufficient on this lens;
  - all frozen hashes match and both supplied suites pass;
  - the original UX blockers around closure, renewed questions, literal
    non-empty strings, receiver continuity, protected release, reopening,
    diagnostics, and rejection authority are closed;
- arguments against immediate acceptance:
  - exact-repeat priority events can claim advancement without a changed
    record;
  - explicit development mode can emit a reviewed-looking verification flag;
- consensus reached:
  - this independent UX lens returns `accept_after_bounded_repair`; no
    specification reopen, integration, or promotion is authorized.
