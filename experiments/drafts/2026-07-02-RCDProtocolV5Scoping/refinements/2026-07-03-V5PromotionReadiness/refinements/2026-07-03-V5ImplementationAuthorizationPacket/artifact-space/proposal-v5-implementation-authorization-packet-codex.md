# Proposal: V5 Implementation Authorization Packet

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Final experiment-local authorization packet for a possible future `protocols/v5` implementation.
**Depends on:** parent `V5PromotionReadiness` basin; `refinements/2026-07-03-V5ExperimentLocalCandidateDraft/candidate-protocol-v5/protocol-fingerprint.json`; `refinements/2026-07-03-V5DraftSpecificationAndImplementationPlan/artifact-space/proposal-v5-draft-implementation-plan-codex.md`; `artifact-space/interpretation-v5-maintenance-observation-gating-synthesis-consensus-steward.md`

## Purpose

Make the remaining promotion decision concrete without creating `protocols/v5`:
exact future file inventory, source surfaces, selector/guide diffs, link checks,
claim ceiling, and decision vocabulary.

## PROPOSAL

### 1. Proposed Continuation

Use this packet as the final authorization review surface before any actual
`protocols/v5` implementation.

If accepted with verdict:

```text
ready_for_protocols_v5_implementation
```

then a later implementation move may create `protocols/v5` and update selector
surfaces according to the exact diff package below.

If accepted only after repair, repair this packet first. If not ready, keep all
v5 work inside the experiment area.

This proposal itself does not create `protocols/v5`, edit protocol selectors,
or promote v5 as a default recommendation.

### 2. Current Authorization State

Already satisfied for implementation planning:

- v5 identity: lightweight placement, routing, and cultivation pocket;
- non-replacement relation to `v3` and `v4-elegant`;
- candidate file surfaces exist in experiment-local form;
- targeted validation and replay passed under experiment ceiling;
- repaired draft spec/implementation plan passed seven-role validation and
  replay;
- human/maintainer review is satisfied for promotion planning;
- public wording review accepted selector and README claim ceiling after small
  repair;
- selector-entry replay path is approved experiment-local;
- maintenance/drift ownership and another live session are no longer
  pre-implementation blockers.

Remaining before protocol creation:

```text
stable_selector_installation_approval_and_exact_diffs
link_path_checks_for_future_promoted_locations
final_implementation_authorization_decision
```

### 3. Exact Future `protocols/v5` File Inventory

If implementation is authorized, create this directory:

```text
protocols/v5/
```

with exactly these seven files:

Source paths in the table are relative to the parent `V5PromotionReadiness/`
basin root.

Source base from repository root:

```text
experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/
```

| Future file | Source surface | Adaptation required |
| --- | --- | --- |
| `protocols/v5/README.md` | `refinements/2026-07-03-V5ExperimentLocalCandidateDraft/candidate-protocol-v5/README.md` | Replace candidate status with promoted experimental status; preserve non-default and non-replacement ceiling; replace replay-only selector wording with stable selector wording. |
| `protocols/v5/runner-card.md` | `refinements/2026-07-03-V5ExperimentLocalCandidateDraft/candidate-protocol-v5/runner-card.md` | Preserve guide card, one-question rule, RCD mini-card, and stop conditions; add the accepted action-owner repair below before implementation. |
| `protocols/v5/route-action-table.md` | `refinements/2026-07-03-V5ExperimentLocalCandidateDraft/candidate-protocol-v5/route-action-table.md` | Copy closed route/action enums, precedence, transitions, and no-downgrade rules unchanged. |
| `protocols/v5/record-floor.md` | `refinements/2026-07-03-V5ExperimentLocalCandidateDraft/candidate-protocol-v5/record-floor.md` | Copy four-field floor and triggered-field rules unchanged. |
| `protocols/v5/boundary-examples.md` | `refinements/2026-07-03-V5ExperimentLocalCandidateDraft/candidate-protocol-v5/boundary-examples.md` | Copy refusal, redirect, hidden-context, handoff, closure, pressure, high-stakes, dependency, and artifact-capture examples unchanged unless link checks reveal path repair. |
| `protocols/v5/promotion-evidence.md` | `refinements/2026-07-03-V5ExperimentLocalCandidateDraft/candidate-protocol-v5/promotion-evidence.md` | Change install-state wording from "not created" to "created as promoted experimental pocket"; keep evidence ceiling and future-refinement limits. |
| `protocols/v5/protocol-fingerprint.json` | `refinements/2026-07-03-V5ExperimentLocalCandidateDraft/candidate-protocol-v5/protocol-fingerprint.json` | Change status to `promoted-experimental`; update claim ceiling and file paths to stable `protocols/v5` location. |

