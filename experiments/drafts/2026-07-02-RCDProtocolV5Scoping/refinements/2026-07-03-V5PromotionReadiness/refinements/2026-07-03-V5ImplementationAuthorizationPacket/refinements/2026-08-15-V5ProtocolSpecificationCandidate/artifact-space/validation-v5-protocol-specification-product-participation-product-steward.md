# Validation: V5 Promotion-Ready Protocol Specification — Product Lens

**Agent:** participation-product-steward
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Independent product validation of the basin-local seven-file V5 protocol specification candidate; executable software and final public promotion are excluded.
**Depends on:** `artifact-v5-promotion-ready-protocol-specification-codex.md`

## Purpose

Determine whether the candidate defines a useful, bounded, adoptable V5 product
whose identity, routing relationship, operational contract, and claim limits are
sufficiently clear for specification acceptance.

## Validation stance

- target artifact(s):
  - basin `README.md` and `basin-fingerprint.json`
  - `artifact-space/artifact-v5-promotion-ready-protocol-specification-codex.md`
  - all seven files under `specification-candidate/protocols/v5/`
  - the parent authorization README's 2026-08-15 terminology clarification
- validation question:
  - Does this work as a product specification for a lightweight pre-execution
    placement pocket, without displacing V3/V4 or creating expectations of
    executable software?
- why this validation matters now:
  - the protocol-document candidate has been separated from software
    implementation and public promotion, but its product routing contract must
    be complete before either downstream move relies on it.

## INTENT

- tension:
  - create real value before execution without adding another ambiguous protocol
    layer or trapping work in perpetual placement
- target artifact or relation:
  - V5 identity, first-use path, V5-to-V3/V4 boundary, transition completeness,
    and specification/code/promotion distinction
- success condition:
  - a low-context runner can identify when V5 applies, make the smallest useful
    move, leave V5 deterministically, preserve a returnable state, and
    understand that neither executable machinery nor public installation
    currently exists

## BOUNDARY

- invariants:
  - V5 remains optional, experimental, pre-execution, and non-replacing
  - the four-field record floor and closed route/action vocabularies remain
    coherent
  - stop, refusal, hidden-context, pressure, handoff, and high-stakes
    protections remain stronger than forward motion
  - specification acceptance does not authorize software claims or public
    promotion
- hard no:
  - treating the Markdown/JSON pocket as executable enforcement
  - making V5 the default for all new or uncertain work
  - weakening V3 for unfamiliar/contested execution or V4 for already-shaped
    compact continuation
  - accepting route values that cannot produce a valid next action
- allowed probes:
  - document-chain replay
  - comparison with the live V3/V4 selector
  - enum/transition coverage inspection
  - JSON parsing, inventory inspection, and recorded-hash comparison

## Relation role

- responds to:
  - `artifact-v5-promotion-ready-protocol-specification-codex.md`
- relation type: validates
- backlink expected in:
  - the specification artifact, basin graph/index, and later synthesis if this
    report is recorded

## Context chain followed

- entry artifact:
  - basin `README.md`
- upstream artifacts read:
  - basin fingerprint
  - specification artifact
  - parent authorization README terminology clarification
  - all seven staged V5 files
  - current `protocols/README.md`, `protocols/ProtocolGuide.md`, and V3/V4 README
    entry surfaces for selector comparison
- neighboring validations / alternatives / counter-proposals read:
  - none; same-round reports were deliberately excluded
  - author-side validation and interpretation were treated only as
    provenance/status references and were not used as independent evidence
- why this chain was enough:
  - it covers the candidate's declared entry route, normative runtime guidance,
    record contract, boundary behavior, evidence ceiling, portable fingerprint,
    and the live products with which V5 must coexist

## Tension pressure

- named tension basin:
  - placement-before-execution versus execution-protocol selection
- open proposals in basin:
  - none
- open counter-paths in basin:
  - keep placement inside V3 shaping
  - accept V5 as a distinct one-pass routing pocket
  - defer automated enforcement to a later software basin
