# RC Basins CLI V0.2

## Purpose

This specification defines the bounded `v0.2` direction for `rc-basins-cli` after the completion of `v0.1`.

The goal of `v0.2` is not to implement dynamic graph intelligence.

The goal is to land the versioning and capability foundation that lets the same CLI grow later without:

- forking into multiple tools
- scattering version flags across ordinary commands
- mixing structural regime negotiation with dynamic weighting semantics too early

## Basis

This specification follows:

- `implementation/specifications/rc-basins-cli-v0.1.md`
- `implementation/basins/2026-03-18-RCBasinsCliV01/`
- `implementation/basins/2026-03-18-RCBasinsCliV02Shaping/`
- `theory/2025-12-GRC-V2.md`
- `theory/2026-01-RC-Distance-v4.md`

## Core decision

`V0.2` should keep one canonical CLI identity:

- `rc-basins-cli`

It should not introduce:

- a second binary
- ordinary per-command `--v0.2` flags as the primary control surface

Instead, `v0.2` should make the basin declare its structural regime.

## Versioning model

The structural regime should be stored in basin-owned metadata.

Candidate fields:

- `schema_version`
- `capabilities`

The CLI should inspect those fields before executing commands.

That means:

- ordinary commands remain stable where possible
- commands can refuse unsupported capability use cleanly
- later dynamic features can be enabled basin-by-basin

## Upgrade model

Changes in structural regime should happen through explicit upgrades.

Candidate command:

- `rc-basins-cli upgrade-basin <path> --to 0.2`

Upgrade behavior should:

- inspect current schema state
- migrate supported metadata fields
- rebuild support surfaces
- refuse unsupported upgrades safely

Ordinary commands should not silently mutate a basin into a new regime.

## How To Use V0.2

`V0.2` is not a second tool and not a global CLI flag.

Use the same CLI:

- `rc-basins-cli`

Enter `v0.2` by upgrading a specific basin family:

1. create or open the basin normally
2. run:
   - `rc-basins-cli upgrade-basin <path> --to 0.2`
3. confirm the basin now shows:
   - `schema_version: 0.2`
   - `capabilities: core-structure, capability-negotiation`

Operationally, that means:

- `v0.1` and `v0.2` use the same ordinary commands
- the basin's own graph, fingerprint, and index declare which structural regime is active
- if a basin has not been explicitly upgraded, treat it as `v0.1`

So the operator model is:

- same CLI
- same command vocabulary
- explicit basin upgrade when `v0.2` capability negotiation is desired
- no per-command version flags

## Relation To V0.3

The first dynamic model now belongs to `v0.3`, not `v0.2`.

That later layer is expected to cover:

- manual budget assignment
- recorded flow events
- accumulated node and edge weights

Interpretation discipline:

- budget is allocated structural attention, not truth
- flow is recorded traversal or use, not asserted importance
- weight is accumulated support or reuse signal, not final value

This keeps the later dynamic layer aligned with the geometric theory without collapsing into rhetorical scoring, while preserving a clean `v0.2` completion boundary.

## Recommended implementation order

### Step 1. Capability foundation

Land:

- basin-declared `schema_version`
- basin-declared `capabilities`
- upgrade command and refusal behavior
- help/documentation updates for capability-aware operation

Current landed slice:

- `artifact-space/graph.json` now carries `metadata.schema_version` and `metadata.capabilities`
- `basin-fingerprint.json` now mirrors that state under `structural_regime`
- `artifact-space/index.md` now surfaces schema version and active capabilities for re-entry
- `rc-basins-cli upgrade-basin <path> --to 0.2` now performs the explicit supported `0.1 -> 0.2` upgrade and rebuilds support surfaces
- `validate-structure` now accepts graph versions `0.1` and `0.2`, with stricter metadata checks for `0.2`
- `implementation/src/rc_basins_graph_schema_v0_2.json` defines the bounded `0.2` graph schema surface

This means the capability-negotiation and upgrade foundation is no longer only a shaping proposal. It is the current implemented entry point into `v0.2`.

### Deferred after v0.2

Do not add dynamic metadata or dynamic commands inside `v0.2`.

Those belong to a later bounded line:

- node-level budgets
- flow-event storage
- reinforced weights
- budget / flow mutation commands

## What v0.2 should not do yet

- no graph-autonomous decision making
- no daemon or queue layer
- no automatic semantic importance inference
- no decay model until reinforcement itself is proven useful
- no protocol-wide mandatory adoption
- no budgets or flows in `v0.2`

## Current acceptance boundary

This specification should be treated as the bounded `v0.2` starting point:

- same CLI
- basin-declared capability state
- explicit upgrades
- dynamic budgets and flows explicitly deferred to `v0.3`

The current local state after the first shaping and implementation move is:

- capability negotiation: landed locally
- explicit `0.1 -> 0.2` upgrade path: landed locally
- budgets and flows: deferred to `v0.3`
- broader multi-family replay: still open

One more boundary is now explicit:

- `v0.2` should not be overread as solving delegated agent obedience to the protocol
- current live evidence says agents may still understand the structural path intellectually while failing to operationalize it during delegation
- that is a PH-4 / current-agent-behavior problem, not a missing `v0.2` feature by itself
