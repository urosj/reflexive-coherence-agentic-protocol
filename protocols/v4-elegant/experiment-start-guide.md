# Experiment Start Guide

This file gives step-by-step instructions for starting a new experiment basin under protocol v4-elegant.

It is intentionally explicit so less capable agents can follow it without reconstructing the pattern from earlier basins.

## Purpose

Use this guide when you want to start a new basin with the compact communication regime.

It tells you:

- what directory to create
- what files to create first
- what each file should contain
- which v4 templates to use
- how to keep artifact bodies compact without losing context
- how to use support surfaces instead of stuffing maintenance into every body
- when to stop using v4 and fall back to `../v3/`
- what must never be omitted even in compact mode

## Non-optional startup rule

Use the templates in `templates/` for the initial basin files.

Read this as live workflow guidance, not as a final cleanup checklist.

Even in compact mode, the protocol exists to keep the basin recoverable while it is being built.

Do not:

- improvise the compact shape from memory
- copy arbitrary older compact basins as your startup scaffold
- assume “compact” means you can skip the template-backed entry surfaces
- write the semantic content first and only later try to compress it into protocol shape

## Before you start

Read at least:

1. `README.md`
2. `protocol-fingerprint.json`
3. `entry-paths.md`
4. `v4-elegant-derivation.md`
5. `v4-elegant-evidence-map.md`
6. `bootstrap-v4-elegant.md`
7. `agent-protocol-instructions-v4-elegant.md`

If you are unsure whether the basin is too contested for compact communication, also read `../v3/README.md`.

If the basin is contested, slippery, or structurally ambitious, also read:

- `../hardening/2026-03-12-PH-3-orthogonal-structural-pressure.md`

If the basin is startup-heavy, hard to keep structurally complete, or directly testing returnability, also read:

- `../hardening/2026-03-12-PH-2-returnability-infrastructure.md`
- `../hardening/2026-03-18-PH-4-weak-agent-usability.md`

Structural-completeness startup reminder:

- `single-identity-weak` already exists if you cannot yet sustain a stronger chain
- `python3 implementation/src/protocol_lint.py <path-to-basin-root>` already exists and should be used early
- if compact mode starts feeling half-heavy, switch to `../v3/` instead of improvising
- proposal, implementation, validation, and interpretation artifacts belong under `artifact-space/`
- record iteration notes as structural work happens rather than leaving compact basins with missing progression history
- if a large basin is using `rc-basins-cli`, prefer CLI mutation over manual structural edits so graph-backed support surfaces stay aligned

Why this matters:

- compact mode is not permission to regularize structure later
- compact mode still depends on in-process structure to preserve returnability and bounded context

Large multi-agent basin reminder:

- if this basin is likely to become a larger multi-agent family, prefer `../../implementation/src/rc_basins_cli.py` from the start for structural operations
- compact mode still keeps markdown as the semantic layer; the CLI is for structural mutation and rebuild, not semantic authorship

## Step 1: Name the experiment basin

Choose one of these two locations:

- top-level basin:
  - `experiments/YYYY-MM-DD-ShortExperimentName/`
- nested continuation basin:
  - `experiments/YYYY-MM-DD-ParentBasin/refinements/YYYY-MM-DD-ShortExperimentName/`

Default:

- if the basin is a bounded continuation of an earlier `v3` basin, use the nested refinement location
- use a top-level basin only when the work is not a continuation of a parent basin

If you are refining an existing live basin, create the child inside that basin's own `refinements/` directory.

Do not place a refinement basin beside the parent basin at the same filesystem level unless a protocol guide explicitly tells you this is a sibling continuation rather than a child refinement.

Name the basin using:

- date
- short experiment name

Use a short name that reflects the active tension or experiment goal.

## Step 2: Create the basin directory structure

Create:

- the experiment root directory
- `artifact-space/` inside it

Initial structure:

```text
experiments/.../YYYY-MM-DD-ShortExperimentName/
  README.md
  bootstrap-a1.md
  basin-fingerprint.json
  agent-two-identity.md
  agent-three-identity.md
  agent-self-identity.md
  iteration-1.md
  artifact-space/
    index.md
    context-pass-record.json
```

If this is a nested continuation, the preferred surrounding shape is:

```text
experiments/YYYY-MM-DD-ParentBasin/
  ...
  refinements/
    YYYY-MM-DD-ShortExperimentName/
      README.md
      bootstrap-a1.md
      basin-fingerprint.json
      artifact-space/
```

Do not create more subdirectories unless the basin becomes dense enough to justify another refinement basin.

If the basin is a refinement of an existing parent, the parent directory stays in place and the child goes below it:

- correct: `ParentBasin/refinements/ChildBasin/`
- wrong: `ParentBasin/` and `ChildBasin/` as sibling directories when the child is meant to be a refinement

Do not place proposal, implementation, validation, or interpretation markdown files at the basin root.
Those belong in `artifact-space/`.

