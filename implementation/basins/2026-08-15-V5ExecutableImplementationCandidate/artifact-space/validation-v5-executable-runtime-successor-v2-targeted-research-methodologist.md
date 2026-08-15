# Validation: V5 Executable Runtime Successor V2 — Targeted Research Revalidation

**Agent:** Research Methodologist  
**Actor slug:** `research-methodologist`  
**Date:** 2026-08-15  
**Status:** Complete  
**Aspect:** Validation  
**Scope:** Targeted independent revalidation of frozen successor V2 against the accepted V3 oracle and the prior Research repair set  
**Depends on:** `implementation-v5-executable-runtime-successor-v2-codex.md`, `artifact-v5-executable-runtime-successor-v2-freeze.md`, `interpretation-v5-executable-runtime-successor-v2-readiness-codex.md`, `interpretation-v5-executable-runtime-five-lens-synthesis-codex.md`, `interpretation-v5-executable-runtime-qingxu-reconciliation-codex.md`, `validation-v5-executable-runtime-candidate-research-methodologist.md`

## Purpose

Determine whether successor V2 closes the prior Research and consolidated
five-lens defects while remaining faithful to the unchanged seven-file V3
source. The decisive question is not whether the authored 50-test suite is
green, but whether every mechanically decidable requirement in this bounded
record/transition kernel is represented, enforced, negatively falsifiable,
and honestly described.

## Frozen targets

### Successor V2

All observed hashes match `artifact-v5-executable-runtime-successor-v2-freeze.md`.

