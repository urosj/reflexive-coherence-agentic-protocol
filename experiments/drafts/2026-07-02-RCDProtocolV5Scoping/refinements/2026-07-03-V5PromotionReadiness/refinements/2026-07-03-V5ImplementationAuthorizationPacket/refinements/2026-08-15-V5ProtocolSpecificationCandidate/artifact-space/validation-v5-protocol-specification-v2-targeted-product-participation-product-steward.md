# Validation: V5 Protocol Specification V2 Targeted Product

**Agent:** participation-product-steward
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Targeted product revalidation of the repaired seven-file V2 specification at `specification-candidate-v2/protocols/v5/`; limited to closure of the prior product repairs, preservation of scope and claim boundaries, and recorded hashes. Executable software and public promotion remain excluded.
**Depends on:** `artifact-v5-protocol-specification-bounded-repair.md`, `validation-v5-protocol-specification-product-participation-product-steward.md`

## Purpose

Determine whether V2 closes the four product defects identified in
`validation-v5-protocol-specification-product-participation-product-steward.md`
without expanding V5's product identity, installation claim, software claim, or
seven-file inventory.

## Validation stance

- target artifact(s):
  - `artifact-v5-protocol-specification-bounded-repair.md`
  - all seven files under `specification-candidate-v2/protocols/v5/`
- validation question:
  - Are the execution exits, selector boundary, candidate/install-state
    distinction, and software boundary now complete and coherent?
- why this validation matters now:
  - V1 had a sound product identity but an incomplete exit contract and
    misleading state seams; V2 must close those defects before specification
    synthesis can treat the product contract as accepted.

## INTENT

- tension:
  - preserve V5 as a light pre-execution placement pocket while making its
    transition into V3 or V4 operationally total
- target artifact or relation:
  - bounded repair of the prior product validation
- success condition:
  - each prior required repair is directly satisfied, the additions remain the
    smallest coherent contract expansion, all seven recorded hashes match, and
    no stable installation or executable behavior is implied

## BOUNDARY

- invariants:
  - V5 remains optional, experimental, pre-execution, and non-replacing
  - V3 owns accepted unfamiliar, contested, audit-sensitive, or
    proposal/validation-bearing execution
  - V4 owns already-shaped compact execution
  - all returnable route/action/owner states are explicit and reject invalid
    values rather than normalizing them
  - public promotion and software implementation remain separate moves
- hard no:
  - accepting an execution route without a legal terminal V5 action
  - assigning receiver responsibility before explicit acceptance
  - treating target installation metadata as current repository state
  - treating Markdown/JSON conformance rules as executable enforcement
  - expanding the repair beyond the seven-file pocket
- allowed probes:
  - direct comparison with the prior product validation
  - route/action/owner compatibility inspection
  - boundary-example replay
  - inventory, JSON, and SHA-256 verification

## Relation role

- responds to:
  - `artifact-v5-protocol-specification-bounded-repair.md`
  - `validation-v5-protocol-specification-product-participation-product-steward.md`
- relation type: validates
- backlink expected in:
  - the repair artifact and the later five-lens revalidation synthesis

## Context chain followed

- entry artifact:
  - `artifact-space/artifact-v5-protocol-specification-bounded-repair.md`
- upstream artifacts read:
  - basin `README.md`
  - prior product validation
  - all seven V2 specification files
- neighboring validations / alternatives / counter-proposals read:
  - none; no same-round revalidation was read
- why this chain was enough:
  - the prior report defines the exact product defects, the repair artifact
    states the intended remedy and hashes, and the V2 tree contains the complete
    resulting contract

## Tension pressure

- named tension basin:
  - lightweight placement versus deterministic execution handoff
- open proposals in basin:
  - none within this targeted revalidation
- open counter-paths in basin:
  - executable implementation and public promotion remain separate future
    decisions, not alternatives to specification repair
- pressure status: low

## PH-3 axis check

- active hardening mode: on
- structural axis tested here:
  - totality and product clarity of the V5-to-V3/V4 exit contract
- nearby axes not resolved by this validation:
  - executable conformance, public selector integration, generalized usability,
    and mature safety evidence

## PH-2 returnability check

- active returnability mode: on
- source surface tested here:
  - V2 README -> runner card -> route/action table -> record floor -> triggered
    boundary examples
- returnability question tested here:
  - Can a new runner preserve route, next action, action owner, and authority
    across waiting, execution entry, handoff, refusal, reopening, and escalation?
- nearby returnability questions not resolved by this validation:
  - pickup through future stable repository selectors and executable tooling
- returnability result: passed

## VALIDATION

- what was checked:
  - closure of all four prior required product repairs
  - preservation of the V5 product identity and claim ceiling
  - boundedness of the record/action expansion
  - exact seven-file inventory
  - JSON consistency and recorded V2 hashes
- how it was checked:
  - compared each prior repair requirement against the V2 normative surfaces
  - traced V3 and V4 exits through route, action, owner, handoff, acceptance, and
    terminal V5 behavior
  - checked the selector boundary against the previously identified V3/V4
    overlap
  - inspected candidate, target-installation, and executable-status statements
    across README, evidence ledger, and fingerprint
  - parsed `protocol-fingerprint.json`
  - independently asserted that all 10 routes have non-empty action mappings,
    all 7 actions have non-empty owner mappings, all compatibility values belong
    to their closed enums, and the six-field floor is complete
  - recomputed SHA-256 for all seven files and compared them with the repair
    artifact
