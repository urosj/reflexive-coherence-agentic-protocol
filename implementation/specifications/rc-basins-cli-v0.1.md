# RC Basins CLI V0.1

## Purpose

This specification defines the first implementation iteration for graph-authoritative basin structure support.

The goal is not to automate reasoning.

The goal is to reduce the maintenance burden of large basins by separating:

- local semantic meaning, which remains in markdown
- global structural coordination, which moves into a graph registry managed by a CLI

This specification is the implementation follow-up to the graph-structure probe line under:

- `experiments/2026-03-18-GraphStructureProtocolProbe/`
- `experiments/2026-03-18-GraphStructureProtocolProbe/refinements/2026-03-18-GraphStructureImplementationExample/`
- `experiments/2026-03-18-GraphStructureProtocolProbe/refinements/2026-03-18-GraphStructureToolingDecision/`

It also uses the prototype direction captured in:

- `implementation/prototypes/graph-cli-prototype/agentic-basin-cli.md`
- `implementation/prototypes/graph-cli-prototype/agentic-cli-quick-reference.md`
- `implementation/prototypes/graph-cli-prototype/query-patterns.md`

The current decision boundary is:

- build a bounded structural CLI first
- treat optional agentic/operator affordances as a later layer on top

## Operator note

`Rc-basins-cli` helps most when it is used during basin construction.

It is not primarily a post-hoc cleanup tool for semantic work that has already been drafted outside the structural workflow.

If an agent writes first and tries to regularize structure later, the CLI can still help with registration and rebuild, but that workflow is outside the tool's strongest fit and will often feel more friction-heavy than a basin that stayed structurally synchronized from the start.

## Position in the implementation plan

This specification sits under:

- `implementation/specifications/protocol-implementation-gap-and-plan.md`
- `implementation/specifications/implementation-iteration-checklist.md`

It addresses three implementation gaps together:

- enforcement gap
- communication-support gap
- pickup gap, indirectly

The enforcement gap is primary.

The reason is simple:

- the protocol already has enough structural knowledge
- large basins are now failing on upkeep cost more than on missing concepts
- the graph-structure probe showed that manual support-surface management is the next limiting cost

## Current verdict

The repository now has enough evidence to justify a structural tooling prototype.

The bounded `v0.1` slice is now implemented and locally complete.

What is justified:

- graph-authoritative global structure for large basins
- markdown-authoritative local meaning
- a CLI that manages structural updates from one source of truth
- bounded next-step hints and stronger scaffold defaults inside that CLI
- descriptive `--help` surfaces so fresh agents can discover the command model without reading the source
- validation that catches artifact-like files outside `artifact-space/`
- validation that catches misplaced iteration files outside the basin root
- dependency checks that refuse `--depends-on` targets whose files have disappeared from disk
- a bounded `add-iteration` helper that writes only to the basin root and rebuilds support surfaces afterward

What is not yet justified:

- protocol-wide graph adoption
- a final graph schema
- replacing markdown with graph-readable semantics
- making a natural-language operator layer the primary authority

## V0.1 completion boundary

`V0.1` should now be treated as complete enough for real usage on examples.

That means:

- use the current command slice as-is
- gather replay and usability feedback from actual basin families
- do not widen the command set only because more features are imaginable

`V0.1` may be reopened when real usage shows a bounded weakness such as:

- scaffold guidance still too thin
- hint logic misleading agents in practice
- graph/index/fingerprint drift under real concurrent use
- missing structural command that repeatedly forces manual repair

Real-usage feedback has already refined one part of the slice:

- misplaced artifact files should not remain invisible to graph validation
- misplaced iteration files should not remain invisible to graph validation
- `init-graph` should refuse to bootstrap around misplaced artifact-like files
- `--depends-on` should refuse graph nodes whose referenced files are missing on disk
- iteration writing should have a correct CLI path instead of only a reminder hint

Real-usage feedback has not yet justified:

- blocking all further structural moves until a new iteration note is added
- trying to police writes performed entirely outside the CLI

## Core design constraint

The implementation must preserve the authority split.

### Markdown authority

Markdown remains authoritative for:

- purpose
- proposal reasoning
- implementation reasoning
- validation logic
- interpretation meaning
- what changed
- what remains unproven

### Graph authority

The graph registry becomes authoritative for:

- basin topology
- artifact-to-artifact relations
- parent-child refinement structure
- validation polarity
- structural traversal paths
- support-surface reconstruction inputs
- canonical structural query results

This includes queries like:

- which validations attach to this proposal
- which basin refined this parent
- which support surfaces are structurally downstream of this mutation

### CLI authority

The CLI becomes authoritative for:

- writing graph structure
- maintaining structural invariants
- rebuilding derived support surfaces from the graph
- checking graph/file consistency

The CLI does not become authoritative for:

- semantic interpretation
- validation judgment
- proposal content
- interpretation content

## Scope boundary

V0.1 is deliberately narrow.

It will not try to solve:

- semantic reasoning generation
- automatic validation writing
- automatic interpretation writing
- automatic PH-3 completion or grading
- automatic PH-2 grading
- final graph schema standardization
- human-facing dashboards
- a full natural-language operator shell

V0.1 is limited to graph-authoritative structural support for large basins.

### Large-basin boundary

This CLI is intended for:

- large basins
- nested basin families
- maintenance-heavy basins
- basins where repeated index/fingerprint/relation upkeep is becoming dominant work

It is not intended as the default tool for simple basins.

## Concurrency boundary

V0.1 must assume that multiple agents may call the CLI independently against the same basin family.

This means structural integrity is also a concurrent-write problem.

Without a locking model, two independent calls can:

- overwrite `artifact-space/graph.json`
- rebuild `artifact-space/index.md` from stale structure
- rebuild `basin-fingerprint.json` with outdated counts
- create racing refinement edges

That would recreate exactly the maintenance drift the tool is supposed to reduce.

### V0.1 locking rule

Use simple lock files first.

Do not introduce:

- daemons
- queues
- background coordination services

until there is evidence they are needed.

### Lock scope

V0.1 should use a basin-family structure lock for all mutating structural commands.

Suggested lock path:

- `.rc-basins.lock`

at the basin root that owns the family graph.

This lock is required for:

- `create-basin`
- `add-artifact`
- `relate`
- `add-refinement`
- `rebuild-index`
- `rebuild-fingerprint`

V0.1 does not yet need fine-grained per-file locking as the primary model.

The first problem is shared structure mutation, not editor-level concurrency.

### Lock file contents

The lock file should be human-readable JSON with at least:

- locker identity
- process id, if available
- hostname, if available
- start time
- target command
- command hash, if practical

### Lock behavior

Mutating commands should:

- acquire the basin-family lock before mutation
- fail fast if the lock exists unless retry flags are used
- release the lock after successful completion
- release the lock on handled failures where the basin is no longer being mutated

### Stale lock handling

V0.1 must include a simple stale-lock policy.

Minimum behavior:

- detect obviously stale locks by age
- use process metadata when available
- expose an explicit unlock path
- never silently delete a lock without reporting why

### Atomic write rule

Locking alone is not sufficient.

All rewritten structural files should use:

- write temp file
- fsync if practical
- atomic rename

at least for:

- `artifact-space/graph.json`
- `artifact-space/index.md`
- `basin-fingerprint.json`

### Recovery from failed transactions

V0.1 must define what happens if a command fails after acquiring the lock but before the structural transaction finishes.

Minimum recovery behavior:

- keep a last-known-good temp or backup copy for each rewritten structural file during the transaction
- attempt rollback automatically if a later step fails after an earlier structural file was written
- if rollback succeeds, report that explicitly
- if rollback fails, leave the basin in a visible recovery state

The simplest visible recovery marker is:

- `RECOVERY_NEEDED` inside the lock file metadata

with:

- what command failed
- which files may be inconsistent
- what explicit recovery command should be run next

V0.1 should prefer explicit damaged-state reporting over silent best-effort repair.

### Read behavior during lock

Read-only commands may still run during a lock.

But they should surface that:

- structural mutation is in progress
- results may be slightly stale until the lock clears

V0.1 should not block all reads just because a write lock exists.

### Manual graph edit rule

V0.1 must assume that humans and agents may sometimes edit `artifact-space/graph.json` directly.