- pressure status: rising

## PH-3 axis check

- active hardening mode: on
- structural axis tested here:
  - product identity and totality of the V5-to-V3/V4 exit contract
- nearby axes not resolved by this validation:
  - software architecture, executable schema enforcement, CLI/API design, final
    public wording integration, and mature safety evidence

## PH-2 returnability check

- active returnability mode: on
- source surface tested here:
  - V5 README -> runner card -> route/action table -> record floor, with
    boundary examples only when triggered
- returnability question tested here:
  - Can a new runner recover the job, make one bounded placement move, identify
    who acts next, and transfer into the appropriate execution pocket without
    basin history?
- nearby returnability questions not resolved by this validation:
  - live repository-link behavior after promotion and pickup through executable
    tooling
- returnability result: mixed

## VALIDATION

- what was checked:
  - product identity and user/job fit
  - smallest useful adoption path
  - positioning relative to V3 and V4
  - value relative to protocol overhead
  - manual operational readiness
  - maintenance burden and drift exposure
  - refusal, pressure, hidden-context, handoff, and overclaiming failure modes
  - separation of specification, software implementation, and public promotion
- how it was checked:
  - followed the declared read path
  - traced every closed route against the transition table and next-action
    vocabulary
  - compared the V5 selector rule with the current V3/V4 selector
  - parsed the fingerprint JSON
  - confirmed the seven staged file hashes match the specification artifact
  - searched the pocket for action-owner, V3/V4 route, installation-status, and
    executable-boundary language
- positive invariant(s) checked:
  - The product job is coherent: V5 places and routes work before execution
    rather than replacing execution protocols (`README.md`, lines 13-28 and
    140-164).
  - The smallest adoption path is strong: ordinary-language entry, a
    runner-first card, one question at a time, triggered deeper surfaces, and a
    four-field record floor (`README.md`, lines 30-66; `runner-card.md`, lines
    5-36; `record-floor.md`, lines 3-38).
  - V3 and V4 retain their identities: explicit proposal/validation machinery
    routes to V3; shaped compact continuation routes to V4 (`README.md`, lines
    97-99; `route-action-table.md`, lines 22-33).
  - Protocol overhead is controlled in use even though the pocket has seven
    files: only the runner card is first-use material, while routing, record,
    boundary, and evidence surfaces are triggered.
  - Boundary behavior is materially stronger than ordinary forward motion.
    Explicit closure, hidden context, authority pressure, deadlines, high
    stakes, handoff constraints, and scaffold dependency each receive concrete
    behavior and claim ceilings.
  - The outer specification lineage now clearly excludes executable routing,
    validation, transition enforcement, CLI/API integration, and tests
    (`artifact`, lines 100-111; parent README, lines 46-53).
  - Inventory, JSON syntax, and recorded hashes are internally consistent.
- negative invariant(s) checked:
  - V5 is not described as the default or as a V3/V4 replacement.
  - Boundary cases do not silently normalize invalid route/action values.
  - The specification artifact does not claim code exists.
  - Public promotion is not treated as complete by the outer basin.
- live produced state inspected:
  - the basin-local seven-file staged specification tree
  - no executable produced state exists or was expected under this scope
- observed effect on coherence:
  - positive at the identity and first-use levels; mixed at the execution
    handoff seam
- observed effect on returnability:
  - the four-field floor and triggered fields preserve a compact re-entry state,
    but two declared outgoing routes lack a total next-action contract
