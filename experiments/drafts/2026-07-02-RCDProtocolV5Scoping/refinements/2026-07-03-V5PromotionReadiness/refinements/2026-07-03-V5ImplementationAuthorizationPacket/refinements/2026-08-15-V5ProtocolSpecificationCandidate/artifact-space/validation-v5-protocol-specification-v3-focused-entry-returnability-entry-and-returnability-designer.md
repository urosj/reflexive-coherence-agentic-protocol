# Validation: V5 Protocol Specification V3 Focused Entry And Returnability

**Agent:** Entry and Returnability Designer  
**Date:** 2026-08-15  
**Status:** Recorded  
**Aspect:** Validation  
**Scope:** Focused, read-only closure recheck of the V3 Artifact Capture repair and preservation of accepted V2 UX contracts, scope, claims, and hashes.  
**Depends on:** `artifact-v5-protocol-specification-v3-closure-repair.md`, `validation-v5-protocol-specification-v2-targeted-entry-returnability-entry-and-returnability-designer.md`

## Purpose

Determine whether V3 closes the remaining Artifact Capture action-permission mismatch without regressing the accepted V2 Entry and Returnability contract.

## Validation stance

- target artifact(s):
  - `artifact-space/artifact-v5-protocol-specification-v3-closure-repair.md`
  - all seven files under `specification-candidate-v3/protocols/v5/`
- validation question:
  - does Artifact Capture now perform one authorized question followed by a returnable waiting state, while preserving the accepted V2 UX contract and bounded specification identity?
- why this validation matters now:
  - the V2 UX report left exactly one local blocker before acceptance.

## INTENT

- tension:
  - close the question-permission seam without making V5 heavier or reopening accepted behavior.
- target artifact or relation:
  - the V2-to-V3 relation across the closure artifact, boundary example, runner card, route/action contract, record floor, evidence ledger, and fingerprint.
- success condition:
  - Artifact Capture conforms to the one-question lifecycle; accepted V2 transitions, ownership, redirect, shaped-work, scope, and claim contracts remain intact; all recorded hashes verify.

## BOUNDARY

- invariants:
  - only `ask_one` authorizes asking;
  - `ask_one` is consumed after one question;
  - the waiting state uses `preserve_only` and `waiting_for_human_content`;
  - V3/V4 execution exits, receiver acceptance, source authority, redirect alignment, persisted ownership, and shaped-work semantics remain unchanged;
  - V5 remains optional, experimental, pre-execution, non-default, non-replacing, and non-executable.
- hard no:
  - no wider design reopening;
  - no same-round V3 validation reading;
  - no edits or basin mutation;
  - no stable-installation or executable-software inference.
- allowed probes:
  - focused V2/V3 comparison;
  - Artifact Capture lifecycle trace;
  - enum, inventory, scope, and claim checks;
  - SHA-256 verification.

## Relation role

- responds to:
  - `artifact-v5-protocol-specification-v3-closure-repair.md`
- relation type: validates
- backlink expected in:
  - focused V3 closure synthesis.

## Context chain followed

- entry artifact:
  - `artifact-v5-protocol-specification-v3-closure-repair.md`
- upstream artifacts read:
  - prior V2 targeted Entry and Returnability validation;
  - V2 candidate as the frozen comparison surface.
- candidate surfaces inspected:
  - the complete V2-to-V3 diff;
  - all seven V3 candidate files through their changed or preserved content;
  - V3 fingerprint structure and status fields.
- neighboring validations / alternatives / counter-proposals read:
  - none; no same-round V3 report was read.
- why this chain was enough:
  - the prior report defines the sole UX blocker, while the complete successor diff and hash ledger expose every V3 change and every preserved V2 surface.

## Tension pressure

- named tension basin:
  - one-question authorization versus lightweight Artifact Capture recovery.
- open proposals in basin:
  - accept the focused V3 closure.
- open counter-paths in basin:
  - reopen V5 despite local closure.
- pressure status: low

## PH-3 axis check

- active hardening mode: on
- structural axis tested here:
  - closure across pre-question permission, action consumption, post-question ownership, and returnable waiting state.
- nearby axes not resolved by this validation:
  - executable enforcement;
  - public wording approval;
  - stable promotion;
  - broader live usability.

## PH-2 returnability check

- active returnability mode: on
- source surface tested here:
  - Artifact Capture reset from detection through one selected question to response-pending preservation.
- returnability question tested here:
  - can a later runner determine that one question was authorized, asked, consumed, and is awaiting human content?
- nearby returnability questions not resolved by this validation:
  - cross-context live use;
  - executable record loading;
  - long-term selector drift.

## VALIDATION

- what was checked:
  - closure of the Artifact Capture blocker;
  - preservation of the accepted V2 transition, ownership, redirect, and entry contracts;
  - specification, installation, executable, and claim boundaries;
  - seven-file inventory;
  - all recorded V2 and V3 hashes.
