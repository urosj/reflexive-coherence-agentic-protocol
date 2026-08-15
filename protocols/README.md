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

## Choose a layer

V5 and V3/V4 do not occupy the same coordinate:

- `v5/` is an installed and selectable **experimental placement layer**;
  - use it when the uncertainty is what kind of continuation belongs, how
    pressure or cultivation affects placement, or the smallest adequate next
    move;
  - it may continue lightly, preserve, hand off, or close without entering an
    execution pocket;
- `v3/` and `v4-elegant/` are installed **execution regimes**;
  - use `v3/` when accepted execution is contested, unfamiliar,
    audit-sensitive, or needs stronger visible shaping and maintenance;
  - use `v4-elegant/` when execution is already bounded enough to remain
    coherent while compact.

V5 is not a flat third peer beside V3 and V4-elegant. If the execution route is
already clear, skip V5.

## Current V5 status

| Status domain | Current state |
| --- | --- |
| Implemented | Yes: the bounded conformance runtime is installed under `../implementation/`. |
| Installed | Yes: the authorized seven-file pocket exists at `v5/`. |
| Selectable | Yes: the experimental placement layer may be chosen under the selector below. |
| Default | No: new work does not normally have to begin in V5. |
| Mature | No: mature safety, generalized usability, autonomous routing, and independent uptake are not established. |

The [V5 scoping lineage](../experiments/drafts/2026-07-02-RCDProtocolV5Scoping/README.md)
remains the historical derivation and promotion record. Earlier status
statements there remain accurate for their point in the process.

## Current recommended path

Use this layered pattern:

1. If route, pressure, cultivation conditions, or the smallest next move are
   genuinely unresolved, use `v5/` for placement.
2. If execution is accepted and needs explicit shaping, validation, or
   auditability, use `v3/`.
3. If execution is already shaped and bounded, use `v4-elegant/` directly.
4. If V3 later bounds the field enough to compress honestly, continue in
   V4-elegant under `V3-to-V4-Transition.md`.

V5 may terminate at placement. Its `next_allowed_action` records the smallest
supported continuation state; it does not grant operational permission,
transfer ownership, or authorize repository or external action.

## Suggested selector

1. Read this file.
2. If placement is unresolved, read `v5/README.md`, then
   `v5/runner-card.md` for one bounded first move.
3. If execution is already the task, choose `v3/README.md` for explicit
   shaping or `v4-elegant/README.md` for already-bounded continuation.
4. Read `ProtocolGuide.md` for the shortest practical version of this choice.
5. Read `V3-to-V4-Transition.md` when an explicit V3 field has become compact
   enough to continue in V4-elegant.
6. Read `Protocol-Becoming.md` for the core philosophy.
7. Read `Protocol-Experiments.md` for experiment-backed V3/V4 tradeoffs.
8. Read `Protocol-Hardening.md` for the strongest current critique and next
   hardening pressures.
9. Read `prototypes/README.md` for valuable experiments that are not canonical
   protocol behavior.
10. Read `prompts/README.md` for stored operator prompts.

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
- `v5/README.md`
  - installed experimental placement/routing/cultivation pocket
  - use this when choosing the kind of continuation is the task; do not treat
    it as a third execution regime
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
  - historical V5 scoping, evidence, specification, implementation, and
    promotion lineage
  - use this for provenance; use `v5/` and this selector for current behavior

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
- `v5/` is the experimental placement pocket derived and pressure-tested under
  `../experiments/drafts/2026-07-02-RCDProtocolV5Scoping/`; its installation and
  selector entry add conformance and integration evidence, not maturity or
  independent-use evidence.

## Temporary de-selection and re-entry

If post-install use exposes a blocker in V5 identity, boundary behavior,
authority, or claim calibration:

1. mark V5 temporarily de-selected on this selector and its fingerprint;
2. keep `v5/` and the historical evidence lineage intact;
3. open a bounded repair basin and state the blocking evidence;
4. revalidate the repaired bytes under the affected gates;
5. re-list V5 only through another synchronized selector decision.

Temporary de-selection changes selectability, not the fact of historical
installation. V3 and V4-elegant remain directly available throughout.

## Compatibility note

Historical basin references were migrated to `v3/`.

This root directory is now only the selector surface. New protocol entry should happen through the subdirectories above.