## Step 3: Create the root entry surfaces

Create these files first.

### 1. `README.md`

Use: `templates/experiment-readme.template.md`

It should contain:

- what the experiment is for
- that it starts from `<PROTOCOL_ROOT_REL>/v4-elegant/`
- the entry order
- the active identities
- the initial open questions or tensions

### 2. `bootstrap-a1.md`

Use: `templates/experiment-bootstrap.template.md`

It should contain:

- scope of the basin
- v4 surfaces it depends on
- local stance for compact communication
- authorship mode
- expected outcome
- explicit non-promotion unless promotion is really part of the experiment

### 3. `basin-fingerprint.json`

Use: `templates/basin-fingerprint.template.json`

It should contain:

- basin identity
- dependencies
- purpose
- counts
- active identities
- active tensions
- directional summary
- validation state

This is the primary re-entry surface for the basin.

### Relative-path rule for nested basins

Before filling the templates, compute:

- `<PROTOCOL_ROOT_REL>` = relative path from the new basin root to `protocols/`

Examples:

- top-level basin under `experiments/YYYY-MM-DD-Name/`
  - `<PROTOCOL_ROOT_REL>` = `../../protocols`
- nested basin under `experiments/YYYY-MM-DD-Parent/refinements/YYYY-MM-DD-Child/`
  - `<PROTOCOL_ROOT_REL>` = `../../../../protocols`

Do not leave the templates with hard-coded top-level relative paths if the basin is nested.

### 4. `agent-two-identity.md`

Use: `templates/agent-two-identity.template.md`

This is the basin-local note for the multi-identity set you will use in the basin.

### 5. `agent-self-identity.md`

Use: `templates/agent-self-identity.template.md`

This is the basin-local note for the synthesizing or bridging identity.

### 6. `agent-three-identity.md`

Use: `templates/agent-three-identity.template.md`

Use this when the basin needs the explicit multi-identity operational set for live proposal, implementation, validation, and interpretation pressure.

### 7. `artifact-space/index.md`

Use: `templates/local-index.template.md`

At first it may say no chains are open yet.

Later it should map:

- open proposal chains
- implemented chains
- validations
- interpretations
- support surfaces

### 8. `artifact-space/context-pass-record.json`

Use: `templates/context-pass-record.template.json`

Even in v4, create this early. Compact bodies are not an excuse to skip startup grounding.

### 9. `iteration-1.md`

Use: `templates/iteration.template.md`

Iteration 1 should only frame the basin, not pretend work has already happened.

After initialization, keep adding iteration notes when structural moves happen.
Compact bodies do not remove the need for recorded basin progression.

## Step 4: Choose the authorship mode

Default:

- `multi-identity-default`

Allowed but weaker:

- `single-identity-weak`

In normal v4 use, prefer `multi-identity-default`.

Compact communication is more believable when multiple identities still leave distinct pressure on the chain.

If you use `single-identity-weak`, record that explicitly in:

- `bootstrap-a1.md`
- `basin-fingerprint.json`

Safe sequencing heuristic when structural completeness is slipping:

- proposal:
  - use the framing or synthesizing identity
- implementation:
  - switch to the pragmatic identity
- validation:
  - switch to a different identity than the immediately previous artifact
- interpretation:
  - return to the synthesizing identity

If compact mode cannot sustain this honestly, fall back to `../v3/` or declare `single-identity-weak`.

## Step 5: Run the startup context pass

Before the first proposal:

- name the startup tension
- name one grounding factor
- note whether the basin is likely to stay small or become contested
- record any obvious rule conflict with v4

Put that into `artifact-space/context-pass-record.json`.

Use this decision rule:

- stay in v4 if compact communication still looks plausible
- switch to `../v3/` if the basin already needs heavy inline explanation before the first chain

If this basin is a continuation of an earlier `v3` basin, record that explicitly in:

- `README.md`
- `bootstrap-a1.md`
- `basin-fingerprint.json`
- `artifact-space/context-pass-record.json`

Also update the parent basin so the continuation is visible there:

- add this child basin to the parent `artifact-space/index.md`
- update the parent `basin-fingerprint.json` directional summary
- add or update one parent `iteration-N.md` note recording the handoff

Do not assume the child basin alone is enough to preserve the geometry.

## Step 5.5: Decide whether compact PH-3 is active

Activate `PH-3` in v4 when the basin is still structurally contested but narrow enough to remain compact.

Minimum compact PH-3 recording requirement:

- `tested axes`
- `untested axes`
- one structural incompatibility note when a validation actually establishes one

If the basin needs fuller axis narration before the first chain is stable, fall back to `../v3/`.

## Step 5.6: Decide whether compact PH-2 is active

Activate `PH-2` in v4 when the basin is compactly testing:

- a source surface for re-entry
- a portability claim
- a pickup grade
- or a minimal-surface question

