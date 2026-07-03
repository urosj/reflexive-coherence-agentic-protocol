# Protocol Guide

Use this file when you want the shortest practical guidance for choosing a protocol pocket.

If you want the fuller experiment-backed reasoning behind these recommendations, read `Protocol-Experiments.md`.

If you want the core philosophy behind the protocol rather than pocket-selection guidance, read `Protocol-Becoming.md`.

## Short answer

The substantive answers can match across protocols.

The important difference is communication regime and safety margin:

- `v3` is the safer first pass for contested, unfamiliar, or higher-stakes work
- `v4-elegant` can carry the same answer when the basin is narrow enough to stay compact

Both pockets implement the same deeper movement: orient, observe, classify, probe, withdraw support, naturalize when possible, and integrate. The file shapes are the operational form of that becoming loop.

## Current recommendation

Treat the current repository guidance as a staged path, not as two equal starting options:

1. start in `v3`
2. shape the issue until the basin is bounded enough
3. move to `v4-elegant` only when compact continuation lowers noise without lowering returnability
4. default to a nested refinement basin of the original `v3` basin
5. only use a sibling continuation when the transition guide explicitly says the continuation is no longer best understood as a child of the original basin

If you are choosing under uncertainty, this is the best current default.

## Current Extension Draft

The current `v5` extension draft lives at:

- `../experiments/drafts/2026-07-02-RCDProtocolV5Scoping/README.md`

It frames `v5` as a lightweight placement, routing, and cultivation pocket for
work that is not yet ready for execution. Its current verdict is
`ready_for_protocols_v5_implementation`, but `protocols/v5` is not installed
yet.

It is a reflexive bootstrap: the draft was developed through the existing
`v3`/`v4-elegant` protocol machinery and the Arc/RCD background papers that it
incorporates, not through an external design method.

Until that implementation exists, use this guide's installed selector path:
`v3` for shaping and contested work, then `v4-elegant` for bounded compact
continuation when justified.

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

## Choose `v3` when

- the basin is contested
- the problem is still being shaped
- disagreement needs to remain highly visible in-body
- participants are weaker agents or new to the protocol
- missing maintenance would be costly

## Choose `v4-elegant` when

- the issue field is already narrow enough to stay coherent while compact
- lower artifact noise matters
- participants can keep support surfaces synchronized
- you want faster scanning and re-entry without losing the local move

## Rule of thumb

If you are unsure, start in `v3`.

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
- heavy explicit protocol: `v3/README.md`
- compact communication protocol: `v4-elegant/README.md`
