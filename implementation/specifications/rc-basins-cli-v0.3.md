# RC Basins CLI V0.3

## Purpose

This specification defines the bounded `v0.3` dynamic-geometry line for `rc-basins-cli`.

The goal is not to land a full flow economy or an autonomous reinforcement field.

The goal is to land bounded local-conservation slices that match the validated `v0.3` boundary:

- explicit local root budget
- parent-child redistribution only
- either basin-local artifact allocation or basin-local artifact weighting
- accumulated edge history kept distinct from present balance
- no reserves in the first landed slice
- no agent-owned budget semantics

## Basis

This specification follows:

- `implementation/specifications/rc-basins-cli-v0.2.md`
- `implementation/basins/2026-04-14-RCBasinsCliV03Shaping/`
- `implementation/basins/2026-04-14-RCBasinsCliV03Shaping/artifact-space/proposal-budget-reserve-flow-geometry-qingxu-qingxu.md`
- `implementation/basins/2026-04-14-RCBasinsCliV03Shaping/artifact-space/interpretation-v0-3-multi-agent-evaluation-synthesis-qingxu-qingxu.md`

## Core decision

`v0.3` should still use the same CLI:

- `rc-basins-cli`

The new layer should be capability-gated and explicit:

- upgrade the basin to `0.3`
- initialize a local budget ledger
- mutate that ledger only through bounded budget commands

The `v0.3` line is intentionally local.
It validates conservation within one basin graph before attempting richer cross-family synchronization.

Two bounded ledger modes now exist:

- `0.3-first-slice`
  - basin budgets plus artifact budget allocation
- `0.3-basin-budget-artifact-weight`
  - basin budgets plus local artifact weights

## Refinement regime rule

When a basin tree is already using `v0.3`, descendant refinement basins now inherit `v0.3` by default.

This is intentional:

- `v0.3` is not only a local option on one basin
- it is also a subtree commitment when the tree is being used for visible activity geometry or returnability-guided replay

So under a `v0.3` parent:

- normal child path:
  - child basin is also `v0.3`
- lightweight child path:
  - only allowed as an explicit exception
  - must carry one of these structured reasons:
    - `semantic-narrowing-only`
    - `temporary-design-scratchpad`
    - `historical-record-only`
    - `non-ledger-sidecar`

## When to use `v0.3`

Use `v0.3` when you explicitly need a bounded dynamic-geometry layer on top of normal basin structure.

Good fit:

- you want to track a conserved root budget inside one basin family
- you want parent-child redistribution only
- you want basin-local artifact allocation recorded explicitly
- you want one read surface for current ledger state
- you want to stay inside the current anti-currency boundary

Do not use `v0.3` when:

- plain `v0.2` structure is already enough
- you need sibling transfer
- you need reserves
- you need generic reinforcement or ranking behavior
- you need a general weighted graph model rather than a conservative budget layer

Practical rule:

- default to `v0.2`
- move to `v0.3` only when explicit local conservation and budget-state visibility are part of the actual problem

## Implemented regime

`v0.3` adds:

- graph version `0.3`
- capability `dynamic-geometry`
- metadata block `metadata.dynamic_geometry`
- optional node-level `budget` fields for basin nodes and for artifact nodes only in `0.3-first-slice`
- node-level artifact `weight` fields in `0.3-basin-budget-artifact-weight`
- explicit transfer fields on `refines` edges:
  - `current_budget_transfer`
  - `accumulated_budget_transfer`
  - `transfer_count`

The first-slice metadata contract is:

- `ledger_version: 0.3-first-slice`
- `reserves_enabled: false`
- `artifact_allocation_mode: subtract-from-basin-balance`

The split-mode metadata contract is:

- `ledger_version: 0.3-basin-budget-artifact-weight`
- `reserves_enabled: false`
- `artifact_allocation_mode: artifact-weight-guidance`
- `artifact_weight_mode: basin-local-guidance`