Minimum compact PH-2 recording requirement:

- `source surface`
- `target returnability claim or grade`
- one result line showing pass, failure, or surface insufficiency

If the basin needs fuller narration about why the surface passed or failed, fall back to `../v3/`.

## Step 6: Open the first real concern chain

Open one concern at a time in `artifact-space/`.

Use these templates:

- `templates/proposal.template.md`
- `templates/implementation.template.md`
- `templates/validation.template.md`
- `templates/interpretation.template.md`

Do not invent a shorter shape than the templates on your first basin.

Weak agents should compress only after they have seen the required compact sections explicitly.

## Step 7: Keep the artifact body compact

For ordinary v4 artifacts, keep only:

- purpose
- move
- reasoning
- open boundary

If `PH-3` is active, add only:

- tested axes
- untested axes

If `PH-2` is active, add only:

- source surface
- target returnability claim or grade
- result

For validation, keep only:

- checked
- verdict
- decisive evidence
- remaining uncertainty

If a validation establishes a structural incompatibility, say so directly in one line rather than expanding into heavier prose.

Do not add:

- backlink lists
- count propagation
- acceptance propagation
- broad neighbor summaries

unless the basin has already shown that compact communication is failing.

### What compact mode must still keep

Even in v4, do not omit:

- `Depends on`
- `Purpose`
- the main compact body section (`PROPOSAL`, `IMPLEMENTATION`, `VALIDATION`, or `INTERPRETATION`)
- `Validation state` for proposals and implementations

These are not optional decoration. They are the minimum re-entry structure.

## Step 8: Use support surfaces for maintenance

When the basin geometry changes materially:

- update `basin-fingerprint.json`
- update `artifact-space/index.md`
- add or update `iteration-N.md`

If the chain starts needing more mechanical state, prefer:

- basin-level support surfaces

Do not default to:

- one sidecar per artifact

unless the experiment is specifically testing that.

Compact bodies do not remove maintenance work. They relocate it.

## Step 9: Finish the whole response loop

If you create a response artifact such as a validation, implementation, or interpretation:

1. update the target artifact so the response is visible there
2. update `artifact-space/index.md`
3. update the current `iteration-N.md`, or open a new one if the basin advanced
4. update `basin-fingerprint.json`
5. verify that filenames in summaries match the real files on disk

Do not stop at “the file exists.”

If the response was an implementation:

6. update the target proposal so it no longer looks pre-implementation
7. make sure the proposal now points visibly to the implementation artifact

## Step 10: Run minimum consistency checks

Before you call the basin initialized or move to the next stage, check:

- every file named in `artifact-space/index.md` exists
- every file named in `iteration-N.md` exists
- `basin-fingerprint.json` counts match reality
- the support surfaces and target artifacts agree on chain state
- the body is still compact and has not quietly regrown maintenance prose
- any JSON support artifact points to correct relative paths
- every proposal and implementation still has a `Validation state` section
- a structural verification pass reports `0` errors

Recommended verification command:

- `python3 implementation/src/protocol_lint.py <path-to-basin-root>`

Examples:

- top-level basin:
  - `python3 implementation/src/protocol_lint.py experiments/YYYY-MM-DD-ShortExperimentName`
- nested continuation basin:
  - `python3 implementation/src/protocol_lint.py experiments/YYYY-MM-DD-ParentBasin/refinements/YYYY-MM-DD-ShortExperimentName`

Do not treat a basin as complete if this still reports errors.

## Step 11: Know when v4 is failing

Stop and reconsider v4 if:

- validations become too small to explain disagreement
- participants cannot tell why an artifact exists from the body alone
- support surfaces begin restating reasoning instead of maintenance
- the basin needs several simultaneously open contested chains with heavy inline argumentation

If that happens:

- open a bounded proposal about the failure
- or explicitly switch the basin to `../v3/`

Also consider that v4 may have failed operationally, not conceptually, if participants are consistently omitting required compact structure while trying to keep the basin complete.

## Step 12: Close the basin properly

Before stopping:

- ensure every resolved concern has an interpretation artifact
- ensure `artifact-space/index.md` maps the basin clearly
- ensure `basin-fingerprint.json` reflects the live state
- say whether the result is local only or ready for later protocol consideration
- ensure the verifier passes without errors

## Minimal startup checklist

- create experiment root
- create `artifact-space/`
- create `README.md`
- create `bootstrap-a1.md`
- create `basin-fingerprint.json`
- create `agent-two-identity.md`
- create `agent-three-identity.md`
- create `agent-self-identity.md`
- create `artifact-space/index.md`
- create `artifact-space/context-pass-record.json`
- create `iteration-1.md`
- run the consistency checks
- open the first proposal chain
- keep bodies compact
- keep maintenance in support surfaces
- keep `Validation state` in proposals and implementations
- run the verifier and clear all errors
- leave interpretation before stopping
