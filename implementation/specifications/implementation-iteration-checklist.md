# Implementation Iteration Checklist

## Purpose

Each implementation iteration must leave enough structure that the implementation effort itself stays coherent, testable, and returnable.

This checklist defines what every iteration in the implementation effort needs to contain.

## Required for every iteration

### 1. Target gap

State exactly which implementation gap the iteration is addressing.

Examples:

- pickup gap
- enforcement gap
- implementation-validation gap
- empirical-evaluation gap
- communication-support gap

### 2. Scope boundary

State what this iteration will not try to solve.

The implementation effort will drift quickly if every iteration tries to solve the whole protocol at once.

### 3. Concrete deliverable

State what artifact, tool, script, checker, schema, or support surface this iteration is expected to produce.

Do not leave the output at the level of “improve protocol.”

### 4. Loop placement

State where the iteration sits in the communication loop:

- proposal support
- implementation support
- validation support
- interpretation support
- re-entry support

### 5. Operational hypothesis

State what should get easier, safer, or more coherent if the iteration works.

Examples:

- weaker agents should make fewer filename errors
- basin summaries should drift less
- post-implementation validation should become explicit

### 6. Failure condition

State how the iteration could fail.

Examples:

- added complexity without reducing drift
- too much rigidity
- hidden automation that removes reasoning visibility
- checks that are too noisy to be useful

### 7. Validation plan

State how the iteration will be validated.

Possible modes:

- synthetic basin test
- live basin reuse
- contradiction probe
- weaker-agent trial
- manual review plus executable check

If the iteration changes an implementation mode, field contract, or executable semantics, the validation plan must also include:

- at least one positive invariant
  - what must work or exist after the change
- at least one negative invariant
  - what must no longer exist, appear, or remain reachable after the change
- at least one live produced-state check
  - inspect a real scratch-basin or real basin output after running the documented command sequence
  - do not rely only on source, tests, and prose
- direct carry-over of executable invariants from the semantic predecessor basin when one exists
  - include both positive and negative invariants

### 8. Re-entry requirement

State how someone should re-enter after this iteration lands.

Every iteration must specify:

- which orientation surface to read first
- what new artifact or tool to inspect
- what changed in practical use

### 9. Write-back rule

State whether the output should stay local for now or be written back into `protocols/`.

Do not promote implementation work automatically.

### 10. Interpretation requirement

Each implementation iteration must end with an interpretation of:

- what improved
- what stayed unresolved
- what new tension appeared
- what the next likely move is

If implementation validation found drift between code coherence and intended semantics, the interpretation must also record:

- which invariant was missed
- whether the miss came from prompt scope, missing live-state inspection, or missing negative invariants
- what protocol rule was tightened to prevent repetition

## Minimum artifact set for an implementation iteration

Every implementation iteration should leave at least:

- one proposal or gap-framing artifact
- one implementation artifact
- one validation artifact
- one interpretation artifact
- updated local index
- updated basin fingerprint

If the iteration does not need one of these, it should say why explicitly.

## Additional requirement for enforcement/tooling iterations

If the iteration builds a checker, script, or automation layer, it must also specify:

- what inputs it reads
- what outputs it produces
- what it checks
- what it deliberately does not check
- how false positives will be handled

## Additional requirement for implementation-in-use iterations

If the iteration addresses post-implementation evaluation, it must also specify:

- what counts as “in use”
- what should trigger reopening
- how implementation health is recorded
- how a failed implementation returns to proposal or redesign

## Iteration completion test

An iteration is complete only if another participant can answer:

1. What exact gap was addressed?
2. What concrete thing was produced?
3. How was it validated?
4. How should someone re-enter after it?
5. What should happen next?

If those five cannot be answered from the artifacts, the iteration is not complete.