## Command surface

The `v0.3` line now exposes these bounded commands.

### 1. Upgrade to `0.3`

Use:

- `rc-basins-cli upgrade-basin <path> --to 0.3`

This:

- upgrades graph metadata and capabilities
- initializes `dynamic_geometry` metadata
- adds zero budgets to tracked nodes
- adds zero transfer fields to existing `refines` edges

### 2. Initialize local root budget

Use:

- `rc-basins-cli init-budget <path> <amount>`

This:

- sets the local root basin node budget
- sets `metadata.dynamic_geometry.initial_budget`
- refuses to run if the local ledger is already initialized

### 3. Adopt artifact-weight split mode

Use:

- `rc-basins-cli adopt-artifact-weight-split <path>`

This:

- switches an existing `0.3` basin into the split ledger mode
- keeps basin budgets as the conserved quantity
- removes artifact-local `budget` fields and uses explicit local `weight` instead
- initializes every existing artifact node with `weight: 0.0` if no explicit local weight has been set yet
- refuses to run if artifact node budgets are non-zero

### 4. Allocate budget to an artifact

Use:

- `rc-basins-cli allocate-budget <path> <node-id> <amount>`

This:

- decreases the local root basin budget
- increases the selected artifact node budget
- records allocation provenance on the artifact node

The first slice supports only local artifact nodes:

- proposal
- implementation
- validation
- interpretation
- artifact

This command is only valid in `0.3-first-slice`.

### 5. Set artifact weight in split mode

Use:

- `rc-basins-cli set-artifact-weight <path> <node-id> <amount>`

This:

- sets a non-negative local artifact `weight`
- records weight-update provenance on the artifact node
- treats the value as basin-local exploratory guidance only

It does not mean:

- truth
- merit
- consensus
- cross-basin value

### 6. Normalize current artifact weights

Use:

- `rc-basins-cli normalize-artifact-weights <path>`

This:

- normalizes current non-negative artifact weights proportionally
- leaves all weights at `0` if the current total is `0`
- does not create a separate closure state or lifecycle phase
- preserves zero-weight artifacts as present in the normalized view

### 7. Transfer budget between local root and child basin

Use:

- `rc-basins-cli transfer-budget <path> <source-basin-node-id> <target-basin-node-id> <amount>`

This bounded transfer only allows:

- local root basin `<->` child basin node

It does not allow:

- sibling transfer
- multi-hop transfer
- reserve movement

On the parent-child `refines` edge, the command updates:

- `current_budget_transfer`
- `accumulated_budget_transfer`
- `transfer_count`
- `weight` (defaults to accumulated transfer if no explicit divergence is already present; when divergent, read it as an edge-local budget trace)

This command is valid in both landed `v0.3` ledger modes:

- `0.3-first-slice`
- `0.3-basin-budget-artifact-weight`

When the child basin is itself a `0.3` basin, this command also synchronizes the child's local ledger:

- inbound root->child transfer:
  - seeds the child ledger if `initial_budget` is absent
  - otherwise adds the amount to child `initial_budget` and child root balance
- outbound child->root transfer:
  - subtracts the amount from child `initial_budget` and child root balance
  - fails if the child root balance cannot cover the pull

This does not:

- restore artifact budgets in split mode
- drain child descendants implicitly
- widen into sibling or reserve transfer

### 8. Show current local budget state

Use:

- `rc-basins-cli show-budget <path>`

This:

- prints the current local ledger state from one read-only surface
- shows:
  - initial budget
  - current root basin budget
  - either non-zero artifact allocations or the current artifact weight surface
  - non-zero child basin balances
  - tracked total and whether it is conserved
  - current and accumulated edge transfer history
- marks an edge as `diverged` when `weight != accumulated_budget_transfer`
- treats displayed `weight` as an edge-local budget trace, not as rank, merit, or reinforcement policy

