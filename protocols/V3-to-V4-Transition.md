# V3 to V4 Transition

Use this guide when a basin should start in `v3` for safety, then move into `v4-elegant` once the issue field is bounded enough to benefit from compact communication.

This is a handoff guide, not a protocol replacement.

## Purpose

Make the transition from `v3` to `v4-elegant` explicit and repeatable so agents do not improvise the switch differently each time.

## When to start in `v3`

Start in `v3` when any of these are true:

- the basin is contested
- the problem is still being shaped
- multiple competing proposals are likely to stay open
- participants are new to the protocol
- missing maintenance would be costly

## When transition to `v4-elegant` is justified

Move from `v3` to `v4-elegant` only when all of these are true:

- the issue field has become narrow enough to state compactly
- the main disagreement geometry is already visible and recoverable
- the basin no longer needs heavy inline derivation in every new artifact
- support surfaces are being maintained reliably
- the current basin or sub-basin can pass structural checks without errors

Good signals:

- one issue field has survived confronting views
- open proposal count is low and stable
- implementations are now mostly bounded follow-through rather than framing work
- participants can explain the current state briefly without losing why the state exists

Bad signals:

- new top-level tensions are still appearing
- proposal closures still require heavy explanation every time
- support surfaces are stale
- linter errors are still present

## Transition rule

Do not switch protocol pockets silently inside the same chain.

When the regime changes, record it explicitly.

Preferred move:

- keep the original `v3` basin as the shaping basin
- open a nested refinement basin inside the `v3` basin for the bounded `v4-elegant` continuation

Only continue in the same basin if the basin itself is explicitly about protocol comparison or communication-regime experimentation.

Use a sibling basin only when the continuation has become meaningfully separate in topic, audience, or operational purpose.

Do not read this exception as permission to place ordinary refinements beside the parent basin.

## Recommended transition shape

### Option A: Nested refinement basin

This is the default and preferred path.

1. Stop the `v3` basin with an interpretation artifact saying the concern is now bounded enough for compact continuation.
2. Record the current accepted direction, open boundary, and unresolved risks.
3. Open a nested refinement basin inside the `v3` basin using `v4-elegant`.
4. In the new nested basin bootstrap and context-pass record, declare that it is a continuation of the earlier `v3` basin.
5. Carry forward only the compact necessary context:
   - current concern
   - accepted direction
   - open boundary
   - active risks
   - key source artifacts

Parent-basin update required:

- add the child basin path to the parent `artifact-space/index.md`
- update the parent `basin-fingerprint.json` directional summary so it states that continuation moved into the nested basin
- add or update a parent `iteration-N.md` note that records why the child basin was opened

The child basin is not enough by itself. The parent basin must also leave a visible breadcrumb to the nested continuation.

Recommended shape:

```text
experiments/YYYY-MM-DD-ParentV3Basin/
  ...
  refinements/
    YYYY-MM-DD-BoundedContinuationV4Elegant/
      README.md
      bootstrap-a1.md
      basin-fingerprint.json
      artifact-space/
```

Why nesting is preferred:

- it keeps the filesystem aligned with the geometry of the problem
- it makes the bounded continuation visibly part of the same larger basin
- it preserves the parent-child relation without relying only on links inside files

### Option A2: Sibling continuation basin

Use this only when the continuation is no longer best understood as the same basin under a narrower identity.

This is not the normal refinement case.

If the new work is still a child of the same basin, put it under the parent's `refinements/` directory instead of beside the parent.

Examples:

- the continuation now addresses a different audience
- the continuation becomes a reusable reference basin for several parents
- the continuation shifts from conceptual refinement into a distinct case-study or operational domain

### Option B: Same basin, explicit regime shift

Use only when the basin is itself studying protocol behavior.

Required extra record:

- one interpretation artifact declaring the shift from `v3` to `v4-elegant`
- one bootstrap or index update stating that later artifacts follow the compact regime
- one explicit note about why the switch is justified now

## What must be carried across

Whether you open a new basin or shift in place, carry these forward explicitly:

- the stable concern or subject slug
- the most recent accepted direction
- the active open boundary
- the main contradictory or cautionary pressure that still matters
- the source artifacts needed to reconstruct why the current state exists

Do not carry forward:

- full historical relation bookkeeping
- every old validation link
- obsolete proposal branches that no longer shape the live direction

If the continuation is nested, the nested basin should still carry a compact handoff package locally rather than assuming the parent directory alone is enough.

At the same time, do not rely only on the child basin to preserve the relationship. The parent basin should say explicitly that the narrower continuation now lives below it.

## Minimum handoff package

At minimum, the receiving `v4-elegant` basin should be able to re-enter from:

- the new basin `README.md`
- the new basin `bootstrap-a1.md`
- the new basin `basin-fingerprint.json`
- the new basin `artifact-space/context-pass-record.json`
- one `v3` interpretation or implementation artifact that states the mature starting point

If the continuation is nested, the parent `v3` basin should also point clearly to the child refinement basin.

Minimum parent update:

- one line in the parent index
- one directional-summary update in the parent fingerprint
- one parent iteration note or interpretation mentioning the nested handoff

## Structural checks before treating the switch as complete

Before calling the transition complete:

- the new `v4-elegant` basin must pass the current linter without errors
- the `v3` basin must clearly state that the bounded continuation moved into the child refinement basin or named sibling continuation basin
- the receiving basin must explicitly cite the source `v3` basin

## Nested continuation after resolution

Further nesting is allowed when the resolved claim itself becomes the target of renewed pressure.

Examples:

- a nested stress-test basin inside a compact continuation
- a case-study basin inside a bounded resolution basin
- a renewed challenge basin testing whether the resolved claim survives a new domain

The directory hierarchy should reflect conceptual narrowing whenever that narrowing is part of the geometry of the problem, not just a convenience split.

## Rule of thumb

Use `v3` to shape the problem.

Use `v4-elegant` to carry the bounded problem forward with less noise.

If you are unsure whether the problem is bounded enough, stay in `v3`.
