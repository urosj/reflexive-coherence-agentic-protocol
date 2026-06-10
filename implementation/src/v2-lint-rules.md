# V2 Lint Rules

## Purpose

This surface defines the exact `v2` lint extensions for `implementation/src/protocol_lint.py`.

`v1` focused on bounded structural integrity.

`v2` extends the linter toward surface trustworthiness:

- structural coverage
- summary-surface reconciliation
- parent/child consistency
- PH-3 evidence-state coherence
- strict iteration discipline

This remains a lint surface, not a semantic scorer or workflow engine.

## Execution order

`v2` checks run after the existing `v1` set:

1. `R9_STRUCTURAL_COVERAGE`
2. `R10_SURFACE_RECONCILIATION`
3. `R11_NESTED_BASIN_CONSISTENCY`
4. `R12_PH3_EVIDENCE_STATE`
5. `R13_ITERATION_DISCIPLINE`

## Severity model

- `error`: control surfaces are structurally unreliable enough that another participant could infer a false basin state
- `warning`: basin remains navigable, but trust in summary/control surfaces is weakened
- `note`: useful context signal without present structural break

## Rule registry

### R9_STRUCTURAL_COVERAGE

- intent: detect files that appear structurally relevant but are absent from graph/index/fingerprint coverage
- inputs:
  - basin root markdown files
  - `artifact-space/*.md`
  - `.lintignore`
  - `artifact-space/graph.json`
  - `artifact-space/index.md`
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
  - a structurally relevant-looking root file is absent from control surfaces and not explicitly ignored
- does not check:
  - semantic correctness of the file

### R10_SURFACE_RECONCILIATION

- intent: detect material disagreement between README, fingerprint, graph, and generated index
- inputs:
  - `README.md`
  - `basin-fingerprint.json`
  - `artifact-space/index.md`
  - `artifact-space/graph.json`
- error if:
  - index counts disagree with graph state
  - index per-kind current-state counts disagree with graph kind counts
  - fingerprint totals disagree materially with live artifact inventory
  - index artifact totals disagree materially with fingerprint totals
  - fingerprint structural regime version disagrees materially with graph schema/version
- warning if:
  - README state conflicts materially with fingerprint/index state
  - fingerprint summary maturity conflicts materially with fingerprint internal status fields
- does not check:
  - quality of the basin’s conclusions

### R11_NESTED_BASIN_CONSISTENCY

- intent: keep parent summaries of nested basins coherent with child-local state
- inputs:
  - parent `basin-fingerprint.json`
  - child `basin-fingerprint.json`
  - child existence under `refinements/`
- error if:
  - parent references a missing child basin
- warning if:
  - parent status summary materially conflicts with child-local status

### R12_PH3_EVIDENCE_STATE

- intent: prevent PH-3 from becoming decorative language without reconciled evidence fields
- inputs:
  - `README.md`
  - `basin-fingerprint.json`
- error if:
  - `tested_axes` / `untested_axes` are internally contradictory
- warning if:
  - PH-3 is invoked narratively while evidence-state fields remain blank or decorative

### R13_ITERATION_DISCIPLINE

- intent: keep iteration history machine-legible and strictly ordered
- inputs:
  - basin-root `iteration-*.md`
- error if:
  - iteration filenames are not exactly `iteration-N.md`
  - duplicate numeric iteration slots exist
- warning if:
  - canonical numbering has gaps

## `.lintignore` contract

Each basin may optionally contain:

- `.lintignore`

This is a plain-text allowlist for intentionally untracked files.

Rules:

- exact relative paths only in `v2`
- blank lines and `#` comments ignored
- may suppress warnings from `R9_STRUCTURAL_COVERAGE`
- may not suppress:
  - chain artifacts under `artifact-space/`
  - `artifact-space/index.md`
  - `artifact-space/graph.json`
  - `basin-fingerprint.json`
  - iteration files

## Explicit non-checks

`v2` still does not include:

- semantic scoring
- automatic graph repair
- automatic index repair
- git policy
- closure or promotion decisions
