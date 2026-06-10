# V1 Small Executable Support

## Purpose

This specification defines the first implementation iteration for the protocol's executable support layer.

V1 is meant to be the smallest useful automation move.

It should reduce preventable drift and attention cost without turning the protocol into a workflow engine or pretending to automate coherence itself.

## Position in the implementation plan

This specification is the concrete first iteration under:

- `implementation/specifications/protocol-implementation-gap-and-plan.md`
- `implementation/specifications/implementation-iteration-checklist.md`

It addresses the review conclusion that the protocol now needs a small executable support layer before broader automation, context compression, or metrics work.

## Protocol reuse requirement

V1 must be built from the existing reusable protocol layer in `protocols/`.

It should not create an independent implementation logic that drifts away from the current protocol pickup surfaces.

The implementation should treat these protocol artifacts as its primary source surfaces:

- `protocols/v3/README.md`
- `protocols/v3/protocol-fingerprint.json`
- `protocols/v3/rule-registry.json`
- `protocols/v3/artifact-filename-convention.md`
- `protocols/v3/experiment-start-guide.md`
- `protocols/v3/bootstrap-v3.md`
- `protocols/v3/agent-protocol-instructions-v3.md`
- `protocols/v3/templates/*.md`
- `protocols/v3/templates/*.json`

The linter and schema work should be a support layer for those surfaces, not a replacement for them.

Implementation-specific artifact work should stay under `implementation/`, not under `experiments/`.

Use:

- `implementation/basins/` for implementation-local proposal, implementation, validation, and interpretation chains
- `implementation/src/` for executable source code

### Acceptance criteria

- every v1 check can be traced back to an existing rule, convention, template, or protocol surface in `protocols/`
- the implementation does not introduce a second competing filename grammar or artifact model
- `implementation/src/v1-lint-rules.md` maps each implemented check back to its `protocols/` source

### V1 does not include

- a separate implementation-only protocol definition
- a new artifact grammar that bypasses `protocols/v3/artifact-filename-convention.md`
- template requirements invented without reference to `protocols/v3/templates/`
- implementation artifact chains placed under `experiments/`

## Target gap

Primary target gap:

- enforcement gap

Secondary target gaps:

- pickup gap, indirectly
- implementation-validation gap, indirectly

The immediate operational problem is simple:

the protocol already knows a lot about artifact hygiene, but that knowledge is still enforced mainly by strong participants noticing drift by hand

### Acceptance criteria

- the v1 implementation is clearly framed as enforcement support, not general protocol automation
- the primary target remains executable integrity support for basin state
- any secondary benefit to pickup or implementation-validation is treated as indirect rather than as a separate v1 objective

### V1 does not include

- context compression beyond basic trust in existing surfaces
- implementation-in-use evaluation beyond preparing one template
- any attempt to automate coherence judgment

## Scope boundary

V1 will not try to solve:

- automated proposal generation
- automated validation of conceptual coherence
- interpretation generation
- consensus building
- tension selection
- dashboard-style protocol health reporting
- full context compression
- full implementation-in-use evaluation
- automatic artifact rewriting

V1 is limited to executable integrity support for live basin state.

### Acceptance criteria

- the implementation work can be described without claiming to automate proposals, validation reasoning, interpretation, or consensus
- any proposed deliverable outside executable integrity support is deferred to a later phase
- the final v1 output is still small enough to be read and understood as one bounded support layer

## Concrete deliverables

V1 should produce these concrete artifacts.

### 1. `implementation/src/protocol_lint.py`

A repository-local integrity checker for protocol artifacts and basin surfaces.

This is the main executable support artifact.

### 2. `protocols/v3/schemas/basin-fingerprint.schema.json`

A JSON Schema for `basin-fingerprint.json`.

This schema should cover only the fields that are stable enough to validate now.

### 3. `implementation/src/v1-lint-rules.md`

