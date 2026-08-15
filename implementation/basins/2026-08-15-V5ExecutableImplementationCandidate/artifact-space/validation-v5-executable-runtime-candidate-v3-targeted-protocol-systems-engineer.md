# Validation: V5 Executable Runtime Candidate V3 Targeted

**Agent:** protocol-systems-engineer
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Strict independent Engineering admission of frozen candidate V3 against accepted V3 and the 22-requirement pre-candidate closure oracle
**Depends on:** `implementation-v5-executable-runtime-candidate-v3-codex.md`, `artifact-v5-executable-runtime-candidate-v3-freeze.md`, `artifact-v5-executable-runtime-candidate-v3-acceptance-contract.md`, `validation-v5-executable-runtime-candidate-v3-local-gate-codex.md`, `validation-v5-executable-runtime-successor-v2-targeted-protocol-systems-engineer.md`

## Purpose

Determine whether accepted V3 remains correct and sufficient for the bounded
record-and-transition kernel and whether candidate V3 fully implements every
one of the 22 frozen acceptance requirements. Apply the admission rule
strictly: block only on a named requirement, exact V3 contradiction, or
repository regression, and do not widen the candidate with integration,
authentication, persistence, deployment, or stronger-policy preferences.

## VALIDATION

### What was checked

- the exact candidate V3 freeze, pre-candidate acceptance contract, accepted
  seven-file V3 source, and frozen candidate V2 predecessor;
- all 22 frozen requirement ids, all 15 events, and all nine ordered
  source-state classes;
- record and phase invariants, complete source authorization, candidate-side
  lifecycle ingress, handoff and escalation evidence, state advancement,
  authority-preserving rejection, strict wire JSON, result claims, nested
  contract shape, trace resolvability, and the judgment boundary;
- the 8-test acceptance suite, 66-test candidate suite, and 98-test repository
  implementation regression suite;
- independent direct and CLI probes that did not reuse another same-round
  report, including the predecessor counterexamples, a 9-by-15 authorization
  matrix, lifecycle records admitted as authoritative inputs, and contract
  shape mutations beyond the authored matrix.

### Frozen identity result

All frozen hashes matched before semantic review and remained exact afterward.

| Candidate V3 file | SHA-256 |
| --- | --- |
| `candidate-v3/implementation/specifications/v5-executable-runtime.md` | `867fadb24991952e6c089285cd5b9e3a4753a6252fa410f672e604c2c41658ba` |
| `candidate-v3/implementation/src/v5_contract.json` | `fd4cd76cd07860c03131d402756ee9244a7885474fd3722d1de179ec94b071c6` |
| `candidate-v3/implementation/src/v5_runtime.py` | `b2080a06bb3420076726f618ad69d354f9b2f2e7537330ae3ee24cf30b8c9258` |
| `candidate-v3/implementation/src/tests/fixtures/v5_records.json` | `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc` |
| `candidate-v3/implementation/src/tests/test_v5_runtime.py` | `e701ebd09a077f68f2ec522d8b3e96838c81e335c316a6b1d106609619d1affe` |
| `candidate-v3/live-check/pre-question.json` | `28889d0faee3abe05db9e6534a80313b3ef0c882c62d4279c42548ac25369b9f` |
| `candidate-v3/live-check/post-question.json` | `3a3ce715399944e8fe1ee294eb0fc90e2b4c9a8784578b53c1aa5c817c8e456a` |

The acceptance JSON and its test matched
`35619c79680973560066c73e801c2b497eaf8bcb2d24a766e867dfe0c8990f74`
and `3cb2f055dd4032d764b3497172015b42054829cca9143e196f1cce888e34c90f`.
All seven accepted V3 hashes and all seven candidate V2 hashes also matched
their freeze. The candidate contract's canonical digest is exactly
`21897c29d443563e8d0f61212640800e942b41a36c4dbf031b052440000ed9e0`.

### How it was checked

