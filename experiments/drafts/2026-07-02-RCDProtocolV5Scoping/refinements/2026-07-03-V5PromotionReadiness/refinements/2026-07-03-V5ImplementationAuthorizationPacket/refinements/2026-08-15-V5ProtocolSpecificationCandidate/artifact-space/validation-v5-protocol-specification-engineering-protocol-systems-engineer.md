# Validation: V5 Promotion-Ready Protocol Specification

**Agent:** Protocol Systems Engineer  
**Date:** 2026-08-15  
**Status:** Recorded  
**Aspect:** Validation  
**Scope:** Independent engineering validation of the basin-local seven-file V5 protocol specification candidate, including later executable-implementation and document-promotion readiness  
**Depends on:** `artifact-v5-promotion-ready-protocol-specification-codex.md`

## Purpose

Determine whether the staged V5 pocket is internally consistent, normatively precise, mechanically traceable, usable as a future executable test oracle, and ready to proceed toward document promotion without conflating specification, software implementation, or stable installation.

## Validation stance

- target artifact(s):
  - `artifact-v5-promotion-ready-protocol-specification-codex.md`
  - all seven files under `../specification-candidate/protocols/v5/`
  - basin README and fingerprint
  - parent terminology clarification
- validation question:
  - Does this constitute a coherent promotion-ready protocol specification, and is it sufficiently precise to constrain a later `V5ExecutableImplementation`?
- why this validation matters now:
  - The basin was correctly reclassified from implementation to specification. Independent validation must now ensure the renamed artifact is more than a coherent document bundle: its normative behavior must be unambiguous enough that later code cannot silently invent semantics.

## INTENT

- tension:
  - preserve a lightweight human-runnable protocol while making its normative state, transitions, rejection behavior, and handoffs precise enough for independent implementation
- target artifact or relation:
  - the seven-file V5 specification and its claimed role as the normative source/test oracle for future software
- success condition:
  - exact inventory and provenance;
  - consistent closed enums;
  - unambiguous record and transition semantics;
  - sufficient positive and negative examples;
  - explicit separation from executable code;
  - no stale repository state after eventual promotion.

## BOUNDARY

- invariants:
  - exactly ten route values;
  - exactly six `next_allowed_action` values;
  - the four-field global record floor remains minimal;
  - `ask_one` is consumed;
  - closure, escalation, and handoff cannot silently downgrade;
  - invalid enum values are rejected, not normalized;
  - action ownership is explicit before waiting, handoff, or presentation of a next move;
  - V5 remains experimental, non-default, and non-replacing;
  - executable code and stable installation remain separate moves.
- hard no:
  - no claim that Markdown/JSON constitutes executable behavior;
  - no inferred defaults for invalid values;
  - no unrecorded route or permission transition where later behavior depends on it;
  - no stable installation that leaves public “V5 is not installed” statements behind.
- allowed probes:
  - read-only file inspection;
  - source/staged diff and SHA-256 comparison;
  - JSON parsing;
  - path resolution;
  - protocol and basin structure validation;
  - inspection of current stable selector/status surfaces.

## Relation role

- responds to:
  - `artifact-v5-promotion-ready-protocol-specification-codex`
- relation type: validates
- backlink expected in:
  - the candidate basin graph, index, fingerprint, and later interpretation

## Context chain followed

- entry artifact:
  - basin `README.md`, basin fingerprint, and specification artifact
- upstream artifacts read:
  - parent basin terminology clarification;
  - relevant authorization-packet inventory, adaptation, and stop-condition sections;
  - accepted source candidate files for hash/diff comparison;
  - V3/V4 protocol fingerprints;
  - V3 machine-readable-boundary guidance;
  - executable-support convention requiring implementation work under `implementation/`.
- neighboring validations / alternatives / counter-proposals read:
  - none;
  - the author-side local validation and interpretation were not read;
  - no same-round validator reports were read.
- why this chain was enough:
  - it establishes intended scope, authorized provenance, existing machine-readable conventions, exact staged content, and the current repository state without borrowing another validator’s judgment.

## Tension pressure

- named tension basin:
  - lightweight human protocol versus deterministic executable contract
- open proposals in basin:
  - none
- open counter-paths in basin:
  - promote the current pocket strictly as human guidance and defer all machine semantics;
  - or repair the normative seams now so promoted documentation can constrain later software.
- pressure status: rising

## PH-3 axis check

- active hardening mode: on
- structural axis tested here:
  - Phase, primary: specification, executable implementation, and promotion remain distinct;
  - Stability, secondary: enums, records, transitions, hashes, and public state cannot drift;
  - Flow, adjacent: a runner or implementation must be able to move from route selection to one legal next state.
