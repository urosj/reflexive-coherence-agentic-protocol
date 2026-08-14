# Validation: V5 Protocol Specification V3 Focused Engineering

**Agent:** protocol-systems-engineer
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Focused closure recheck of Engineering findings in `specification-candidate-v3/protocols/v5/`
**Depends on:** `artifact-v5-protocol-specification-v3-closure-repair.md`, `validation-v5-protocol-specification-v2-targeted-engineering-protocol-systems-engineer.md`

## Purpose

Determine whether V3 closes the remaining record-value and transition-postcondition findings from the V2 engineering revalidation while preserving the accepted enum, compatibility, record-floor, scope, and claim boundaries.

## Validation stance

- target artifact:
  - `artifact-space/artifact-v5-protocol-specification-v3-closure-repair.md`
- target tree:
  - all seven files under `specification-candidate-v3/protocols/v5/`
- prior dependency:
  - `artifact-space/validation-v5-protocol-specification-v2-targeted-engineering-protocol-systems-engineer.md`
- validation question:
  - Are the remaining V2 engineering seams now closed without introducing contract drift?
- why this matters:
  - V2 was architecturally sound but still required inference for triggered-field values and the lifecycle of `continue_light` and `preserve_only`.

## INTENT

- tension:
  - finish deterministic record and transition semantics without enlarging the protocol
- success condition:
  - every triggered value has an explicit type and invalid-value path;
  - human-response routing admits every compatible action;
  - `continue_light` has a bounded consumption postcondition;
  - `preserve_only` has explicit authority and release semantics;
  - every concrete record fixture conforms;
  - enums, maps, global floor, scope, claims, and hashes remain exact.

## BOUNDARY

- invariants:
  - exactly ten routes;
  - exactly seven next-action values;
  - exactly four action-owner values;
  - exactly six globally required record fields;
  - route/action and action/owner maps remain unchanged from V2;
  - all allowed record values are non-empty strings;
  - invalid input cannot be coerced, defaulted, admitted, or used to advance state;
  - V5 remains uninstalled, non-default, non-replacing, and non-executable;
  - public promotion remains separate.
- hard no:
  - no new route, action, owner, or global field;
  - no implicit multi-step `continue_light`;
  - no time- or re-entry-based release of `preserve_only`;
  - no false installation or executable-conformance claim.
- allowed probes:
  - read-only V2/V3 comparison;
  - JSON and YAML parsing;
  - SHA-256 recomputation;
  - compatibility and allow-list comparison;
  - path and stable-state resolution.
- mutation:
  - none.

## Relation role

- responds to:
  - `artifact-v5-protocol-specification-v3-closure-repair`
  - prior V2 targeted engineering validation
- relation type:
  - focused closure revalidation
- backlink expected in:
  - focused V3 revalidation synthesis or specification-acceptance interpretation

## Context chain followed

- entry artifacts:
  - V3 closure-repair artifact;
  - prior V2 engineering report.
- candidate surfaces read:
  - all seven V3 files;
  - corresponding V2 files only for preservation and hash comparison.
- neighboring validations:
  - no same-round V3 report was read or used.
- why this chain was enough:
  - the assigned questions are fully represented by the V2 residual findings, V3 repair record, candidate diffs, machine-readable fingerprint, and concrete fixtures.

## Tension pressure

- named tension basin:
  - lightweight protocol versus deterministic returnable state
- pressure status:
  - resolved for the Engineering closure scope
- reason:
  - V3 adds only the missing value and lifecycle rules while preserving all accepted contract inventories.

## PH-3 axis check

- active hardening mode: on
- structural axes tested:
  - Stability: V2-to-V3 enum, map, floor, claim, and hash preservation;
  - Flow: response, light-continuation, and preservation transitions;
  - Phase: specification remains separate from installation and executable implementation.
- nearby axes not resolved:
  - UX judgment;
  - empirical evidence strength;
  - public wording approval;
  - promotion authorization.

## PH-2 returnability check

- active returnability mode: on
- surfaces tested:
  - `record-floor.md`
  - `route-action-table.md`
  - `boundary-examples.md`
  - `protocol-fingerprint.json`
- returnability question:
  - Can another runner validate and resume every conforming record without guessing value types or action-release semantics?
- result:
  - positive.

## VALIDATION

- what was checked:
  - exact seven-file inventory;
  - V2 and V3 recorded hashes;
  - V3 JSON validity;
  - triggered-field allow-list and type rule;
  - global and triggered invalid-value behavior;
  - human-response action completeness;
  - `continue_light` consumption;
  - `preserve_only` authority and release;
  - enum, map, and global-floor preservation;
  - all concrete YAML records;
  - scope, claim, installation, and executable boundaries.
