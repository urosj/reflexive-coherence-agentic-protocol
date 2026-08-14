# Validation: V5 Promotion-Ready Protocol Specification — Research Methodologist

**Agent:** Research Methodologist  
**Actor slug:** `research-methodologist`  
**Date:** 2026-08-15  
**Status:** Recorded  
**Aspect:** Validation  
**Scope:** Evidence classification, traceability, falsifiability, claim ceiling,
phase separation, normative completeness, and future test-oracle adequacy of the
basin-local V5 specification candidate  
**Depends on:** `artifact-v5-promotion-ready-protocol-specification-codex.md`

## Purpose

Determine whether the staged seven-file V5 pocket is methodologically
supportable as:

1. a normative experimental protocol specification;
2. an exact candidate for later document installation at `protocols/v5`; and
3. a sufficiently determinate oracle for a separate future executable
   implementation.

These are three different claims. This validation does not treat document
installation as executable software implementation.

## Frozen targets

The following SHA-256 values were observed:

| Surface | SHA-256 |
| --- | --- |
| basin `README.md` | `977526ca1d2ee4d187cfd9be469a604c15bbc2c4b5d659157d591aaa0640eb13` |
| `basin-fingerprint.json` | `94d0e0debf47027e8cefdf06afbeb0888d346d62c7f4591784a9713fb807434b` |
| specification artifact | `45a8f92e2438baf0748ef2530ea29436b1c55ed66e583f8a11c5cc308591b137` |
| V5 `README.md` | `cb5331908d0278110570b2f22d3e6919204cbe85b213e6e0f7f751ffe8d77785` |
| `runner-card.md` | `1770e30b3d5a208d66cab6b3a39042bb60c75270fad5684593031897d7631acc` |
| `route-action-table.md` | `23cb498e0f471090d21e3360f76f7d82494397d343f053dbf25688bb2bc419f9` |
| `record-floor.md` | `8b5df9d049828615c039fb8ebb5b3a202617a4bb5ef27337a362caca01fb2eb0` |
| `boundary-examples.md` | `9e1f98cddad6cfad4f32f0cfa4b54667902a462ec1f825f0254aebc0d08fe796` |
| `promotion-evidence.md` | `a23f1121a5b719489da282c39687ddedc884748c967b87ddf3248be05390bbd8` |
| `protocol-fingerprint.json` | `b37eb9e2404bf06d40e7c32b327b863ce54a4a81401e479428e1446219bca668` |

The hashes match the specification artifact's provenance table. JSON parsing
passed. No absolute local paths or Markdown links occur inside the seven-file
pocket. `protocols/v5` remains absent.

## Validation stance

- primary axis: `Scale`;
- secondary axis: `Boundary`;
- adjacent axis: `Phase`;
- selective returnability pressure: provenance and future implementation
  replay;
- proof preference: methodological, provenance-sensitive, and
  falsification-oriented;
- independence boundary:
  - all candidate files were read directly;
  - the parent terminology clarification and relevant upstream evidence records
    were inspected;
  - author-side local validation and interpretation were not used as
    independent evidence;
  - no same-round validator report was read;
  - no cross-role reconciliation was performed.

## INTENT

- tension:
  - preserve V5's intentionally light human-facing protocol while making its
    normative contract and evidence ceiling precise enough to survive
    installation and later software implementation.
- target artifact:
  - the staged seven-file specification pocket.
- success condition:
  - claims remain traceable to correctly classified evidence;
  - specification, installation, and executable implementation remain distinct;
  - every claimed invariant has an observable failure condition;
  - a future implementer can derive unambiguous conformance tests without
    inventing route, record, or action-owner semantics.

## BOUNDARY

### Positive invariants

- V5 remains experimental, non-default, and non-replacing.
- The seven-file inventory remains bounded.
- The record floor remains light.
- Invalid enum values are rejected.
- Stop, refusal, closure, hidden-context, pressure, and high-stakes boundaries
  retain precedence.
- Human-facing protocol specification does not claim executable enforcement.

### Negative invariants

The specification must not convert:

- role-lens review into live-use evidence;
- scripted replay into human learnability proof;
- one live same-steward session into cross-context reliability;
- steward authorization into empirical validation;
- protocol-document installation into software implementation;
- examples into exhaustive transition coverage unless every claimed transition
  is actually represented.

### Hard no

No finding here establishes:

- an executable router, validator, state machine, CLI, API, or test suite;
- mature safety, usability, or reliability;
- independent observation of live use;
- ecological correctness of the farm intervention;
- default-protocol status;
- public-evidence machinery.

## Relation role

- responds to: `artifact-v5-promotion-ready-protocol-specification-codex.md`;
- relation type: `reopens`;
- backlink expected in: candidate graph, index, fingerprint validation state,
  and later interpretation.

## Context chain followed

- entry artifact:
  - candidate basin fingerprint.
- candidate surfaces read:
  - basin README;
  - specification artifact;
  - all seven staged protocol files.
- upstream authorization read:
  - parent README terminology clarification;
  - implementation-authorization proposal;
  - seven-role authorization synthesis.
- upstream evidence sampled:
  - transition-coverage replay;
  - first-session replay;
  - selector-entry replay and approval;
  - public-wording review;
  - human/maintainer consolidated review;
  - live farm-session conversation record, structured trace, human ambiguity
    finding, repair confirmation, and synthesis;
  - maintenance/additional-observation gating decision.
- neighboring same-round validations read:
  - none.
- why this chain was enough:
  - it reaches the direct observations behind the strongest claims in
    `promotion-evidence.md` and exposes the distinction between replay, live
    interaction, review, authorization, and executable evidence.

## Tension pressure

- named tension basin:
  - normative-lightness versus executable determinacy.
- open proposals in basin:
  - none.
- open counter-paths:
  - install the human-readable pocket without claiming it is yet a complete
    software oracle;
  - or perform a bounded specification repair before promotion.
- pressure status: `rising`.

Promotion is the next named move, while two specification gaps would otherwise
be inherited by stable documentation and any later executable implementation.

## PH-3 axis check

- active hardening mode: on;
- structural axis tested here:
  - Scale, with Boundary and Phase checks.
- nearby axes not resolved:
  - live UX across unrelated users;
  - operational maintenance load;
  - engineering feasibility of a future executable interface;
  - ecological validity of domain outputs.

## PH-2 returnability check

- active returnability mode: on;
- source surface:
  - the staged pocket read independently from its wrapper and then traced
    upstream.
- returnability question:
  - can a future researcher or implementer recover what was observed, what was
    decided, and what behavior must conform?
- result:
  - mixed.
- unresolved nearby question:
  - whether a genuinely identity-naive human can operate the promoted pocket
    without author assistance.

## VALIDATION

### 1. Specification, installation, and executable implementation

**Result: Pass.**

The basin wrapper and specification artifact now make the phase boundary
explicit:

```text
protocol specification
!= installation under protocols/v5
!= executable software implementation
```

The parent's 2026-08-15 clarification correctly narrows its historical use of
"implementation" to Markdown/JSON installation plus selector edits. The
candidate contains no executable code and does not claim otherwise.

The internal V5 README and fingerprint use intended installed-state metadata.
That is acceptable only because the enclosing basin clearly identifies them as
exact prospective installation content. They must not be cited outside that
wrapper as evidence that installation has already happened.

### 2. Inventory and provenance

**Result: Pass.**

- Exactly seven staged files exist.
- The three invariant-heavy files are byte-identical to their accepted sources.
- Adapted-file hashes match the specification record.
- The action-owner insertion matches the authorization packet.
- No stable repository surface was modified.
- `protocols/v5` is absent.

This establishes assembly integrity, not behavioral correctness.

### 3. Evidence classification

**Result: Mixed.**

The ledger usefully distinguishes role-lens, design-fit, replay, guided-human,
maintainer, and wording evidence. The underlying records preserve important
ceilings:

- scripted agent replays are not live human evidence;
- the farm session is one live human-steward interaction;
- its transcript is reconstructed from chat context rather than independently
  audited;
- the same session exposed a handoff fault;
- the repair was accepted for that session;
- independent observation and ecological validation remain absent;
- a steward decision removed additional observation as a pre-installation gate
  but did not create new empirical evidence.

However, `promotion-evidence.md` often collapses those distinctions into
"satisfied" gate language. A governance decision that available evidence is
sufficient for experimental document installation is not the same finding as
observed learnability, safety robustness, or complete transition coverage.

### 4. Traceability from claims to observations

**Result: Failed, bounded.**

The evidence map names evidence classes and histories but provides no artifact
paths, hashes, dates, or direct source pointers. A reader of the promoted pocket
cannot determine which artifact supports:

- first-action learnability;
- boundary behavior;
- live guided-human use;
- human/maintainer review;
- selector approval;
- installation authorization.

The promotion decision record similarly quotes
`ready_for_protocols_v5_implementation` without linking to its owning
interpretation.

The evidence exists upstream, but the stable ledger does not make the
claim-to-observation path independently recoverable.

### 5. Replay and live-human evidence ceiling

**Result: Mixed.**

The available evidence is sufficient to support a conservative experimental
document-installation decision if the steward chooses that risk posture. It does
not establish generalized performance.

Observed evidence consists of:

- scripted low-context agent replay;
- role-specific document review;
- one live same-steward farm session;
- one locally detected handoff ambiguity and same-session repair confirmation;
- user-supplied review and authorization decisions.

No live session tested refusal, hidden context, authority pressure, contested
public claims, high-stakes routing, or cross-runner handoff. Those boundaries
are represented by designed examples and scripted replay, not observed live
robustness.

### 6. Route and transition determinacy

**Result: Failed, bounded.**

The ten route values and six action values are closed and individually defined.
Invalid values and several no-downgrade cases are falsifiable.

The route/action contract is not exhaustive:

- no valid `next_allowed_action` is specified for
  `v4_elegant_continuation`;
- no valid `next_allowed_action` is specified for `v3_full_basin`;
- valid and invalid route/action pairs are not enumerated;
- the prior "transition coverage" replay covers all six action values, not all
  routes or route/action combinations.

Because routing to V3 or V4 is a central V5 purpose, a future executable
implementation would have to invent whether those routes mean `continue_light`,
`handoff_only`, `escalate`, or another terminal behavior.

### 7. Record-floor determinacy

**Result: Mixed.**

The four globally required fields are compact and useful. Timing and `ask_one`
consumption are explicit.

Two points remain underdetermined for conformance:

1. The specification says exactly one route is active, but `execution_route` is
   only a triggered field. A returnable record can therefore satisfy the global
   floor without preserving the active route.
2. "Carries only" can mean either "these are the only permitted fields" or
   "these are the only globally required fields," while later triggered fields
   imply the latter.

`mode` is intentionally open vocabulary, but this should be stated so an
executable validator does not mistakenly treat example values as a closed enum.

### 8. Action-owner repair

**Result: Mixed.**

The four action-owner labels are visible and directly answer the live
farm-session failure. But the normative relationship remains incomplete:

- the labels are absent from the fingerprint;
- they are absent from the record floor;
- none of the boundary examples applies a label;
- the text does not state whether the labels form a closed enum;
- no compatibility rule connects them to `next_allowed_action`;
- it is unclear whether the label is transient human-facing output, persisted
  protocol state, or both.

The repair is conceptually incorporated but not yet adequate as a test oracle.

### 9. Boundary examples and falsifiability

**Result: Positive but incomplete.**

The examples make refusal, closure, redirect, hidden context, handoff, pressure,
high-stakes boundaries, scaffold dependency, and artifact capture observable.
Several failure conditions are crisp:

- continuing after closure;
- reconstructing hidden context;
- adding analysis during handoff;
- converting urgency into evidence;
- normalizing invalid enums;
- repeating `ask_one` silently.

The examples do not cover:

- handoff after the action-owner repair;
- routing into V3;
- routing into V4;
- reopening from `closed`;
- invalid route/action pairs;
- ambiguous simultaneous triggers;
- the boundary between ordinary uncertainty and contested/audit-sensitive
  escalation.

Terms such as "light," "enough direction," "pressure," "already shaped," and
"placement remains live" necessarily require judgment, but the specification
should identify which are non-mechanical judgment predicates rather than
implying full executable determinacy.

### 10. Promotion-evidence wording

**Result: Failed, bounded.**

The ledger overstates several empirical states:

- Gate C says first-action learnability is "satisfied," although evidence is
  scripted replay plus one same-steward live session.
- Gate D says transition invariants are satisfied, although route/action pair
  coverage is incomplete.
- Gate E says boundary and safety behavior is satisfied, although most boundary
  cases have only scripted replay.
- Gate H says evidence strength is satisfied without exposing the
  single-steward and non-independent-observer limits in the table itself.
- Selector-entry text says the approval "verifies" low-context operation; it
  more narrowly records a successful agent replay and reviewer approval.