- nearby axes not resolved by this validation:
  - participant-language quality;
  - empirical safety strength;
  - product adoption value;
  - maintenance ownership.

## PH-2 returnability check

- active returnability mode: on
- source surface tested here:
  - `record-floor.md`, `route-action-table.md`, `runner-card.md`, and `boundary-examples.md`
- returnability question tested here:
  - Can another runner or future executable component resume from a record without guessing the active route, legal action, unlock condition, or action owner?
- nearby returnability questions not resolved by this validation:
  - whether ordinary users understand the selector;
  - whether the record remains lightweight in live use;
  - whether external maintainers can sustain it.

## VALIDATION

- what was checked:
  - seven-file inventory and file identities;
  - source/staged provenance and authorized adaptations;
  - JSON validity and fingerprint consistency;
  - route, action, foreground-axis, and record-floor vocabulary;
  - route precedence and route/action compatibility;
  - permission-consumption and no-downgrade behavior;
  - invalid-value rejection;
  - action-owner semantics;
  - boundary examples as positive and negative test oracles;
  - absence of executable-code claims;
  - prospective paths and current stable-surface state;
  - readiness for a later atomic document promotion.
- how it was checked:
  - enumerated the candidate directory;
  - parsed `protocol-fingerprint.json`;
  - recomputed all seven SHA-256 hashes;
  - diffed all staged files against the accepted source candidate;
  - resolved artifact dependency paths;
  - searched for absolute local paths and links;
  - ran `rc-basins-cli validate-structure --validate-all`;
  - compared normative statements and examples across all seven files;
  - inspected all current repository surfaces that state whether V5 is installed.

### Concrete check results

| Check | Result | Engineering finding |
| --- | --- | --- |
| File inventory | positive | Exactly seven files exist with no extras. |
| Provenance | positive | All recorded staged hashes match recomputation. `route-action-table.md`, `record-floor.md`, and `boundary-examples.md` are byte-identical to their accepted sources; the other four diffs match the authorized adaptation categories. |
| JSON and paths | positive | Fingerprint JSON parses; artifact dependencies resolve; no `/home/`, `/Users/`, or `file://` reference occurs in the candidate. |
| Basin structure | positive with support warning | Protocol lint and basin structure report no findings. The graph reports the already-known manual-edit freshness warning caused by reclassification; it should be reconciled before further CLI mutation. |
| Closed enums | positive | The ten routes and six actions match between the route table and fingerprint; the action values also match the record floor. |
| Global record contract | mixed | The four fields are consistent, but “every record carries only” those fields conflicts with the later triggered-field sections. It is unclear whether the four are an exact object shape or merely globally required fields. |
| Route persistence | contradictory to deterministic replay | The route table requires exactly one active route, but `execution_route` is optional “only when route preservation matters.” A returnable record can therefore omit state required to validate route/action compatibility. |
| Transition totality | mixed | Light V5 routes, parked, handoff, escalation, and closure have rows. `v4_elegant_continuation` and `v3_full_basin` have no allowed-next-action definition, despite being first-class routes. |
| Permission lifecycle | mixed | `ask_one` consumption is clear. Re-entry after a human response, release from escalation, completion of handoff, and reopening into a specific route/action are not normatively defined. |
| No-downgrade semantics | positive in intent, insufficiently operational | The prohibitions are sound, but “not for convenience” does not define the evidence or actor authorized to release an escalated state. |
| Invalid values | positive in intent, insufficiently operational | Route/action values must be rejected rather than normalized, but rejection behavior is undefined: whether to fail validation, preserve raw input, park, escalate, or emit a diagnostic is unspecified. Missing and invalid values are also not distinguished. |
| Action ownership | mixed | The four labels and the obligation to name an owner are clear in the runner card, but no record field, machine-readable enum, route/action mapping, invalid-value rule, or worked example preserves them. |
| Test-oracle coverage | mixed | Boundary examples cover closure, redirect, hidden context, handoff, pressure, high stakes, scaffold dependency, and artifact capture. They do not cover invalid route/action input, V3/V4 transfer, closed-state reopening, escalation release, post-response continuation, or action-owner output. |
| Executable boundary | positive | The candidate explicitly excludes router/state-machine code, schemas, enforcement code, CLI/API integration, and tests. Repository conventions also place future implementation work under `implementation/`. |
| Candidate/stable separation | positive | `protocols/v5` remains absent and no stable file was changed by this candidate. |
| Promotion synchronization | blocking for later promotion | The original four-surface envelope is no longer complete. `QUICK_START.md` and `experiments/README.md` also state that `protocols/v5` is not installed. Creating `protocols/v5` while updating only the original four surfaces would leave contradictory public repository state. |
| Evidence-ledger temporal state | mixed | `promotion-evidence.md` says `protocols/v5` is created, while later saying “after protocol-document installation, if authorized” and “before any promotion move.” The wrapper explains prospective stable content, but the eventual stable file should not retain contradictory pre/post-install language. Its fingerprint purpose also still says “missing promotion evidence.” |