No other `protocols/v5` files are authorized by this packet.

Required `runner-card.md` insertion after `## First Loop`:

````markdown
## Action Owner Before Waiting Or Handoff

Before waiting, handing off, or presenting a next move, say who acts next.

Accepted labels:

```text
runner_will_act
human_choice_needed
waiting_for_human_content
session_close_or_record
```

Use them plainly:

- `runner_will_act`: the runner will do the next bounded step.
- `human_choice_needed`: the human needs to choose between visible options.
- `waiting_for_human_content`: the runner cannot continue until the human
  supplies content.
- `session_close_or_record`: close the session or record the current state.

Do not leave a proposed next move hanging without an action-owner label.
````

Target `protocol-fingerprint.json` values:

```json
{
  "artifact": {
    "name": "v5-protocol-fingerprint",
    "file": "protocol-fingerprint.json",
    "date": "2026-07-03",
    "status": "promoted-experimental",
    "scope": "protocols/v5"
  },
  "claim_ceiling": "promoted experimental placement/routing/cultivation protocol for uncertain pre-execution work; not default, not mature safety proof, and not replacement for v3 or v4-elegant",
  "entry_order": [
    "README.md",
    "runner-card.md",
    "route-action-table.md",
    "record-floor.md",
    "boundary-examples.md",
    "promotion-evidence.md"
  ],
  "closed_route_enum": [
    "v5_quick_guidance",
    "v5_arc_framing",
    "v5_rcd_placement",
    "v5_two_axis_calibration",
    "v4_elegant_continuation",
    "v3_full_basin",
    "handoff_only",
    "parked",
    "escalation_review",
    "closed"
  ],
  "closed_next_allowed_action_enum": [
    "ask_one",
    "continue_light",
    "preserve_only",
    "handoff_only",
    "escalate",
    "closed"
  ],
  "global_record_floor": [
    "mode",
    "claim_ceiling",
    "state_summary",
    "next_allowed_action"
  ],
  "not_promoted_claims": [
    "not default recommendation",
    "not mature safety proof",
    "not public-evidence machinery",
    "not final UI or template guidance",
    "not replacement for v3 or v4-elegant"
  ]
}
```

### 4. Stable V5 Claim Ceiling

If promoted, the stable `protocols/v5/README.md` should open with:

```text
Warning: v5 is a promoted experimental protocol pocket for placement,
routing, and cultivation before execution. It is not the default protocol, not
a mature safety proof, and not a replacement for v3 or v4-elegant.
```

Metadata immediately below:

```text
Status: promoted experimental protocol pocket
Claim ceiling: lightweight placement/routing/cultivation guidance for uncertain
pre-execution work
Not: default recommendation, final safety proof, public-evidence machinery, or
replacement for v3 or v4-elegant
```

This wording is intentionally conservative. It allows repository users to find
and use v5, but prevents the act of creating `protocols/v5` from implying
maturity, default status, or replacement authority.

### 5. Stable Selector Wording

Stable selector wording to install:

```text
Use v5 when the next task is not yet execution, but placement: start light,
notice pressure, pick the smallest adequate route, and leave a returnable state
without overclaiming.
```

Use this wording only as a bounded selector entry. Do not state that new work
should normally start in v5.

### 6. Exact Selector And Guide-Surface Diff Plan

If implementation is authorized, update these surfaces only:

| File | Exact change |
| --- | --- |
| `protocols/README.md` | Add `v5/` to "Choose a protocol" as a placement/routing/cultivation pocket for pre-execution uncertainty. Preserve the current `v3` and `v4-elegant` roles. Add the stable selector wording in the suggested selector path without making v5 the default. |
| `protocols/ProtocolGuide.md` | Add a short v5 section before the `v3`/`v4-elegant` choice: before choosing `v3` or `v4-elegant`, use v5 only if the work is still placement rather than execution; once execution is clear, route to quick guidance, Arc/RCD framing, `v4-elegant`, or `v3` as appropriate. Include this skip line: "If the next execution path is already clear, skip v5 and choose `v3` or `v4-elegant` directly." |
| `FIRST_PASS_GUIDE.md` | Add one optional mention under protocol selector: v5 is available for uncertain pre-execution placement; it is not the default start for ordinary basin execution. |
| `README.md` | Add one bounded mention in the protocol map or start path only after `protocols/v5` exists: v5 is a promoted experimental placement pocket, not the default protocol. |