| File | Observed SHA-256 | Match |
| --- | --- | --- |
| `candidate-v2/implementation/specifications/v5-executable-runtime.md` | `280ee09147c7ffdfb1415d1ccbf504ff98b8a7a34dceac3e13f107922300d9f1` | Yes |
| `candidate-v2/implementation/src/v5_contract.json` | `87d6e771d5a1e5f759a780956c09bf2d7d4e7ce4eb6e282bffe3f57d8bbefa91` | Yes |
| `candidate-v2/implementation/src/v5_runtime.py` | `0d0a8f9f50a1006884a34bb41310a3c6a77304c8f02f6632a7baa44c2b7bb1f9` | Yes |
| `candidate-v2/implementation/src/tests/fixtures/v5_records.json` | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` | Yes |
| `candidate-v2/implementation/src/tests/test_v5_runtime.py` | `9e732650e42d0b2637b90cdcf5f8a8b2c5c5e2f960a0929814bae27f3e65781a` | Yes |
| `candidate-v2/live-check/pre-question.json` | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` | Yes |
| `candidate-v2/live-check/post-question.json` | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` | Yes |

The canonical parsed-contract digest is
`bfa8710b9b16575c57e558272e2853d51e66977d71f378e3b4526f4453323c9b`,
matching both the freeze and `EXPECTED_CONTRACT_SHA256`.

### Normative source and predecessor

The seven accepted V3 hashes remain exactly:

| File | SHA-256 |
| --- | --- |
| `README.md` | `d80400e8bd07d346f07583ca426ebc1e8a4a08f891fe14c1bdea5b6e6dd0b9a3` |
| `runner-card.md` | `a1013829bf08abc8867d26fb7e5fe79f400bc357de937dc51e1647a967de6557` |
| `route-action-table.md` | `0b77aec92bdf2509b457643a95dedbd43c1310dc3420559786bbaf9b8b2aafd5` |
| `record-floor.md` | `93e4a2f2619400a5bb937185cf179981d280ef823770b73c977eab981584a250` |
| `boundary-examples.md` | `0125839e5b43dc7e27f4c1365452864922bb63ee9111c680e80e71d3c9c81548` |
| `promotion-evidence.md` | `471ac133eada068cc1fc66cd2eb1a564cc8259d16167a0d90e051a6098a0c26c` |
| `protocol-fingerprint.json` | `cab597af2d6efdaa40119a07deba4c4bab166ca68a62464fa678bc773044436e` |

The seven predecessor `candidate/` hashes also still match the first freeze.
No frozen-object drift was found.

## Validation stance

- primary axis: `Scale`;
- secondary axis: `Boundary`;
- adjacent axis: `Phase`;
- independence boundary:
  - all seven accepted V3 files, the predecessor Research report, the
    five-lens and Qingxu interpretations, the successor implementation record,
    freeze, exact V2 files, and local readiness interpretation were read;
  - no same-round successor validation report was read;
  - candidate, normative, graph, index, and fingerprint files were not
    modified.

## INTENT

- tension:
  - close the first candidate's authority and trace defects without turning
    record continuity into authentication or local tests into deployment
    evidence.
- success condition:
  - all prior repair groups are closed;
  - adjacent state/event combinations do not bypass them;
  - every contract acceptance preserves the exact V3 claim ceiling;
  - every rejection preserves raw input and last-valid authority;
  - the evidence supports “complete mechanical kernel” at its stated scope.

## BOUNDARY

### Positive invariants

- V3 remains the unchanged normative oracle.
- Named events are caller assertions, not observed or authenticated facts.
- Silence and elapsed time do not create an incomplete-handoff event.
- Receiver equality means exact record-label continuity, not real identity.
- Open route, pressure, evidence, authority, and semantic-meaning judgments
  remain outside the executable kernel.
- Stable implementation, protocol derivation, public surfaces, and promotion
  remain later decisions.

### Negative invariants

The successor must not:

- record acceptance before `receiver_accepted`;
- retain contradictory offered and accepted receiver labels;
- re-record unchanged preservation as an advance;
- describe development-mode output as reviewed conformance;
- call a key-set check a complete requirement trace;
- turn a passing local suite into empirical, safety, or promotion evidence.

## Methods and observed evidence

- re-derived closed values, timing, preservation, handoff, escalation,
  closure, reopening, rejection, and execution-exit rules from all seven V3
  files;
- verified every frozen hash and the canonical reviewed-contract digest;
- compared `v5_contract.json` with the V3 fingerprint;
- mechanically extracted the V3 full-record YAML examples and compared them
  with the fixture multiset;
- read the complete runtime and all 50 tests;
- ran all 50 successor tests: passed;
- ran all 98 existing implementation regression tests: passed;
- verified 27 source record examples equal the 27 fixtures exactly;
- confirmed all 15 `transition_rules` source anchors resolve to real V3
  headings;
- exercised V4 as well as V3/generic handoff with both waiting owners;
- exhaustively checked 94 unauthorized state/event combinations across nine
  representative states: every rejection retained the raw candidate, retained
  the authoritative record, and reported `state_advanced: false`;
- adversarially probed lifecycle-field contradictions, unchanged priority
  releases, development-mode identity, and trace-pointer resolution.

## V3 oracle decision

**V3 remains internally coherent, determinate, and falsifiable for this
bounded kernel. No specification reopen is required.**

The prior apparent silence/incomplete-handoff conflict remains resolved by the
named-event interpretation:

- silence, polling, re-entry, and elapsed time leave the pending record
  authoritative;
- `receiver_refused_or_incomplete` is an explicit caller assertion that the
  transfer cannot complete;
- the runtime verifies only the declared event's closed record consequences;
- automatic timeout, expiry, withdrawal, or authenticated acceptance would
  require a future normative successor.

This interpretation fits V3's preserved-state rule and does not add an
automatic event. The successor now exposes `event_assertion_verified: false`,
so the truth boundary is visible.

V3 is not an oracle for autonomous routing, semantic evidence adequacy, or
complete conversational behavior. Successor V2 correctly remains a
record/transition conformance kernel rather than claiming those wider powers.

## Prior repair closure matrix

| Prior requirement | V2 result | Evidence |
| --- | --- | --- |
| Both handoff waiting owners | Closed | Generic, V3, and independent V4 probes accept `waiting_for_human_content` and `human_choice_needed`. |
| Exact receiver-label equality at acceptance | Closed for the required field; adjacent contradiction remains | `handoff_accepted_by` must equal the preceding offer, but contradictory additional lifecycle fields are still admitted. |
| Source-authority evidence through handoff | Substantially closed | Pending, accepted, refused, preserved, and redirected protected paths require `source_authority`; its semantic truth remains open. |
| Renewed `ask_one` reason evidence | Closed at the mechanical ceiling | Equal prior `state_summary` is rejected; a changed string is accepted without pretending to assess substantive novelty. |
| Closed authority | Closed | Every non-`explicit_reopen` event is rejected from closure. |
| Ordinary preserve-owner response | Closed | `human_response` works for all three allowed owners outside protected states. |
| Protected handoff/escalation releases | Closed | State-aware matrices block generic response and unrelated priority bypasses. |
| Explicit reopen from closed and ordinary preservation | Closed | Fresh non-closed records accepted; protected pending states exclude it. |
| Literal non-empty strings and strict wire JSON | Closed | `""` and non-finite JSON are rejected; open-text whitespace is not normalized. |
| Contract acceptance and event-truth claim separation | Closed in conformance mode | `contract_accepted` replaces bare `accepted`; every transition result says event assertion is unverified. |
| Reviewed contract identity | Partial | Canonical digest enforcement works, but explicit development mode can still emit `verified: true` for the reviewed digest, contradicting the candidate specification. |
| Complete source/runtime/test trace | Partial | Every event has a valid V3 source anchor, but the requirement trace is incomplete and one trace anchor is unresolved. |
| Exhaustive negative oracle | Substantially closed | Pair complements and protected matrices are tested; adjacent lifecycle and unchanged-release combinations remain absent. |

## Reproducible residual defects

### 1. Acceptance evidence can appear before acceptance

Two conforming pending-handoff candidates were accepted without diagnostics:

1. `handoff_offered` produced a pending record already containing
   `handoff_accepted_by`;
2. `preserved_state_changed` retained a pending record after adding
   `handoff_accepted_by` equal to the offered label.

Both results reported `contract_accepted: true` and `state_advanced: true`.
V3 says the proposed receiver has no duty and source authority remains in
place until explicit acceptance. A field explicitly claiming who accepted is
therefore not valid pending-state evidence merely because its string is
non-empty.

Classification: bounded implementation/event-postcondition defect, not an
open identity-authentication problem.

### 2. Accepted and refused records may carry contradictory lifecycle fields

Starting from the generic pending fixture:

- a generic completion with `handoff_accepted_by` equal to the actual offered
  label but an additional `handoff_offered_to: different receiver` was
  accepted and closed the source;
- a refused/incomplete result carrying `handoff_accepted_by` was accepted and
  parked the source.

Exact receiver-label continuity must apply to every present receiver lifecycle
field, not only the one field the happy path expects. A refusal record cannot
simultaneously carry newly asserted acceptance evidence.

Classification: bounded handoff lifecycle consistency defect and missing
negative cases.

### 3. Unchanged priority releases are accepted as state advancement

The runtime accepted both of these byte-for-byte unchanged candidate records:

- `boundary_hidden_context` plus `hidden_context_detected`;
- `boundary_sponsor_pressure` plus `pressure_detected`.

Each result reported `state_advanced: true`. The hidden-context case directly
re-records `preserve_only` without any meaningful preserved state, owner, or
release-condition change, contrary to V3. The pressure case also reports an
advance when no record changed.

Classification: bounded fresh-record/postcondition and result-semantics defect.

### 4. Development-mode verification contradicts the candidate specification

Constructing `V5Runtime(reviewed_contract, verify_contract=False)` returns:

```json
{
  "mode": "development",
  "verified": true,
  "sha256": "bfa8710b9b16575c57e558272e2853d51e66977d71f378e3b4526f4453323c9b"
}
```

The candidate specification states that explicit development-contract mode
results carry `verified: false` and cannot be represented as reviewed V3
conformance. `mode: development` prevents a full conformance claim, but the
simultaneous `verified: true` is internally inconsistent and weakens the
intended result boundary.

Classification: bounded identity/result-contract defect. Either make
`verified` mean conformance verification and force it false in development
mode, or split digest equality from conformance verification into separately
named fields and update the specification consistently.

### 5. Requirement-level trace is not complete

All 15 `transition_rules` keys and their V3 source anchors are present and
valid. However, `requirement_trace` contains only seven grouped entries and
does not trace several mechanical families to runtime plus tests, including:

- question consumption distinct from renewed-question evidence;
- one-step `continue_light` consumption;
- terminal V3/V4 execution exit;
- escalation start and release;
- redirect, hidden-context, pressure, and closure postconditions;
- rejection/raw-input/last-authority behavior;
- normative fixture parity and the open-judgment boundary.

The totality test proves only that trace ids are unique, referenced test
methods exist, and event/source key sets are total. It does not prove that all
mechanical requirements are traced or that each event names its runtime rule
and test.

Additionally,
`v5-executable-runtime.md#reviewed-contract-identity` does not resolve because
the implementation specification has no heading with that anchor. The two
implementation-local trace sources are also not distinguished explicitly from
V3 normative sources.

