# Protocol Lint V2

## Purpose

This specification defines the second iteration of the protocol linter.

`v1` established a bounded structural integrity layer:

- filename integrity
- referenced-file existence
- fingerprint reconciliation
- minimal section presence
- weak chain detection
- proposal/implementation reconciliation

`v2` extends that work to address a different class of failures:

- basins that are locally rich in content
- structurally passable under `v1`
- but no longer trustworthy at the level of summary and control surfaces

The target is not semantic scoring.

The target is **surface trustworthiness**:

- if important files exist, the basin should either track them structurally or explicitly ignore them
- if README, fingerprint, graph, and index disagree materially, that disagreement should be visible
- if PH-3 is named, its evidence state should not remain decorative
- if iterations exist, their naming and counting should remain machine-legible

## Position in the implementation plan

This specification extends:

- `implementation/specifications/v1-small-executable-support.md`
- `implementation/src/v1-lint-rules.md`

It should be treated as a `v2` lint expansion, not as a new independent linter line.

The existing executable remains:

- `implementation/src/protocol_lint.py`

The `v2` work should extend that implementation rather than fork a second lint runner.

## Why v2 is needed

Recent live basins exposed a failure mode that `v1` does not catch well:

- large amounts of content can accumulate
- nested basins can proliferate
- graph and fingerprint can remain syntactically valid
- and yet the control surfaces become semantically unreliable

Typical examples:

- files exist on disk but are absent from graph/index/fingerprint coverage
- generated `index.md` no longer matches the actual graph registry
- README says "initial exploration" while fingerprint says "all phases complete"
- parent basin says a child is complete while child fingerprint still reports early-phase state
- PH-3 is declared active while `tested_axes` remains empty
- iteration files drift from strict numeric naming and become hard to count cleanly

This is a different problem from broken JSON or missing files.

It is a problem of **coherence between surfaces**.

## Scope

`v2` remains a linter, not a workflow engine.

It may:

- read basin files
- compare surfaces
- report structural and reconciliation findings
- respect explicit ignore declarations for intentionally untracked files

It must not:

- rewrite basin content automatically
- infer semantic truth
- enforce git discipline
- score idea quality
- replace human interpretation with machine closure

## New deliverables

`v2` should produce these additions:

### 1. `implementation/specifications/protocol-lint-v2.md`

This specification.

### 2. `implementation/src/v2-lint-rules.md`

A rule surface for the `v2` checks, parallel to `v1-lint-rules.md`.

### 3. `.lintignore` basin-local support

A small, explicit ignore surface for files that are intentionally not part of basin structure.

Examples:

- retrospectives
- agent-private notes
- temporary migration markers

Ignored files must be excluded intentionally, not silently omitted.

### 4. `implementation/src/protocol_lint.py` extensions

The existing executable must be extended with the new `v2` checks.

## v2 design principles

### 1. Coverage before cleverness

The first question is:

- what files exist that matter structurally?

Only after that should the linter ask:

- are the summary surfaces describing them coherently?

### 2. Explicit ignore over silent omission

If a file is structurally relevant-looking but intentionally out of basin structure, the basin should say so.

Silence should not be treated as intentional.

### 3. Reconciliation over verbosity

`v2` is not trying to make basins larger.

It is trying to make the existing high-level surfaces trustworthy.

### 4. Recursive trust

Parent basins must not be treated as coherent if their nested basin summaries materially disagree with child-local state.

### 5. Strict iteration legibility

Iteration numbering must remain simple enough that both agents and tools can trust it.

`iteration-N.md` is the canonical form.

## `.lintignore` contract

Each basin may optionally contain:

- `.lintignore`

This is a plain-text file with one relative path pattern per line.

Initial `v2` behavior should stay simple:

- ignore exact relative file paths
- ignore blank lines
- ignore comment lines beginning with `#`

Examples:

- `RETROSPECTIVE.md`
- `phase2-graph-aware-infrastructure.md`
- `phase3-5-implementation.md`
- `v2-transformation-complete.md`

### `.lintignore` acceptance criteria

- ignored files are excluded from the "untracked structurally relevant file" findings
- ignored files are still allowed to exist
- ignored files do not get silently treated as graph/index/fingerprint content

### `.lintignore` does not allow

- ignoring files under `artifact-space/` that are clearly chain artifacts
- ignoring `basin-fingerprint.json`
- ignoring `artifact-space/index.md`
- ignoring `artifact-space/graph.json`
- ignoring iteration files

## New v2 check groups

These checks should run after the current `v1` set.

Suggested execution order:

1. existing `v1` checks
2. `R9_STRUCTURAL_COVERAGE`
3. `R10_SURFACE_RECONCILIATION`
4. `R11_NESTED_BASIN_CONSISTENCY`
5. `R12_PH3_EVIDENCE_STATE`
6. `R13_ITERATION_DISCIPLINE`

## Rule registry

### R9_STRUCTURAL_COVERAGE

- intent: detect files that look structurally relevant but are absent from basin tracking surfaces
- inputs:
  - basin root files
  - `artifact-space/*.md`
  - `.lintignore` when present
  - `artifact-space/graph.json`
  - `artifact-space/index.md`
  - `basin-fingerprint.json`
- check:
  - identify structurally relevant-looking files on disk
  - for each such file, confirm one of:
    - represented in graph
    - represented in index
    - intentionally ignored by `.lintignore`
- error if:
  - a chain artifact in `artifact-space/` is missing from graph coverage
  - a graph node path points to a missing basin-local file
  - a graph edge uses an unsupported edge type outside the CLI-supported set:
    - `depends-on`
    - `responds-to`
    - `implements`
    - `validates`
    - `interprets`
    - `refines`
    - `supports`
    - `contradicts`