### 9. Add a refinement under `v0.3`

Use:

- `rc-basins-cli add-refinement <parent> <child-name>`

Optional explicit control:

- `--regime {inherit,0.1,0.3}`
- `--regime-exception-reason <structured-label>`

Current rule:

- default is `inherit`
- under a `0.3` parent, inherited child regime is therefore `0.3`
- explicit `0.1` under a `0.3` parent requires `--regime-exception-reason`

The child records:

- parent regime
- child regime
- selection mode
- any exception reason

## Short user guide

This is the smallest normal `v0.3` operator sequence for `0.3-first-slice`.

Assume:

- the basin already exists
- the basin has at least one artifact node
- the basin may already have one child refinement basin

### 1. Upgrade the basin

```bash
python3 implementation/src/rc_basins_cli.py upgrade-basin <basin-path> --to 0.3
```

Use this when you want to turn an existing structural basin into a bounded dynamic-geometry basin.

### 2. Initialize the root budget

```bash
python3 implementation/src/rc_basins_cli.py init-budget <basin-path> 10
```

This creates the local ledger and places the full starting budget on the root basin node.

### 3. Find the node ids you want to use

Read one of:

- `artifact-space/index.md`
- `artifact-space/graph.json`

Typical node ids look like:

- `proposal:proposal-budget-reserve-flow-geometry-qingxu-qingxu`
- `implementation:implementation-first-slice-local-conservation-qingxu`
- `basin:2026-04-14-V03SupportAndExpressiveness`

### 4. Allocate part of the root budget to an artifact

```bash
python3 implementation/src/rc_basins_cli.py allocate-budget <basin-path> \
  implementation:implementation-first-slice-local-conservation-qingxu 3.5
```

This reduces the root basin balance and records `3.5` on the target artifact node.

### 5. Transfer budget from the root basin to a child basin

```bash
python3 implementation/src/rc_basins_cli.py transfer-budget <basin-path> \
  basin:2026-04-14-RCBasinsCliV03Shaping \
  basin:2026-04-14-V03SupportAndExpressiveness \
  4
```

This:

- decreases the root basin budget
- increases the child basin node budget
- updates the parent-child `refines` edge with:
  - `current_budget_transfer`
  - `accumulated_budget_transfer`
  - `transfer_count`

If the child basin is also a `0.3` basin, it now also:

- seeds the child ledger on first inbound transfer
- adds to the child ledger on later inbound transfer
- reduces the child ledger on pull, but only when the child root balance can cover it

### 6. Inspect the ledger from one surface

```bash
python3 implementation/src/rc_basins_cli.py show-budget <basin-path>
```

You should now see:

- initial budget
- current root basin balance
- non-zero artifact allocations
- non-zero child basin balances
- tracked total
- conservation status
- edge transfer history

### 7. Validate the structure

```bash
python3 implementation/src/rc_basins_cli.py validate-structure <basin-path> --validate-all
```

This should stay clean after each meaningful budget mutation.

### Example state

If you start with `10`, allocate `3.5` to one artifact, and transfer `4` to one child basin, the local state should read approximately like this:

- root basin: `2.5`
- artifact allocation total: `3.5`
- child basin total: `4.0`
- tracked total: `10.0`

So local conservation still holds:

- `initial_budget == tracked_total`

## Split-mode operator sequence

Use this when you want conserved basin budgets but artifact-local guidance weights instead of artifact-local budgets. In this mode every artifact should carry an explicit local `weight`, including `0.0` for inactive-but-present artifacts.

### 1. Upgrade and initialize

```bash
python3 implementation/src/rc_basins_cli.py upgrade-basin <basin-path> --to 0.3
python3 implementation/src/rc_basins_cli.py adopt-artifact-weight-split <basin-path>
python3 implementation/src/rc_basins_cli.py init-budget <basin-path> 10
```

### 2. Set local artifact weights