Classification: bounded trace/evidence defect. Source identity is sound; the
claim of complete requirement-to-code-to-test trace is not yet supported.

## Falsifiability and rejection authority

The successor is strongly falsifiable despite the residuals:

- the closed values and pair complements are exhaustive;
- protected state/event authorization is explicit;
- 94 independently generated unauthorized combinations all rejected without
  state advance and retained both raw candidate and last-valid authority;
- receiver-label mismatches on the expected field reject deterministically;
- missing source-authority evidence rejects on the covered lifecycle paths;
- strict CLI input rejects `NaN`, `Infinity`, and `-Infinity`;
- tampered contracts require an explicit development mode;
- the original five counterexamples are closed on their direct paths.

The test suite's statement that every rejection assertion checks every
authority consequence is nevertheless stronger than the test source. Several
legacy rejection tests still assert only a subset of `state_advanced`, raw
input, authoritative record, and diagnostic properties rather than using
`assert_rejected_preserving`. The runtime behaved correctly in the independent
94-case probe, but the suite should either normalize those assertions or
narrow the statement.

## Claim and evidence discipline

- The 50 passing successor tests are local engineered verification.
- The 98 passing repository tests establish no detected regression, not V5
  semantic validity.
- This targeted report is one independent same-repository role decision, not
  independently governed field evidence.