- observed fit or mismatch:
  - **Fit:** The candidate solves a real job that V3 and V4 do not foreground:
    deciding what kind of work should happen before beginning execution.
  - **Fit:** The protocol can remain light because taxonomy and record expansion
    stay runner-side and triggered.
  - **Mismatch:** `v4_elegant_continuation` and `v3_full_basin` are members of
    the closed active-route enum (`route-action-table.md`, lines 3-18), but
    neither receives a row in the transition table (lines 85-95).
    `continue_light` is explicitly limited there to `v5_*` routes, while
    `escalate` names V3 but not the direct V4 transition. A conforming record
    therefore cannot determine the legal `next_allowed_action` for both
    execution exits.
  - **Mismatch:** The action-owner repair is useful but remains detached from
    the record and transition contract. The runner card requires one of four
    labels (`runner-card.md`, lines 38-59), yet no V3/V4 exit example shows
    which label applies or whether the label is recorded, rendered to the
    human, or both.
  - **Mismatch:** The candidate's selector boundary is directionally correct
    but not yet collision-proof against the live selector. V5 says to use
    placement when execution is not yet the task; the live guide sends
    "problem still being shaped," unfamiliar, and contested work to V3. The
    specification needs one explicit rule distinguishing uncertainty about
    **which route to enter** from uncertainty **inside an accepted execution
    problem**.
  - **Mismatch:** The outer basin truthfully says V5 is not installed, while
    `promotion-evidence.md` says "Protocol install state: `protocols/v5`
    created" and the portable fingerprint reports stable scope/status. The
    specification artifact explains that these are intended installed-state
    values, but a direct reader or machine consumer of the staged pocket can
    still mistake target state for repository fact.
  - **Mismatch:** The stable-facing V5 README does not itself say that the
    pocket is Markdown/JSON guidance without executable enforcement. That
    omission recreates the expectation gap that caused the
    implementation/specification distinction to be corrected.
- returnability result: mixed
- validation polarity: mixed
- verdict: accept_after_bounded_repair
- suggested continuation:
  - repair the four bounded seams below, then run a targeted product recheck
    before synthesis

### Required bounded repairs

1. **Make both execution exits total.** Add explicit transition rows and at
   least one compact example for `v4_elegant_continuation` and
   `v3_full_basin`. Each must identify a legal existing `next_allowed_action`,
   state whether V5 ends when that action is consumed, and name the action
   owner. If the existing six-value action enum cannot express the intended
   transition honestly, reopen that enum explicitly rather than relying on
   inference.

2. **State the selector boundary in one operational rule.** V5 owns uncertainty
   about placement or route choice; V3 owns shaping once unfamiliar, contested,
   audit-sensitive, or proposal/validation-bearing execution is accepted; V4
   owns already-shaped compact execution. If deciding the route itself requires
   proposal or validation machinery, exit to V3 rather than recursively
   continuing in V5.

3. **Remove target/current-state ambiguity.** In `promotion-evidence.md`, label
   the represented state as the target state after promotion rather than the
   current repository install state, or carry separate `specification_state`
   and `target_install_state` fields. Apply the same distinction to
   machine-readable metadata if it is intended to be consumed outside the
   wrapper basin.

4. **Put the software boundary on the future stable entry surface.** Add a short
   sentence to the staged V5 README stating that this pocket specifies runner
   behavior in Markdown/JSON and does not provide executable routing,
   validation, or enforcement. This remains true after promotion and prevents
   protocol installation from being mistaken for software implementation.

### Non-blocking product risks

- Seven files are acceptable because first-use cost is low, but duplicated
  route/action vocabularies create maintenance burden. Promotion should assign
  drift checking without reopening specification acceptance.
- Additional live sessions remain appropriate for usability learning; they are
  not required to judge this bounded experimental specification.
- Public selectors must be synchronized as a separate promotion bundle. This
  validation does not approve those diffs.

## Consensus notes

- arguments for proceed:
  - distinct and credible pre-execution job
  - small user-facing first move
  - strong claim ceiling and boundary behavior
  - clear outer separation from executable software
  - bounded inventory with verified provenance
- arguments against proceed:
  - incomplete V3/V4 route-to-action mapping prevents a total operational
    contract
  - route-selection overlap with live V3 guidance is not yet explicit enough
  - intended installed-state metadata can be mistaken for present state
  - the future stable README does not directly deny executable enforcement
- consensus reached:
  - single-lens independent validation; cross-role consensus was not attempted
- consensus notes:
  - the defects are local specification seams, not evidence that the V5 product
    identity should be reopened.
