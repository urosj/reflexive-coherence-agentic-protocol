# V5 Protocol Pocket

This directory is the installed V5 experimental protocol pocket for placement,
routing, and cultivation before execution. It is not the default protocol, not
a mature safety proof, and not a replacement for V3 or V4-elegant.

**Protocol status:** installed and selectable experimental pocket; not default
**Specification source:** accepted seven-file candidate V3 after the complete
five-lens repair and closure chain
**Claim ceiling:** lightweight placement/routing/cultivation guidance for
uncertain pre-execution work
**Executable status:** bounded record/transition conformance support is
installed under `../../implementation/`; it is not an autonomous router,
event authenticator, safety oracle, or semantic judgment engine
**Not:** default recommendation, final safety proof, public-evidence machinery,
or replacement for `v3` or `v4-elegant`

## Status domains

| Domain | Current state |
| --- | --- |
| Implemented | The optional bounded conformance runtime exists under `../../implementation/`. |
| Installed | This authorized seven-file pocket exists at `protocols/v5/`. |
| Selectable | The repository selector may route genuinely unresolved placement work here. |
| Default | No. Clear execution work should go directly to V3 or V4-elegant. |
| Mature | No. Mature safety, generalized usability, autonomous routing, and independent uptake remain unestablished. |

## What V5 Is

`v5` is a lightweight placement, routing, and cultivation pocket.

It helps a human or agent:

1. start lightly;
2. notice pressure and boundaries;
3. place the work before executing it;
4. choose the smallest adequate route;
5. leave a returnable state;
6. stop, hand off, continue, park, or escalate without inflating the claim.

`v5` does not run Arc, RCD, `v3`, or `v4-elegant` in full by default. It keeps
Arc and RCD visible as attention axes long enough to decide where the next move
belongs.

## Normative Status

These documents specify runner behavior. Their enums, required fields,
precedence, transitions, rejection rules, and boundary examples are normative
for V5 conformance, but they are not executable enforcement.

Human or agent runners must apply judgment to open predicates such as
`pressure`, `enough direction`, `already shaped`, and `placement remains live`.
The bounded implementation at
`../../implementation/specifications/v5-executable-runtime.md` assists with
closed values and transitions. It does not settle those judgment predicates
and is not required for human or agent use of this protocol pocket.

`next_allowed_action` is a continuation guard: it preserves the smallest
currently supported continuation state. It is not a permission engine and
does not by itself authorize an external action, repository write, ownership
transfer, or maintainer decision.

## Entry Order

Start here:

1. `runner-card.md`
2. `route-action-table.md`, only when route choice or transition rules are
   unclear
3. `record-floor.md`, when a returnable record is needed
4. `boundary-examples.md`, when stop, redirect, pressure, high-stakes, hidden
   context, handoff, or claim-integrity behavior is live
5. `promotion-evidence.md`, only for readiness, review, or evidence questions
6. `../../implementation/specifications/v5-executable-runtime.md`, only when
   executable conformance support or its judgment boundary matters

Do not ask the human to fill the files. Use them as runner-side support.

## First Move

Use the guide card first:

```text
Start light.
Check pressure.
Keep taxonomy runner-side unless it helps.
Choose the smallest adequate route.
Read next_allowed_action before asking or adding content.
Ask at most one useful placement question when needed and permitted.
Record the smallest returnable state, including execution_route and action_owner.
Stop or escalate when light guidance is no longer adequate.
```

Default opening:

```text
What should we keep in view, and what needs to move next?
```

If the human already supplied enough direction, do not ask the opening
question. Summarize the visible state and route lightly.

Ordinary pressure can remain compatible with light continuation. Use the named
`pressure_detected` event only when pressure crosses the route-precedence
boundary by threatening refusal or redirect rights, social safety, or claim
integrity. The event records that judgment; the runtime does not authenticate
it.

## Plain Options

Expose only useful options:

- keep this as a quick pulse;
- clarify what appeared;
- clarify what conditions are needed;
- keep both appearance and conditions in view;
- continue from known structure;
- slow down because trust, pressure, or evidence is at stake;
- stop, hand off, or preserve state.

## Route Summary

Choose one active route:

```text
v5_quick_guidance
v5_arc_framing
v5_rcd_placement
v5_two_axis_calibration
v4_elegant_continuation
v3_full_basin
handoff_only
parked
escalation_review
closed
```

Use `v4_elegant_continuation` when shaped work only needs compact
continuation. Use `v3_full_basin` when explicit proposal, validation, and
interpretation machinery is needed.

`shaped work` means the goal, operative boundary, responsible actor, and next
executable step are clear enough that placement is no longer the task.

## Attention Axes

Arc contributes the becoming axis:

```text
What appeared?
What kind of thing is it?
What support or boundary makes it possible?
What can be honestly claimed?
```

RCD contributes the development axis:

```text
What conditions would let this property arise, stabilize, vary, recover,
transfer, and become more native?
```

Use `v5_rcd_placement` when continuity of conditions is unclear. Do not import
the full RCD ledger as the default `v5` surface.

## RCD Placement Mini-Card

When `v5_rcd_placement` is selected, keep this runner-side:

```text
field:
user_position:
condition_aim:
current_support:
missing_condition:
claim_ceiling:
next_cultivation_move:
renewed_attunement_question:
```

Ask at most one placement question at a time. Preserve the human's language
unless a label helps them redirect or understand the next move.

## Claim Ceiling

This specification supports bounded validation of lightweight placement,
routing, and cultivation behavior. The installed pocket can route shaped
execution to `v3` or `v4-elegant`; V5 does not perform either protocol in
full.

It cannot support:

- default recommendation;
- mature safety or usability claims;
- public-evidence readiness;
- replacement claims over Arc, RCD, `v3`, or `v4-elegant`.

## Scaffold and capacity provenance

Scaffolded success may show real supported capacity. Record it as:

```text
real supported capacity
+ visible facilitation dependency
+ open naturalization question
```

Do not dismiss a capacity merely because support is present, and do not call it
native merely because a supported run succeeds. Use `agent_scaffold`,
`support_debt`, and `naturalization_debt` only when those distinctions are
actually live.

## Action authority

V5 may recommend or preserve a next move without owning the consequential
change:

- the human or steward owns consent, refusal, redirect, and closure unless a
  narrower local authority is explicitly recorded;
- the runner may ask, summarize, prepare a handoff, or begin same-runner
  execution only where the current action and owner fields support it;
- a receiver owns a handoff only after explicit acceptance;
- a repository maintainer retains stable-write and admission authority;
- an external system acts only under its own authorization boundary;
- escalation begins review but does not decide the outcome or automatically
  enter V3.

Rejection preserves the prior authority state. A protocol record cannot grant
an actor authority the actor did not otherwise have.

## Executable Support Boundary

The optional installed implementation provides:

- record-shape and enum validation;
- route/action and action/owner compatibility checks;
- state-aware event authorization and declared postconditions;
- authority-preserving rejection;
- reviewed-contract and requirement-trace checks.

It does not determine whether an open predicate is true, choose a route from
natural language, verify a receiver's real authority, persist workflow state,
or replace human/agent interpretation. See
`../../implementation/specifications/v5-executable-runtime.md`.

## Selector Boundary

Stable selector wording:

```text
Use v5 when the next task is not yet execution, but placement: start light,
notice pressure, pick the smallest adequate route, and leave a returnable state
without overclaiming.
```

Operational separation:

- use V5 when the uncertainty is **which route or kind of work should come
  next**;
- use V3 once an unfamiliar, contested, audit-sensitive, or
  proposal/validation-bearing execution problem has been accepted;
- use V4-elegant when execution is already shaped and only compact continuation
  remains;
- if deciding the route itself requires proposal, validation, or interpretation
  machinery, exit V5 to V3 rather than recursively continuing placement.

Do not state that new work should normally start in V5. If the next execution
path is already clear, skip V5 and choose V3 or V4-elegant directly.

V5 may also conclude with `continue_light`, `preserve_only`, `handoff_only`, or
`closed` without entering either execution pocket.

## Temporary de-selection

If post-install use exposes a blocker in identity, boundary behavior,
authority, or claim calibration, the root selector may temporarily de-select
V5. Keep this installed pocket and its evidence history intact, open a bounded
repair basin, revalidate the affected gates, and re-list V5 only through a new
synchronized selector decision. De-selection changes current selectability,
not the historical fact of installation.