A short companion rule surface listing exactly what the linter checks in v1 and how those checks map to protocol rules in `protocols/`.

### 4. `protocols/v3/templates/validation-in-use.template.md`

A first template for post-implementation validation in use.

This is included because v1 should prepare the later implementation-validation loop even if it does not automate that loop yet.

### Acceptance criteria

- `implementation/src/protocol_lint.py` exists and can be run against a target basin
- `protocols/v3/schemas/basin-fingerprint.schema.json` exists and validates only currently stable structure
- `implementation/src/v1-lint-rules.md` exists and maps checks to concrete source surfaces in `protocols/`
- `protocols/v3/templates/validation-in-use.template.md` exists and supports later post-implementation re-entry
- at least one implementation-local basin under `implementation/basins/` is available to exercise the tooling iteration

### V1 does not include

- automated rewriting or autofix behavior
- a general protocol engine
- metrics dashboards
- context-summary generation
- multi-file orchestration beyond lint-style reporting

## Step-by-step implementation plan

V1 should be built in a fixed sequence.

The point of the sequence is to keep implementation effort bounded and to avoid building checks before their source surfaces are stable enough to support them.

### Step 1. Create the implementation-local v1 basin

Create one implementation-local basin under:

- `implementation/basins/[v1-basin-name]/`

This basin is where the implementation iteration should leave its proposal, implementation, validation, and interpretation chain.

How this maps to the rest of v1:

- satisfies the requirement that implementation artifact work stays under `implementation/`
- gives v1 a local place to validate itself without polluting `experiments/`
- provides the concrete basin used in the re-entry and interpretation steps later

Acceptance criteria:

- the basin exists under `implementation/basins/`
- it has the minimum root surfaces needed for an implementation-local chain
- its bootstrap explicitly says it is implementing `v1-small-executable-support.md`

Does not include:

- promotion into `protocols/`
- new protocol research under `experiments/`

### Step 2. Write `v1-lint-rules.md`

Write the rule surface before writing the linter.

This rule surface should map each planned check to its source surface in `protocols/`, define severity, and state the non-checks.

How this maps to the rest of v1:

- operationalizes the protocol reuse requirement
- prevents the code from inventing rules ad hoc
- defines the exact check boundary for the later implementation artifact

Acceptance criteria:

- each v1 check group has a concrete rule entry
- each rule entry maps to one or more `protocols/` source surfaces
- each rule entry defines `error`, `warning`, and any explicit non-checks

Does not include:

- implementation code
- speculative future checks outside v1

### Step 3. Define the initial basin-fingerprint schema

Create:

- `protocols/v3/schemas/basin-fingerprint.schema.json`

This should validate only the stable subset of `basin-fingerprint.json`.

How this maps to the rest of v1:

- enables the minimal JSON validation check group
- sharpens the machine-readable state boundary
- keeps the linter from making implicit assumptions about JSON structure

Acceptance criteria:

- the schema validates the stable fields already used in live basins
- unstable or highly variable fields are left permissive or omitted
- the schema is narrow enough to support v1 without freezing the whole protocol

Does not include:

- schemas for all protocol artifacts
- a full machine-readable derivation model

### Step 4. Create the validation-in-use template

Create:

- `protocols/v3/templates/validation-in-use.template.md`

This prepares the later implementation-validation loop without requiring it to be fully automated now.

How this maps to the rest of v1:

- addresses the implementation-validation gap indirectly
- ensures v1 does not stop at implementation-only thinking
- creates the surface later basins can reuse when testing implementation in use

Acceptance criteria:

- the template exists
- it clearly distinguishes post-implementation use from ordinary validation
- it can be referenced from the v1 interpretation as the next-step support surface

Does not include:

- automation for in-use validation
- pass/fail metrics for implementation quality

### Step 5. Implement `implementation/src/protocol_lint.py`

Build the first executable support artifact.

Implement the check groups in the order already defined in this specification.