- positive invariant(s) checked:
  - **Execution exits are total.** `enter_execution` now explicitly ends V5 and
    begins the selected V3 or V4 phase. Both routes have legal
    `enter_execution`, `handoff_only`, and `preserve_only` paths
    (`route-action-table.md`, lines 68-90 and 104-164).
  - **Ownership is joined to the transition contract.** `action_owner` is a
    required closed value, every action has an owner compatibility rule, and
    receiver duty begins only after explicit acceptance (`runner-card.md`,
    lines 38-67 and 106-118; `route-action-table.md`, lines 92-135).
  - **Both requested exit examples exist.** V4 has a same-runner terminal exit;
    V3 has offer, pending, accepted, and execution-entry states
    (`boundary-examples.md`, lines 269-336).
  - **The selector collision is resolved.** V5 owns uncertainty about which
    route or kind of work comes next; V3 owns accepted unfamiliar, contested,
    audit-sensitive, or machinery-bearing execution; V4 owns shaped compact
    continuation. Recursive V5 placement is explicitly rejected when route
    choice itself requires proposal or validation (`README.md`, lines 178-200;
    `route-action-table.md`, lines 46-66).
  - **Target and current state are separated.** The README, evidence ledger, and
    fingerprint distinguish the bounded-repair candidate, absent repository
    installation, and target promoted-experimental state (`README.md`, lines
    3-19; `promotion-evidence.md`, lines 3-13; fingerprint, lines 2-36).
  - **The stable-facing software boundary is explicit.** The README states that
    the pocket supplies normative Markdown/JSON guidance and no router,
    validator, transition enforcement, CLI/API integration, or conformance suite
    (`README.md`, lines 17-19 and 40-49).
  - **The reopened invariants are product-justified and bounded.** Adding
    `enter_execution`, `execution_route`, and `action_owner` directly resolves
    the prior inexpressible execution exits. It does not add a new product job
    or user-facing intake burden; the runner still owns the record.
  - **Lifecycle behavior is returnable.** Question consumption, response
    re-evaluation, handoff acceptance/refusal, closure reopening, escalation
    release, and invalid-input rejection now preserve authority and prevent
    silent state advance.
  - **Scope is preserved.** The candidate contains exactly the authorized seven
    files, with no stable repository or executable-software surface included.
  - **Hashes match.** All seven recomputed V2 SHA-256 values exactly match the
    repair artifact:
    - `README.md`: `30e098bedde1c08934dbbedd17748b52a045079f20f57324c165e3cd4b7f5db2`
    - `runner-card.md`: `a1013829bf08abc8867d26fb7e5fe79f400bc357de937dc51e1647a967de6557`
    - `route-action-table.md`: `7172e1e8ef186e37f1f59deb86e6134e920b303d562e0e237f60bb5a47fe1ec4`
    - `record-floor.md`: `f83a432c908edd81349e05f4af34252ddc05c88d2b65cc4bc1a7ac4ff4377c21`
    - `boundary-examples.md`: `3e528d9c9b8e71f5d9708234a9359ea91042eb75ffab29850c2e835dddd18059`
    - `promotion-evidence.md`: `cfd0fb995af673c4feefca5b308381de0a73976139ec2fe759c13b2cecf872bc`
    - `protocol-fingerprint.json`: `50a3c45086256d2f3a399841abf1a8abe38d3e2116ab460b1cf89b2cf84d9505`
- negative invariant(s) checked:
  - no route is absent from route/action compatibility
  - no action is absent from action/owner compatibility
  - no execution entry permits further V5 content
  - no handoff offer silently transfers authority
  - no candidate metadata claims installation has occurred
  - no surface claims executable enforcement exists
  - no default, mature-safety, generalized-usability, or replacement claim was
    introduced
- live produced state inspected:
  - the complete basin-local V2 specification tree and its machine-readable
    fingerprint
  - no executable state exists or was required
- observed effect on coherence:
  - the product identity is unchanged while its execution exits and authority
    transfer are now explicit and total
- observed effect on returnability:
  - the six-field floor carries the minimum state needed to recover route,
    permission, and responsibility without reconstructing them from prose
- observed fit or mismatch:
  - all four prior product mismatches are closed
  - the extra two global fields and seventh action modestly increase runner-side
    protocol weight, but each is necessary to remove a previously material
    ambiguity; this remains proportionate to the experimental product value
- returnability result: passed
- validation polarity: positive
- remaining blockers:
  - none within this targeted specification scope
- verdict: accept
- suggested continuation:
  - include this result in the independent revalidation synthesis
  - if all required lenses agree, mark V2 accepted as the specification
    candidate
  - keep public/status-surface promotion as a fresh atomic bundle
  - keep executable software as a separately proposed and validated basin

## Consensus notes

- arguments for proceed:
  - all prior product defects have direct normative repairs and examples
  - the V3/V4 boundary is now legible
  - route, action, owner, and authority transitions are total
  - installation and software claims remain explicitly absent
  - inventory and hashes are exact
- arguments against proceed:
  - the stronger six-field record floor adds maintenance cost
  - public wording and real-world uptake remain bounded by limited evidence
- consensus reached:
  - single-lens targeted product revalidation is positive; cross-role synthesis
    remains separate
- consensus notes:
  - the added record weight is justified by deterministic exit and responsibility
    recovery. Remaining evidence and promotion work does not reopen the repaired
    product specification.
