# Validation: V5 Protocol Specification V2 Targeted Engineering

**Agent:** protocol-systems-engineer
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Targeted revalidation of prior engineering blockers in `specification-candidate-v2/protocols/v5/`
**Depends on:** `artifact-v5-protocol-specification-bounded-repair.md`, `validation-v5-protocol-specification-engineering-protocol-systems-engineer.md`

## Purpose

Determine whether V2 closes the prior Protocol Systems Engineer blockers without reopening V5’s identity, authorizing stable promotion, or claiming executable implementation.

## Validation stance

- target artifact:
  - `artifact-space/artifact-v5-protocol-specification-bounded-repair.md`
- target tree:
  - all seven files under `specification-candidate-v2/protocols/v5/`
- prior dependency:
  - `artifact-space/validation-v5-protocol-specification-engineering-protocol-systems-engineer.md`
- validation question:
  - Are the exact record contract, transition system, action ownership, rejection/no-downgrade behavior, fixtures, evidence status, scope boundaries, and hashes now sufficiently closed?
- why this matters:
  - V2 explicitly reopens the record floor and action enum. Those changes require independent confirmation before specification acceptance.

## INTENT

- tension:
  - retain a lightweight human-runnable protocol while making its persisted state and transition contract deterministic enough to constrain later implementation
- success condition:
  - exact allowed record shape and value constraints;
  - complete route/action/owner compatibility and lifecycle postconditions;
  - rejected input cannot advance state;
  - closure, escalation, and handoff remain non-downgradable;
  - fixtures cover the repaired transitions;
  - evidence and installation claims remain calibrated;
  - all recorded hashes match.

## BOUNDARY

- invariants:
  - exactly ten routes;
  - the authorized V2 action enum contains seven values, including `enter_execution`;
  - every returnable record persists `execution_route`, `next_allowed_action`, and `action_owner`;
  - every route/action and action/owner pair is explicitly allowed or invalid;
  - receiver responsibility begins only after acceptance;
  - invalid state never receives a default or advances;
  - V5 remains an uninstalled, non-default, non-replacing specification candidate;
  - stable promotion and executable implementation remain separate moves.
- hard no:
  - no normalization of invalid values;
  - no silent repeated `ask_one`;
  - no silent reopening, escalation release, or authority transfer;
  - no claim that the candidate is installed or executable.
- allowed probes:
  - read-only file inspection;
  - JSON parsing;
  - SHA-256 recomputation;
  - compatibility-table comparison;
  - YAML fixture checking;
  - path and stable-state resolution.
- mutation:
  - none.

## Relation role

- responds to:
  - `artifact-v5-protocol-specification-bounded-repair`
  - prior engineering validation
- relation type:
  - targeted revalidation
- backlink expected in:
  - later five-lens synthesis or acceptance interpretation

## Context chain followed

- entry artifacts:
  - basin README and fingerprint;
  - bounded-repair artifact;
  - prior engineering validation.
- upstream dependency read:
  - five-lens repair synthesis, specifically its authorized V2 repair contract.
- candidate surfaces read:
  - all seven V2 files.
- stable state inspected:
  - absence of `protocols/v5`;
  - existence and current V5 status of the seven promotion-owning surfaces.
- same-round isolation:
  - no same-round validator verdict or substantive report content was used.

## Tension pressure

- named tension basin:
  - lightweight protocol versus exact replayable contract
- pressure status:
  - falling substantially, but not fully resolved
- reason:
  - the central route, action, owner, handoff, reopening, escalation, and rejection model is now coherent; two small deterministic-oracle seams remain.

## PH-3 axis check

- active hardening mode: on
- structural axes tested:
  - Phase: specification, stable promotion, and executable implementation remain separate;
  - Stability: hashes, closed enums, compatibility maps, and persisted route/owner state;
  - Flow: consumption of each allowed action and the resulting state.
- nearby axes not resolved:
  - empirical usability;
  - mature safety;
  - maintenance ownership;
  - public promotion authorization.

## PH-2 returnability check

- active returnability mode: on
- surfaces tested:
  - `record-floor.md`
  - `route-action-table.md`
  - `runner-card.md`
  - `boundary-examples.md`
- returnability question:
  - Can a runner resume from a conforming record without guessing route, next action, owner, or release authority?
- result:
  - positive for the supplied fixtures and primary lifecycle paths;
  - mixed for undeclared triggered-field types and two underspecified action/event seams.

## VALIDATION

- what was checked:
  - exact seven-file inventory;
  - JSON validity;
  - recorded and recomputed hashes;
  - Markdown/fingerprint enum and compatibility identity;
  - all-route compatibility coverage;
  - global required record fields;
  - triggered-field allow-list behavior;
  - action-owner persistence;
  - question, response, V3/V4 exit, handoff, escalation, closure, and reopening behavior;
  - invalid-input rejection;
  - all YAML record fixtures;
  - evidence-ledger state and source-pointer resolution;
  - installation, executable, and claim boundaries.
- how it was checked:
  - recomputed SHA-256 for all seven files;
  - parsed `protocol-fingerprint.json`;
  - compared Markdown compatibility tables to the fingerprint;
  - parsed 27 actual YAML record fixtures and checked required fields, allowed fields, route/action compatibility, and action/owner compatibility;
  - resolved all 12 evidence source paths and all seven named promotion status surfaces;
  - checked for absolute local paths and current stable installation.

### Concrete check results

