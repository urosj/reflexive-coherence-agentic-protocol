# Interpretation: V5 Executable Runtime Candidate V3 Five Lens Synthesis

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Admission-rule synthesis of five independent reviews of frozen executable candidate V3
**Depends on:** `validation:validation-v5-executable-runtime-candidate-v3-targeted-management-steward`, `validation:validation-v5-executable-runtime-candidate-v3-targeted-participation-product-steward`, `validation:validation-v5-executable-runtime-candidate-v3-targeted-entry-and-returnability-designer`, `validation:validation-v5-executable-runtime-candidate-v3-targeted-protocol-systems-engineer`, `validation:validation-v5-executable-runtime-candidate-v3-targeted-research-methodologist`, `artifact:artifact-v5-executable-runtime-candidate-v3-freeze`, `artifact:artifact-v5-executable-runtime-candidate-v3-acceptance-contract`

## Purpose

Reconcile the five independent role reports without voting away a reproducible
counterexample or silently widening the pre-frozen acceptance closure.

## Interpretation

### 1. Decision

The five-lens consensus verdict is `accept_after_bounded_repair`.

Accepted protocol specification V3 at commit `39927d6` is correct and
sufficient for the bounded record-and-transition kernel. The pre-candidate
22-requirement acceptance oracle is also sufficient. No report supports
`specification_reopen_required` or `closure_oracle_reopen_required`.

Frozen executable candidate V3 is not accepted as-is. Every admitted blocker
is candidate-local and already maps to a requirement frozen before candidate
V3 was implemented.

### 2. Independent results

| Lens | Verdict | Admitted blocker groups |
|---|---|---|
| Management | `accept_after_bounded_repair` | authority disposition; nested contract shape |
| Product | `accept_after_bounded_repair` | accepted-handoff lifecycle egress; authority disposition; nested contract shape |
| Entry and Returnability | `accept_after_bounded_repair` | authority disposition; nested contract shape |
| Engineering | `accept_after_bounded_repair` | authority disposition; nested contract shape and malformed-trace CLI failure |
| Research | `accept_after_bounded_repair` | accepted-handoff lifecycle egress; nested contract shape; requirement-trace completeness |

All reviewers verified the frozen identities. The common baseline was 8/8
acceptance-oracle checks, 66/66 candidate tests, and 98/98 repository
implementation regressions. Research additionally reproduced all 27 source
fixtures, every compatibility complement, 625 record mutations, and all 94
unauthorized source-state/event pairs.

The process is counterexample-based, not majority voting. A single
reproducible finding blocks acceptance when it violates a frozen requirement.
Convergence across lenses increases confidence, but is not needed to admit a
valid counterexample.

### 3. Bounded repair closure

#### R1 — make authority disposition a static lifecycle invariant

Frozen requirement: `A-AUTHORITY-DISPOSITION`.

`validate_record` currently accepts offer/pending/accepted/refused handoff
shapes after `source_authority` is removed. Those records can re-enter as the
purported last-valid record and proceed to acceptance, generic completion, or
terminal execution. Transition producers require authority text, but the
public re-entry validator does not preserve the invariant.

Required repair:

- require literal non-empty `source_authority` on every mechanically
  identifiable offer, pending, accepted, and refused handoff record;
- retain the changed-disposition rule on `receiver_accepted` and continuity on
  refusal, preservation, and redirect;
- add direct validation, re-entry, CLI, completion, refusal, and terminal
  negative cases with the field removed.

This checks asserted evidence presence, not real authority or authentication.

#### R2 — allow valid acceptance history through later authorized events

Frozen requirements: `A-HANDOFF-PHASE-EVIDENCE`,
`A-SOURCE-STATE-AUTHORIZATION`, `A-CLOSURE-REOPEN-REDIRECT`, and
`A-PRIORITY-POSTCONDITIONS`.

