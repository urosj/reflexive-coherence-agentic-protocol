# V1 Lint Rules

## Purpose

This surface defines the exact v1 lint checks for `implementation/src/protocol_lint.py`.

It implements the validated consolidation bundle from:

- `implementation/basins/2026-03-10-V1SmallExecutableSupport/artifact-space/proposal-v1-lint-consolidation-bundle-break-this-first.md`

This rule surface is intentionally narrow:

- structural integrity checks only
- no semantic coherence scoring
- no workflow-engine behavior

## Scope

Target scope is one basin path, for example:

- `implementation/basins/2026-03-10-V1SmallExecutableSupport`

The linter may read repository-level support files when needed (such as protocol surfaces), but findings are produced for the target basin.

## Severity model

- `error`: structural break likely to block returnability or produce incorrect basin state
- `warning`: structural risk or drift signal that should be reviewed before promotion
- `note`: non-blocking context signal

## Output contract

Each finding should include at least:

- `severity`
- `rule_id`
- `file`
- `message`
- `suggested_action`

Findings should be grouped by `rule_id` in output presentation.

## Execution order

Checks should run in this order for v1:

1. `R1_FILENAME_INTEGRITY`
2. `R2_REFERENCED_FILE_EXISTENCE`
3. `R3_FINGERPRINT_RECONCILIATION`
4. `R4_FINGERPRINT_JSON_MINIMAL`
5. `R5_REQUIRED_SECTION_PRESENCE`
6. `R6_RESPONSE_MAINTENANCE_BASICS`
7. `R7_WEAK_CHAIN_DETECTION`
8. `R8_IMPLEMENTATION_RECONCILIATION`

## Rule registry

### R1_FILENAME_INTEGRITY

- intent: enforce the chain filename grammar in artifact-space
- protocol sources:
  - `protocols/v3/artifact-filename-convention.md`
  - `protocols/v3/agent-protocol-instructions-v3.md`
  - `protocols/v3/experiment-start-guide.md`
- inputs:
  - target basin `artifact-space/*.md`
- check:
  - chain artifact filenames must match `<aspect>-<subject-slug>-<actor-slug>.md`
  - `<aspect>` must be one of: `proposal`, `implementation`, `validation`, `interpretation`, `artifact`
  - support artifacts (`index.md`, audits, registers) are exempt
- error if:
  - a chain artifact filename violates the pattern
  - aspect prefix is unknown
- warning if:
  - actor slug is not lowercase kebab-case
  - filename uses historical style that embeds target aspect in subject slug
- does not check:
  - semantic quality of subject slug wording

### R2_REFERENCED_FILE_EXISTENCE

- intent: catch broken local references in key orientation surfaces
- protocol sources:
  - `protocols/v3/bootstrap-v3.md`
  - `protocols/v3/agent-protocol-instructions-v3.md`
  - `protocols/v3/experiment-start-guide.md`
- inputs:
  - target basin `artifact-space/index.md`
  - target basin `iteration-*.md`
  - target basin `basin-fingerprint.json`
- check:
  - files listed in known output/reference sections exist on disk
  - links in `validation_state` arrays in fingerprint resolve
- error if:
  - referenced local file does not exist
- warning if:
  - referenced path exists but appears outside intended basin-local scope unexpectedly
- does not check:
  - correctness of reasoning in referenced artifacts

### R3_FINGERPRINT_RECONCILIATION

- intent: keep fingerprint counts synchronized with live files
- protocol sources:
  - `protocols/v3/bootstrap-v3.md`
  - `protocols/v3/agent-protocol-instructions-v3.md`
  - `protocols/v3/experiment-start-guide.md`
- inputs:
  - target basin `basin-fingerprint.json`
  - target basin `artifact-space/*.md`
  - target basin `iteration-*.md`
- check:
  - `counts.proposals` matches proposal file count
  - `counts.implementations` matches implementation file count
  - `counts.validations` matches validation file count
  - `counts.interpretations` matches interpretation file count
  - `counts.iterations` and `iterations_run` match `iteration-*.md` count
- error if:
  - any count mismatch is detected
- warning if:
  - `directional_summary.most_recent_validated_direction` is empty while validations exist
- does not check:
  - whether counts should have included support artifacts

### R4_FINGERPRINT_JSON_MINIMAL

- intent: validate minimal stable fingerprint structure
- protocol sources:
  - `protocols/v3/machine-readable-boundary.md`
  - `protocols/v3/protocol-context-pass.md`
  - `implementation/specifications/v1-small-executable-support.md`
- inputs:
  - target basin `basin-fingerprint.json`
  - optional `protocols/v3/schemas/basin-fingerprint.schema.json` when present
- check:
  - JSON parses
  - minimal required keys are present
  - if schema file exists, validate against schema
- error if:
  - JSON parse fails
  - required top-level keys are missing
  - schema validation fails (when schema is available)
- warning if:
  - optional but expected keys are missing
- does not check:
  - narrative quality of summary fields

### R5_REQUIRED_SECTION_PRESENCE

