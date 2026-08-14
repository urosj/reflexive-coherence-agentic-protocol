# Validation: V5 Protocol Specification V2 Entry And Returnability Revalidation

**Agent:** Entry and Returnability Designer  
**Date:** 2026-08-15  
**Status:** Recorded  
**Aspect:** Validation  
**Scope:** Targeted, read-only revalidation of repaired V2 UX blockers in `specification-candidate-v2/protocols/v5/`, plus scope, claim-boundary, and hash verification.  
**Depends on:** `artifact-v5-protocol-specification-bounded-repair.md`, `validation-v5-protocol-specification-entry-returnability-entry-and-returnability-designer.md`

## Purpose

Determine whether the bounded V2 repair closes the prior Entry and Returnability blockers without reopening the wider V5 design.

## Validation stance

- target artifact(s):
  - `artifact-space/artifact-v5-protocol-specification-bounded-repair.md`
  - all seven files under `specification-candidate-v2/protocols/v5/`
- validation question:
  - are V3/V4 transfers, one-question resets, redirects, action ownership, and shaped-work entry now operationally coherent and returnable?
- why this validation matters now:
  - targeted revalidation is required before the repaired specification can be accepted.

## INTENT

- tension:
  - preserve V5’s lightweight entry while making every question, transfer, owner, and return state explicit.
- target artifact or relation:
  - the relation between the repair artifact and the repaired runner card, route/action table, record floor, boundary examples, and fingerprint.
- success condition:
  - all five prior UX blockers close, hashes and boundaries remain truthful, and no repaired example contradicts the normative action contract.

## BOUNDARY

- invariants:
  - V5 remains optional, experimental, pre-execution, non-default, non-replacing, and non-executable.
  - V3/V4 entry ends V5 content.
  - only `ask_one` authorizes a question; its use is consumed.
  - action ownership survives in every returnable record.
  - no receiver acquires responsibility before acceptance.
- hard no:
  - no broader conceptual re-review;
  - no same-round validation reading;
  - no edits or basin mutation;
  - no acceptance of an example that instructs an action its record does not authorize.
- allowed probes:
  - targeted transition and example tracing;
  - enum and fingerprint comparison;
  - SHA-256 verification;
  - stable-installation boundary checks.

## Relation role

- responds to:
  - `artifact-v5-protocol-specification-bounded-repair.md`
- relation type: validates
- backlink expected in:
  - targeted five-lens revalidation synthesis.

## Context chain followed

- entry artifact:
  - `artifact-v5-protocol-specification-bounded-repair.md`
- upstream artifacts read:
  - prior Entry and Returnability validation;
  - `protocols/v3/templates/validation.template.md`
- candidate surfaces read:
  - all seven V2 candidate files.
- neighboring validations / alternatives / counter-proposals read:
  - none; no same-round revalidation was read.
- why this chain was enough:
  - it contains every prior UX blocker, the claimed repairs, the complete repaired normative contract, and the frozen hash ledger.

## Tension pressure

- named tension basin:
  - lightweight question UX versus closed action authorization.
- open proposals in basin:
  - accept V2;
  - repair the remaining artifact-capture example locally.
- open counter-paths in basin:
  - reopen the overall V5 concept.
- pressure status: rising

## PH-3 axis check

- active hardening mode: on
- structural axis tested here:
  - closure across question instructions, `next_allowed_action`, ownership, cross-protocol exit, and persisted return state.
- nearby axes not resolved by this validation:
  - executable enforcement;
  - broader usability evidence;
  - maintenance ownership;
  - stable promotion correctness.

## PH-2 returnability check

- active returnability mode: on
- source surface tested here:
  - entry through waiting, redirect, V3/V4 execution exit, handoff acceptance, and re-entry records.
- returnability question tested here:
  - can a later runner determine the active route, permitted action, responsible actor, and authority boundary without reconstructive guesswork?
- nearby returnability questions not resolved by this validation:
  - cross-context live use;
  - executable re-entry;
  - long-term selector drift.