How this maps to the rest of v1:

- turns the rule surface into executable support
- gives the implementation effort its main concrete deliverable
- operationalizes the enforcement gap response

Acceptance criteria:

- the script runs against a target basin path
- the script emits grouped findings with severity
- the script implements only the v1 checks defined in this specification and in `v1-lint-rules.md`

Does not include:

- auto-fix behavior
- a background service
- repository mutation as part of lint execution

### Step 6. Run historical replay validation

Run the linter against previously observed basins with known drift patterns.

How this maps to the rest of v1:

- validates the operational hypothesis against known failures
- tests whether the rule surface was specified tightly enough
- provides evidence for the interpretation artifact

Acceptance criteria:

- at least one known historical drift case is caught
- the findings can be mapped back to the intended check groups
- unexpected noise is recorded for refinement

Does not include:

- immediate promotion of the tool into reusable protocol

### Step 7. Run false-positive review on a relatively coherent basin

Run the linter on a basin that is thought to be relatively coherent and inspect the findings manually.

How this maps to the rest of v1:

- tests whether v1 is useful rather than merely strict
- validates the failure-condition concerns around noise and overreach
- supports refinement before weaker-agent use

Acceptance criteria:

- warning quality is reviewed manually
- noisy checks are identified clearly
- no check is kept as an `error` if it cannot justify that severity structurally

Does not include:

- broad metrics or dashboards

### Step 8. Run one weaker-agent or weaker-agent-like trial

Use the tool during one basin startup or continuation where the participant is more likely to benefit from executable support.

How this maps to the rest of v1:

- tests the actual operational hypothesis
- checks whether the tool reduces rescue effort from stronger participants
- provides evidence for whether v1 should remain local or be promoted

Acceptance criteria:

- one trial is documented
- the outcome says whether the tool helped, confused, or slowed the participant
- any missing guidance is captured explicitly

Does not include:

- claiming general protocol readiness from a single trial

### Step 9. Leave interpretation and promotion decision

Finish the implementation-local chain with interpretation, then decide whether anything should be written back into `protocols/`.

How this maps to the rest of v1:

- satisfies the implementation-iteration checklist
- makes the implementation effort returnable
- prevents silent promotion of immature support tooling

Acceptance criteria:

- the interpretation states what drift was caught and what still escaped
- the interpretation states whether attention cost actually went down
- the interpretation recommends either local continuation or selective write-back

Does not include:

- automatic promotion into `protocols/`
- treating implementation completion as proof of usefulness

## Loop placement

This iteration primarily supports:

- proposal support
- implementation support
- validation support
- re-entry support

It does this by making basin state more trustworthy before participants continue the loop:

`proposal -> action / implementation -> validation -> interpretation`

### Acceptance criteria

- the deliverables make it easier to trust basin state before continuing a live chain
- the tool supports the loop without replacing any of the communicative steps
- participants can still decide what to do next without the tool claiming authority over that decision

### V1 does not include

- automatic next-step selection
- automatic promotion or reopening decisions
- automatic interpretation of basin state

## Operational hypothesis

If v1 works:

- weaker agents will make fewer filename and backlink errors
- basin summaries will drift less
- stale file references will be caught before they spread
- re-entry will become cheaper because basin surfaces will be more trustworthy
- post-implementation validation will be easier to add because the basin state is cleaner

### Acceptance criteria

- at least one historical drift type already seen in a basin is caught by the tool
- the tool exposes structural drift faster than manual rereading alone
- the tool produces findings that a weaker agent can act on without strong participant rescue

## Failure condition

V1 fails if:

- the checker is so noisy that agents ignore it
- the checker requires more manual effort than it saves
- the checker enforces unstable parts of the protocol too early
- the checker starts to replace communicative judgment with rigid pass/fail claims
- the checker catches only cosmetic issues while missing the real sources of drift

### Acceptance criteria

