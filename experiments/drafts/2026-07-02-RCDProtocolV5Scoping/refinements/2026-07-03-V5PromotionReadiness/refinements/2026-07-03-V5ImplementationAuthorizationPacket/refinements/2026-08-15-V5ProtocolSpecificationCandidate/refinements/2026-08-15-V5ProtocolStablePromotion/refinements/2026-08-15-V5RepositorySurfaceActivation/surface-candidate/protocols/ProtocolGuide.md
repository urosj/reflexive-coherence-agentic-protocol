# Protocol Guide

Use this file when you want the shortest practical guidance for choosing a protocol pocket.

If you want the fuller experiment-backed reasoning behind these recommendations, read `Protocol-Experiments.md`.

If you want the core philosophy behind the protocol rather than pocket-selection guidance, read `Protocol-Becoming.md`.

## Short answer

V5 is a placement layer; V3 and V4-elegant are execution regimes.

- choose `v5` when deciding the kind of continuation, pressure response,
  cultivation condition, or smallest next move is itself the live task;
- choose `v3` when accepted execution needs explicit shaping, validation,
  auditability, or a larger safety margin;
- choose `v4-elegant` when execution is already narrow enough to stay compact.

V5 is optional, experimental, and not the default. It may end in light
continuation, preservation, handoff, or closure without entering V3 or V4.

## Current recommendation

Treat the current guidance as layered rather than as three equal starting
options:

1. If placement is unresolved, use `v5` lightly.
2. If the execution regime is already clear, skip V5.
3. Use `v3` for explicit execution shaping.
4. Use `v4-elegant` directly for already-bounded execution, or later when V3
   has bounded the issue enough that compression lowers noise without lowering
   returnability.
5. For V3-to-V4 movement, default to a nested refinement basin; use a sibling
   only when the transition guide says the continuation is no longer best
   understood as a child.

The installed V5 pocket is at `v5/README.md`; its historical derivation and
promotion record remains under
`../experiments/drafts/2026-07-02-RCDProtocolV5Scoping/README.md`.

## Structural support recommendation

Independent of pocket choice:

- for small basins, manual protocol use is still fine
- for larger basin families in multi-agent environments, prefer `../implementation/src/rc_basins_cli.py`

Why:

- it keeps graph, index, and fingerprint mutations synchronized
- it reduces support-surface drift
- it now has enough local evidence to act as the preferred structural support path for larger projects

Current boundary:

- preferred for larger multi-agent basin families
- optional for small or simple basins
- not yet a mandatory protocol requirement

## PH-3 activation

Independent of pocket choice, activate `PH-3` when:

- the basin is contested or slippery
- the claim is structural rather than merely local
- premature closure is a real risk
- you need to know which dimensions were actually tested rather than only who argued

Primary record:

- `hardening/2026-03-12-PH-3-orthogonal-structural-pressure.md`

Practical rule:

- `v3` + PH-3 is the normal starting combination for hard basins
- `v4-elegant` should only carry the compact PH-3 traces that remain necessary after narrowing

## PH-2 activation

Independent of pocket choice, activate `PH-2` when:

- the basin is explicitly testing re-entry rather than only reasoning quality
- compressed-source recovery or minimal-surface sufficiency is part of the task
- the goal is to check whether a field transfers into a new domain without full-tree access
- outsider readability or pickup grade is part of the success condition

Primary record:

- `hardening/2026-03-12-PH-2-returnability-infrastructure.md`

Practical rule:

- use `v3` when the returnability claim itself is under pressure and needs explicit chain-level tracking
- let `v4-elegant` carry only the compact PH-2 traces when the basin is already bounded and the main need is a lighter record of source surface, target grade, and result

## Choose `v5` when

- the uncertainty is placement rather than accepted execution;
- pressure, authority, hidden context, or cultivation conditions may change
  the smallest adequate route;
- a light continuation, preserve, handoff, or stop outcome may be sufficient.

Skip V5 when the execution route is already clear. A V5
`next_allowed_action` is a continuation guard, not permission for an external
action or repository write.

## Choose `v3` when

- the basin is contested
- the accepted execution problem still needs explicit shaping
- disagreement needs to remain highly visible in-body
- participants are weaker agents or new to the protocol
- missing maintenance would be costly

## Choose `v4-elegant` when

- the issue field is already narrow enough to stay coherent while compact
- lower artifact noise matters
- participants can keep support surfaces synchronized
- you want faster scanning and re-entry without losing the local move

## Rule of thumb

If you are unsure what kind of continuation belongs, start lightly in V5. If
placement is settled but execution conditions remain uncertain, use V3.

Move to `v4-elegant` when the basin is bounded enough that compact communication reduces noise more than it reduces safety.

If you expect to do that on purpose, read `V3-to-V4-Transition.md`.

## Why this guidance exists

The current recommendation comes from observed protocol runs, not only from design intent.

Most importantly:

- an earlier `v4-elegant` comparison basin failed structurally because compactness was over-read as permission to omit structure
- after tightening `v4-elegant` instructions, a later comparison basin reached the same substantive answer as `v3`
- the result was not “same protocol, different style”; it was “same answer, different robustness profile”
- the current evidence therefore favors a staged `v3 -> v4-elegant` operating pattern

## Next read

- selector and protocol pockets: `README.md`
- core philosophy: `Protocol-Becoming.md`
- fuller evidence and tradeoffs: `Protocol-Experiments.md`
- operational handoff from heavy to compact: `V3-to-V4-Transition.md`
- structural CLI support for large basin families: `../implementation/specifications/rc-basins-cli-v0.1.md`
- experimental placement layer: `v5/README.md`
- heavy explicit protocol: `v3/README.md`
- compact communication protocol: `v4-elegant/README.md`