- intent: keep artifacts minimally structured without forcing full ceremony
- protocol sources:
  - `protocols/v3/templates/proposal.template.md`
  - `protocols/v3/templates/implementation.template.md`
  - `protocols/v3/templates/validation.template.md`
  - `protocols/v3/templates/interpretation.template.md`
  - `protocols/v3/experiment-start-guide.md`
- inputs:
  - target basin `artifact-space/*.md`
- check:
  - proposal artifacts contain at least: `## Purpose`, `## PROPOSAL`, `## Validation state`
  - implementation artifacts contain at least: `## Purpose`, `## IMPLEMENTATION`, `## Validation state`
  - validation artifacts contain either:
    - full template sections, or
    - lightweight-valid minimum: metadata block, clear target artifact, and explicit verdict
- error if:
  - required minimum sections for proposal/implementation are missing
  - validation artifact lacks both full-template form and lightweight-valid minimum
- warning if:
  - validation artifact is lightweight-valid but does not include full template sections
- does not check:
  - rhetorical style or argument quality inside sections

### R6_RESPONSE_MAINTENANCE_BASICS

- intent: ensure response artifacts are reflected back into basin surfaces
- protocol sources:
  - `protocols/v3/agent-protocol-instructions-v3.md`
  - `protocols/v3/artifact-filename-convention.md`
  - `protocols/v3/experiment-start-guide.md`
- inputs:
  - target basin `artifact-space/proposal-*.md`
  - target basin `artifact-space/validation-*.md`
  - target basin `artifact-space/implementation-*.md`
  - target basin `artifact-space/index.md`
  - target basin latest `iteration-*.md`
  - target basin `basin-fingerprint.json`
- check:
  - each validation artifact target exists
  - target proposal lists corresponding validation link in its validation state
  - index mentions response artifacts
  - latest iteration lists the new response artifacts in outputs
  - fingerprint `validation_state` arrays include validation artifacts when relevant
- error if:
  - response artifact target is missing
  - target proposal has no matching validation link
- warning if:
  - response artifact exists but is missing from index, iteration output list, or fingerprint links
- does not check:
  - whether polarity choice (positive/contradictory) was conceptually correct

### R7_WEAK_CHAIN_DETECTION

- intent: flag weak-evidence chains where one identity carries consecutive chain steps
- protocol sources:
  - `protocols/v3/bootstrap-v3.md`
  - `protocols/v3/agent-protocol-instructions-v3.md`
  - `protocols/v3/experiment-start-guide.md`
- inputs:
  - target basin `artifact-space/proposal-*.md`
  - target basin `artifact-space/implementation-*.md`
  - target basin `artifact-space/validation-*.md`
  - target basin `artifact-space/interpretation-*.md`
  - target basin `bootstrap-a1.md`
  - target basin `artifact-space/index.md`
  - target basin `basin-fingerprint.json`
- check:
  - resolve explicit `Depends on` links across chain artifacts
  - compare direct dependency edges for consecutive steps only:
    - `proposal -> implementation`
    - `implementation -> validation`
    - `validation -> interpretation`
  - when the same parsed identity appears on both sides of a consecutive edge, emit weak-chain finding
  - default severity is `warning`; downgrade to `note` when basin declares `single-identity-weak` mode in local surfaces
- warning if:
  - same identity carries a consecutive chain edge and weak mode is not declared
- note if:
  - same identity carries a consecutive chain edge and weak mode is explicitly declared
- does not check:
  - real-world identity provenance beyond declared artifact metadata
  - non-consecutive chain reuse
  - cross-basin identity reservation or enforcement

### R8_IMPLEMENTATION_RECONCILIATION

- intent: detect proposal-to-implementation reconciliation drift after implementation artifacts land
- protocol sources:
  - `protocols/v3/bootstrap-v3.md`
  - `protocols/v3/agent-protocol-instructions-v3.md`
  - `protocols/v3/experiment-start-guide.md`
- inputs:
  - target basin `artifact-space/implementation-*.md`
  - target basin `artifact-space/proposal-*.md`
- check:
  - for each implementation artifact, inspect explicit `Depends on` targets
  - when target is an explicit proposal artifact:
    - target proposal must exist
    - target proposal must include backlink to implementation artifact
    - target proposal status/acceptance must not remain pre-implementation once implementation is present
- error if:
  - explicit implementation target proposal does not exist
  - target proposal does not link the implementation artifact
- warning if:
  - target proposal state appears pre-implementation after implementation is present
- does not check:
  - whether implementation quality was conceptually correct
  - interpretation linkage as part of first-pass reconciliation
  - global reconciliation beyond explicit local dependency edges

## Explicit non-checks for v1

V1 intentionally does not check:

- conceptual correctness of proposals
- quality of interpretation reasoning
- consensus legitimacy beyond recorded structure
- automated promotion/demotion decisions
- automatic file rewriting or auto-fix

## Re-entry note

To re-enter this rule surface in the basin:

1. read `implementation/basins/2026-03-10-V1SmallExecutableSupport/artifact-space/proposal-v1-lint-consolidation-bundle-break-this-first.md`
2. read `implementation/basins/2026-03-10-V1SmallExecutableSupport/artifact-space/validation-v1-lint-consolidation-bundle-nofixedpoint.md`
3. read this file
4. then implement `implementation/src/protocol_lint.py` against this bounded rule set