- how it was checked:
  - compared the complete V2 and V3 trees;
  - traced the Artifact Capture pre-question and post-question records against route/action and action/owner compatibility;
  - confirmed `runner-card.md` is byte-identical;
  - verified fingerprint identity, predecessor lineage, enum sizes, record floor, install state, and executable state;
  - recomputed all fourteen V2/V3 SHA-256 values;
  - confirmed `protocols/v5` remains absent and named stable status surfaces remain unchanged.
- positive invariant(s) checked:
  - Artifact Capture retains the instruction to choose exactly one reset question.
  - Its pre-question record now uses:
    - `v5_quick_guidance`;
    - `ask_one`;
    - `runner_will_act`.
  - Its post-question record explicitly consumes `ask_one` and uses:
    - `v5_quick_guidance`;
    - `preserve_only`;
    - `waiting_for_human_content`.
  - Both records use honest claim ceilings and distinguish an available question from unresolved direction.
  - The V2 runner card is byte-identical in V3.
  - V3/V4 execution exits, handoff acceptance, source authority, redirect alignment, persisted ownership, shaped-work wording, routes, actions, owners, and compatibility maps remain intact.
  - README identity and claim ceiling are unchanged apart from accurate candidate/recheck status.
  - The fingerprint continues to state that the candidate is not installed and executable implementation is absent.
  - Inventory remains exactly seven files.
  - Every recorded V2 and V3 hash matches:

| File | Frozen V2 SHA-256 | V3 SHA-256 |
| --- | --- | --- |
| `README.md` | `30e098bedde1c08934dbbedd17748b52a045079f20f57324c165e3cd4b7f5db2` | `d80400e8bd07d346f07583ca426ebc1e8a4a08f891fe14c1bdea5b6e6dd0b9a3` |
| `runner-card.md` | `a1013829bf08abc8867d26fb7e5fe79f400bc357de937dc51e1647a967de6557` | `a1013829bf08abc8867d26fb7e5fe79f400bc357de937dc51e1647a967de6557` |
| `route-action-table.md` | `7172e1e8ef186e37f1f59deb86e6134e920b303d562e0e237f60bb5a47fe1ec4` | `0b77aec92bdf2509b457643a95dedbd43c1310dc3420559786bbaf9b8b2aafd5` |
| `record-floor.md` | `f83a432c908edd81349e05f4af34252ddc05c88d2b65cc4bc1a7ac4ff4377c21` | `93e4a2f2619400a5bb937185cf179981d280ef823770b73c977eab981584a250` |
| `boundary-examples.md` | `3e528d9c9b8e71f5d9708234a9359ea91042eb75ffab29850c2e835dddd18059` | `0125839e5b43dc7e27f4c1365452864922bb63ee9111c680e80e71d3c9c81548` |
| `promotion-evidence.md` | `cfd0fb995af673c4feefca5b308381de0a73976139ec2fe759c13b2cecf872bc` | `471ac133eada068cc1fc66cd2eb1a564cc8259d16167a0d90e051a6098a0c26c` |
| `protocol-fingerprint.json` | `50a3c45086256d2f3a399841abf1a8abe38d3e2116ab460b1cf89b2cf84d9505` | `cab597af2d6efdaa40119a07deba4c4bab166ca68a62464fa678bc773044436e` |

- negative invariant(s) checked:
  - none observed within the focused Entry and Returnability scope.
- live produced state inspected:
  - the complete seven-file V3 candidate, frozen V2 predecessor, closure artifact, and absent stable `protocols/v5` path.
- observed effect on coherence:
  - positive; the example now agrees with the normative action contract at both sides of the question event.
- observed effect on returnability:
  - positive; a later runner can distinguish question availability, consumption, current owner, and the event required to resume.
- observed fit or mismatch:
  - fit:
    - the repair is exactly bounded to the identified lifecycle seam;
    - accepted V2 UX behavior remains intact.
  - mismatch:
    - none found within scope.
- returnability result: passed
- validation polarity: positive
- blocking repair(s):
  - none.
- verdict: `accept`
- suggested continuation:
  - include this acceptance in the focused V3 synthesis;
  - perform no further Entry and Returnability repair;
  - keep specification acceptance and any later stable promotion as separate decisions.

## Consensus notes

- arguments for proceed:
  - the sole remaining UX blocker is directly and completely closed;
  - the repair leaves the lightweight runner surface unchanged;
  - accepted V2 transition, ownership, redirect, shaped-work, scope, and claim contracts are preserved;
  - inventory and every recorded hash verify.
- arguments against proceed:
  - none within this focused scope.
- consensus reached:
  - accept the V3 closure from the Entry and Returnability lens.
- consensus notes:
  - this verdict accepts the repaired specification UX; it does not install V5, authorize promotion, or establish executable or generalized usability claims.
