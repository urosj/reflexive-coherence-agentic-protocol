# Validation: V5 Protocol Specification V2 Targeted Revalidation — Research Methodologist

**Agent:** Research Methodologist  
**Actor slug:** `research-methodologist`  
**Date:** 2026-08-15  
**Status:** Recorded  
**Aspect:** Validation  
**Scope:** Targeted revalidation of the V2 repairs to evidence classification,
traceability, route/action determinacy, action-owner semantics, claim
boundaries, provenance, and future behavioral test-oracle sufficiency  
**Depends on:** `artifact-v5-protocol-specification-bounded-repair.md`, `validation-v5-protocol-specification-research-research-methodologist.md`

## Purpose

Determine whether `specification-candidate-v2/protocols/v5/` closes the Research
Methodologist's three prior repair clusters without broadening the V5 claim:

1. close the normative transition contract;
2. finish action-owner specification;
3. recalibrate and link the evidence ledger.

This pass also checks preservation of the distinction among normative
specification, later document installation, and separate executable
implementation.

## Frozen targets

Observed V2 SHA-256 values:

| File | Observed SHA-256 | Matches repair artifact |
| --- | --- | --- |
| `README.md` | `30e098bedde1c08934dbbedd17748b52a045079f20f57324c165e3cd4b7f5db2` | Yes |
| `runner-card.md` | `a1013829bf08abc8867d26fb7e5fe79f400bc357de937dc51e1647a967de6557` | Yes |
| `route-action-table.md` | `7172e1e8ef186e37f1f59deb86e6134e920b303d562e0e237f60bb5a47fe1ec4` | Yes |
| `record-floor.md` | `f83a432c908edd81349e05f4af34252ddc05c88d2b65cc4bc1a7ac4ff4377c21` | Yes |
| `boundary-examples.md` | `3e528d9c9b8e71f5d9708234a9359ea91042eb75ffab29850c2e835dddd18059` | Yes |
| `promotion-evidence.md` | `cfd0fb995af673c4feefca5b308381de0a73976139ec2fe759c13b2cecf872bc` | Yes |
| `protocol-fingerprint.json` | `50a3c45086256d2f3a399841abf1a8abe38d3e2116ab460b1cf89b2cf84d9505` | Yes |

The frozen V1 hashes also remain unchanged.

Additional mechanical observations:

- exactly seven V2 files exist;
- `protocol-fingerprint.json` parses;
- all ten route keys appear in the fingerprint compatibility map;
- all seven action keys appear in the action-owner compatibility map;
- every closed action and every closed action-owner value appears in its
  respective compatibility structure;
- all repository-relative evidence source pointers resolve;
- no absolute local path occurs in the candidate;
- `protocols/v5` remains absent.

## Validation stance

- primary axis: `Scale`;
- secondary axis: `Boundary`;
- adjacent axis: `Phase`;
- targeted question:
  - did V2 close the prior research-method blockers without converting
    specification precision into unsupported empirical or executable claims?
- independence boundary:
  - the repair artifact, all seven V2 files, the prior Research Methodologist
    report, and directly relevant earlier evidence records were inspected;
  - no same-round revalidation was read;
  - author-side repair claims were treated as provenance requiring direct
    confirmation;
  - no cross-role synthesis was performed.

## INTENT

- tension:
  - make the V5 specification sufficiently determinate for future conformance
    work while keeping its evidence and capability ceiling experimental.
- target artifact:
  - `artifact-v5-protocol-specification-bounded-repair.md` and its seven-file V2
    tree.
- success condition:
  - each prior required repair is either demonstrably closed or reduced to an
    exact, local correction;
  - no installation or executable claim is introduced;
  - claim-to-evidence recovery is possible;
  - future implementations need not invent route, action, ownership, or
    lifecycle behavior.

## BOUNDARY

### Positive invariants

- V5 remains a pre-execution placement pocket.
- V3 and V4 remain separate execution protocols.
- Document installation remains a later atomic repository move.
- Executable enforcement remains absent and separately governed.
- Judgment predicates remain visible as judgment rather than being presented as
  mechanically solved.
- Evidence class, review decision, and authorization remain distinct.

### Negative invariants

V2 must not treat:

- a closed enum as automatic executable enforcement;
- designed examples as live robustness;
- prior V1 replay as validation of new V2 behavior;
- same-repository validator multiplicity as independently governed uptake;
- historical installation authorization as current installation;
- a conditional repair decision as rejection of the V5 architecture.

### Hard no

This revalidation supplies no:

- executable router, schema validator, CLI/API, or conformance suite;
- stable `protocols/v5` installation;
- public-selector approval;
- generalized learnability or safety evidence;
- independent live observer;
- mature or default status.

## Relation role

- responds to: `artifact-v5-protocol-specification-bounded-repair.md`;
- relation type: `reopens`;
- backlink expected in:
  - the V2 revalidation synthesis and any successor candidate record.

