# Interpretation: V5 Executable Runtime Five-Lens Synthesis

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Synthesis of independent Management, Product, UX, Engineering, and Research validation of the frozen V5 executable candidate and its V3 oracle
**Depends on:** `validation:validation-v5-executable-runtime-candidate-management-steward`, `validation:validation-v5-executable-runtime-candidate-participation-product-steward`, `validation:validation-v5-executable-runtime-candidate-entry-and-returnability-designer`, `validation:validation-v5-executable-runtime-candidate-protocol-systems-engineer`, `validation:validation-v5-executable-runtime-candidate-research-methodologist`

## Purpose

Resolve the five independent verdicts into one basin-local decision, distinguish
specification questions from executable defects, and define the smallest
successor repair that can support a truthful mechanical-conformance claim.

## Five-lens result

| Lens | Primary verdict | Strongest contribution |
| --- | --- | --- |
| Management | `specification_reopen_required` | release authority, receiver continuity, reviewed-contract provenance |
| Product | `accept_after_bounded_repair` | state-aware releases, handoff lifecycle, minimum useful interface |
| UX | `accept_after_bounded_repair` | closure recovery, repeat-question evidence, string and result semantics |
| Engineering | `accept_after_bounded_repair` | dispatch correctness, strict JSON, contract totality, negative coverage |
| Research | `accept_after_bounded_repair` | oracle reconstruction, counterexamples, traceability, claim discipline |

All fourteen frozen hashes matched. The authored candidate suite passed 28 of
28 tests; Research also passed 98 repository implementation tests and exact
fixture/source comparisons. Those results establish source identity and a
substantial working core. They do not establish transition completeness: all
five lenses found reproducible authority-sensitive gaps outside the supplied
suite.

## Interpretation

### 1. The V3 oracle remains accepted for this bounded kernel

Four lenses found the seven-file V3 source coherent and sufficiently
determinate. Management found one apparent conflict:

- `preserve_only` is not released by time and remains authoritative until a
  named release event occurs;
- the refused/incomplete handoff example includes a receiver who "does not
  answer."

The conflict is resolved by the event boundary already present in V3. A lack
of response is not itself a state transition. `receiver_refused_or_incomplete`
is the named, caller-asserted event that says the offered handoff cannot
complete. The conformance kernel may validate the record and the event's
closed consequences; it may not infer that event from elapsed time or silence,
nor certify the truth or authority of the assertion.

Accordingly:

- pending non-response remains `preserve_only`;
- explicit refusal or an explicit caller determination of incompleteness may
  use `receiver_refused_or_incomplete`;
- silence, polling, re-entry, or elapsed time never auto-fires that event;
- expiry, offer withdrawal, authenticated authority, or automatic
  non-response detection would be new normative behavior and would require a
  future specification successor.

This is a bounded interpretation of the existing named-event model, not a V3
repair. The successor implementation specification and interface must state it
explicitly. No frozen V3 file is changed in this basin.

### 2. The frozen executable candidate is not accepted

The architecture is viable: exact source lock, record validation, functional
results, raw-input retention, ordinary action consumption, terminal V3/V4
exit, and the open-judgment ceiling are substantially correct. The code does
not yet fully implement every mechanically decidable V3 requirement, however.

The five reports converge on these required repair groups.

#### A. Protect authority before dispatch

- From a `closed` authoritative record, authorize only `explicit_reopen` into
  a fresh non-closed record. Reject pressure, hidden-context, redirect, and
  every other event without state advance. A repeated close may be an explicit
  no-op but must not report an advance.
- Make `preserve_only` release state-aware. Generic `human_response` must not
  bypass a pending escalation's decision-source requirement or a pending
  handoff's acceptance/refusal boundary.
- Add `explicit_reopen` as a legitimate preservation release while retaining
  the fresh-record and precedence-re-evaluation requirements.
- Permit a conforming human response for every V3-permitted preservation
  owner when no stronger handoff, escalation, or closure guard applies.

#### B. Complete handoff and question continuity

- Permit both `waiting_for_human_content` and `human_choice_needed` after a
  handoff offer.
- Preserve `handoff_offered_to` and `source_authority` through pending,
  accepted/completed, and refused/incomplete handoff records where V3 makes
  that continuity material.
- Require the declared `handoff_accepted_by` label to equal the preceding
  `handoff_offered_to` label. This is mechanical record continuity, not
  authentication of the real receiver or its authority.
- When `human_response` reauthorizes `ask_one`, require at least a changed
  `state_summary`; substantive novelty remains runner judgment.
- State that `receiver_refused_or_incomplete` is an explicit caller assertion
  and cannot be generated from silence alone.

#### C. Repair the executable and wire contracts

- Align V3's literal non-empty rule by rejecting `""` without trimming
  open-text fields. Closed-enum membership remains exact.
- Reject `NaN`, `Infinity`, and `-Infinity` at the CLI boundary and emit only
  standards-compliant JSON.
- Replace or qualify bare result `accepted` so it means contract/postcondition
  acceptance, not verified real-world event truth.
- Bind conformance-mode results to the reviewed contract identity, or clearly
  separate an unverified development-contract mode and expose the contract
  digest/status in results.
- Represent or trace every event postcondition, route-specific release guard,
  evidence requirement, terminal rule, and V3 source location. The JSON
  contract must not be described as the full closed contract while material
  rules remain invisible hard-coded branches.

#### D. Make the negative oracle proportionate to the claim

- Add a protected state/event matrix for closed, question-waiting, parked,
  pending-handoff, and pending-escalation states.
- Cover both allowed and forbidden handoff owners and receiver-label
  continuity, stale and changed question reasons, every triggered empty-string
  case, all absent compatibility pairs, strict JSON failures, tampered
  contracts, and terminal execution behavior.
- For every rejection, assert `state_advanced: false`, unchanged last-valid
  authority, retained raw candidate input, and deterministic diagnostics.
- Add a requirement-to-contract-to-code-to-test trace and rerun the complete
  repository implementation regression suite.

### 3. Basin-local decision

The consolidated verdict is:

```text
v3_oracle_sufficient_with_named-event-interpretation
frozen_executable_candidate_not_accepted
bounded_successor_repair_required
promotion_not_authorized
```

The Management concern is retained as useful pressure and answered explicitly;
it does not force a normative reopen because the runtime is not authorized to
infer the disputed event. If later work seeks automatic timeout, expiry,
withdrawal, or evidence-based incompleteness, that work must return to a new V5
specification candidate rather than enter through implementation code.

### 4. What this does not prove

- It does not accept or mutate the frozen executable candidate.
- It does not establish route-selection quality, genuine receiver identity,
  qualified authority, evidence adequacy, usability, or generalized safety.
- It does not authorize installation under `implementation/src/` or
  `implementation/specifications/`.
- It does not derive `protocols/v5/` or justify repository-facing V5 status.
- Passing a repaired local suite will not replace targeted independent
  revalidation.

### 5. Next bounded move

Create a successor executable candidate in this same basin while preserving
the frozen candidate and its reports unchanged. Apply only the repair groups
above, freeze new hashes, and run targeted revalidation through all five lenses:

- Management: named-event authority and reviewed-contract provenance;
- Product: state-aware releases and handoff returnability;
- UX: result language, recovery, question repetition, and exact string behavior;
- Engineering: transition totality, strict JSON, and negative matrices;
- Research: V3 traceability, receiver-label continuity, and claim discipline.

Only a converged successor may become input to a later, separate integration
and promotion decision.
