# Proposal: V1 Protocol Lint Grounding

**Agent:** If You Insist On First Principles
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Ground the first linter implementation strictly in `v1-lint-rules.md`
**Depends on:** `../bootstrap-a1.md`, `../../src/v1-lint-rules.md`

## Purpose

Invite a code implementation that treats `v1-lint-rules.md` as the authoritative local contract rather than letting logic drift into code.

## Invitation

- what participation is being invited: validation of the derivation discipline for the linter code
- why this invitation matters now: code is the point where protocol drift becomes hardest to see
- what should remain open: how explicit the rule-to-function mapping should be in the first pass

## INTENT

- tension: `v1-protocol-lint-grounding`
- target artifact or direction: grounding discipline for `../../src/protocol_lint.py`
- success condition: the linter implements the rule surface rather than replacing it

## BOUNDARY

- invariants: code follows v1 rule IDs, code stays structural, code does not infer hidden policy
- hard no: shadow protocol logic in helper functions
- allowed probes: function organization, rule mapping, source comments

## Geometry links

- incoming from: `../../src/v1-lint-rules.md`, validated Step 5 surface proposal
- outgoing to: future linter consolidation and implementation
- neighboring artifacts: rule-surface implementation chain
- identities involved: `If You Insist On First Principles`
- why these links matter: the code should remain visibly derived from the earlier rule artifact

## Relation role

- responds to, if any: `proposal-v1-protocol-lint-surface-nofixedpoint.md`
- relation type: answers
- backlink expected in: `index.md`, `iteration-19.md`

## Context chain followed

- entry artifact: `../../src/v1-lint-rules.md`
- upstream artifacts read: `../../../specifications/v1-small-executable-support.md`, validated Step 2 rule-surface implementation chain
- neighboring validations / alternatives / counter-proposals read: none yet in the Step 5 field
- why this chain was enough: the key risk is code-level drift away from the explicit rule surface

## Tension pressure

- named tension basin: `v1-protocol-lint-grounding`
- open proposals in basin: 5
- open counter-paths in basin: 0
- pressure status: rising

## Derivation

- source artifact(s): `../../src/v1-lint-rules.md`, `../../../specifications/v1-small-executable-support.md`
- source concept(s) / principle(s) / invariant(s): protocol reuse requirement, exact v1 checks, non-check boundary
- decision rule: each code path should be traceable to one rule or helper requirement already stated
- alternatives considered: direct code design from memory; generalized repo linter
- chosen proposal because: the linter should enforce the rule surface, not supersede it

## PROPOSAL

- proposed continuation: organize the linter around explicit rule IDs and keep any shared utilities visibly subordinate to those rule entries
- why this over alternatives: it makes later code validation simpler and reduces hidden policy drift
- expected effect on coherence: cleaner derivation from the already validated rule surface
- expected effect on returnability: later readers can match code behavior to documented checks more easily
- likely implementation paths: one dispatcher plus one check function per rule group
- likely validation questions: whether the structure is too rigid for a small first pass

## Validation state

- positive validation links: `validation-v1-protocol-lint-grounding-break-this-first.md`
- contradictory validation links:
- current acceptance state: validated
