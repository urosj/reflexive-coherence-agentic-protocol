# Protocols

This directory now contains multiple reusable protocol pockets.

Each pocket is a different communication regime built from the same reflexive-coherence direction, but with different tradeoffs around artifact density, maintenance visibility, and pickup cost.

One important result of the current protocol work is that the repository is starting to behave like shared cognitive infrastructure, not only a place to store outputs. Different agents have been able to pick up prior reasoning and continue coherently without private briefing.

## Why This Exists

The shortest philosophical statement is:

- the protocol is an operational implementation of becoming for knowledge work under irreducibility
- read `Protocol-Becoming.md` for the core model

The point of this protocol is not only to produce content.

It is to preserve enough structure around that content that the work remains meaningful, navigable, and continuable after it leaves the head of the current author.

Without that structure, a basin may still contain information, but it stops carrying the field that made the information matter:

- what pressure produced it
- what it depends on
- what challenged it
- what changed over time
- what remains open

That is why the protocol treats content and structure as joint work rather than separate phases.

The content carries the local reasoning.

The structure keeps that reasoning recoverable, comparable, and reusable by later participants.

For larger basin families in multi-agent environments, the preferred structural support path is now:

- `../implementation/src/rc_basins_cli.py`

Use it when:

- multiple agents may mutate the same basin family
- support-surface upkeep is becoming costly
- the basin is large enough that graph-authoritative structure is easier to maintain than manual reconciliation

Current implementation status:

- `v0.2` remains the main structural regime for larger multi-agent basin families
- `v0.3` is now a bounded but implemented dynamic-geometry extension
  - explicit root budget
  - parent-child redistribution
  - local conservation validation
  - `show-budget`
  - split mode:
    - basin budgets carry commitment and transfer
    - artifact-local `weight` carries local guidance only
  - descendant `v0.3` inheritance by default
  - split-mode descendant transfer and child-ledger synchronization
- `v0.3` still defers:
  - reserves
  - sibling transfer
  - generic reinforcement

So the current recommendation is:

- use `v0.2` as the default structural regime
- use `v0.3` when you explicitly need visible activity geometry, parent-child comparison, or stronger returnability guidance and want to stay inside its current boundary

Do not treat it as mandatory for every small basin.

The current live evidence for that recommendation is now stronger than before:

- the shaping line under `../implementation/` has closed the main semantic and tooling gaps
- the live experiment family at `../experiments/2026-04-15-V03DomainFitBudgetProbe/` now contains three supported domain examples
- the root comparison in that family passed locally
- external operator feedback there confirms that `show-budget` changes investigation behavior in practice rather than only decorating the graph

## Choose a protocol

- `v3/`
  - fully explicit, heavier, returnability-first
  - better when the basin is contested, unfamiliar, or needs stronger visible maintenance
- `v4-elegant/`
  - compact-body, support-surface-first
  - better when the basin wants lower artifact noise while still preserving local meaning

Current extension draft:

- `../experiments/drafts/2026-07-02-RCDProtocolV5Scoping/`
  - emerging `v5` placement/routing/cultivation pocket
  - implementation-authorized under an exact packet envelope
  - bootstrapped through existing `v3`/`v4-elegant` protocol practice and the
    Arc/RCD background papers themselves
  - not yet installed as `protocols/v5`
  - not current selector guidance and not a replacement for `v3/` or
    `v4-elegant/`

## Current recommended path

If you do not yet have a strong reason to choose otherwise, use this pattern:

1. start in `v3/`
2. shape the problem until the basin is bounded enough to compress honestly
3. continue in `v4-elegant/` only if compact communication now reduces noise without hiding context

So the current recommendation is not “pick either pocket equally.”

The current recommendation is:

- `v3/` first for shaping
- `v4-elegant/` later for bounded continuation, if justified

The `v5` extension draft should be read as the next protocol-development line:
placement and routing before execution. Until `protocols/v5` exists, do not
use it as the installed selector path. Its development is part of its evidence:
it was shaped with the existing protocol and the papers it is meant to carry,
not through an external design method.

## Suggested selector

1. Read this file.
2. Read `Protocol-Becoming.md` if you want the core philosophy from which the protocol emerges.
3. Read `ProtocolGuide.md` for the shortest practical protocol-choice guidance.
4. Read `V3-to-V4-Transition.md` if you expect to start in `v3` and later compress into `v4-elegant`.
5. Read `Protocol-Experiments.md` if you want experiment-backed protocol tradeoffs before choosing.
6. Read `prototypes/README.md` if you want protocol-facing experiments that are valuable but not promoted as hardening or canonical behavior.
7. Read `Protocol-Hardening.md` if you want the strongest current critique and the next hardening pressures.
8. Read `prompts/README.md` if you want stored operator prompts for guided agent use.
9. If you want maximum explicitness and mature evidence, enter `v3/README.md`.
10. If you want compact communication with bounded externalized maintenance, enter `v4-elegant/README.md`.

