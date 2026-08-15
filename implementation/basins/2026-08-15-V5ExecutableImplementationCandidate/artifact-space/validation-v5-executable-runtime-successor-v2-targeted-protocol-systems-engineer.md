# Validation: V5 Executable Runtime Successor V2 Targeted

**Agent:** protocol-systems-engineer
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Independent targeted Engineering revalidation of frozen successor V2 against the accepted V3 specification and the consolidated predecessor repair set
**Depends on:** `implementation-v5-executable-runtime-successor-v2-codex.md`, `artifact-v5-executable-runtime-successor-v2-freeze.md`, `interpretation-v5-executable-runtime-five-lens-synthesis-codex.md`, `interpretation-v5-executable-runtime-qingxu-reconciliation-codex.md`

## Purpose

Determine whether the accepted V3 pocket remains a correct and sufficient
mechanical oracle, and whether frozen successor V2 fully implements that oracle
after the first candidate's authority, transition, wire-format, provenance,
and coverage repairs.

## VALIDATION

### What was checked

- the seven-file accepted V3 specification pocket at commit `39927d6`;
- all seven frozen successor files under `candidate-v2/` and all seven frozen
  predecessor files under `candidate/`;
- contract shape, source lock, closed values, compatibility maps, protected
  state/event matrices, event postconditions, record invariants, result fields,
  reviewed/development contract modes, and judgment-boundary wording;
- every runtime dispatch branch, including closure, question consumption,
  ordinary preservation, handoff, escalation, redirect, hidden context,
  pressure, explicit reopening, and terminal execution exit;
- the 50-test successor suite, the 98-test repository implementation suite,
  strict JSON behavior, and the two live CLI paths;
- adversarial adjacent paths not present in the successor suite, especially
  exact-repeat priority events, protected-state ingress through weaker events,
  protected waiting-owner continuity, and canonical-contract development mode.

### How it was checked

- recomputed all 21 frozen SHA-256 values: seven successor files, seven V3
  source files, and seven predecessor files; every value matched its freeze;
- ran
  `PYTHONDONTWRITEBYTECODE=1 python -m unittest -v implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v2/implementation/src/tests/test_v5_runtime.py`:
  50 of 50 tests passed;
- ran
  `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s implementation/src/tests -p 'test_*.py'`:
  98 of 98 tests passed;
- parsed the contract with `jq -e`, compiled the runtime source in memory, and
  confirmed that no bytecode artifacts remained in the frozen successor;
- replayed the real CLI question transition: exit `0`, reviewed digest
  `bfa8710b9b16575c57e558272e2853d51e66977d71f378e3b4526f4453323c9b`,
  `contract_accepted: true`, and `event_assertion_verified: false`;
- replayed the unanswered repeat through the real CLI: exit `1`,
  `contract_accepted: false`, `state_advanced: false`, raw candidate retained,
  and the waiting record unchanged and authoritative;
- exercised `NaN`, `Infinity`, and `-Infinity` through the real CLI via the
  supplied suite; each returned exit `2` and emitted standards-compliant JSON
  diagnostics rather than accepting or echoing a non-finite token;
- constructed read-only library probes from the frozen fixtures for the
  residual paths recorded below. No candidate, normative, graph, index, or
  fingerprint file was changed.

## Frozen-object result

The successor hashes match exactly:

| File | SHA-256 |
| --- | --- |
| `candidate-v2/implementation/specifications/v5-executable-runtime.md` | `280ee09147c7ffdfb1415d1ccbf504ff98b8a7a34dceac3e13f107922300d9f1` |
| `candidate-v2/implementation/src/v5_contract.json` | `87d6e771d5a1e5f759a780956c09bf2d7d4e7ce4eb6e282bffe3f57d8bbefa91` |
| `candidate-v2/implementation/src/v5_runtime.py` | `0d0a8f9f50a1006884a34bb41310a3c6a77304c8f02f6632a7baa44c2b7bb1f9` |
| `candidate-v2/implementation/src/tests/fixtures/v5_records.json` | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` |
| `candidate-v2/implementation/src/tests/test_v5_runtime.py` | `9e732650e42d0b2637b90cdcf5f8a8b2c5c5e2f960a0929814bae27f3e65781a` |
| `candidate-v2/live-check/pre-question.json` | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` |
| `candidate-v2/live-check/post-question.json` | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` |

The seven V3 hashes remain
`d80400e8...`, `a1013829...`, `0b77aec9...`, `93e4a2f2...`,
`0125839e...`, `471ac133...`, and `cab597af...` as recorded in the
freeze. The seven predecessor hashes also remain exact. There is no object
drift.

## V3 oracle result

The V3 specification remains internally coherent and sufficiently determinate
for this bounded executable kernel. Its closed enums, compatibility tables,
field floor, named-event postconditions, action-consumption rules, preservation
authority, rejection behavior, handoff lifecycle, escalation release,
reopening, and terminal V3/V4 exit form an implementable oracle. Open predicates
remain explicitly outside mechanical enforcement.

The refused-or-incomplete handoff wording remains coherent under the recorded
named-event interpretation: the event is an explicit caller assertion, while
silence, polling, re-entry, and elapsed time do not fire it. No finding below
requires a V3 reopen. The V3 README's pre-acceptance lifecycle wording is stale
metadata, not a contradictory behavioral rule.

## Repairs that now pass

Successor V2 closes the first Engineering report's principal defects:

- authorization precedes dispatch, and a closed record rejects every event
  except `explicit_reopen`;
- generic response no longer releases an already pending handoff or
  escalation;
- both handoff waiting owners work at offer time, exact declared receiver-label
  equality is enforced at acceptance, and required authority fields remain
  visible;
- renewed `ask_one` requires changed `state_summary` evidence;
- explicit reopening works from closure and ordinary preservation but not from
  protected pending states;
- open text follows V3's literal non-empty rule without trimming;
- strict wire JSON rejects non-finite constants;
- conformance mode rejects an altered contract, all transition results use
  `contract_accepted`, and event truth is explicitly unverified;
- all absent compatibility pairs, all triggered empty/wrong-type values,
  terminal execution, named Qingxu negative cases, and protected current-state
  matrices receive executable tests.

These are material improvements, and rejection paths inspected in this round
preserve raw input, do not advance state, and retain the last-valid authority.

## Residual implementation defects

### 1. Weaker events can manufacture a protected pending state

`_authorized_events` protects a record that is already classified as pending,
but no next-state ingress rule prevents an ordinary event from creating that
classification without the corresponding named offer or escalation event.
Reproducible examples:

- `boundary_question_waiting` plus `human_response` to
  `boundary_generic_handoff_pending` is accepted; a following
  `receiver_accepted` to `boundary_generic_handoff_completed` is also accepted.
  The source session therefore closes without `handoff_offered` having occurred
  in the checked transition sequence.
- An ordinary `v3_full_basin / preserve_only` record with no offer evidence can
  use `preserved_state_changed` to add `handoff_offered_to` and
  `source_authority`; the runtime accepts it as pending and then accepts
  `receiver_accepted` into `enter_execution`.
- `boundary_question_waiting` plus `human_response` can create
  `escalation_review / preserve_only`; the runtime then accepts
  `escalation_resolved`, although `escalation_started` was never checked.

This is an implementation-sequencing defect, not event authentication. The
caller may still assert that a named offer or escalation event occurred, but
the runtime should require that assertion under the corresponding event name
instead of allowing a weaker event to bundle the stronger transition.

### 2. Protected waiting-owner invariants do not survive re-recording

`handoff_offered` and `escalation_started` correctly require
`waiting_for_human_content` or `human_choice_needed`. However,
`preserved_state_changed` only fixes route and action. From both a pending
handoff and a pending escalation, a changed record with
`action_owner: session_close_or_record` is accepted with
`state_advanced: true`. Global action/owner compatibility admits that pair, but
the route-specific pending-state contract does not: a pending receiver or
decision must continue to name the human-content or human-choice owner until a
specific release or closure event occurs.

The same invariant should be enforced on every transition that retains a
protected pending state, including redirect where applicable.

### 3. Exact-repeat priority events report a state advance

Two exact-repeat probes are accepted with no diagnostics and
`state_advanced: true`:

- `boundary_hidden_context` plus `hidden_context_detected` with the identical
  record;
- `boundary_sponsor_pressure` plus `pressure_detected` with the identical
  record.

The hidden-context case directly conflicts with V3's rule that
`preserve_only` is re-recorded only when meaningful preserved state, owner, or
release conditions change. In both cases the result field is false as a matter
of structure: an identical authoritative record did not advance. Require a
changed candidate, or define an accepted idempotent result with
`state_advanced: false`; do not report an advance for equality.

### 4. Development-mode provenance contradicts its own specification

With the exact reviewed contract and `--development-contract`, the CLI returns:

```text
mode: development
verified: true
sha256: bfa8710b9b16575c57e558272e2853d51e66977d71f378e3b4526f4453323c9b
```

The implementation specification says development-contract results carry
`verified: false`. `verified` currently means digest equality even when the
caller explicitly disabled verification. Make `verified` mode-dependent and,
if useful, expose digest equality under a separate field. Add direct-library
and CLI tests using the canonical contract in development mode, not only a
tampered contract.

The contract shape gate is also incomplete for this public development path:
`result_contract` is not required by `_validate_contract_shape`, and a
development contract with that section removed initializes successfully.
Either validate the full nested contract shape or narrow development mode to a
clearly smaller declared schema.

### 5. The trace is represented but not yet complete

All 15 events have textual `transition_rules`, but `requirement_trace` contains
only seven coarse entries. The test named
`test_transition_rules_and_requirement_trace_are_total` proves that the 15
event names exist, trace IDs are unique, and referenced test methods exist; it
does not prove that every event postcondition, protected-state ingress rule,
terminal rule, rejection invariant, or required evidence field maps through
source, runtime rule, and positive/negative tests. It also does not validate
source anchors or runtime-rule symbols.

This falls short of the candidate's stronger claim of a complete
requirement-to-runtime-to-test trace. Complete the mapping, or narrow the claim
and name precisely what is traced.

## Bounded repair required

1. Add next-state ingress guards so only `handoff_offered` creates a new
   pending-handoff state and only `escalation_started` creates a new
   pending-escalation state; allow preservation/redirect only when the source
   was already in the corresponding protected state. Add negative sequence
   tests for `human_response`, `preserved_state_changed`, `light_step_completed`,
   `redirected`, `explicit_reopen`, and `escalation_resolved` as applicable.
2. Enforce the two permitted human waiting owners on every candidate that
   remains pending handoff or pending escalation, and test
   `session_close_or_record` rejection with unchanged authority.
3. Reject exact-repeat hidden-context and pressure transitions, or return an
   explicit accepted no-op with `state_advanced: false`; add direct and CLI
   tests for both.
4. Make development-mode `verified` false even for the reviewed digest, add a
   separate digest-match fact if needed, validate the declared result/nested
   contract shape, and test canonical and altered development contracts.
5. Expand the trace so every mechanically enforced V3 event/postcondition,
   protected ingress/release, evidence requirement, rejection invariant, and
   terminal rule has a verifiable source-to-runtime-to-test path.

These repairs are local to the successor implementation, JSON contract,
candidate specification, and tests. They do not require changing the accepted
V3 source or adding persistence, authentication, semantic routing, or other
open-judgment automation.

## Result

- observed effect on coherence:
  - strongly improved and locally green, but still mixed because weaker events
    can create stronger protected states and exact equality can be reported as
    an advance;
- observed effect on returnability:
  - rejection and ordinary lifecycle returnability are sound, but pending
    owner/provenance continuity and development-mode result provenance remain
    insufficient for an acceptance claim;
- observed fit or mismatch:
  - V3 is a sufficient oracle; successor V2 substantially implements it, but
    does not yet fully implement the complete named-event and result contract;
- returnability result: bounded successor repair required before acceptance;
- validation polarity: mixed;
- verdict: `accept_after_bounded_repair`

## Consensus notes

- arguments for continuation:
  - all frozen objects and source locks are exact;
  - all 148 supplied tests pass;
  - the first candidate's material closed-state, escalation-release,
    receiver-label, question-repeat, string, strict-JSON, and claim-language
    defects are repaired;
  - the V3 oracle remains coherent and no open judgment was automated.
- arguments against accepting successor V2:
  - the adversarial sequences above bypass named-event provenance or
    route-specific owner constraints;
  - two accepted exact repeats make `state_advanced` untrue;
  - development mode and traceability overstate what was verified.
- consensus reached:
  - none; this is one independent Engineering lens, recorded without reading
    any same-round successor V2 validation report.
