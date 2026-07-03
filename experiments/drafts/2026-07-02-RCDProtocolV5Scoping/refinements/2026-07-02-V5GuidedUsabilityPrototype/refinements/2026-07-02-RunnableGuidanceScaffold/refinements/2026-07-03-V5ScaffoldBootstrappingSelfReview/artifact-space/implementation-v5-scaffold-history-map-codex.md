# Implementation: V5 Scaffold History Map

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Implementation
**Scope:** History map and evidence classification for the runnable guidance scaffold.
**Depends on:** `proposal-v5-scaffold-bootstrapping-self-review-codex.md`

## Purpose

Record the first bootstrapping self-review map: what the scaffold history
actually contributed to v5, what remains weak, and what should or should not
feed promotion planning.

## IMPLEMENTATION

### 1. Move

Mapped the runnable guidance scaffold history against the accepted v5
readiness-gate lenses:

- first-action and learnability;
- transition and record invariants;
- boundary behavior;
- public/institutional claim ceiling;
- evidence strength;
- usefulness versus process weight.

This map is not a validation. It is the first self-review artifact to be
validated later.

Start here for re-entry:

```text
The scaffold history supports v5 runner constraints, especially refusal,
redirect, re-entry, and record-floor discipline. It does not support promotion.
```

### 2. History Classification

| Scaffold move | Classification | v5 gate relation | Promotion-planning consequence |
| --- | --- | --- | --- |
| Runnable scaffold proposal and seven-role consensus | Essential evidence | Gate C, Gate H | Establishes the guided-usability problem and role-reviewed need for a lightweight scaffold. Not promotion evidence. |
| Quick-pulse execution | Useful hardening | Gate C | Supports cooperative light entry locally. Too cooperative and narrow for promotion evidence. |
| Human redirect execution | Essential evidence | Gate C, Gate E | Made redirect rights operational enough to influence v5 boundary behavior. Still scripted, not live. |
| Refusal-to-park execution | Useful hardening | Gate E | Shows refusal and parking can be represented, but does not establish hard-stop behavior. |
| Hard-stop refusal execution | Essential evidence | Gate E, Gate F | Shows that refusal may require stop without alternate elicitation. Strong scaffold finding, still scripted. |
| Low-context re-entry with embedded prompt | Useful hardening | Gate C, Gate D | Shows re-entry can preserve boundary when guidance is embedded. Does not prove record-only recovery. |
| Externalized re-entry guidance | Essential evidence | Gate C, Gate D | Supports runner-side guidance rather than storing prompts in parked records. Useful for v5 record-floor separation. |
| Bare-metadata re-entry failure | Essential negative evidence | Gate C, Gate D, Gate E | Shows metadata alone can reopen elicitation. Directly supports runner-contract and `next_allowed_action` discipline. |
| Mixed-results review | Essential synthesis | Gate H | Prevented endless local repair by identifying which details were essential and which could be optional hardening. |
| Essential findings for v5 | Essential synthesis | Gate C, Gate H | Legitimately pushed runner-contract constraints into parent v5 scoping. Not final protocol evidence. |

### 3. Route, Action, And Record Invariant Statement

The scaffold history supports this invariant relation:

```text
records preserve bounded state;
routes select the permissible continuation context;
actions are constrained by next_allowed_action.
```

Consequences:

- descriptive metadata alone is not enough to protect refusal boundaries;
- runner-side guidance is required when the record would otherwise invite
  renewed elicitation;
- record floors should preserve returnability, not expand into intake schemas;
- `next_allowed_action` is necessary because the next move must be constrained,
  not inferred from narrative context.

### 4. What The Scaffold Supports

The scaffold history supports these claims:

- guided usability needs behavior-before-schema constraints;
- first contact must stay light and conversational;
- redirect and refusal are not edge cases; they are core safety behavior;
- hard-stop refusal must not trigger alternate elicitation;
- re-entry safety requires runner guidance, not only descriptive metadata;
- record floors must not become intake forms;
- mixed results are useful when they stop unnecessary local hardening.

### 5. Social Boundary And Claim Ceiling

The social-boundary evidence status is:

| Risk surface | Evidence status | Remaining gap |
| --- | --- | --- |
| Redirect rights | operational in scripted case | not live, not unequal-authority tested |
| Refusal rights | operational in refusal-to-park and hard-stop cases | not live, not sponsor/maintainer pressure tested |
| Hidden context | indirectly exposed through re-entry and metadata failure | hidden runner context shaping consent/refusal remains untested |
| Authority/social pressure | mostly named as a ceiling | no scaffold move directly tests coercive authority, maintainer authority, deadline pressure, or weak-runner compliance |
| Affected parties | implied | human requester, future runner, maintainer, public reader, and institution-facing audience are not yet distinguished in replay evidence |
| Public/institutional claim ceiling | explicitly stated | not public-evidence machinery and not promotion proof |

This means the scaffold history can inform pressure replay design, but cannot
count as pressure evidence for promotion.

### 6. What It Did Not Prove

The scaffold history does not prove:

- live human usability;
- weak-agent robustness under real pressure;
- selector-entry behavior from repository surfaces;
- public-evidence readiness;
- institutional safety;
- final v5 protocol readiness;
- readiness to create `protocols/v5`.

### 7. Process-Weight Review

The history shows a real risk: scaffold work can become endless detail
hardening if every mixed result triggers another local repair.

The useful stopping rule that emerged was:

```text
continue only when the result changes the v5 gate, runner contract, or
promotion evidence map
```

Using that rule:

- hard-stop refusal and bare-metadata re-entry were essential;
- externalized re-entry was useful because it repaired a real boundary;
- split minimal-repair comparison became optional because the parent runner
  contract could carry the finding;
- further scaffold cases should be justified by a promotion-plan gate, not by
  local completeness pressure.

### 8. Evidence Strength

Evidence status:

- role validations: useful for interpretation, not live evidence;
- scripted executions: useful for mechanism discovery, not deployment proof;
- low-context re-entry: useful for weak-runner signals, still controlled;
- negative case evidence: strong for identifying prohibitions;
- no live human-content session from this scaffold line;
- no selector-entry replay from repository surfaces;
- no public-evidence machinery.

### 9. Promotion-Plan Feed

The scaffold history should feed the promotion plan as:

- evidence that first-use replay must include redirect, refusal, and hard stop;
- evidence that replay outputs must record boundary preservation;
- evidence that `next_allowed_action` and runner-side guidance are necessary;
- evidence that record floors should stay minimal;
- evidence that negative cases are useful and should not be hidden.

It should not be used as:

- proof that v5 is ready;
- proof of live usability;
- proof of public evidence readiness;
- reason to create `protocols/v5`;
- substitute for human/maintainer review.

## Validation state

- positive validation links:
  - `validation-v5-scaffold-history-map-learning-facilitator.md`
  - `validation-v5-scaffold-history-map-invariant-math.md`
  - `validation-v5-scaffold-history-map-field-sociologist.md`
  - `validation-v5-scaffold-history-map-operating-viability.md`
- interpretation links:
  - `interpretation-v5-scaffold-bootstrapping-self-review-synthesis-consensus-steward.md`
- contradictory validation links:
- current acceptance state: accepted as bounded scaffold-history evidence map;
  not promotion evidence