## Context chain followed

- entry artifact:
  - `artifact-v5-protocol-specification-bounded-repair.md`.
- target surfaces:
  - all seven files in `specification-candidate-v2/protocols/v5/`.
- prior judgment:
  - `validation-v5-protocol-specification-research-research-methodologist.md`.
- limited supporting chain:
  - first-round five-lens synthesis, solely to check its recorded decision
    against the repair artifact;
  - prior boundary and pressure replay records, solely to recover their actual
    scenario counts;
  - evidence sources named by the V2 ledger, checked for path existence.
- same-round reports:
  - none.
- why this chain was enough:
  - it tests the exact prior blockers and the V2 ledger's traceability claims
    without reopening the broader V5 design.

## Tension pressure

- named tension basin:
  - evidence-trace precision after normative repair.
- open proposals:
  - none.
- remaining counter-path:
  - accept the substantive specification repair while correcting two narrow
    evidence/provenance statements before promotion.
- pressure status: `low`.

## PH-3 axis check

- active hardening mode: on;
- structural axis:
  - Scale, with Boundary and Phase.
- nearby axes not resolved:
  - live UX;
  - public wording fit;
  - software-interface design;
  - maintenance ownership;
  - cross-context reliability.

## PH-2 returnability check

- active returnability mode: on;
- source surface:
  - V2 specification and its evidence index.
- question:
  - can a later reviewer recover the active route, permitted action, responsible
    actor, evidence source, evidence class, and current phase?
- result:
  - passed for the normative record contract;
  - mixed for two provenance/evidence-index statements identified below.

## VALIDATION

### 1. Repair cluster: normative transition contract

**Result: Closed.**

V2 now supplies:

- ten closed routes;
- seven closed next actions, including the explicit `enter_execution` boundary;
- a total route/action compatibility table;
- explicit invalid-pair rejection;
- V3 and V4 execution-exit semantics;
- response-arrival postconditions;
- handoff offer, acceptance, refusal, and completion behavior;
- escalation release;
- closure and explicit reopening;
- terminal consumption of `enter_execution`.

The fingerprint contains the same route/action compatibility structure. All ten
route keys are present, and all seven action values occur in the compatibility
map.

A future implementation no longer has to invent whether entry into V3 or V4
means light continuation, escalation, handoff, or execution-phase transition.

### 2. Repair cluster: record-floor determinacy

**Result: Closed.**

The record floor now states unambiguously that:

- six fields are globally required;
- `execution_route` is required for re-entry;
- `action_owner` is required;
- the global floor is a minimum rather than an exact object shape;
- additional fields are allowed only under named triggers;
- unknown top-level fields are nonconforming;
- `mode` is open descriptive vocabulary;
- the other global string fields must be non-empty;
- closed route, action, and owner values must satisfy compatibility tables;
- missing and invalid fields do not receive defaults.

This closes the prior ambiguity between an active route and an optional route
record.

### 3. Repair cluster: action-owner specification

**Result: Closed.**

The four owner values are now:

- declared as a closed enum;
- persisted in every returnable record;
- present in the fingerprint;
- related explicitly to all seven next actions;
- represented in the examples;
- protected by invalid-pair rejection.

The specification also separates preparing a handoff from transferring
authority. Receiver duty and authority begin only after explicit acceptance.
Refusal, silence, or incomplete transfer leaves the source state authoritative.

This is sufficiently determinate as a behavioral test oracle.

### 4. Boundary and lifecycle fixtures

**Result: Closed for specification purposes.**

The V2 examples now cover seventeen designed fixture sections, including the
cases previously absent:

- V3 execution exit;
- V4 execution exit;
- accepted execution handoff;
- generic handoff completion;
- refused or incomplete handoff;
- question response and repeat protection;
- explicit reopening;
- escalation release;
- invalid values, missing fields, invalid compatibility pairs, and unknown
  fields.

The examples consistently carry the six-field floor and compatible
route/action/owner combinations in the cases inspected.

These are normative designed fixtures. They do not become live evidence merely
because they are now complete.

### 5. Open judgment versus mechanical conformance

**Result: Pass.**

The V2 README explicitly identifies `pressure`, `enough direction`, `already
shaped`, and `placement remains live` as open judgment predicates. Closed values
and declared transitions are normative, while the specification does not
pretend that all placement judgments can be automated.

The pocket is therefore sufficient as a behavioral test oracle for declared
enums, records, compatibility, lifecycle, and negative transitions. It is
not—and does not claim to be—a final wire-format schema or executable
conformance suite.

### 6. Specification, installation, and executable phase separation

**Result: Pass.**

The V2 README, promotion ledger, and fingerprint consistently distinguish:

```text
current bounded-repair specification candidate
→ possible later atomic document installation
→ separate future executable implementation
```

The fingerprint records:

- current scope under `specification-candidate-v2`;
- repository install state `not-installed`;
- target install state `promoted-experimental`;
- executable status `absent`;
- required current status surfaces for a later atomic promotion.

The listed status surfaces correspond to current repository surfaces that
mention V5, including `CONTRIBUTING.md`, `QUICK_START.md`, and
`experiments/README.md`.

### 7. Claim ceiling

**Result: Pass.**

V2 remains bounded to lightweight placement, routing, and cultivation guidance.
It expressly excludes:

- default status;
- mature safety and usability;
- generalized learnability;
- executable enforcement;
- replacement of V3 or V4;
- public-evidence machinery.

The addition of `enter_execution` defines a phase crossing; it does not claim
that V5 executes V3 or V4.

### 8. Evidence calibration

**Result: Substantively closed, with one exact residual repair.**

The repaired ledger now correctly distinguishes:

- evidence class;
- actor/governance relation;
- observed scenario extent;
- source pointer;
- observation limit;
- reviewer decisions;
- steward authorization;
- unestablished claims.

It accurately states that:

- the farm session is one same-steward session with a reconstructed trace and no
  independent observer;
- the prior transition replay covered action values, not all V2 compatibility
  pairs;
- public wording review applies to the prior wording;
- historical installation authorization did not install V5 and adds no
  behavioral observation;
- current V2 revalidation remains separate.

All listed repository-relative source pointers resolve.

One row does not fully meet its own stated evidence-index contract:

- “Boundary and pressure behavior” reports its scenario extent only as
  `Scripted cases`, not a count.
- Its two named replay sources contain eight cases: four boundary cases and four
  pressure cases.
- The row classifies current designed examples but does not point directly to
  the V2 `boundary-examples.md` containing seventeen repaired fixture sections.

Required correction:

```text
8 prior scripted replay cases (4 boundary + 4 pressure);
17 current V2 designed fixture sections, not yet live-replayed
```

Add the V2 boundary-examples path to that row and preserve the non-live
observation limit.

### 9. Provenance hashes

**Result: Mechanical pass; semantic wording repair required.**

All V1 and V2 hashes match the repair artifact. The original V1 tree remains
immutable.

However, the repair artifact says it preserves “the rejected v1 candidate.”
That conflicts with the first-round synthesis, which explicitly records that:

- all five reports returned conditional continuation after repair;
- no lens recommended rejection;
- the candidate was not acceptable or promotable as-is.

Calling V1 “rejected” converts a bounded conditional decision into a stronger
negative decision than the validators made.

Required correction:

```text
the superseded v1 candidate, which was not acceptable or promotable as-is
```

This is a provenance correction, not a reopening of the specification design.

### 10. Future test-oracle sufficiency

**Result: Pass at the declared scope.**

For the behavioral contract, a future executable-implementation proposal can
now derive falsifiable assertions for:

- required fields;
- closed values;
- route/action compatibility;
- action/owner compatibility;
- invalid and missing inputs;
- state non-advance on rejection;
- question consumption and response;
- V3/V4 phase entry;
- handoff authority;
- escalation release;
- closure and reopening.

The future software proposal must still choose serialization, interfaces,
diagnostic representation, and executable harness design. Those are
implementation concerns and are correctly excluded here.

## Remaining blockers

Two narrowly bounded research-method blockers remain before this exact V2
package should be treated as accepted for promotion preparation:

1. Correct the repair artifact's inaccurate `rejected v1 candidate`
   classification.
2. Give the boundary/pressure evidence row an exact scenario count, add the
   current V2 fixture pointer, and distinguish prior replay from current
   unreplayed designed fixtures.

No route, action, owner, record, lifecycle, selector-boundary, or claim-ceiling
redesign is required.

## Polarity and decision

- returnability result: mixed-positive;
- validation polarity: mixed-positive;
- substantive specification repair: passed;
- remaining issue class: provenance and evidence-index calibration only;
- verdict: `accept_after_bounded_repair`.

## What this validation does not establish

- agreement from other V2 validators;
- cross-role consensus;
- public wording approval of V2;
- stable document installation;
- executable conformance;
- live V2 route/action/owner replay;
- generalized safety, usability, or reliability;
- independently governed uptake;
- maintenance ownership.

## Consensus notes

- arguments for continuation:
  - all three prior research repair clusters are substantively closed;
  - the V2 contract is total enough to serve as a behavioral oracle;
  - phase and claim boundaries are materially stronger;
  - evidence sources are now directly recoverable.
- arguments against immediate acceptance:
  - one provenance sentence misstates the five validators' decision;
  - one evidence row still lacks the promised count and direct V2 fixture
    pointer.
- consensus reached:
  - none; this is one independent targeted revalidation.
- suggested continuation:
  - preserve frozen V2, apply the two evidence/provenance corrections in the
    next hash-frozen candidate or formally authorized text-only successor,
    update affected hashes, and perform a focused Research Methodologist
    recheck. No broad redesign or new evidence campaign is indicated.