```bash
python3 implementation/src/rc_basins_cli.py set-artifact-weight <basin-path> \
  proposal:proposal-first-qingxu 4

python3 implementation/src/rc_basins_cli.py set-artifact-weight <basin-path> \
  validation:validation-second-smith 1
```

### 3. Normalize when you want a partition view

```bash
python3 implementation/src/rc_basins_cli.py normalize-artifact-weights <basin-path>
```

After this example, the two artifacts normalize to:

- `0.8`
- `0.2`

### 4. Inspect the combined surface

```bash
python3 implementation/src/rc_basins_cli.py show-budget <basin-path>
```

You should now see:

- conserved basin budget state
- child basin budget state
- artifact weight surface
- tracked total based on basin budgets only

You can also transfer basin budget to a child basin in split mode:

```bash
python3 implementation/src/rc_basins_cli.py transfer-budget <basin-path> \
  basin:<root-basin-id> \
  basin:<child-basin-id> \
  3
```

This changes basin commitment only. It does not mutate artifact weights.
When the child basin is also `0.3`, it also seeds or adjusts the child basin's local ledger. Artifact weights still remain unchanged.

## Conservation model

This candidate validates only local conservation:

- `initial_budget == sum(tracked node budgets in the local graph)`

Tracked nodes depend on the ledger mode.

In `0.3-first-slice`:

- basin nodes
- artifact nodes

In `0.3-basin-budget-artifact-weight`:

- basin nodes only

Artifact nodes in split mode should not carry `budget` at all.
They should carry only:

- local `weight`
- weight update provenance

This means:

- local root balance
- child basin balances represented in the local graph
- artifact allocations represented in the local graph when the ledger is `0.3-first-slice`

must remain conserved together.

Artifact weights in split mode are not part of the conserved budget total.

## Edge semantics in the support-and-expressiveness slice

The first landed slice used:

- `weight = accumulated_budget_transfer`

as a compressed edge signal.

The support-and-expressiveness continuation relaxes that equality.

The bounded rule becomes:

- `accumulated_budget_transfer` remains the immutable historical transfer volume
- `current_budget_transfer` remains the currently transferred amount on the parent-child edge
- `weight` remains optional, non-negative, and defaults to accumulated transfer when the edge is first created or first updated through transfer
- when `weight` diverges, it should be read as an `edge-local budget trace`
- later transfer operations must preserve any explicit divergence already present on `weight`

In this slice, `edge-local budget trace` means:

- still in the budget family, not a normalized coefficient
- local to the edge, not to an agent
- trace-like, not current balance
- descriptive, not allocative

It must not be read as:

- reward
- merit
- ranking
- allocation target
- reinforcement policy

This keeps the current slice additive:

- no reinforcement commands are introduced
- no extra dynamic policy is introduced
- historical transfer volume and edge-local budget trace are no longer forced to collapse into one field

## What this candidate explicitly does not do

- no reserves
- no decay
- no generic reinforcement command
- no automatic cross-basin synchronization of child graph budgets
- no agent reward or status fields
- no sibling redistribution
- no inflationary budget creation

These remain later questions, not part of the first landed slice.

## Validation behavior

`validate-structure` should reject:

- invalid `0.3` metadata or missing `dynamic-geometry` capability
- negative node budgets
- any artifact node budget field in artifact-weight split mode
- missing artifact node weights in artifact-weight split mode
- negative artifact weights in artifact-weight split mode
- invalid transfer fields on `refines` edges
- negative `refines.weight`
- local conservation failure

## Intended value

The point of this first implementation candidate is not to prove the full theory.

The point is to make the validated `v0.3` boundary executable enough that later basin work can test:

- whether local budgeted structure improves geometry preservation
- whether accumulated edge history improves returnability
- whether the anti-currency boundary remains legible in practice

## Current boundary

Treat this as:

- a bounded first implementation candidate

not:

- a complete dynamic Reflexive Coherence runtime