This is allowed, but it should not be invisible.

Minimum behavior:

- track the last CLI-managed graph write time
- detect if the graph was manually modified after that point
- warn before overwriting such a graph during rebuild or mutation
- recommend `validate-structure` before proceeding

V0.1 should not silently erase manual structural edits without surfacing that a divergence happened.

## Operational hypothesis

If V0.1 works:

- large-basin structure drift should decrease
- repeated support-surface maintenance should decrease
- re-entry into large basin families should become easier because one structural layer stays synchronized
- strong participants should spend less effort repairing counts, links, and topology by hand
- concurrent structural mutations should fail safely instead of corrupting shared basin state

If V0.1 fails:

- it will add another layer without reducing drift
- it will hide structure behind tooling
- it will blur the markdown/graph authority split
- it will create too much schema rigidity too early

## Concrete deliverables

V0.1 should produce these concrete artifacts.

### 1. `implementation/src/rc_basins_cli.py`

A repository-local CLI for structural basin operations.

This is the main executable support artifact.

### 2. `implementation/src/rc_basins_graph_schema_v0_1.json`

A JSON Schema for the first graph registry format.

This should validate only the stable structural fields needed for V0.1.

### 3. Locking support inside the CLI

V0.1 must include a small locking layer for mutating commands.

This does not need a separate daemon or service.

It does need:

- lock acquisition
- lock release
- stale lock detection
- explicit unlock support
- atomic structural writes

### 4. `implementation/specifications/rc-basins-cli-v0.1.md`

This specification.

### 5. One implementation-local basin

Create one implementation basin under:

- `implementation/basins/`

This basin should define, build, validate, and interpret the V0.1 CLI itself.

### 6. Optional support surface

If needed, add:

- `implementation/src/rc_basins_cli_commands.md`

only if command discoverability becomes unclear during implementation.

## Protocol reuse requirement

V0.1 must reuse the current protocol surfaces rather than inventing a second protocol.

Primary source surfaces:

- `protocols/README.md`
- `protocols/v3/README.md`
- `protocols/v3/protocol-fingerprint.json`
- `protocols/v3/experiment-start-guide.md`
- `protocols/v3/bootstrap-v3.md`
- `protocols/v3/machine-readable-boundary.md`
- `protocols/v3/templates/*.md`
- `protocols/v3/templates/*.json`
- `protocols/hardening/2026-03-12-PH-2-returnability-infrastructure.md`
- `protocols/hardening/2026-03-12-PH-3-orthogonal-structural-pressure.md`

The CLI is a support layer for those surfaces, not a replacement for them.

## Graph registry model

### Registry location

For V0.1, the default graph registry should live at:

- `artifact-space/graph.json`

inside the basin root that owns the family-level structure.

This keeps the graph local, visible, and close to the human support surfaces it helps rebuild.

### One registry per basin family

V0.1 should prefer:

- one family-level graph registry

over:

- many disconnected child registries

Child-local registries may be considered later if a family becomes too large, but they are not required for the first implementation.

### Graph v0.1 minimum node fields

Each node must contain only the fields needed for structural coordination now:

- `id`
- `kind`
- `path`

Optional but allowed:

- `status`
- `agent`
- `date`
- `tags`

V0.1 should not require semantic fields like:

- `axes_tested`
- `returnability_grade`
- `semantic_summary`

Those may be added later after the structural base stabilizes.

### Graph v0.1 minimum edge fields

Each edge must contain:

- `source`
- `target`
- `type`

Optional but allowed:

- `weight`
- `polarity`
- `notes`

### Required edge types in V0.1

Only support the smallest stable relation set first:

- `depends-on`
- `responds-to`
- `implements`
- `validates`
- `interprets`
- `refines`
- `supports`
- `contradicts`

Do not expand this set aggressively in V0.1.

### Weight boundary

Weights are allowed in V0.1 because the theory supports flux-sensitive structure.

But they should remain:

- optional
- human-assigned
- advisory

V0.1 should not depend on sophisticated weighting logic for correctness.

### Schema versioning and migration

The graph schema will evolve.

V0.1 therefore needs an explicit version field and a bounded migration policy.