Candidate V3 correctly permits only `receiver_accepted` to introduce or change
`handoff_accepted_by`, but its snapshot validator additionally permits that
field only on the immediate accepted-execution or closed-completion shape.
Together those rules make both retaining and removing legitimate historical
acceptance evidence invalid during later authorized transitions.

Reproduced dead ends include accepted V3 execution-ready records under
`hidden_context_detected` and `pressure_detected`, accepted execution-ready
redirects, and a completed generic handoff under `explicit_reopen`.

Required repair:

- continue rejecting acceptance evidence in pending and refused results;
- continue allowing only `receiver_accepted` to introduce or change it;
- permit unchanged historical acceptance evidence on later conforming records
  where an authorized event changes lifecycle shape;
- add accepted V3 and V4 subclasses to the priority/redirect matrix and generic
  completed-handoff closure to the explicit-reopen matrix.

This does not make `validate_record` claim that a real receiver accepted; the
caller-asserted history boundary remains explicit.

#### R3 — enforce the complete nested machine-contract shape

Frozen requirement: `A-CONTRACT-SHAPE`.

Development mode still initializes with malformed nested contracts, including
wrong-typed or duplicate judgment entries, numeric trace identifiers,
undeclared or incomplete transition-rule members, inconsistent event
partitions, and overlapping required/triggered fields. A non-object trace entry
can escape through the CLI as an uncaught `AttributeError`.

Required repair:

- define exact required and allowed keys for each transition-rule variant;
- enforce unique non-empty string values throughout trace and judgment lists;
- require required and triggered field sets to be disjoint;
- require priority/action-event partitions and referenced events to be exact
  and total;
- reject non-object nested entries deterministically through both library and
  CLI paths;
- freeze the complete mutation matrix as negative tests.

Development mode may relax reviewed-digest conformance only. It does not relax
the declared interface shape.

#### R4 — make the requirement trace evidential rather than token-presence based

Frozen requirement: `A-REQUIREMENT-TRACE`.

The current 22 rows exist and their named files, anchors, and tests resolve,
but the runtime-rule test splits a dotted name and accepts unrelated token
presence anywhere in runtime or contract text. Research also found missing
normative source associations across eleven rows, including material record
floor clauses.

Required repair:

- carry the frozen normative source associations for every requirement, using
  explicit candidate-local replacements only for implementation-local
  predecessor anchors;
- resolve classes, methods, functions, and named contract branches
  structurally rather than through unrelated string-token presence;
- name positive and negative tests for each material clause, including the R1
  and R2 adjacent cases;
- add mutations that prove false-resolving symbols and incomplete source/test
  associations reject.

### 4. What this does not reopen

No repair may add event authentication, real receiver or authority
verification, semantic route choice, persistence, concurrency, time-based
handoff refusal, deployment, integration, or stable API promises. These remain
outside the bounded kernel under `A-JUDGMENT-BOUNDARY`.

The earlier overreach that only `handoff_offered` may first introduce a named
receiver remains rejected. Accepted V3 allows `handoff_offered_to` on a
non-pending `handoff_ready` record before the offer is consumed.

### 5. Meaning for candidate numbering

The acceptance oracle did not guarantee that author-side candidate V3 would
contain no implementation mistakes. It guaranteed that the target could no
longer move during review. The five reports found real misses inside that
fixed target, so immutability requires a separately recoverable successor.

That successor is an implementation-candidate revision of the same accepted
protocol specification V3; it is not a new protocol specification V4. If the
existing directory numbering is retained, it may be called `candidate-v4/`,
but its gate remains the unchanged 22-requirement oracle plus the four repair
clusters above.

### 6. Next likely move

Create one basin-local executable successor from frozen candidate V3. Change
only the candidate specification, machine contract, runtime, and tests needed
for R1–R4. Before freezing it, add direct regression probes for every
counterexample recorded by the five reports. Then revalidate only that exact
repair closure against the same accepted V3 and acceptance-oracle hashes.

No integration, stable implementation promotion, `protocols/v5` derivation,
or repository-facing status update is authorized by this interpretation.