- the implementation defines clear ways to recognize noise, overreach, and shallow checking
- the validation plan can detect whether the tool is being ignored because of poor signal quality

## Automation boundary

V1 should make one boundary explicit.

### What v1 can check

- filename grammar
- file existence for referenced artifacts
- shallow required-section presence for known artifact aspects
- basic fingerprint count reconciliation
- basic backlink presence when a response is already claimed
- JSON parsing and schema conformance for stable machine-readable surfaces

### What v1 should not claim to check

- whether a proposal is good
- whether a validation is right
- whether an interpretation is deep enough
- whether consensus is justified
- whether a basin should continue
- whether a tension was chosen wisely

Those remain communicative and interpretive acts.

### Acceptance criteria

- the tool’s checks can be enumerated as structural checks rather than conceptual judgments
- the implementation docs explicitly say which decisions remain human or agent judgment
- no v1 output claims acceptance, consensus, or correctness of reasoning

## Machine-readable state boundary for v1

Before the checker exists, the machine-readable state it validates must stay narrow.

V1 should treat these as authoritative enough to validate structurally:

- `basin-fingerprint.json`
- existing artifact filenames in a basin
- `iteration-N.md`
- `artifact-space/index.md`

V1 may also read:

- `protocols/v3/rule-registry.json`
- `protocols/v3/artifact-filename-convention.md`
- `protocols/v3/templates/*.md`
- `protocols/v3/templates/*.json`

V1 should not invent a larger state model than these surfaces already imply.

### Acceptance criteria

- the schema and checker only rely on currently existing structured surfaces
- no new global state model is introduced just to satisfy the checker
- markdown remains the source for reasoning-heavy content

### V1 does not include

- a full repository-wide knowledge graph
- a machine-readable derivation model for all markdown reasoning
- schemas for unstable or still-evolving protocol artifacts
- a parallel machine-readable state model disconnected from `protocols/v3/protocol-fingerprint.json` and `protocols/v3/rule-registry.json`

## Tool inputs

The v1 checker should read:

- the target basin root
- `basin-fingerprint.json`
- `artifact-space/index.md`
- all `iteration-N.md` files present in the basin
- artifact filenames under `artifact-space/`
- selected protocol templates and naming guidance from `protocols/`

Optional later input:

- a basin-local ignore file for acknowledged exceptions

### Acceptance criteria

- the tool can run using only repository-local basin files plus protocol guidance surfaces
- the required input set is small and explicit
- optional inputs do not become hidden requirements for v1
- the implementation clearly states which checks come from which `protocols/` surfaces
- implementation-local validation can happen entirely under `implementation/` without depending on new artifact chains in `experiments/`

## Tool outputs

The v1 checker should produce:

- human-readable findings
- machine-readable exit status
- a short summary grouped by issue type

Suggested finding levels:

- `error`: structural issue likely to break returnability
- `warning`: likely drift or mismatch that needs review
- `note`: advisory suggestion only

Optional later output:

- JSON report file

### Acceptance criteria

- findings are readable enough to guide manual repair
- exit status distinguishes success from structural failure
- issue summaries are grouped by type rather than emitted as an unstructured stream

### V1 does not include

- auto-generated patch files
- automatic issue suppression
- a web UI, dashboard, or persistent service

## Exact v1 checks

V1 should implement these checks first and in this order.

### Acceptance criteria

- the implementation follows this order unless a later iteration explicitly revises the plan
- each shipped check can be described in one sentence and tied to a concrete drift type
- every v1 check stays structural and repository-local

### V1 does not include

- semantic scoring of artifact quality
- consensus detection
- contradiction resolution
- cross-basin conceptual comparison

### Check group 1. Filename integrity

- chain artifact filenames match the grammar in `protocols/v3/artifact-filename-convention.md`
- known aspect prefixes are recognized
- response artifacts preserve the subject slug of the artifact they answer when the target can be derived from the file content

