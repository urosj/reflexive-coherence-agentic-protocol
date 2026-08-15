# Implementation

This directory is for turning the protocol from a research prototype into a usable implementation system.

The protocol already has:

- theory grounding
- experimental evidence
- reusable protocol surfaces

What is still missing is an execution layer that reduces manual attention cost while preserving the protocol's communicative and reflexive character.

## Structure

- `specifications/`
  Current implementation gaps, target architecture, and iteration checklists.
- `basins/`
  Implementation-local experiment and refinement basins for building support tooling without polluting `experiments/`.
- `src/`
  Executable implementation code and support scripts.

## Current focus

The current focus is not replacing the protocol with automation.

It is building automation that supports:

- communication
- coordination
- traceability
- returnability
- validation in use

without collapsing the protocol into a rigid workflow engine.

## Current implementation state

The implementation layer now has four practical lines:

- V5 executable runtime support layer
  - installs the independently accepted closed mechanical kernel under
    `implementation/src/`
  - validates records, event authorization, transition postconditions,
    authority-preserving rejection, and reviewed-contract identity
  - leaves route placement, event truth, receiver authority, and other open
    judgments with the human or agent runner
  - supports the installed selectable experimental `protocols/v5/` pocket but
    does not make V5 default, choose routes semantically, authenticate event
    truth, or authorize repository/external action

- `rc-basins-cli v0.2`
  - the preferred structural mutation path for larger multi-agent basin families
  - graph-authoritative structure, support-surface rebuilds, and guided basin upkeep
- `rc-basins-cli v0.3`
  - a bounded dynamic-geometry extension that is now implemented and live-tested
  - explicit root budget
  - parent-child redistribution
  - local conservation validation
  - `show-budget`
  - split mode:
    - basin budgets carry structural commitment and transfer
    - artifact-local `weight` carries local guidance only
  - descendant `v0.3` inheritance by default
  - explicit structured exceptions for `0.1` descendants under `v0.3`
  - split-mode descendant transfer
  - child-ledger seeding and synchronization after real parent-child transfer
- basin visualization utility `v0.2`
  - reads existing basin graph registries without mutating basin content
  - renders animated local HTML inspection surfaces for basin families
  - supports recursive refinement discovery, Context/Growth replay, search,
    filters, status auras, basin ownership regions, and quiet parent-child basin
    hierarchy
  - keeps generated outputs local and ignored by git unless a future explicit
    publishing decision is made

What `v0.3` does not yet include:

- reserves
- sibling transfer
- generic reinforcement
- broader dynamic-geometry widening

So the current implementation result is not a general weighted-agent economy. It is a conservative geometry layer that is now stable enough for guided use, comparative inquiry, and further observation.

The current `v0.3` evidence line now has two main surfaces:

- [basins/2026-04-14-RCBasinsCliV03Shaping/README.md](basins/2026-04-14-RCBasinsCliV03Shaping/README.md)
  - shaping, semantic tightening, implementation repairs, and the development retrospective
- [../experiments/2026-04-15-V03DomainFitBudgetProbe/README.md](../experiments/2026-04-15-V03DomainFitBudgetProbe/README.md)
  - live experiment family with three supported domain examples and a root comparison result

The most important operational result from that experiment line is no longer merely “the commands exist.”
It is that `show-budget` now has live external evidence as a real navigation surface rather than only an internal diagnostic.

The basin visualization line is an inspection aid, not a structural authority.
Its source specification is
[specifications/basin-visualization.md](specifications/basin-visualization.md),
and the utility entry point is documented in
[src/utils/README.md](src/utils/README.md).

## Recommended entry points

- [specifications/v5-executable-runtime.md](specifications/v5-executable-runtime.md)
- [src/v5_runtime.py](src/v5_runtime.py)
- [specifications/rc-basins-cli-v0.2.md](specifications/rc-basins-cli-v0.2.md)
- [specifications/rc-basins-cli-v0.3.md](specifications/rc-basins-cli-v0.3.md)
- [specifications/protocol-lint-v2.md](specifications/protocol-lint-v2.md)
- [specifications/basin-visualization.md](specifications/basin-visualization.md)
- [src/utils/README.md](src/utils/README.md)
- [basins/2026-04-14-RCBasinsCliV03Shaping/README.md](basins/2026-04-14-RCBasinsCliV03Shaping/README.md)

## Layout rule

Implementation work should stay self-contained under `implementation/`.

That means:

- reusable protocol knowledge stays in `protocols/`
- protocol research and field experiments stay in `experiments/`
- implementation-specific probing, validation, and refinement stay in `implementation/basins/`
- executable code stays in `implementation/src/`

Implementation should use `protocols/` as source material, not use `experiments/` as its live artifact basin.