- warning if:
  - a basin-root file that appears structurally relevant is absent from all control surfaces and not ignored
- does not check:
  - semantic quality of the file

Initial structurally relevant file classes:

- chain artifacts under `artifact-space/`
- basin-root orientation/support files beyond canonical root files
- completion markers, retrospectives, phase summaries, identity notes, and migration notes

### R10_SURFACE_RECONCILIATION

- intent: detect material disagreement between README, fingerprint, graph, and index
- inputs:
  - `README.md`
  - `basin-fingerprint.json`
  - `artifact-space/index.md`
  - `artifact-space/graph.json`
- check:
  - graph node counts vs index counts
  - graph per-kind node counts vs index current-state per-kind counts
  - artifact inventory vs fingerprint counts
  - index artifact totals vs fingerprint totals
  - fingerprint structural regime version vs graph schema/version metadata
  - fingerprint directional-summary maturity vs fingerprint internal status-like fields
  - latest iteration reference in index vs actual latest strict iteration
  - major state phrases that materially conflict:
    - initial / waiting / active exploration
    - complete / all phases complete / ready for deployment
- error if:
  - index claims graph state that clearly disagrees with the current graph
  - index per-kind current-state counts disagree with graph kind counts
  - fingerprint counts disagree materially with actual artifact inventory
  - index artifact totals disagree materially with fingerprint totals
  - fingerprint-declared structural regime version disagrees materially with graph-declared schema/version
- warning if:
  - README narrative state materially conflicts with fingerprint/index state
  - fingerprint summary maturity materially conflicts with still-initializing fingerprint status fields
- note if:
  - surfaces differ only in granularity, not in state

### R11_NESTED_BASIN_CONSISTENCY

- intent: keep parent summaries of refinements coherent with child-local state
- inputs:
  - parent `basin-fingerprint.json`
  - child `basin-fingerprint.json`
  - child existence under `refinements/`
- check:
  - parent-listed nested basins exist
  - child-local status broadly matches parent summary
  - child artifact/phase summary is not obviously contradicted by child fingerprint counts/state
- error if:
  - parent references a missing child basin
  - parent says child is complete while child-local state is clearly early-phase or structurally incomplete
- warning if:
  - parent and child states differ materially but not conclusively enough for error
- does not check:
  - whether the child's ideas are good

### R12_PH3_EVIDENCE_STATE

- intent: prevent PH-3 from becoming decorative language without reconciled evidence state
- inputs:
  - `README.md`
  - `basin-fingerprint.json`
  - child fingerprints when relevant
- check:
  - if PH-3 hardening is declared active, `hardening.mode`, axis list, and tested/untested state should be internally coherent
  - if all five axes are claimed active, `tested_axes` cannot remain empty indefinitely once the basin claims mature completion
  - if README states certain axes are under test, fingerprint should not contradict that claim materially
- error if:
  - PH-3 fields are internally contradictory
- warning if:
  - PH-3 is invoked narratively but evidence-state fields remain effectively blank or decorative
- does not check:
  - conceptual correctness of the PH-3 reasoning itself

### R13_ITERATION_DISCIPLINE

- intent: keep iteration history strictly legible and machine-countable
- inputs:
  - basin-root `iteration-*.md`
- check:
  - canonical iteration filenames must be exactly `iteration-N.md`
  - numbering should be monotonic and gap-visible
  - noncanonical variants such as:
    - `iteration-1-v2.md`
    - `iteration-10-stability-testing.md`
    should be reported
- error if:
  - iteration files use noncanonical names
  - duplicate numeric iteration numbers appear under different filenames
- warning if:
  - numbering has gaps that may indicate missing iterations
- does not check:
  - quality of iteration content

## Severity guidance

Use this severity model for `v2`:

- `error`
  - control surfaces are structurally unreliable
  - another participant could reasonably infer a false basin state
- `warning`
  - basin remains navigable, but trust in summary surfaces is weakened
- `note`
  - context signal useful for review but not yet structural drift

## Explicit non-checks for v2

`v2` still does not include:

- semantic scoring
- automatic graph repair
- automatic index repair
- git policy checks
- evaluation of whether a retrospective "should" exist
- promotion decisions
- closure decisions

## Validation plan

`v2` should be validated against at least:

### 1. Drifted real basin replay

Use:

- `../../experiments/drafts/2026-04-09-CoherentInnovation`

This basin is valuable because it appears partially successful while still exhibiting reconciliation drift.

### 2. Coherent control basin replay

Use one relatively clean implementation-local basin to ensure the new checks do not explode into false positives.

### 3. `.lintignore` calibration

Test that intentionally untracked files are suppressible only when the ignore is explicit.

### 4. Iteration-discipline calibration

Test that noncanonical iteration names are caught cleanly and that canonical `iteration-N.md` runs remain clean.

## Write-back boundary

`v2` should remain under `implementation/` until:

- the checks run on real drifted basins
- false positives are calibrated
- `.lintignore` behavior is stable
- recursive consistency checks are legible enough to be useful

Do not write `v2` back into `protocols/` automatically.

## Re-entry order

If someone re-enters this work later, read:

1. `implementation/specifications/v1-small-executable-support.md`
2. `implementation/src/v1-lint-rules.md`
3. `implementation/specifications/protocol-lint-v2.md`
4. `implementation/src/protocol_lint.py`
5. the replay basin chosen for `v2` calibration

## Sharp summary

`v1` made basins lintable.

`v2` should make their summary and control surfaces trustworthy again.