Reason:

this is the most common and cheapest-to-detect returnability break

Acceptance criteria:

- the checker flags filenames that violate the protocol grammar
- the checker can identify aspect prefixes it understands
- when the response target is derivable from file content, subject-slug mismatch is reported

Does not include:

- forced renaming
- inference of missing target artifacts from guesswork

### Check group 2. Referenced-file existence

- every file named in `artifact-space/index.md` exists
- every file named in each `iteration-N.md` exists
- every file named in key `basin-fingerprint.json` link lists exists

Reason:

the basin cannot be trusted if its orientation surfaces point to missing files

Acceptance criteria:

- missing files referenced by index, iterations, or key fingerprint link lists are reported
- the report names the referencing surface as well as the missing target

Does not include:

- guessing intended replacements for missing files
- auto-repair of broken references

### Check group 3. Fingerprint reconciliation

- `iterations_run` matches the existing `iteration-N.md` files
- `counts.iterations` matches the existing iteration files
- counts for proposals, implementations, validations, and interpretations match the existing basin artifacts

Reason:

re-entry becomes misleading when the fingerprint and the live file field diverge

Acceptance criteria:

- iteration counts are checked against the actual iteration files on disk
- aspect counts are checked against actual basin artifact files
- mismatches are reported with both expected and observed values

Does not include:

- semantic classification of ambiguous support artifacts
- automatic rewriting of fingerprint counts

### Check group 4. Minimal JSON validation

- `basin-fingerprint.json` parses
- `basin-fingerprint.json` conforms to the initial schema

Reason:

machine-readable pickup surfaces must at least be structurally valid before agents depend on them

Acceptance criteria:

- invalid JSON is reported as an error
- schema violations are reported against the initial stable schema only

Does not include:

- validation of unstable experimental JSON surfaces beyond the declared schema
- semantic meaning checks for free-text entries

### Check group 5. Required-section presence

For known artifact types:

- proposal artifacts contain proposal-oriented sections
- implementation artifacts contain implementation-oriented sections
- validation artifacts contain validation-oriented sections
- interpretation artifacts contain interpretation-oriented sections

This should stay shallow in v1.

It should check for clearly expected headings derived from `protocols/v3/templates/`, not attempt semantic judgment.

Acceptance criteria:

- missing required high-level headings are reported for known artifact aspects
- the check uses shallow heading presence rather than content evaluation

Does not include:

- judging whether a section is well written
- checking whether every bullet is filled in meaningfully

### Check group 6. Basic response maintenance

For response artifacts:

- the target artifact is named in `Depends on:` or an equivalent response section

For target artifacts:

- if the target claims the response has already been absorbed, there is a visible trace of that response in the target artifact or summary surfaces

Reason:

the PCE basin showed that creating the response file alone is not enough

Acceptance criteria:

- response artifacts that omit their target relation are reported
- target artifacts that claim absorbed responses without visible trace are reported
- summary-surface drift related to response maintenance is detectable

Does not include:

- full bidirectional graph validation for all historical basin artifacts
- deciding whether a response should have been absorbed

## V1 non-checks

The checker should explicitly not try to decide:

- whether a proposal is conceptually strong
- whether a validation is persuasive
- whether an implementation solved the real problem
- whether an interpretation is insightful
- whether consensus is adequate
- whether local divergence budgets are well chosen

Those would create a false sense of machine judgment.

### Acceptance criteria

- the tool documentation repeats these non-checks explicitly
- none of the implemented checks silently crosses into these judgments

## False-positive handling

V1 should default to non-destructive advisory behavior.

That means:

- warnings should explain what surface drifted
- findings should point to the exact file involved
- uncertain cases should degrade to `warning` or `note`, not `error`
- the tool should prefer under-claiming to pretending certainty

If a check cannot be made reliably from stable structure alone, it should not be an `error` in v1.

### Acceptance criteria