Minimum behavior:

- every graph file must carry a schema version
- the CLI must detect version mismatch before mutation
- if migration is safe and explicit, the CLI may perform it
- if migration is not explicitly implemented, the CLI must refuse mutation and report the mismatch clearly

V0.1 must not silently rewrite an older graph into a newer shape without reporting that migration occurred.

## CLI command set

The first CLI should be structural and explicit.

The command name should be:

- `rc-basins-cli`

not:

- `ph3-cli`

because the tool is not specific to PH-3 and already overlaps PH-2, graph structure, and general basin maintenance.

### Required commands for V0.1

#### 1. `create-basin`

Create a basin root with:

- `README.md`
- `bootstrap-a1.md`
- `basin-fingerprint.json`
- `artifact-space/index.md`
- `artifact-space/graph.json`

This command should support:

- top-level basin creation
- nested basin creation through an explicit parent option

It should not attempt to write semantic content beyond template-backed scaffolding.

#### 2. `init-graph`

Bootstrap a graph registry for an existing basin family that predates `rc-basins-cli`.

This command is essential because V0.1 must work not only for newly created basins but also for already-recorded large basin families.

It should:

- scan the basin root for existing structural files
- register the basin root as a graph node
- register existing root artifacts as graph nodes
- register immediate refinement basins as graph nodes
- add the smallest safe edge set from visible structural metadata
- optionally rebuild index and fingerprint support surfaces after graph initialization

It must not:

- infer semantic reasoning from prose bodies
- fabricate rich edge semantics that are not visibly present
- rewrite older markdown artifacts just to satisfy the graph model

#### 3. `add-artifact`

Register a new artifact and optionally scaffold its file.

This command should:

- create the markdown file from the appropriate template when asked
- add the node to `graph.json`
- optionally add structural edges to existing nodes

It must not infer semantic reasoning from the command itself.

#### 4. `relate`

Create or update a graph edge between two nodes.

This command is essential because the graph is now the structural source of truth.

It should support:

- explicit edge type
- optional weight
- optional polarity

#### 5. `add-refinement`

Create a nested basin and register its structural relationship to the parent family graph.

This command should:

- create the child basin root
- register the child basin node
- add the `refines` edge
- rebuild the parent support surfaces as needed

#### 6. `rebuild-index`

Rebuild:

- `artifact-space/index.md`

from the graph plus minimal local metadata.

This command should regenerate only the structural summary parts.

It must not rewrite semantic content sections in markdown artifacts.

#### 7. `add-iteration`

Create the next `iteration-N.md` at the basin root.

This command should:

- compute the next numeric iteration id from the basin root
- write the new iteration file only at the basin root
- optionally record output paths
- rebuild index and fingerprint so the latest iteration surface stays visible

It must not:

- write iteration files inside `artifact-space/`
- create iteration files in arbitrary subdirectories
- infer semantic content beyond the short summary or explicit outputs supplied by the operator

#### 8. `rebuild-fingerprint`

Rebuild or reconcile the structural portions of:

- `basin-fingerprint.json`

This includes:

- counts
- relation-linked summaries that are explicitly structural
- validation link lists where they are graph-traceable

It should not overwrite interpretive prose that still belongs to the human-facing fingerprint.

#### 9. `validate-structure`

Check:

- orphaned nodes
- broken paths
- missing linked files
- invalid edge references
- graph/schema violations
- graph/fingerprint/index drift

This is the graph-side equivalent of `protocol_lint.py`, not a replacement for it.

It should also support a combined mode such as:

- `validate-all`

that runs:

- graph/schema/registry checks
- `protocol_lint.py`

and returns one aggregated report.

It should also catch:

- artifact-like files outside `artifact-space/`
- iteration files outside the basin root

#### 10. `unlock`

Provide an explicit unlock path for stale or abandoned locks.

This command should:

- show current lock metadata
- require explicit confirmation flags for destructive unlock behavior
- report why the unlock happened

#### 11. `spider-walk`

Traverse the graph from a starting node with optional depth and edge filters.

V0.1 output should default to:

- stdout

with an optional:

- `--write-report`

flag to emit a markdown report.

It should also support:

- `--format=json`