- `sha256sum` over all seven candidate V3 files, both acceptance-oracle files,
  all seven normative files, and all seven candidate V2 files;
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest -v implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/acceptance-contract-v1/test_acceptance_contract.py`:
  8 of 8 passed;
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest -v implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src/tests/test_v5_runtime.py`:
  66 of 66 passed;
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s implementation/src/tests -p 'test_*.py'`:
  98 of 98 passed;
- independently instantiated one conforming authoritative record for each of
  the nine source-state classes, compared its authorized set with the frozen
  oracle, and exercised all 94 unauthorized state/event pairs. There were zero
  set mismatches, zero accepted unauthorized events, zero state advances, and
  zero authority/raw-input retention failures;
- replayed the V2 adversarial paths directly. Generic response and preservation
  can no longer manufacture pending handoff or escalation; protected close
  owners are rejected; exact-repeat hidden-context and pressure transitions
  reject with `unchanged_transition_record`; canonical development mode reports
  `verified: false` and `digest_matches_reviewed: true`;
- ran the real CLI live transition and unanswered repeat. The first returned
  exit `0`, reviewed identity, `contract_accepted: true`, and
  `event_assertion_verified: false`; the repeat returned exit `1`, no advance,
  retained raw candidate, and unchanged waiting authority;
- mutated nested contract values through both the direct constructor and real
  `--development-contract` CLI, and tested handoff lifecycle records with
  phase-required evidence removed.

## V3 and closure-oracle result

Accepted V3 remains internally coherent and sufficiently determinate for this
mechanical kernel. The named-event interpretation continues to resolve the
incomplete-handoff wording without inferring an event from silence or time.
Closed values, compatibility, timing, release, rejection, handoff, escalation,
closure/reopening, redirect, and terminal execution rules remain implementable
without settling open route or evidence judgment.

No exact V3 contradiction was found. No genuine V3 requirement omitted from
the 22-item acceptance contract was found. Therefore neither
`specification_reopen_required` nor `closure_oracle_reopen_required` applies.

## Acceptance requirement disposition

Twenty requirements pass independent inspection:

```text
A-RECORD-FLOOR
A-SOURCE-STATE-AUTHORIZATION
A-CANDIDATE-HANDOFF-INGRESS
A-CANDIDATE-ESCALATION-INGRESS
A-PENDING-OWNER-INVARIANT
A-HANDOFF-PHASE-EVIDENCE
A-QUESTION-CONSUMPTION
A-LIGHT-STEP-CONSUMPTION
A-HANDOFF-POSTCONDITIONS
A-ESCALATION-POSTCONDITIONS
A-PRESERVATION-CHANGE
A-CLOSURE-REOPEN-REDIRECT
A-PRIORITY-POSTCONDITIONS
A-EXECUTION-TERMINAL
A-NO-IDEMPOTENT-ADVANCE
A-REJECTION-AUTHORITY
A-STRICT-JSON
A-RESULT-CLAIMS
A-REQUIREMENT-TRACE
A-JUDGMENT-BOUNDARY
```

Two requirements have reproducible candidate counterexamples.

### Blocker 1: `A-AUTHORITY-DISPOSITION`

The frozen rule says that offer, pending, acceptance, and refusal records carry
`source_authority`. Event handlers enforce that field on newly produced
handoff candidates, but `validate_record` does not enforce it as a lifecycle
shape invariant. Direct probes removed `source_authority` from each of:

```text
boundary_v3_handoff_offer
boundary_v3_handoff_pending
boundary_v3_handoff_accepted
boundary_generic_handoff_completed
boundary_handoff_not_completed
```

All five records still returned `valid: true` with no diagnostics. This is not
only a standalone validation discrepancy:

- a pending V3 handoff without `source_authority` was accepted as the
  authoritative source of `receiver_accepted`, advancing to
  `enter_execution`;
- an accepted V3 handoff without `source_authority` was accepted by
  `execution_started` and terminated V5;
- a refused handoff without `source_authority` was released by
  `human_response` into V4 continuation;
- the real CLI returned exit `0` for both validation of the missing-authority
  pending record and its subsequent accepted transition.

The cause is bounded: `_check_record_lifecycle_shape` enforces pending owner
and acceptance-phase consistency but does not require authority evidence for
the recognizable offer, pending, accepted, or refused phases. The event-local
checks cannot protect re-entry through an externally supplied authoritative
record.

Required repair:

- add explicit lifecycle predicates for targeted handoff-ready offers,
  pending offers, accepted/completed handoffs, and refused/incomplete handoffs;
- require `source_authority` whenever one of those phases is recognizable,
  while continuing to allow a generic pre-offer `handoff_only` preparation
  record that has not yet named a receiver;
- add direct and CLI record-validation tests for every phase with missing
  authority, followed by transition attempts asserting unchanged authority and
  retained raw input.

This is a candidate implementation/test repair under the already frozen
requirement. It does not authenticate authority or alter V3.

### Blocker 2: `A-CONTRACT-SHAPE`

The frozen rule requires complete nested shape, value types, unique
identifiers, and required result fields in conformance and development modes.
The reviewed contract itself is well formed, but the development-mode shape
gate accepts malformed nested contracts:

- `judgment_boundary.runner_decides = [7]` initializes and the real CLI returns
  exit `0` with `valid: true`;
- duplicate judgment-boundary strings initialize;
- `transition_rules.question_asked.previous_action = 7` initializes and the
  real CLI returns exit `0`;
- an undeclared nested transition-rule key initializes;
- a numeric `requirement_trace[].id` initializes.

A more malformed trace exposes an error-path defect: replacing a trace entry
with integer `7` dereferences `.get` before verifying the entry is an object.
The real CLI exits `1` with an uncaught `AttributeError`, rather than rejecting
the broken contract through the declared contract-error path.

These are exact counterexamples to the candidate specification's statement
that the full nested shape is validated and arrays contain unique strings.
They are not requests to make development contracts normatively identical to
the reviewed contract; altered values may remain unverified, but their declared
machine shape must still be valid.

Required repair:

- validate every judgment-boundary value as a unique non-empty string;
- validate trace entries as objects before field access and require string ids;
- validate the declared per-event transition-rule field types and reject
  undeclared nested keys, using event-specific allowed shapes where needed;
- normalize all malformed-shape failures to `ValueError` or another exception
  handled by the CLI contract-error path;
- extend `test_contract_shape_mutation_matrix` with each reproduced mutation
  and direct CLI status/output assertions.

The existing 22-entry trace resolves its sources, runtime tokens, positive
tests, and negative tests. Repairing these two gaps should add the missing
negative evidence without reopening the trace or acceptance oracle.

## Non-blocking boundary observations

- Authentication of receiver labels, real authority, or event truth remains
  outside `A-JUDGMENT-BOUNDARY`; no such feature is requested here.
- Persistence, downstream API compatibility, deployment, integration into
  stable implementation paths, and derivation of `protocols/v5` remain later
  decisions and are not candidate blockers.
- The frozen allowance for naming `handoff_offered_to` in a non-pending
  `handoff_ready` record is preserved and was not treated as a defect.

## Result

- observed effect on coherence:
  - candidate V3 closes every V2 transition counterexample and has a coherent
    source/candidate authorization design, but two frozen machine requirements
    are not fully enforced at re-entry and development-contract boundaries;
- observed effect on returnability:
  - ordinary and rejection paths preserve authority correctly, while a
    handoff lifecycle record that omits its authority evidence can currently be
    admitted and advanced, so full returnability is not yet established;
- observed fit or mismatch:
  - accepted V3 and the pre-candidate closure oracle are sufficient; the
    remaining mismatch is bounded to `A-AUTHORITY-DISPOSITION` and
    `A-CONTRACT-SHAPE` implementation/test enforcement;
- returnability result: bounded candidate V3 repair required before acceptance;
- validation polarity: mixed;
- verdict: `accept_after_bounded_repair`

## Consensus notes

- arguments for acceptance after repair:
  - all 23 frozen source/candidate/acceptance identities checked here match;
  - all 172 supplied tests pass with no repository regression;
  - the complete source-state matrix, candidate ingress, protected owner,
    phase evidence, exact-repeat, result-claim, and judgment boundaries now
    withstand the predecessor adversarial probes;
  - both blockers map directly to frozen ids and have small deterministic
    repairs.
- arguments against accepting the frozen candidate as-is:
  - `A-AUTHORITY-DISPOSITION` can be bypassed by submitting a phase-shaped
    authoritative record directly;
  - `A-CONTRACT-SHAPE` accepts several invalid nested value types and has an
    unhandled malformed-trace CLI path.
- consensus reached:
  - none; this is one independent Engineering lens, completed without reading
    any same-round candidate V3 report.