| Check | Result | Engineering finding |
| --- | --- | --- |
| Inventory | positive | Exactly seven V2 files exist with no extras. |
| Hashes | positive | All seven recomputed SHA-256 values exactly match the bounded-repair artifact. |
| JSON | positive | The fingerprint parses successfully. |
| Closed contracts | positive | Ten routes, seven actions, and four owners are consistently declared. |
| Compatibility identity | positive | Markdown and fingerprint route/action and action/owner maps match exactly. Every route has an allowed action and every action has an allowed owner. |
| Persisted route and owner | positive | `execution_route` and `action_owner` are globally required and present in every actual record fixture. |
| Fixture conformance | positive | All 27 actual YAML record fixtures contain the six-field floor, use allowed top-level fields, and satisfy both compatibility maps. |
| V3/V4 exits | positive | `enter_execution` cleanly ends V5; same-runner and accepted-receiver paths are distinguished from pending handoff. |
| Handoff authority | positive | Offers create no receiver duty; refusal or incompleteness preserves source authority; completed generic handoff closes the source. |
| Closure and escalation | positive | Reopening creates a new record; escalation release requires a recorded qualified/authorized decision or supplied missing boundary. |
| Rejection behavior | positive with one residual seam | Raw invalid input is preserved outside the record, diagnostics are required, state cannot advance, and missing values receive no defaults. Wrong-type or empty values for open string fields are not explicitly routed through this behavior. |
| Exact field contract | mixed | Six global fields have explicit constraints and unknown top-level fields are rejected. Triggered fields are exhaustively named but their value types and emptiness constraints are not declared. |
| Event/postcondition totality | mixed | All routes and actions have compatibility coverage and the required lifecycle cases are present. The human-response row omits `handoff_only`, although a resulting route may require it. `continue_light` consumption also lacks an explicit “re-evaluate and write the next record” postcondition; the persistence semantics of `preserve_only` are implicit rather than explicit. |
| Test-oracle coverage | positive with dependency on the preceding seam | Required V3, V4, handoff, repeated-question, response, reopening, escalation-release, owner, and invalid-input cases exist. Their records conform, but the remaining action lifecycle ambiguity prevents a fully total oracle. |
| Evidence ledger | positive | Candidate, repository-install, target-install, observation, review, and authorization states are separated. All 12 repository-relative evidence pointers resolve. |
| Scope and claims | positive | The candidate consistently says uninstalled and non-executable; `protocols/v5` remains absent. Seven current promotion/status owners are named for the separate atomic promotion move. |
| Absolute paths | positive | No `/home/`, `/Users/`, or `file://` reference occurs in V2. |

### Remaining bounded repairs

1. **Finish the record value contract.**

   Declare the type and empty-value rule for every triggered field, either individually or through a normative default such as “all triggered fields are non-empty strings unless otherwise stated.” State explicitly that a wrong-type or otherwise constraint-invalid field invokes the same rejection behavior as invalid closed values.

2. **Finish action/event postconditions.**

   - Add `handoff_only` to the actions permitted after a human response when the resulting route requires transfer.
   - State that consuming `continue_light` performs one bounded step, then requires precedence re-evaluation and a fresh conforming record.
   - State whether `preserve_only` remains authoritative until a named release event or is consumed and re-recorded.

3. **Refresh hashes after those textual repairs.**

   Recompute the affected V2 hashes and update the bounded-repair record before one final focused engineering check.

- positive invariants checked:
  - inventory, hashes, closed enums, compatibility maps, owner persistence, fixture conformance, rejection without normalization, handoff consent, evidence calibration, and phase separation.
- negative invariants checked:
  - no invalid-value defaulting;
  - no state advance on rejected input;
  - no unanswered-question repetition;
  - no silent closure reopening;
  - no convenience-based escalation release;
  - no receiver duty before acceptance;
  - no false stable-installation or executable claim.
- live produced state inspected:
  - V2 candidate tree;
  - bounded-repair hash record;
  - evidence pointers;
  - stable `protocols/v5` absence.
- observed effect on coherence:
  - V2 resolves the architectural blockers and is materially more coherent than V1. Remaining issues are narrow contract-completion defects.
- observed effect on returnability:
  - route, action, and ownership now survive re-entry. Triggered-field validation and post-`continue_light` replay still require small clarification.
- observed fit or mismatch:
  - strong fit as a bounded experimental specification candidate; not yet a fully total implementation oracle.
- returnability result:
  - mixed-positive
- validation polarity:
  - mixed-positive
- verdict:
  - `accept_after_bounded_repair`
- suggested continuation:
  - apply only the two contract clarifications above;
  - refresh affected hashes;
  - run one final engineering-only closure check;
  - synthesize all five targeted verdicts separately;
  - keep public promotion as a distinct atomic review and mutation.

## Consensus notes

- arguments for proceed:
  - all central V1 architectural gaps are repaired;
  - route and owner state are now persisted;
  - V3/V4 execution exits and handoff authority are explicit;
  - supplied fixtures are mechanically conforming;
  - evidence and scope claims are disciplined.
- arguments against immediate acceptance:
  - triggered-field values still lack an exact type contract;
  - one event row contradicts the otherwise complete route/action map by omitting `handoff_only`;
  - `continue_light` and `preserve_only` lifecycle semantics still require inference.
- consensus reached:
  - no; this is one targeted engineering revalidation.
- consensus notes:
  - no conceptual reopening or rejection is warranted. The remaining repair is small, localized, and should not alter the route, action, owner, or global-record-floor inventories.