- finding severity levels are documented in the tool or its companion rule surface
- uncertain cases are downgraded rather than overstated
- the validation plan includes manual review of warning quality

## Validation plan

V1 should be validated in three stages.

### Stage 1. Historical basin replay

Run the linter against existing basins with known drift incidents:

- `experiments/2026-03-10-ProtocolContextEngineProbe`
- `experiments/2026-03-10-ProtocolAutonomousProbe`

Goal:

confirm that the checker catches real historical failures already observed in practice

### Stage 2. False-positive check

Run the linter against a relatively coherent basin and review the findings manually.

Good candidates:

- `experiments/2026-03-10-ProtocolV3PickupProbe`
- `experiments/2026-03-10-Tension`

Goal:

make sure the checker is advisory and useful rather than noisy and brittle

### Stage 3. Weaker-agent trial

Use the tool during a new basin startup or continuation by a weaker agent.

Goal:

see whether it lowers repair effort instead of just adding another required step

### Acceptance criteria

- at least one historical basin replay is completed
- at least one relatively coherent basin is reviewed for false positives
- at least one weaker-agent or weaker-agent-like trial is attempted before promotion

### V1 does not include

- broad protocol promotion based on one clean run
- metrics dashboards as the primary validation method

## Re-entry requirement

After v1 lands, re-entry should work like this:

1. read `implementation/specifications/v1-small-executable-support.md`
2. read `implementation/src/v1-lint-rules.md`
3. inspect the referenced source surfaces in `protocols/`
4. inspect `implementation/src/protocol_lint.py`
5. run the linter on the target basin or implementation-local basin
6. read the reported issues before continuing the live chain

The key practical change after re-entry is:

participants should no longer need to infer basic artifact drift by hand before acting

### Acceptance criteria

- another participant can follow the re-entry steps without prior involvement in the implementation work
- the new tool and rule surface are enough to understand what changed in practice
- another participant can see which current `protocols/` surfaces the tool is enforcing

## Write-back rule

This v1 effort should stay in `implementation/` until:

- the linter exists
- the schema exists
- the rule surface exists
- the tool has been run on at least one live basin
- the warning quality is acceptable

Only then should reusable references be added into `protocols/`.

### Acceptance criteria

- v1 stays local to `implementation/` until the listed conditions are satisfied
- promotion into `protocols/` is treated as a separate decision rather than as automatic completion

## Interpretation requirement

V1 must end with an interpretation artifact that states:

- what types of drift were actually caught
- what types of drift still escaped
- whether the tool reduced attention cost in practice
- whether it shifted behavior for weaker agents
- what the next likely implementation step is

### Acceptance criteria

- the interpretation explicitly distinguishes caught drift from uncaught drift
- the interpretation says whether attention cost actually changed
- the interpretation states the next likely move without pretending v1 is complete

## Proposed v1 file layout

The expected initial output layout is:

- `implementation/src/protocol_lint.py`
- `implementation/basins/[v1-basin-name]/`
- `protocols/v3/schemas/basin-fingerprint.schema.json`
- `implementation/src/v1-lint-rules.md`
- `protocols/v3/templates/validation-in-use.template.md`

### Acceptance criteria

- these paths exist by the end of the v1 implementation iteration
- their roles remain narrow and consistent with this spec

## Why this is the right v1

This is the smallest executable support layer that:

- reduces attention cost
- respects the communication-first nature of the protocol
- catches the drift already observed in live basins
- prepares later context compression
- prepares later implementation-in-use validation

It does not try to automate the protocol.

It makes the protocol easier to trust while participants continue to communicate through the existing loop:

`proposal -> action / implementation -> validation -> interpretation`

### Acceptance criteria

- the resulting implementation is recognizably smaller than a general protocol platform
- it lowers friction on known drift cases without collapsing the protocol into rigid automation
- it preserves reasoning visibility while making structural hygiene executable
