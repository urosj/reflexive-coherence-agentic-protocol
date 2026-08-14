# Validation: V5 Promotion-Ready Protocol Specification Entry And Returnability

**Agent:** Entry and Returnability Designer  
**Date:** 2026-08-15  
**Status:** Recorded  
**Aspect:** Validation  
**Scope:** Independent validation of the V5 protocol specification candidate through low-context entry, cognitive load, first-action clarity, one-question behavior, action ownership, routing, returnability, boundary UX, and specification/code/promotion separation.  
**Depends on:** `artifact-v5-promotion-ready-protocol-specification-codex.md`

## Purpose

Validate whether the staged seven-file V5 pocket is understandable and safely operable as a lightweight placement protocol before it is promoted to stable repository surfaces.

## Validation stance

- target artifact(s):
  - `artifact-v5-promotion-ready-protocol-specification-codex.md`
  - all seven files under `specification-candidate/protocols/v5/`
- validation question:
  - can a low-context runner enter lightly, choose and leave a legible route, ask no more than one question, preserve agency and boundaries, and create a state another runner can resume without reconstructive guesswork?
- why this validation matters now:
  - promotion would turn the staged documents into an operative repository protocol. Small inconsistencies in route transitions, question discipline, or action ownership would then become normative behavior.

## INTENT

- tension:
  - V5 must remain lighter than V3/V4 while still making route, boundary, ownership, and re-entry state explicit enough to prevent drift.
- target artifact or relation:
  - the relation between the runner card, route/action table, record floor, boundary examples, and target-state promotion evidence.
- success condition:
  - a low-context runner can identify the first move, complete one placement loop, know who acts next, transfer into another protocol or stop state, and leave an unambiguous returnable record.

## BOUNDARY

- invariants:
  - V5 remains optional, experimental, pre-execution, and non-replacing.
  - taxonomy remains runner-side unless useful.
  - one-question permission is consumed after use.
  - refusal, closure, hidden context, pressure, handoff, and high-stakes boundaries override light continuation.
  - every returnable state preserves an honest claim ceiling and an allowed next action.
- hard no:
  - no silent continuation after closure or escalation;
  - no multi-question intake disguised as a light reset;
  - no route whose required next action is undefined;
  - no redirect that removes continuation rights the human actually retained;
  - no conflation of the document specification, stable promotion, and executable software.
- allowed probes:
  - trace the documented first loop;
  - replay question/wait/return;
  - trace handoff into V3 and V4;
  - compare boundary examples with the route/action contract;
  - inspect whether action ownership survives into a returnable state.

## Relation role

- responds to:
  - `artifact-v5-promotion-ready-protocol-specification-codex.md`
- relation type: validates
- backlink expected in:
  - the candidate basin's validation state and later five-role synthesis.

## Context chain followed

- entry artifact:
  - candidate-basin `README.md`
- upstream artifacts read:
  - `basin-fingerprint.json`
  - `artifact-v5-promotion-ready-protocol-specification-codex.md`
  - parent `V5ImplementationAuthorizationPacket/README.md`, including its 2026-08-15 terminology clarification
  - `protocols/v3/templates/validation.template.md`
- candidate surfaces read:
  - `README.md`
  - `runner-card.md`
  - `route-action-table.md`
  - `record-floor.md`
  - `boundary-examples.md`
  - `promotion-evidence.md`
  - `protocol-fingerprint.json`
- neighboring validations / alternatives / counter-proposals read:
  - none; author-side local validation and interpretation were treated only as provenance, and no same-round validation report was read.
- why this chain was enough:
  - it contains the complete proposed runtime contract, its target-state evidence claims, its declared provenance and scope, and the clarification separating protocol installation from executable implementation.

## Tension pressure

- named tension basin:
  - minimal placement UX versus complete route and return-state semantics.
- open proposals in basin:
  - the staged seven-file V5 protocol specification.
- open counter-paths in basin:
  - promote the pocket unchanged;
  - repair only the conflicting runtime surfaces;
  - reopen the wider V5 design.
- pressure status: rising

## PH-3 axis check

- active hardening mode: on
- structural axis tested here:
  - closure across route choice, `next_allowed_action`, action ownership, record persistence, and cross-protocol transfer.
- nearby axes not resolved by this validation:
  - executable router design;
  - schema or transition enforcement in code;
  - maintenance ownership after promotion;
  - current public-selector diff correctness.

## PH-2 returnability check

- active returnability mode: on
- source surface tested here:
  - the path from protocol entry through runner card, route choice, question consumption, record floor, handoff, parking, escalation, or closure.
- returnability question tested here:
  - does the pocket preserve enough state for a later runner to know what happened, why the route was chosen, who acts next, and what action is permitted?
- nearby returnability questions not resolved by this validation:
  - observed comprehension by additional live users;
  - long-term selector drift;
  - re-entry from an executable implementation.

## VALIDATION

- what was checked:
  - low-context entry and first-action discoverability;
  - cognitive load and runner-side taxonomy;
  - one-question timing and consumption;
  - route precedence and route-to-action closure;
  - action-owner visibility and persistence;
  - returnable record sufficiency;
  - refusal, redirect, hidden-context, handoff, pressure, high-stakes, and closure behavior;
  - clarity of the specification, software, and promotion boundaries.