## VALIDATION

- what was checked:
  - V3/V4 transition and ownership;
  - both one-question reset blocks;
  - redirect/route alignment;
  - persisted `action_owner`;
  - plain-language shaped-work definition;
  - specification/install/executable claim boundaries;
  - V1 and V2 hashes.
- how it was checked:
  - traced same-runner V4 entry and accepted-receiver V3 entry;
  - traced handoff offer, pending, acceptance, refusal, and source-authority behavior;
  - compared reset instructions with the closed action semantics;
  - inspected every concrete returnable record for `action_owner`;
  - compared fingerprint enums and status fields with normative Markdown;
  - recomputed all fourteen recorded SHA-256 hashes;
  - confirmed `protocols/v5` remains absent and the named stable status surfaces are unchanged.
- positive invariant(s) checked:
  - `enter_execution` now closes both V3 and V4 transitions and terminates V5 content.
  - Same-runner continuation and receiver-dependent handoff have explicit ownership and authority rules.
  - The runner-card reset now says to choose at most one prompt and never ask all three.
  - The redirect example now explicitly requests a handoff without continued analysis, matching `handoff_only`.
  - `action_owner` is globally required, closed, compatibility-checked, and present in every inspected example record.
  - “Shaped work” is defined plainly as having a clear goal, operative boundary, responsible actor, and next executable step.
  - Candidate, installation, and executable-software states remain clearly separated.
  - All seven V2 hashes exactly match the repair artifact:
    - `30e098…f5db2`
    - `a10138…6557`
    - `7172e1…1ec4`
    - `f83a43…37c21`
    - `3e528d…18059`
    - `cfd0fb…872bc`
    - `50a3c4…9505`
  - All seven frozen V1 hashes also match exactly.
- negative invariant(s) checked:
  - `boundary-examples.md` tells the runner to “choose exactly one of these questions” in the Artifact Capture reset, but the accompanying record authorizes `continue_light`. Under the runner card and action table, only `ask_one` authorizes asking; after asking, the state must become `preserve_only`. The repaired wording therefore still conflicts with its recorded permission.
- live produced state inspected:
  - the complete seven-file V2 candidate, its repair artifact, and the absent stable `protocols/v5` path.
- observed effect on coherence:
  - strongly positive across four repaired seams; locally contradictory at the artifact-capture reset.
- observed effect on returnability:
  - V3/V4 transfer and ownership are now deterministic; the reset example still leaves a runner unsure whether asking is permitted.
- observed fit or mismatch:
  - fit:
    - execution exit, acceptance, source authority, redirect, ownership, and shaped-work semantics align across surfaces.
  - mismatch:
    - the artifact-capture instruction asks for a question while its record authorizes non-question continuation.
- returnability result: mixed
- validation polarity: mixed
- blocking repair(s):
  1. Align the Artifact Capture reset with the action contract. Either:
     - use `ask_one` / `runner_will_act` before the selected question and `preserve_only` / `waiting_for_human_content` afterward; or
     - state that the selected prompt is runner-side only and must not be asked unless a separate `ask_one` record authorizes it.
  2. Refresh the repaired `boundary-examples.md` hash in the bounded-repair artifact.
- verdict: `accept_after_bounded_repair`
- suggested continuation:
  - make only the local Artifact Capture correction;
  - replay that pre-question/post-question transition;
  - recompute the affected hash;
  - return it for this narrow targeted recheck without reopening V5.

## Consensus notes

- arguments for proceed:
  - four prior UX blockers are fully closed;
  - cross-protocol transitions and persisted ownership are substantially stronger;
  - scope and claim boundaries remain accurate;
  - all recorded hashes currently verify.
- arguments against proceed:
  - one normative example still directs an action its state does not authorize.
- consensus reached:
  - accept after one bounded example-level repair.
- consensus notes:
  - no conceptual reopening or wider UX redesign is warranted.
