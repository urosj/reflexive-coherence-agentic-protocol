# Interpretation: V5 Executable Runtime Candidate V4 Five Lens Synthesis

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Admission-rule synthesis of five independent targeted reviews of frozen executable candidate V4
**Depends on:** `validation-v5-executable-runtime-candidate-v4-targeted-management-steward.md`, `validation-v5-executable-runtime-candidate-v4-targeted-participation-product-steward.md`, `validation-v5-executable-runtime-candidate-v4-targeted-entry-and-returnability-designer.md`, `validation-v5-executable-runtime-candidate-v4-targeted-protocol-systems-engineer.md`, `validation-v5-executable-runtime-candidate-v4-targeted-research-methodologist.md`, `artifact-v5-executable-runtime-candidate-v4-freeze.md`, `artifact-v5-executable-runtime-candidate-v3-acceptance-contract.md`

## Purpose

Reconcile the five independent candidate V4 reports without majority voting,
double-counting repeated findings, or widening the 22-requirement acceptance
closure after implementation.

## Interpretation

### 1. Decision

The five-lens synthesis verdict is `accept_after_bounded_repair`.

Accepted protocol specification V3 at commit `39927d6` remains correct and
sufficient for the bounded record-and-transition kernel. The frozen
22-requirement acceptance oracle also remains sufficient. No report supports
`specification_reopen_required` or `closure_oracle_reopen_required`.

Frozen executable candidate V4 is not accepted as-is. Four reproducible
candidate-local repair clusters remain, each already admitted by a frozen
requirement. The process is counterexample-based: Engineering's positive
result is retained as strong evidence over the cases it exercised, but it
cannot negate a concrete contradictory input reproduced by another lens.

### 2. Independent results

| Lens | Verdict | Admitted result |
| --- | --- | --- |
| Management | `accept_after_bounded_repair` | contradictory offered/accepted receiver labels survive validation and egress |
| Product | `accept_after_bounded_repair` | retained acceptance history makes a later explicit handoff offer unrealizable |
| Entry and Returnability | `accept_after_bounded_repair` | development mode accepts changes to frozen interface values and matrices |
| Engineering | `accept` | all replayed and independently generated cases pass |
| Research | `accept_after_bounded_repair` | required-field identity substitution and false test-evidence resolution remain |

Every lens verified the frozen identities and ran the same green executable
baseline: 8/8 acceptance checks, 70/70 candidate tests, and 98/98 repository
implementation regressions. Candidate V4 therefore has a strong tested core,
but the 176 supplied checks are not a complete proof of the frozen contract.

### 3. Non-duplicated bounded repair closure

#### R5 — enforce same-record handoff receiver identity

Frozen requirement: `A-HANDOFF-PHASE-EVIDENCE`.

When both `handoff_offered_to` and `handoff_accepted_by` are present, candidate
V4 does not statically require literal equality. A mismatched accepted record
validates, can execute terminally, and can be produced by a later redirect.

Required repair:

- require literal equality whenever both labels are present;
- apply it during validation, re-entry, terminal entry, and later authorized
  priority, redirect, closure, and reopening paths;
- preserve valid records where the optional offered-history label is absent or
  exactly equal;
- do not infer or authenticate real receiver identity.

#### R6 — retire obsolete acceptance only at a new named handoff boundary

Frozen requirements: `A-SOURCE-STATE-AUTHORIZATION`,
`A-CANDIDATE-HANDOFF-INGRESS`, `A-HANDOFF-PHASE-EVIDENCE`, and
`A-HANDOFF-POSTCONDITIONS`.

A conforming record with accepted history can validly return to
`handoff_ready`, where `handoff_offered` is authorized. No conforming pending
candidate exists: retaining old `handoff_accepted_by` violates the pending
phase, while removing it is rejected as a forbidden acceptance change.

Required repair:

- allow `handoff_offered` to retire obsolete `handoff_accepted_by` only when it
  explicitly starts a new handoff from a conforming non-pending
  `handoff_ready` source;
- keep removal, introduction, or relabeling forbidden through weaker events;
- preserve the new offer label and non-empty source-authority evidence through
  the new lifecycle;
- add an end-to-end accepted-history to new-pending-handoff regression and its
  negative neighbors.

#### R7 — enforce the exact frozen interface values in development mode

Frozen requirements: `A-CONTRACT-SHAPE`, `A-RECORD-FLOOR`,
`A-SOURCE-STATE-AUTHORIZATION`, and `A-CLOSURE-REOPEN-REDIRECT`.

Candidate V4 checks many nested types, keys, and partitions but does not close
all interface values. Reproduced accepted mutations include adding or removing
pending-handoff events, substituting a required floor field, repartitioning a
priority event, and weakening route/action compatibility. Consequences range
from unauthorized protected-state release to public `AssertionError` or
`KeyError` paths.

Required repair:

- compare all closed machine-interface values with the frozen identities:
  required and triggered fields, routes, actions, owners, foreground axes,
  compatibility maps, event partitions, and all nine source-state event sets;
- keep explicit development mode free to vary digest identity and
  non-interface experimental metadata, but not the declared interface that
  the runtime consumes;
- reject every coordinated interface mutation deterministically through both
  library and CLI paths.

#### R8 — resolve trace evidence to collected tests

Frozen requirement: `A-REQUIREMENT-TRACE`.

The reviewed 22-row trace is materially complete, but its verifier accepts any
test-instance attribute. Ordinary helpers and lifecycle methods such as
`record`, `assert_rejected_preserving`, and `setUp` can therefore be named as
positive or negative test evidence.

Required repair:

- resolve test references against the exact collected test-method set, not
  arbitrary attributes;
- freeze helper and lifecycle substitutions as negative resolver cases;
- preserve the now-complete normative source associations and structural
  runtime-rule resolution.

### 4. Reconciliation of the positive Engineering report

Engineering exercised broad matrices—94 unauthorized pairs, 40 exact repeats,
70 lifecycle-ingress attacks, 17 accepted-history cases, 114 nested-shape
mutations, and the complete reviewed trace—with no failure. That evidence
shows the residual surface is narrow and that R1–R4 substantially closed.

The other reports use inputs not present in those matrices: contradictory
same-record receiver labels, a second handoff after accepted history, exact
closed-value substitutions, and real helper names masquerading as tests.
Those observations are directly reproducible and map to frozen requirements,
so they remain blocking without implying that Engineering's evidence was
incorrect.

### 5. What this does not reopen

No repair may add event authentication, real receiver or authority
verification, semantic route selection, persistence, concurrency, timeout
semantics, integration, deployment, or stable API promises. Those remain open
runner judgments or later integration concerns under `A-JUDGMENT-BOUNDARY`.

The candidate implementation, oracle, accepted V3 source, stable
`implementation/`, `protocols/`, and repository-facing status surfaces remain
unchanged by this validation round.

### 6. Next likely move

Preserve candidate V4 and create one separately recoverable basin-local
executable successor implementing only R5–R8. Freeze direct regressions for
every admitted counterexample before review, then run targeted independent
revalidation against the same accepted V3 and acceptance-oracle hashes.

No integration, stable implementation promotion, `protocols/v5` derivation,
or repository-facing status update is authorized by this interpretation.