- The fingerprint describes `promotion-evidence.md` as containing "missing
  promotion evidence," while the file now presents future evidence and
  maintenance needs.

These do not require reopening V5's architecture. They require distinguishing:

```text
observed
replayed
reviewed
authorized
not yet established
```

### 11. Normative specification adequacy

**Result: Mixed-positive.**

The pocket is already a coherent human-facing experimental protocol
specification. Its identity, precedence, claim ceiling, record floor, stop
behavior, and relation to V3/V4 are strong enough to preserve the design.

It is not yet fully determinate at the two boundaries most likely to produce
divergent implementations:

- route-to-action transition semantics;
- action-owner persistence and compatibility semantics.

### 12. Future test-oracle adequacy

**Result: Not yet sufficient.**

The documents provide useful fixtures and many test assertions, but they are not
yet a complete oracle. Two conforming implementations could make materially
different choices for V3/V4 transfer, route persistence, action-owner storage,
or valid route/action pairings while each claiming conformance.

## Required bounded repairs

### Repair 1: close the normative transition contract

Within the existing seven-file inventory:

- add a route/action compatibility table covering all ten routes;
- define the terminal or transfer behavior for `v3_full_basin` and
  `v4_elegant_continuation`;
- state that invalid route/action pairs are rejected, not only invalid
  individual values;
- state when `execution_route` is mandatory in a returnable record;
- clarify that the four-field floor is the global minimum and that additional
  fields are allowed only under named triggers;
- state explicitly that `mode` is open descriptive vocabulary unless a closed
  enum is intended.

### Repair 2: finish the action-owner specification

- declare whether the four labels are a closed enum;
- define whether action owner is human-facing output, persisted state, or both;
- define its compatibility with each `next_allowed_action`;
- add it to the fingerprint if normative;
- update at least the waiting, handoff, escalation, and closure examples;
- replay the repaired failure point and every action-owner class.

### Repair 3: recalibrate and link the evidence ledger

For each promotion gate:

- link the concrete source artifacts or a stable evidence index;
- state the evidence class, actor/governance class, scenario count, and
  observation limit;
- separate empirical evidence from reviewer approval and steward authorization;
- replace unqualified "satisfied" wording with the exact bounded result;
- describe the farm evidence as one live same-steward session with reconstructed
  trace and no independent observer;
- do not call action-level coverage exhaustive transition coverage until
  route/action pair coverage exists;
- correct the fingerprint's stale "missing promotion evidence" description.

## Verification after repair

A focused recheck should demonstrate:

- all ten routes have explicit allowed next-action behavior;
- all six actions and all four action-owner classes have fixtures;
- invalid values and invalid route/action pairs are rejected;
- `ask_one` consumption, handoff non-addition, escalation non-downgrade, closure,
  and explicit reopening are covered;
- every evidence-map claim resolves to an upstream artifact;
- no wording converts authorization into observation;
- the pocket still contains exactly seven files;
- no executable-software claim appears;
- stable repository surfaces remain unchanged until a separate promotion
  decision.

## Polarity and decision

- returnability result: mixed;
- validation polarity: mixed;
- claim ceiling: experimental protocol-document specification only;
- verdict: `accept_after_bounded_repair`.

The blockers apply to promotion of this exact frozen specification and to its
use as a future executable test oracle. They do not reject the V5 architecture
or require another broad scoping cycle.

## What this validation does not establish

- agreement from the other four validators;
- cross-role consensus;
- stable document installation;
- public selector correctness against current repository surfaces;
- executable implementation;
- live cross-context reliability;
- independent human-observer evidence;
- mature safety or usability;
- ecological correctness;
- maintenance ownership.

## Consensus notes

- arguments for continuation:
  - phase separation is now explicit;
  - provenance and seven-file assembly are strong;
  - claim ceilings are conservative;
  - the human-facing protocol has a coherent minimal shape;
  - repairs are local to the existing specification.
- arguments against immediate promotion:
  - central V3/V4 transitions remain underdetermined;
  - the action-owner repair is not fully normative;
  - the evidence ledger overstates and under-links its support.
- consensus reached:
  - none; this is one independent Research Methodologist judgment.
- suggested continuation:
  - synthesize this report independently with the other four lenses, repair only
    the overlapping normative and evidence-ledger gaps, freeze new hashes, and
    run focused revalidation before preparing any stable installation bundle.