for machine consumption.

This keeps the traversal tool useful without automatically generating noise files.

### Optional convenience commands for later

Do not include these in V0.1 unless the implementation basin proves they are necessary:

- `sync-markdown-to-graph`
- `query`
- `explain`
- `summarize`
- natural-language command parsing
- `generate-test-data`

Those belong to a later optional operator layer.

## Structural transaction rule

Mutating commands in V0.1 should behave like small structural transactions:

1. acquire basin-family lock
2. read current graph state
3. apply mutation in memory
4. validate graph schema
5. atomically write `graph.json`
6. rebuild requested derived surfaces
7. atomically write derived surfaces
8. release lock

If a step fails:

- stop the transaction
- leave prior stable files in place
- report failure clearly
- do not normalize partial structural mutation as the steady state

## Support-surface rebuild rule

The rebuild direction in V0.1 should be primarily:

- graph -> support surfaces

not:

- prose markdown -> inferred graph

This matters because deep inference from prose will recreate ambiguity.

The CLI may read limited metadata from markdown headers.

It should not try to reconstruct semantic structure from narrative body text.

## Relationship to PH-3 and PH-2

### PH-3

V0.1 should support PH-3 structurally without trying to enforce full PH-3 reasoning completion.

Allowed in V0.1:

- node or artifact tags that indicate tested axes
- warnings about missing axis declaration surfaces

Not allowed yet:

- blocking validation state because a basin did not cover enough axes

The first tooling layer should warn before it blocks.

### PH-2

V0.1 should support PH-2 by making structural recovery easier in large basins.

Allowed in V0.1:

- spider-walks
- compact structural traversals
- family-level graph reconstruction

Not required yet:

- automatic PH-2 grading
- automatic minimal-surface detection

## Advisory next-step support

V0.1 may expose bounded structural next-step hints.

Allowed in V0.1:

- command-time hints after mutating structural commands
- an `Open next steps` section in generated index surfaces
- hints derived only from graph state, artifact counts, and simple local file presence
- post-interpretation refinement-or-closure hints when no child basin exists yet

Not allowed in V0.1:

- semantic generation of the next artifact
- blocking the workflow because a suggested next step was not taken
- pretending the tool knows the content that should be written next

The design rule is:

- structural suggestion, not semantic authorship

## Better scaffold defaults

V0.1 may also improve scaffold quality as long as scaffolds remain template-like.

Allowed in V0.1:

- kind-specific scaffold sections for proposal, implementation, validation, and interpretation artifacts
- stronger default `README.md` and `bootstrap-a1.md` entry surfaces for newly created basins
- placeholder bullets that help a fresh agent see what still needs to be filled
- stronger local guidance inside scaffolded markdown without adding hidden structure outside the graph
- startup checklists and first-step guidance that remain structural rather than semantic

Not allowed in V0.1:

- auto-filled semantic conclusions
- invented validation results
- scaffold text that pretends the work is already complete
- startup text that silently decides the basin’s real claim or verdict

## Minimum graph schema example

The first schema should look more like this than the richer earlier draft:

```json
{
  "version": "0.1",
  "basin_id": "2026-03-18-GraphStructureProtocolProbe",
  "nodes": [
    {
      "id": "basin:graph-probe",
      "kind": "basin",
      "path": "."
    },
    {
      "id": "artifact:proposal-graph-extension",
      "kind": "proposal",
      "path": "artifact-space/proposal-graph-structure-protocol-extension-qingxu.md"
    },
    {
      "id": "basin:tooling-decision",
      "kind": "basin",
      "path": "refinements/2026-03-18-GraphStructureToolingDecision/"
    }
  ],
  "edges": [
    {
      "source": "artifact:proposal-graph-extension",
      "target": "basin:graph-probe",
      "type": "depends-on"
    },
    {
      "source": "basin:tooling-decision",
      "target": "basin:graph-probe",
      "type": "refines",
      "weight": 0.8
    }
  ]
}
```

That is enough to start.

## Validation plan

V0.1 should be validated in four ways.

### 1. Implementation-local basin

Use one implementation basin under:

- `implementation/basins/`

to define, build, validate, and interpret the CLI itself.

### 2. Live basin reuse