Do not update `CONTRIBUTING.md` in the first implementation move. Maintenance
and drift expectations remain captured in `protocols/v5/promotion-evidence.md`
unless later use shows contributor guidance needs a stable policy edit.

Exact insertion text for `protocols/README.md`, under `## Choose a protocol`
before the `v3/` bullet:

```text
- `v5/`
  - promoted experimental one-pass placement, routing, and cultivation pocket
  - use when the next task is not yet execution, but placement: start light,
    notice pressure, pick the smallest adequate route, and leave a returnable
    state without overclaiming
  - not the default protocol and not a replacement for `v3/` or
    `v4-elegant/`
```

Exact insertion text for `protocols/README.md`, under
`## Current recommended path` before the numbered list:

```text
If the work is not yet ready for execution, use `v5/` only as one light
pre-execution placement pass before choosing an execution pocket. If the
execution path is already clear, skip `v5/` and use the staged `v3` ->
`v4-elegant` guidance below.
```

Exact selector insertion for `protocols/README.md`, under
`## Suggested selector` after item 3, renumbering the following items:

```text
4. If the next task is not yet execution but placement, read
   `v5/README.md` or `v5/runner-card.md`; otherwise skip `v5/`.
```

Exact insertion text for `protocols/ProtocolGuide.md`, after
`## Short answer` and before `## Current recommendation`:

```text
## V5 Placement Pocket

Use `v5/` only when the next task is not yet execution, but placement: start
light, notice pressure, pick the smallest adequate route, and leave a
returnable state without overclaiming.

Before choosing `v3` or `v4-elegant`, use `v5` only as one light
pre-execution placement pass if the work is still placement rather than
execution. If the next execution path is already clear, skip `v5` and choose
`v3` or `v4-elegant` directly.

`v5` is not the default protocol and not a replacement for `v3` or
`v4-elegant`.
```

Exact insertion text for `FIRST_PASS_GUIDE.md`, under
`## 2. Use The Protocol Selector` after the first paragraph:

```text
If the selector question is itself unclear, `protocols/v5/` is available as a
promoted experimental placement pocket. Use it only to decide the smallest
adequate route before execution. It is not the default start for ordinary basin
execution.
```

Exact insertion text for root `README.md`, under `## Repository Map` in the
`protocols/` bullet after the existing description:

```text
It also includes `protocols/v5/`, a promoted experimental placement pocket for
uncertain pre-execution work. `v5` is not the default protocol and not a
replacement for `v3` or `v4-elegant`.
```

### 7. Link And Path Check Plan

Before committing a future implementation, run:

```text
rg -n "(/home/|/Users/|file://)" protocols/v5 protocols/README.md protocols/ProtocolGuide.md FIRST_PASS_GUIDE.md README.md
```

Expected result:

```text
no matches
```

Also inspect all new relative links in:

```text
protocols/v5/README.md
protocols/README.md
protocols/ProtocolGuide.md
FIRST_PASS_GUIDE.md
README.md
```

Required path rule:

- no absolute local filesystem paths;
- links from `protocols/v5/` to sibling protocol pockets must use relative
  paths such as `../v3/README.md` and `../v4-elegant/README.md`;
- links from repository-root surfaces must remain repository-relative.

### 7.1 Implementation Checklist

The later implementation move must perform these steps in order:

1. Verify `protocols/v5` does not already exist.
2. Create `protocols/v5/`.
3. Copy the seven candidate files from the source base named in section 3.
4. Apply the exact status and claim-ceiling adaptations in sections 3 and 4.
5. Apply the exact selector/guide insertions in section 6.
6. Run the absolute-path check in section 7.
7. Inspect every new relative link for resolution from its owning file.
8. Verify the closed route enum, closed `next_allowed_action` enum, global
   record floor, timing/no-downgrade rules, and invalid-value rejection match
   the accepted candidate.
9. Verify no extra stable files or selector/guide surfaces were edited.
10. Stop if any implementation stop condition in section 8 is triggered.

### 8. Implementation Stop Conditions

