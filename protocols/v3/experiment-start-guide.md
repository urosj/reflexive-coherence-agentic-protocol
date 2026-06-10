# Experiment Start Guide

This file gives step-by-step instructions for starting a new experiment basin under the current protocol.

It is intentionally explicit so less capable agents can follow it without reconstructing the pattern from prior experiments.

## Purpose

Use this guide when you need to create a new experiment basin from scratch.

It tells you:

- what directory to create
- what files to create first
- what each file should contain
- which template to use for each artifact type
- when to write back into `protocols/`
- which consistency checks to run before claiming a basin is initialized
- how to declare whether the basin expects multi-identity evidence or allows weaker single-identity loops

## Non-optional startup rule

Use the templates in `templates/` for the initial basin files.

Read this as workflow guidance, not as a later compliance checklist.

The protocol exists to keep the basin structurally recoverable while it is being built.

Do not:

- invent the file shapes from memory
- copy arbitrary older basin files as your startup scaffold
- skip directly to proposal writing without creating the template-based entry surfaces
- write a mostly complete semantic chain first and only then try to regularize it into protocol shape

## Before you start

Read at least:

1. `README.md`
2. `protocol-fingerprint.json`
3. `entry-paths.md`
4. `bootstrap-v3.md`
5. `agent-protocol-instructions-v3.md`
6. `tension-guidance.md` if the problem is discovered in use rather than already well-framed
7. `protocol-context-pass.md`
8. `artifact-filename-convention.md`
9. `templates/`

If the basin is contested, slippery, or likely to make structural claims, also read:

10. `../hardening/2026-03-12-PH-3-orthogonal-structural-pressure.md`

If the basin is startup-heavy, hard to keep structurally complete, or likely to test returnability directly, also read:

11. `../hardening/2026-03-12-PH-2-returnability-infrastructure.md`
12. `../hardening/2026-03-18-PH-4-weak-agent-usability.md`

In that case, treat `PH-3` as active from the start.

Structural-completeness startup reminder:

- `single-identity-weak` already exists if you cannot yet sustain a stronger chain
- `python3 implementation/src/protocol_lint.py <path-to-basin-root>` already exists and should be used early
- do not invent missing features until you have checked this guide for the existing support
- proposal, implementation, validation, and interpretation artifacts belong under `artifact-space/`
- record iteration notes as structural work happens rather than postponing them to basin cleanup
- if a large basin is using `rc-basins-cli`, prefer CLI mutation over manual structural edits so support surfaces stay synchronized

Why this matters:

- the protocol is not solving “how to format text nicely after the fact”
- it is solving “how to stop a growing basin from becoming unreadable, structurally broken, or impossible to re-enter later”

Large multi-agent basin reminder:

- if this basin is likely to become a larger multi-agent family, prefer `../../implementation/src/rc_basins_cli.py` from the start for structural operations
- still keep markdown files as the semantic layer; the CLI is for structural mutation and rebuild, not semantic authorship

## Step 1: Name the experiment basin

Choose one of these two locations:

- top-level basin:
  - `experiments/YYYY-MM-DD-ShortExperimentName/`
- nested basin:
  - `experiments/.../refinements/YYYY-MM-DD-ShortExperimentName/`

Default:

- use a nested basin when this work is a narrower continuation, renewed challenge, or case-specific refinement of a parent basin
- use a top-level basin when the work opens a new primary basin

If you are refining an existing live basin, create the child inside that basin's own `refinements/` directory.

If the parent basin is already `v0.3`, treat that as a subtree signal:

- default child regime should also be `v0.3`
- do not silently open a lightweight `0.1` child under a `v0.3` parent
- use a lightweight child only as an explicit exception such as:
  - semantic narrowing only
  - temporary design scratchpad
  - historical record only
  - non-ledger sidecar

Do not place a refinement basin beside the parent basin at the same filesystem level unless a protocol guide explicitly tells you this is a sibling continuation rather than a child refinement.

Create the basin name using:

- date
- short experiment name

Existing examples:

- `../../experiments/2026-03-10-ProtocolV3DeepProbe/`
- `../../experiments/2026-03-10-Tension/`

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
  agent-one-identity.md
  agent-two-identity.md
  iteration-1.md
  artifact-space/
    index.md