Use the existing graph-structure probe line as the first real target.

This is better than a tiny isolated example because the whole point of the CLI is to reduce large-basin maintenance burden.

The first replay step on that target should be:

- `init-graph`

because existing recorded basins will not already contain a graph registry.

### 3. Drift check

Run:

- `rc-basins-cli validate-structure`
- `python3 implementation/src/protocol_lint.py`

together on the same basin family.

The two should complement rather than contradict each other.

### 4. Concurrent-write check

Run one explicit concurrency test:

- start one mutating command that acquires the family lock
- attempt a second mutating command against the same basin family
- verify the second call fails cleanly or retries cleanly
- verify the final graph/index/fingerprint state remains coherent

### 5. Performance check

Run at least one scale-oriented check against synthetic or amplified basin data.

The first target does not need to be ambitious, but V0.1 should at least aim for:

- basin families with more than 100 nodes
- more than 200 edges
- ordinary mutating commands that do not feel stalled in normal local use

The point is not exact benchmarking precision yet.

The point is to catch obviously poor structural algorithms before they become part of the tool.

### 6. Manual review

Check that:

- generated `index.md` remains human-legible
- rebuilt `basin-fingerprint.json` remains interpretable
- graph authority does not erase local markdown meaning

## Re-entry requirement

After V0.1 lands, a participant should re-enter by reading:

1. `implementation/specifications/rc-basins-cli-v0.1.md`
2. the implementation basin interpretation under `implementation/basins/`
3. the CLI help output
4. the graph-structure probe interpretation if they need the theory/evidence boundary

They should then be able to answer:

- what the tool owns
- what it does not own
- what it reads
- what it rebuilds
- how it was validated
- how it behaves under concurrent calls

## Write-back rule

V0.1 should stay local to implementation until all of these are true:

- the implementation basin is complete
- the CLI has been used on the graph-structure probe family
- graph/fingerprint/index rebuilds are stable
- there is at least one interpretation stating what remained unresolved

Do not write V0.1 into `protocols/` automatically.

## Essential items the earlier draft left too loose

The earlier draft was directionally good, but V0.1 needs these corrections:

### 1. Naming correction

Use:

- `rc-basins-cli`

not:

- `ph3-cli`

### 2. Authority correction

Do not say markdown is the primary source of truth in general.

Say:

- markdown is authoritative for local meaning
- graph is authoritative for global structure

### 3. Smaller MVP graph

Do not start by requiring rich semantic metadata in every node.

Start with structural fields only.

### 4. Warning before enforcement

Do not block PH-3/PH-2 reasoning states too early.

Start with:

- detect
- report
- warn

before:

- block

### 5. Rebuild direction

Keep rebuild mostly:

- graph -> support surfaces

not:

- prose -> inferred graph

### 6. Output noise boundary

`spider-walk` should not always generate files.

Report files should be optional.

### 7. Real-target-first rule

The first real evaluation target should be the graph-structure probe family, not just a toy basin.

### 8. Concurrency rule

The earlier draft did not address independent concurrent calls.

V0.1 needs explicit locking plus atomic writes, otherwise the structure layer will corrupt itself under real use.

### 9. Recovery rule

The earlier draft did not define what happens when a locked structural transaction fails partway through.

V0.1 needs explicit rollback or visible recovery-needed state, otherwise failed mutations will become silent corruption.

### 10. Migration rule

The earlier draft did not say how graph schema evolution should be handled.

V0.1 needs explicit version mismatch behavior to avoid silent destructive rewrites.

### 11. Existing-basin bootstrap rule

The earlier draft assumed the CLI would mostly create new graph-backed basins.

V0.1 also needs an explicit bootstrap path for already-recorded basin families, otherwise the tool cannot prove value on the real maintenance-heavy targets that justified it.

## Next likely move

Create the implementation basin for `rc-basins-cli` under:

- `implementation/basins/`

Then implement only:

- graph schema v0.1
- `create-basin`
- `init-graph`
- `add-artifact`
- `relate`
- `add-refinement`
- `rebuild-index`
- `rebuild-fingerprint`
- `validate-structure`
- `unlock`

and stop there before building any natural-language operator layer.