Even if this packet is accepted, the later implementation must stop before
committing if it discovers:

- a required source candidate file is missing;
- a selector diff makes v5 look default or replacement-grade;
- a link/path check fails and cannot be repaired locally;
- stable wording drops the claim ceiling;
- the promoted `runner-card.md` omits action-owner labels before waiting or
  handoff;
- `next_allowed_action`, route enum values, global record-floor fields,
  timing/no-downgrade rules, or invalid-value rejection semantics drift from
  the accepted candidate;
- affected-party, cost-bearer, dissent/refusal, or authority-pressure fields
  are weakened in promoted boundary examples or evidence surfaces;
- implementation expands beyond the seven-file `protocols/v5` inventory and
  four named selector/guide surfaces.

### 9. Future Refinement Position

Maintenance/drift ownership and additional live sessions are not
pre-implementation blockers.

They remain future lifecycle concerns:

- later live sessions may improve examples and runner guidance;
- maintenance drift may justify a later checklist or contributor-policy update;
- ecological/domain review may improve the pasture patch-role artifact, but it
  does not block `protocols/v5` implementation authorization.

### 10. Decision Options

The authorization interpretation for this basin must choose exactly one:

```text
ready_for_protocols_v5_implementation
accepted_after_small_repair
not_ready
```

Decision meanings:

| Decision | Meaning |
| --- | --- |
| `ready_for_protocols_v5_implementation` | A later implementation may create `protocols/v5` and apply the named selector/guide diffs, with no additional basin required before implementation. |
| `accepted_after_small_repair` | The packet direction is accepted, but named repairs must be applied and rechecked before implementation. |
| `not_ready` | Keep v5 in experiment area; do not create `protocols/v5`. |

### 11. Why This Over Alternatives

Why not create `protocols/v5` immediately:

- the remaining blocker is not more design evidence, but final authorization of
  exact diffs;
- creating files before the decision would collapse review and implementation.

Why not run more live sessions first:

- the maintainer/steward decision explicitly says another live session is not a
  pre-implementation blocker;
- further sessions are better treated as post-install refinement evidence.

Why not broaden maintenance policy first:

- maintenance/drift is real but not a blocker for initial promoted experimental
  installation;
- broad policy edits would increase scope beyond the authorization decision.

### 12. Expected Effect On Coherence

At proposal time, this packet was intended to convert the readiness state from:

```text
accepted_for_promotion_planning_but_not_implementation_authorized
```

to either:

```text
ready_for_protocols_v5_implementation
```

or a clearly bounded non-authorization result.

It should prevent the final step from smuggling in new design decisions.

### 13. Expected Effect On Returnability

A later runner should be able to re-enter from this packet and know:

- which files to create;
- which existing files to edit;
- which wording to preserve;
- which checks to run;
- what would still remain future refinement rather than implementation blocker;
- what exact authorization verdict is needed before protocol creation.

### 14. Likely Validation Questions

Seven-role validation should ask:

- basin-engineer: is the exact file/diff package structurally scoped enough?
- conversation-ux: does the selector remain light, ordinary-language, and
  non-defaulting?
- invariant-math: are route/action enums, record floor, timing, and
  no-downgrade invariants protected through promotion?
- field-sociologist: are authority pressure, affected parties, public claim
  ceilings, and non-replacement boundaries preserved?
- operating-viability: can a future implementer apply this without guessing or
  broadening scope?
- learning-facilitator: can a new user find v5 without mistaking it for the
  default path or a heavy intake form?
- minimum-agent-runner: can a low-context agent execute the later
  implementation from this packet safely?

## Validation state

- implementation links:
- positive validation links:
  - `validation-v5-implementation-authorization-packet-basin-engineer.md`
  - `validation-v5-implementation-authorization-packet-conversation-ux.md`
  - `validation-v5-implementation-authorization-packet-invariant-math.md`
  - `validation-v5-implementation-authorization-packet-field-sociologist.md`
  - `validation-v5-implementation-authorization-packet-operating-viability.md`
  - `validation-v5-implementation-authorization-packet-learning-facilitator.md`
  - `validation-v5-implementation-authorization-packet-minimum-agent-runner.md`
- interpretation links:
  - `interpretation-v5-implementation-authorization-packet-seven-role-synthesis-consensus-steward.md`
- contradictory validation links:
- current acceptance state: seven-role validated after repair;
  `ready_for_protocols_v5_implementation`