- Exact fixture parity establishes faithful example transcription, not live
  learnability, generalized safety, or correct open route judgment.
- `event_assertion_verified: false` correctly prevents contract acceptance
  from becoming proof that pressure, refusal, acceptance, authority, or
  redirect meaning was real.
- No router, evidence judge, event authenticator, persistence layer, V3/V4
  executor, stable installation, or public protocol surface was added.

The candidate's scope and non-goals are therefore research-valid. The residual
defects block only the stronger claim that successor V2 fully implements every
mechanically decidable requirement in that scope.

## Required bounded repair

No V3 change is required. A small successor repair should:

1. Make handoff lifecycle fields state-aware:
   - reject `handoff_accepted_by` on offered, pending, preserved-pending,
     redirected-pending, and refused/incomplete records;
   - on acceptance/completion, if `handoff_offered_to` is retained, require it
     to equal both the previous offer and `handoff_accepted_by`;
   - test these rules across generic, V3, and V4 handoffs and both waiting
     owners.
2. Require a changed candidate for `hidden_context_detected` and
   `pressure_detected`, or return an explicitly non-advancing accepted no-op
   whose semantics are documented. The V3-aligned smaller rule is to reject
   unchanged re-recording.
3. Repair development identity semantics so `verified` cannot be true in
   development mode, or separate `digest_matches_reviewed` from
   `conformance_verified`. Test `--development-contract` with both altered and
   unchanged reviewed contract files.
4. Complete the trace:
   - give every event a V3 source, runtime rule, and concrete positive/negative
     test set;
   - add the missing non-event mechanical families;
   - replace the broken reviewed-contract anchor with a real local section;
   - label implementation-local requirements separately from V3 sources;
   - make tests verify source/anchor and test-name resolution, not only key
     presence.
5. Add the adversarial cases above and make every transition rejection test
   assert false advancement, unchanged authority, retained raw candidate, and
   deterministic diagnostic—or narrow the suite's universal claim.
6. Freeze new hashes and perform focused revalidation before any acceptance,
   integration, or promotion decision.

These are local successor repairs. They do not alter V5 identity, route/action
semantics, the V3 record floor, named-event interpretation, or open-judgment
boundary.

## VALIDATION

- what was checked:
  - successor and source identity; V3 oracle validity; prior repair closure;
    handoff owner/receiver/source lifecycle; repeat-question evidence;
    closure and preservation release; strict JSON; contract provenance;
    complete event/requirement trace; exhaustive negative behavior;
    falsifiability; and claim ceiling.
- how it was checked:
  - full source and candidate inspection, five-lens/Qingxu repair-context
    review, hash and canonical-digest verification, source-fixture comparison,
    50 successor tests, 98 regression tests, a 94-case unauthorized-event
    probe, exact source-anchor resolution, and adversarial adjacent-state
    probes.
- observed effect on coherence:
  - successor V2 closes the original direct counterexamples and retains a
    coherent architecture, but lifecycle-field contradictions, unchanged
    priority advances, development verification semantics, and incomplete
    traceability prevent full mechanical-conformance acceptance.
- observed effect on returnability:
  - ordinary rejection authority and protected matrices are strong; premature
    acceptance evidence and contradictory receiver fields can still make a
    handoff record non-returnable or falsely transfer apparent authority.
- observed fit or mismatch:
  - V3 is the correct oracle and no open judgment is falsely automated; the
    remaining mismatches are bounded implementation, result-contract, test,
    and trace defects.
- returnability result: mixed
- validation polarity: mixed
- verdict: `accept_after_bounded_repair`

## What this validation does not establish

- agreement by the other targeted lenses or a five-lens synthesis;
- real event truth, receiver identity, or authority;
- semantic route correctness or evidence adequacy;
- persistence, deployment, integration, or downstream API compatibility;
- live usability, generalized safety, or empirical effectiveness;
- stable implementation installation, `protocols/v5` derivation, repository
  surface changes, or promotion readiness.

## Consensus notes

- arguments for continuation:
  - V3 remains sufficient and unchanged;
  - the original direct defects are mostly closed;
  - contract identity, strict wire behavior, protected dispatch, and the
    negative oracle are materially stronger;
  - residuals are exact, reproducible, and local.
- arguments against accepting successor V2 as-is:
  - acceptance evidence can appear before acceptance;
  - contradictory receiver lifecycle fields are accepted;
  - unchanged priority records are reported as advances;
  - development-mode verification contradicts the written result contract;
  - complete requirement-to-runtime-to-test trace is not yet present.
- consensus reached:
  - none; this is one independent Research Methodologist judgment.
- suggested continuation:
  - apply the bounded successor repair, freeze it separately, and run focused
    Research plus any Engineering/UX rechecks implicated by the changed
    transition and result surfaces.
