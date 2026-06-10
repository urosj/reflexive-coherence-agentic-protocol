# Protocol Implementation Gap And Resolution Plan

## Purpose

This document states the current gap between the protocol as a successful research prototype and the protocol as a usable implementation system.

It also defines the current resolution plan for closing that gap.

## Current verdict

The repository demonstrates that reflexive-coherence coordination is possible.

What it does not yet demonstrate is that the protocol can be used reliably without sustained high attention from a strong participant.

The current protocol is therefore:

- conceptually strong
- experimentally promising
- operationally expensive
- not yet sufficiently automated

## Main implementation gap

The protocol currently depends on disciplined manual attention for tasks that should be partially automated.

This creates five implementation gaps.

### 1. Pickup gap

Re-entry cost is too high.

Participants must read too many surfaces before acting, especially weaker agents and humans.

Current symptom:

- the protocol preserves backstory well
- but it does not yet compress it well enough for practical reuse

### 2. Enforcement gap

There is no executable validator or linter layer.

The protocol depends on people or agents remembering to:

- keep filenames coherent
- update backlinks
- update indexes
- update fingerprints
- keep counts and states synchronized

Current symptom:

- the protocol knows what good practice is
- but it does not automatically check whether that practice was followed

### 3. Implementation-validation gap

The protocol is good at producing proposals, implementations, validations, and interpretations.

It is still weak at re-entering after implementation and evaluating the implementation in live use.

Current symptom:

- a chain often feels complete once implementation exists
- but real protocol maturity only starts after implementation is used, validated, and possibly reopened

### 4. Empirical-evaluation gap

The protocol has open questions and promotion logic, but its pass/fail criteria are still not operational enough.

Current symptom:

- rules can be `validated-local` or `probe-proven`
- but failure conditions, measurable regressions, and reopening triggers are still too implicit

### 5. Communication-support gap

The protocol is correctly framed as open probing through communication and coordination.

But the current tooling layer does not yet actively support that loop.

Current symptom:

- proposal -> implementation -> validation -> interpretation is defined
- but there is no assistance layer that helps participants move through that loop cleanly

## Design constraint

The goal is not to turn the protocol into a rigid workflow engine.

The implementation must support communicative open probing, not replace it.

Automation should:

- reduce friction
- reduce drift
- lower attention cost
- preserve reasoning visibility

Automation should not:

- hide derivation
- collapse participation into command execution
- remove the need for interpretation
- replace the chain with dashboards alone

## Resolution direction

The implementation work should proceed in four connected tracks.

### Track 1. Protocol state support

Build machine-readable support for the live state of a basin.

Target outputs:

- basin validators
- chain consistency checks
- fingerprint/index/count reconciliation
- link and filename verification

Goal:

make protocol hygiene executable rather than merely remembered

### Track 2. Context compression

Build ways to reduce pickup cost without losing derivation and evidence.

Target outputs:

- compact re-entry packets
- generated summaries from evidence chains
- bounded context views for agents
- protocol state snapshots derived from live artifacts

Goal:

let weaker agents enter the protocol without rereading the whole field every time

### Track 3. Implementation-in-use validation

Make post-implementation re-entry a first-class part of the protocol.

Target outputs:

- implementation re-entry checklist
- in-use validation artifacts and templates
- explicit reopen criteria after implementation
- implementation health markers in basin fingerprints

Goal:

treat implementation as the start of another evaluation loop, not the end of the chain

### Track 4. Empirical pass/fail criteria

Define sharper criteria for when protocol moves helped, failed, regressed, or should be reopened.

Target outputs:

- measurable protocol quality indicators
- explicit falsification triggers
- promotion/demotion rules tied to observed outcomes

Goal:

move the protocol from “coherent narrative” toward “coherent and testable system”

## Proposed implementation sequence

### Phase 1. Integrity tooling

Build the lowest-level executable protocol checks first.

This should include:

- artifact naming checks
- required-section checks
- backlink presence checks
- index and fingerprint reconciliation checks
- missing-file detection

Why first:

because every later automation layer depends on trustworthy basin state

### Phase 2. Context engine support

Build startup and re-entry support from the now-checkable protocol state.

This should include:

- startup context-pass support
- re-entry context generation
- compact agent pickup support

Why second:

because context compression without integrity checks will just compress drift

### Phase 3. Implementation-in-use loop

Build the protocol layer that evaluates implemented changes in live use.

This should include:

- explicit post-implementation re-entry
- in-use validation artifacts
- reopen-on-observed-friction paths

Why third:

because the protocol currently overvalues implementation completion

### Phase 4. Metrics and falsification

Build empirical criteria on top of the above.

This should include:

- protocol health indicators
- measurable regressions
- promotion/demotion signals

Why fourth:

because metrics without working operational traces will be shallow

## Initial implementation target

The first implementation target should be:

an executable protocol integrity layer for basin artifacts

This is the smallest move that:

- lowers attention cost
- catches drift early
- supports weaker agents
- prepares later automation

## Minimum success condition

This implementation effort is succeeding if a weaker agent can:

1. start from `protocols/`
2. create or continue a basin
3. receive machine-checkable feedback on protocol drift
4. re-enter after implementation
5. validate implementation in use

without a strong participant manually repairing the basin every time

## Open questions

- Which integrity checks should be mandatory versus advisory?
- How much context compression is possible before derivation becomes too lossy?
- How should post-implementation validation be represented in the artifact model?
- Which quality indicators are genuinely empirical rather than cosmetic?
- How much automation can be introduced before the protocol loses communicative openness?