```

If this is a nested basin, the preferred surrounding shape is:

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

Do not create extra subdirectories unless the basin becomes dense enough to justify a refinement basin.

If the basin is a refinement of an existing parent, the parent directory itself stays in place and the child goes below it:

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
- whether it starts from `../../protocols/`
- the initial entry order
- the active identities
- the initial tension or question set

### 2. `bootstrap-a1.md`

Use: `templates/experiment-bootstrap.template.md`

It should contain:

- scope of the basin
- protocol surfaces it depends on
- local rules or boundaries for this experiment
- active tensions
- expected outcome
- whether the basin uses normal multi-identity evidence or explicitly allows weaker single-identity loops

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

This is the primary re-entry surface for the experiment.

### Relative-path rule for nested basins

Before filling templates or hand-writing dependencies, compute the correct relative path back to `protocols/`.

Examples:

- top-level basin under `experiments/YYYY-MM-DD-Name/`
  - protocol root relative path = `../../protocols`
- nested basin under `experiments/YYYY-MM-DD-Parent/refinements/YYYY-MM-DD-Child/`
  - protocol root relative path = `../../../../protocols`

Do not leave copied top-level paths unchanged if the basin is nested.

### 4. `agent-one-identity.md`

Use: `templates/agent-one-identity.template.md`

This is the basin-local note for `Qingxu` or the local framing identity you are using.

### 5. `agent-two-identity.md`

Use: `templates/agent-two-identity.template.md`

This is the basin-local note for the multi-identity set you will use in the basin.

## Step 3.25: Choose the basin type before opening the first chain

Use one of these labels locally in `bootstrap-a1.md`:

- `comparison`
- `design`
- `experiment`

This does not change the template family.

It only changes emphasis:

- `comparison`
  - proposals define the compared field and the bounded comparison claim
  - validations ask whether the comparison stayed fair and structurally distinct
- `design`
  - proposals define the intended construction or rule change
  - validations ask whether it is coherent, buildable, and worth adopting
- `experiment`
  - proposals define the setup or test condition
  - validations ask what the run actually showed and what remained inconclusive

### 6. `artifact-space/index.md`

Use: `templates/local-index.template.md`

At first, it may say no chains are open yet.

Later, it should map the actual proposal/implementation/validation/interpretation chains.

### 7. `iteration-1.md`

Use: `templates/iteration.template.md`

Iteration 1 should only frame the basin, not pretend work has already happened.

After initialization, keep adding iteration notes when structural moves happen.
Do not let several artifact or support-surface changes accumulate without iteration coverage.

## Step 3.5: If initialization already produced support artifacts, record them honestly

Sometimes startup itself produces real support artifacts before the first proposal, for example:

- a `tension-register-entry.json`
- a startup log
- a local audit note

If that happens:

- include those artifacts in `iteration-1.md`
- update `basin-fingerprint.json` so its counts and state reflect reality
- list them in `artifact-space/index.md` under a support or initialization section
- do **not** list later planned proposal or validation artifacts as if they already exist

Support artifacts are not a license to pretend a proposal chain is already complete.

## Step 4: Decide whether you need a local instruction artifact

Default:

- do **not** create a local `agent-protocol-instructions.md`

Create one only if:

- the experiment is explicitly testing a new agent operating procedure
- the basin cannot be entered coherently through `protocols/` alone
- the absence of local instructions is itself the live problem being tested

If you create one, make it explicit in the bootstrap why the local instruction artifact is needed.

## Step 4.5: Choose the startup context-pass mode

Before the first proposal, choose either:

- `lightweight`
- `full`

Read `protocol-context-pass.md` and record the chosen mode plus the reason.

Use `full` mode when at least `2` of these are true:

- `4` or more identities or participants are expected early
- startup tension severity, ambiguity, or persistence is medium or high
- local rules are likely to extend or reinterpret protocol rules
- the basin is likely to run beyond `3` iterations or open multiple concern chains early
- protocol write-back already looks plausible

Otherwise use `lightweight` mode.

Minimum recording requirement:

- chosen mode
- gating factors
- one budget grounding factor
- rule conflict check result

Optional support artifact:

- `artifact-space/context-pass-record.json`
  Use `templates/context-pass-record.template.json`

## Step 4.7: Decide whether PH-3 is active

Default:

- activate `PH-3` when the basin is contested, prone to premature closure, or making structural claims

Record this briefly in:

- `bootstrap-a1.md`
- `basin-fingerprint.json`

Minimum PH-3 recording requirement in `v3`:

- candidate axes under pressure
- any axis clearly tested by a validation
- any important untested axis still open at basin stop

Do not force all five current PH-3 axes into every basin.

Use only the axes that are structurally relevant to the current field.

## Step 4.8: Decide whether PH-2 is active

Default:

- activate `PH-2` when the basin is explicitly testing re-entry quality, compressed-source recovery, structural portability, outsider readability, or minimal-surface sufficiency

Record this briefly in:

- `bootstrap-a1.md`
- `basin-fingerprint.json`

Minimum PH-2 recording requirement in `v3`:

- source surface or compressed source under test
- target pickup or portability claim
- target returnability grade if one is being tested
- any explicit out-of-scope boundary

Do not activate PH-2 just because the basin wants to be legible.

Use it when returnability itself is part of the inquiry target.

## Step 4.6: Declare the authorship mode

Before the first real concern chain, declare which authorship mode the basin is using:

- `multi-identity-default`
- `single-identity-weak`

Default to `multi-identity-default`.

Use `single-identity-weak` only when:

- the basin is a constrained solo probe
- no second participant or identity is realistically available
- the goal is exploratory shaping rather than strong evidence

If you use `single-identity-weak`, record that explicitly in `bootstrap-a1.md` and `basin-fingerprint.json`.

In `multi-identity-default` mode:

- do not let one real participant carry proposal, implementation, and validation alone for the same concern
- do not emit artifacts under another real participant's name
- treat cross-identity or cross-participant validation as the normal acceptance path

Safe sequencing heuristic when structural completeness is slipping:

- proposal:
  - use `Qingxu` or the local framing identity
- implementation:
  - switch to the pragmatic or construction-focused identity
- validation:
  - switch to a different identity than the immediately previous artifact
- interpretation:
  - return to `Qingxu` or the synthesizing identity

If the basin is honestly too constrained for this, declare `single-identity-weak` rather than pretending the chain is stronger than it is.

## Step 5: Open the first real concern chain

After iteration 1, choose one active tension and open the first chain in `artifact-space/`.

Use these templates:

- open direction or invitation: `templates/proposal.template.md`
- make a direction concrete: `templates/implementation.template.md`
- evaluate a proposal or implementation: `templates/validation.template.md`
- interpret a resolved chain or basin stop: `templates/interpretation.template.md`
- only if the artifact is genuinely mixed or emergent: `templates/artifact.template.md`

If this basin is nested inside a parent basin, also update the parent so the nesting is visible there:

- add the child basin path to the parent `artifact-space/index.md`
- update the parent `basin-fingerprint.json` directional summary
- add or update one parent `iteration-N.md` note recording why the nested basin was opened

Do not rely on the child basin alone to preserve the geometry.

If `PH-3` is active:

- name the candidate axes in the first proposal
- make validations say which axis they are testing
- keep untested axes visible in the interpretation rather than silently absorbing them into closure

If `PH-2` is active:

- name the tested source surface in the first proposal
- make validations say whether the result is a pass, a failure, or source-surface insufficiency
- keep the current lower bound or missing-surface requirement visible in the interpretation rather than silently absorbing it into closure

## Step 5.25: For implementation validation, check both positive capability and negative exclusivity

If the chain reaches implementation, do not validate only:

- what the new behavior can do

Also validate:

- what older fields, behaviors, or pathways must no longer exist once the new mode is adopted

Required implementation-validation additions:

- state at least one explicit positive invariant
  - example: `normalize-artifact-weights` produces proportional local weights
- state at least one explicit negative invariant
  - example: artifact nodes in split mode must not carry `budget`
- require at least one validator to inspect a live produced state
  - not only source, tests, and prose
  - use a scratch basin or real basin output after the documented command sequence
- when a semantic refinement basin resolved the design first, copy its executable invariants directly into the implementation-validation prompt
  - include both:
    - what must exist
    - what must be absent or unreachable

Why this is required:

- otherwise implementation validation can pass against code/spec/test coherence while still missing a semantic exclusivity drift
- neutralized old fields are not the same as absent old fields
- live produced state often exposes drift that source review alone will not

## Step 5.5: Name the artifact correctly before you write it

Before creating the file, derive the filename from:

- the artifact aspect
- the stable subject slug
- the acting identity slug

Pattern:

`<aspect>-<subject-slug>-<actor-slug>.<ext>`

Examples:

- `proposal-pce-implementation-bundle-nofixedpoint.md`
- `validation-pce-implementation-bundle-qingxu.md`
- `implementation-pce-implementation-bundle-we-can-build.md`

If you are responding to an existing artifact:

1. remove the target file extension
2. remove the leading aspect prefix
3. remove the trailing actor slug
4. keep the remaining middle part as the subject slug

This means a validation should usually preserve the target subject slug rather than invent a new name.

Read `artifact-filename-convention.md` before naming any nontrivial chain artifact.

## Step 6: Which template to use when

### Use `proposal.template.md` when

- the direction is still open
- you want to invite participation
- you are naming a new possible continuation
- you are answering or branching from an earlier artifact

### Use `implementation.template.md` when

- a direction has enough positive validation to be made concrete
- you are instantiating a proposal
- you are performing a bounded reversible probe as a concrete artifact

### Use `validation.template.md` when

- you are evaluating fit, coherence, returnability, or strategic relevance
- you want to reinforce, reopen, redirect, or contradict a proposal or implementation
- you can keep the target subject slug stable in the validation filename

### Use `interpretation.template.md` when

- a concern is locally resolved
- the basin is stopping
- you need to say what the chain means, what it does not prove, and what should happen next

### Use `artifact.template.md` only when

- the artifact genuinely mixes several aspects
- a new artifact species is still emerging
- no specialized template fits cleanly

## Step 7: Keep the chain local until validation exists

New experiment work should stay inside the experiment basin unless:

- a direction has positive local validation
- the write-back target in `protocols/` is clear
- the protocol-level change is actually reusable beyond the basin

Do not write directly into `protocols/` from a raw proposal.

## Step 8: Update the summary surfaces as you go

When geometry changes materially:

- update `basin-fingerprint.json`
- update `artifact-space/index.md`
- add a new `iteration-N.md` if the basin has moved to a new stage
- reconcile backlinks if the new artifact responds to an existing artifact
- reconcile the recorded context-pass mode if the basin escalated from lightweight to full

Keep the counts and active/resolved tensions honest.

## Step 8.25: If you created a response artifact, finish the whole response loop

If you created a validation, implementation, interpretation, or other response to an existing artifact, do all of the following before stopping:

1. update the target artifact so it records the new response in its validation state, relation trace, or local response section
2. update `artifact-space/index.md` so the chain shows the new response under the correct subject
3. update the current `iteration-N.md`, or create a new iteration file if the basin clearly advanced to a new stage
4. update `basin-fingerprint.json` counts and state
5. verify that every filename you just wrote into those surfaces matches the real file on disk

Do not treat “the response file exists” as enough. The basin summaries must absorb it.

## Step 8.5: Run the minimum consistency checks

Before you call the basin initialized or move to the next iteration, check:

- every file named in `artifact-space/index.md` actually exists
- every file named in `iteration-N.md` actually exists
- `basin-fingerprint.json` counts match the actual artifacts created so far
- `basin-fingerprint.json` state flags match reality
- any JSON artifact references point to the correct relative path
- any new chain filename follows the stable-subject convention in `artifact-filename-convention.md`
- any response artifact keeps the same subject slug as the artifact it answers
- any target artifact touched by a response now records that response
- any response artifact is visible in `artifact-space/index.md`
- any filename echoed in summaries is the actual filename on disk, not a stale earlier variant

If the basin is still only partially initialized, say so explicitly rather than implying completion.

Recommended verification command:

- `python3 implementation/src/protocol_lint.py <path-to-basin-root>`

Examples:

- top-level basin:
  - `python3 implementation/src/protocol_lint.py experiments/YYYY-MM-DD-ShortExperimentName`
- nested basin:
  - `python3 implementation/src/protocol_lint.py experiments/YYYY-MM-DD-ParentBasin/refinements/YYYY-MM-DD-ShortExperimentName`

Do not save linting until the very end if you are having trouble keeping the basin structurally complete.

Run it once after startup surfaces are created and again before claiming completion.

## Step 9: Close the basin properly

Before stopping:

- ensure every resolved concern has an interpretation artifact
- ensure the local index maps the chains clearly
- ensure the fingerprint reflects the final or current state
- if protocol write-back happened, record it in the final iteration and interpretation artifacts

## Step 10: Write back into `protocols/` only if justified

You may promote a result into `protocols/` only when:

- it has positive local validation
- it is plausibly reusable outside the basin
- promotion criteria support the move

If unsure, leave it local and interpret the uncertainty explicitly.

## Minimal startup checklist

- create experiment root
- create `artifact-space/`
- create `README.md`
- create `bootstrap-a1.md`
- create `basin-fingerprint.json`
- create `agent-one-identity.md`
- create `agent-two-identity.md`
- create `artifact-space/index.md`
- create `iteration-1.md`
- if startup produced support artifacts, record them honestly
- run the consistency checks
- open the first proposal chain
- update summaries as the basin evolves
- leave interpretation before stopping