- how it was checked:
  - followed the declared entry order;
  - traced ordinary, waiting, V3/V4 transfer, redirect, handoff, escalation, and closure paths across all normative surfaces;
  - compared examples with the closed route and action enums;
  - checked whether the minimum record retained the information required by the runner card.
- positive invariant(s) checked:
  - The README gives a clear runner-first entry order and explicitly says not to make the human fill protocol files.
  - The guide card supplies a compact first loop: check pressure, choose the smallest adequate route, read the allowed action, ask at most one question, and leave a small record.
  - The default opening can be skipped when direction is already present, avoiding ritualized intake.
  - Arc, RCD, support-debt, and pressure fields are triggered rather than global, containing cognitive load.
  - `ask_one` is explicitly consumed, and the post-question state changes to `preserve_only`.
  - Refusal, closure, hidden context, handoff-only, sponsor pressure, deadline pressure, and high-stakes examples generally preserve user agency and claim integrity.
  - The candidate basin, specification artifact, and parent clarification now distinguish the normative document specification, later stable installation, and future executable software.
- negative invariant(s) checked:
  - The route/action contract does not specify an allowed next action for `v4_elegant_continuation` or ordinary transfer into `v3_full_basin`. Those are closed route values and central outputs, but the transition table covers only light V5 routes, parking, handoff, escalation, and closure. A returnable V5 record therefore cannot deterministically encode an ordinary cross-protocol transition.
  - The runner card's "Small reset" asks three consecutive questions, and the artifact-capture example repeats the same three-question block. This conflicts directly with the otherwise strong one-question rule.
  - The redirect example maps "focus only on the handoff constraints" to `handoff_only`. That route forbids adding content, although the human redirected the topic rather than clearly forbidding analysis. The example can unnecessarily remove a continuation right.
  - The runner card requires an action-owner label before waiting, handoff, or presentation of a next move, but `record-floor.md` provides no field or persistence rule for that label and no example contains one. The live utterance may therefore be clear while the returnable state loses ownership.
- live produced state inspected:
  - the complete staged seven-file target tree and its enclosing specification/provenance records; no executable state exists or was claimed.
- observed effect on coherence:
  - strongly positive at the protocol-identity level. The pocket stays optional, bounded, pre-execution, and claim-conscious. Coherence weakens only at the route/action and owner/record seams.
- observed effect on returnability:
  - positive for waiting, parking, escalation, closure, and explicit handoff examples;
  - incomplete for transfer into V3/V4 and for persistence of action ownership.
- observed fit or mismatch:
  - fit:
    - the runner card is genuinely lightweight;
    - plain route hints shield users from the ten-value enum;
    - triggered fields preserve detail without creating a mandatory intake form;
    - boundary examples give concrete behavior rather than abstract safety language.
  - mismatch:
    - "choose one active route" and "obey `next_allowed_action`" cannot both be completed for two important route values;
    - a three-question reset contradicts the promised interaction rhythm;
    - action-owner clarity is present in conversation guidance but absent from the returnable record contract;
    - the redirect example confuses narrowed scope with content-free handoff.
- returnability result: mixed
- validation polarity: mixed
- blocking repairs:
  1. Complete the V3/V4 transition contract. Define the allowed action and ownership behavior when V5 selects either execution pocket, including whether the same runner continues or a protocol-boundary handoff record is produced. This can use the existing enums if their semantics are made explicit.
  2. Make both three-line reset blocks conform to the one-question rule: mark them as runner-side selection prompts from which exactly one is chosen, or replace them with one bounded question.
  3. Align the redirect example with its route. Either make the human request explicitly handoff-only, or choose a route/action that permits continued work inside the redirected scope.
  4. Preserve action ownership in returnable state. Add a triggered `action_owner` field or an equally explicit persistence rule, define when each accepted label applies, and demonstrate it in waiting and handoff/cross-protocol examples.
- non-blocking refinement:
  - add one plain-language sentence defining "shaped work" so a low-context runner can distinguish V4 continuation from V5 placement without relying on prior protocol vocabulary.
- verdict: `accept_after_bounded_repair`
- suggested continuation:
  - make the four repairs only in the affected normative surfaces;
  - replay ordinary V3 transfer, ordinary V4 transfer, one-question waiting, redirect-with-continuation, explicit handoff, and closure;
  - verify that the route/action enums remain closed and synchronized with the fingerprint;
  - return the repaired pocket for targeted recheck rather than reopening the overall V5 concept.

## Consensus notes

- arguments for proceed:
  - first entry is compact, ordinary-language, and runner-led;
  - taxonomy and heavier records stay out of the human's path;
  - pressure, refusal, closure, and claim-ceiling behavior are unusually explicit;
  - the specification/software/promotion distinction is now understandable from the basin lineage.
- arguments against proceed:
  - two central execution routes lack normative next-action closure;
  - action ownership can disappear when the state is handed to a later runner;
  - two examples contradict or overconstrain the promised interaction behavior.
- consensus reached:
  - independent UX stance supports the specification after a small, local repair pass; no broader conceptual reopening is indicated.
- consensus notes:
  - the strongest property of V5 is its lightness. The repairs should close transition and return-state gaps without adding a larger intake surface or exposing more taxonomy to the human.