### Required bounded repairs

1. **Make the record contract exact.**

   Replace “carries only” with an explicit distinction between globally required fields and optional triggered fields. Declare field types and whether unknown extra fields are rejected or preserved. Explain whether active route is runtime-only or persisted; if route/action compatibility is meant to be replayable, define when `execution_route` is required.

2. **Close the route/action and transition contract.**

   Define legal next actions for all ten routes, especially `v3_full_basin` and `v4_elegant_continuation`. Specify postconditions for V3/V4 transfer, response after `ask_one`, explicit reopening, completed handoff, and release from escalation. This can be done without changing the accepted route or action enum values.

3. **Make action ownership a normative, preservable contract.**

   Define the four action-owner labels as a closed enum, add a triggered `action_owner` record field or explicitly define its separate output envelope, map relevant next actions to permitted owners, and reject invalid owner labels. Reflect the enum in `protocol-fingerprint.json`.

4. **Define rejection and no-downgrade failure behavior.**

   State what the runner or validator does when route/action/owner input is missing or invalid: preserve the raw value, do not advance state, emit a diagnostic, and require explicit correction or escalation. Define the authority/evidence that permits release from escalated, handed-off, or closed states.

5. **Complete the test-oracle set.**

   Add compact cases for invalid route, invalid action, repeated `ask_one`, response arrival, explicit reopening, V3 transfer, V4 transfer, escalation release, handoff completion, and action-owner presence. Each case should identify input state, event, expected route, expected action, owner, and rejection/transition result.

6. **Repair stable evidence-ledger wording.**

   Make `promotion-evidence.md` consistently describe its installed state and distinguish future status expansion from the already-authorized experimental installation. Update the fingerprint’s description of that file so it no longer says “missing promotion evidence.”

7. **Refresh the promotion envelope separately and atomically.**

   Before creating stable `protocols/v5`, inspect and update every owning surface whose factual state changes. The current set includes at least the original four surfaces plus `QUICK_START.md` and `experiments/README.md`. This remains a separate promotion move and does not authorize edits during specification repair.

- positive invariant(s) checked:
  - inventory, hashes, JSON, paths, enum identity, claim ceiling, boundary coverage, and phase separation all hold.
- negative invariant(s) checked:
  - no invalid-value normalization is authorized;
  - no silent repeated question is authorized;
  - no silent downgrade from closure, escalation, or handoff is authorized;
  - no executable behavior or stable installation is falsely claimed by the basin wrapper.
- live produced state inspected:
  - the staged candidate tree;
  - current absence of `protocols/v5`;
  - current public V5 status statements;
  - current CLI validation output.
- observed effect on coherence:
  - Conceptual and provenance coherence are strong. Machine-semantic coherence remains incomplete at the seams between route, record, action, and owner.
- observed effect on returnability:
  - Human-readable returnability is plausible, but deterministic replay is not yet guaranteed because active route and action ownership may be omitted.
- observed fit or mismatch:
  - The artifact fits a human-facing experimental protocol pocket and correctly excludes executable code. It does not yet fulfill the stronger implied role of a sufficient implementation oracle without bounded normative repair.
- returnability result: mixed
- validation polarity: mixed
- verdict: `accept_after_bounded_repair`
- suggested continuation:
  - produce a specification revision that preserves the seven-file inventory and enum values while applying repairs 1–6;
  - recompute provenance hashes and run targeted independent revalidation;
  - prepare the separately reviewed atomic promotion bundle covering every current V5 status owner;
  - only after specification and promotion decisions are complete, propose `V5ExecutableImplementation` under `implementation/` with schemas, APIs, enforcement code, and executable tests derived from the repaired oracle.

## Consensus notes

- arguments for proceed:
  - core protocol identity is stable;
  - file inventory and provenance are exact;
  - boundaries and claim ceilings are conservative;
  - the software/document distinction is now honest;
  - all identified semantic gaps can be repaired without redesigning the V5 route taxonomy.
- arguments against proceed:
  - current records cannot always preserve the route needed for deterministic replay;
  - two first-class routes have no defined next action;
  - action-owner behavior is not machine-preservable;
  - rejection and unlock behavior remain underspecified;
  - current public-surface scope would leave stale “not installed” claims after promotion.
- consensus reached:
  - no; this is one independent engineering validation and does not synthesize the other roles.
- consensus notes:
  - The candidate should not be rejected or conceptually reopened. Its architecture is supportable, but specification precision and promotion synchronization need the bounded repairs above before the engineering gate is positive.