- how it was checked:
  - recomputed all fourteen V2/V3 SHA-256 values;
  - parsed both fingerprints and compared preserved contract members;
  - compared V2 and V3 file diffs;
  - extracted the Markdown triggered-field list and compared it with the fingerprint;
  - compared both Markdown compatibility tables with the fingerprint maps;
  - parsed and checked all 27 complete V3 record fixtures;
  - verified evidence paths, promotion-status paths, forbidden absolute paths, and stable installation state.

### Concrete check results

| Check | Result | Engineering finding |
| --- | --- | --- |
| Inventory | positive | V3 contains exactly the same seven-file inventory. |
| Recorded hashes | positive | All seven frozen V2 hashes and all seven V3 hashes exactly match the closure-repair artifact. |
| Frozen V2 lineage | positive | The V3 fingerprint’s predecessor hash matches the frozen V2 fingerprint. |
| JSON | positive | The V3 fingerprint parses successfully. |
| Triggered-field type | positive | All 33 triggered fields are closed by name and require non-empty string values. Arrays, objects, numbers, booleans, nulls, and empty strings are explicitly invalid. |
| Triggered allow-list identity | positive | The 33 Markdown-triggered fields exactly match the fingerprint allow-list. |
| Invalid behavior | positive | Wrong-type, empty, null, or otherwise constraint-invalid global or triggered fields invoke rejection without coercion, defaulting, admission, action, or state advance. |
| Human-response handoff | positive | The response rule now includes `handoff_only`; its action set equals the complete seven-value action enum, subject to resulting-route compatibility. |
| `continue_light` lifecycle | positive | It authorizes exactly one bounded runner step, is then consumed, and requires precedence re-evaluation plus a fresh conforming record before further content or questioning. |
| `preserve_only` lifecycle | positive | The last valid record remains authoritative until a named event releases it. Time, re-entry, and repeated recording do not release it. Release requires precedence re-evaluation and a fresh record. |
| Route enum | preserved | All ten route values are byte-for-byte identical in the V2 and V3 fingerprints. |
| Action enum | preserved | All seven action values are identical. |
| Owner enum | preserved | All four owner values are identical. |
| Global record floor | preserved | The six required fields are identical. |
| Route/action map | preserved | The complete ten-route compatibility map is identical and matches Markdown. |
| Action/owner map | preserved | The complete seven-action owner map is identical and matches Markdown. |
| Concrete record fixtures | positive | All 27 full YAML record fixtures contain the six required fields, use only allowed fields, carry non-empty strings, and satisfy route/action and action/owner compatibility. |
| Artifact Capture fixture | positive | It now has a conforming `ask_one` pre-question record and `preserve_only` waiting record. |
| Runner card | preserved | It is byte-identical between V2 and V3. |
| Claim ceiling | preserved | Fingerprint claim ceiling and non-promoted claims are unchanged. |
| Installation and executable boundaries | preserved | Repository-install, target-installation, executable-implementation, and required status-surface declarations are unchanged. |
| Stable state | positive | `protocols/v5` remains absent. |
| Paths | positive | All 14 evidence pointers and all required promotion-status surfaces resolve; no absolute local path occurs in V3. |

### Blockers

None within the assigned Engineering closure scope.

- positive invariants checked:
  - triggered value types;
  - invalid-field rejection;
  - response-action completeness;
  - bounded `continue_light`;
  - authoritative `preserve_only`;
  - inventory, enum, map, floor, fixture, hash, scope, and claim preservation.
- negative invariants checked:
  - no coercion or defaulting;
  - no state advance from invalid input;
  - no open-ended light continuation;
  - no silent preservation release;
  - no contract inventory drift;
  - no false stable or executable claim.
- live produced state inspected:
  - frozen V2 tree;
  - V3 closure tree;
  - closure-repair hash table;
  - current absence of stable `protocols/v5`.
- observed effect on coherence:
  - the remaining V2 ambiguities are closed without changing protocol identity or compatibility structure.
- observed effect on returnability:
  - positive; value validation and action lifecycle no longer require inference.
- observed fit or mismatch:
  - V3 fits the intended lightweight specification while providing a sufficiently exact normative oracle for a later, separately authorized implementation.
- returnability result:
  - positive
- validation polarity:
  - positive
- verdict:
  - `accept`
- suggested continuation:
  - include this positive Engineering verdict in the focused V3 closure synthesis;
  - if the other assigned closure lenses also accept, treat the V3 specification as accepted;
  - keep stable public promotion as a separate atomic decision and mutation;
  - keep executable implementation as a later distinct phase.

## Consensus notes

- arguments for proceed:
  - every assigned V2 engineering finding is directly repaired;
  - all concrete records pass the complete field and compatibility contract;
  - no enum, map, floor, claim, or installation-boundary drift occurred;
  - both V2 and V3 hash lineages are exact.
- arguments against proceed:
  - none within this focused scope.
- consensus reached:
  - no; this is one focused Engineering validation.
- consensus notes:
  - Engineering acceptance does not authorize stable promotion, public wording changes, or executable software.