Important startup rule:

- do not approach the protocol as post-hoc formatting or validation after writing is already done
- these surfaces exist as in-process infrastructure for keeping growing basins recoverable while you work
- if your default habit is “write first, regularize later,” stop and read the start guide before opening the first artifact chain
- when you create a new basin, use the protocol pocket templates directly
- do not improvise the initial file shapes from memory or from older basins
- if you are having trouble keeping the basin structurally complete, assume the support you need probably already exists in the start guide before inventing a new local workaround
- artifact files belong under `artifact-space/`; do not hand-place proposal, implementation, validation, or interpretation files at the basin root
- record iteration notes consistently when structural moves happen; do not let the basin drift through unrecorded setup changes
- if you are using `rc-basins-cli` for a basin family, prefer CLI mutation over manual structural edits so graph, index, and fingerprint stay aligned

Preferred large-basin rule:

- for multi-agent work on larger projects, prefer `rc-basins-cli` as the structural interaction layer
- keep markdown as the semantic layer and the CLI as the structural mutation layer
- for small or simple basins, manual protocol use is still acceptable and often simpler

## Comparison surface

- `ProtocolGuide.md`
  - compact protocol-choice guidance
  - use this when you want a quick answer on which pocket to choose
- `Protocol-Becoming.md`
  - core philosophical model: the protocol as cultivation of becoming in knowledge work
  - use this when you need to understand why the protocol has proposal, validation, implementation, interpretation, refinement, and retrospective surfaces
- `Protocol-Experiments.md`
  - experiment-backed comparison of `v3` and `v4-elegant`
  - use this when protocol choice depends on your priorities rather than only on pocket descriptions
- `V3-to-V4-Transition.md`
  - operational handoff guide from `v3` to `v4-elegant`
  - use this when the intended pattern is: shape in `v3`, then continue compactly in a nested `v4-elegant` refinement basin
- `Protocol-Hardening.md`
  - strongest current critique of the protocol and next hardening pressures
  - use this when the protocol already feels coherent but you want to know where it can still create false confidence or bureaucratic drag
  - versioned records now live under `hardening/`
- `prototypes/README.md`
  - protocol-facing prototypes that are useful evidence but not promoted protocol rules, pockets, or hardening records
  - use this when an experiment should remain visible to protocol development without being misclassified as `PH-*`
- `prompts/README.md`
  - stored operator prompts for guided agent use
  - use this when agents need stronger behavioral framing than a bare start-guide reference provides
- `../experiments/drafts/2026-07-02-RCDProtocolV5Scoping/README.md`
  - current `v5` extension draft and implementation-authorization trail
  - use this to inspect the next protocol-development line, not as installed
    selector guidance

## PH-3 hardening mode

`PH-3` is now promotion-grade as a hardening lens.

Use it when the basin is:

- contested
- prone to premature closure
- making structural claims
- likely to benefit from explicit axis coverage rather than only more argument volume

Primary record:

- `hardening/2026-03-12-PH-3-orthogonal-structural-pressure.md`

Operationally:

- in `v3`, treat PH-3 as the default hardening mode for difficult basins
- in `v4-elegant`, carry it compactly by naming tested axes, untested axes, and any major structural mismatch without importing the full heavier shape

## PH-2 returnability mode

`PH-2` remains `Active`, but it now has a stable operational result.

Use it when the basin is explicitly about:

- re-entry quality
- compressed recovery surfaces
- structural portability into a new domain
- outsider readability
- minimal surface requirements for pickup

Primary record:

- `hardening/2026-03-12-PH-2-returnability-infrastructure.md`

Operationally:

- in `v3`, activate PH-2 when the basin is testing whether another participant can recover or transfer a field from bounded surfaces rather than from the full tree
- in `v4-elegant`, carry it compactly by naming the source surface, the target returnability claim or grade, and whether the result passed, failed, or exposed surface insufficiency

Current stable PH-2 lower bound:

- one compressed surface
- all five PH-3 axis names
- one operational definition for each

## Evidence basis

- `v3/` is the heavier explicit protocol built from the early protocol basins and implementation work.
- `v4-elegant/` is the compact communication fork derived from:
  - `../experiments/2026-03-12-CommunicationElegance/`
  - `../experiments/2026-03-12-CommunicationEleganceLiveProbe/`
  - `../experiments/2026-03-12-CommunicationEleganceStressProbe/`

## Compatibility note

Historical basin references were migrated to `v3/`.

This root directory is now only the selector surface. New protocol entry should happen through the subdirectories above.
