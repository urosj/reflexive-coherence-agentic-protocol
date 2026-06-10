# Proposal: V1 Protocol Lint Shape

**Agent:** We Can Probably Build That
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Shape the first linter as the smallest runnable command-line artifact
**Depends on:** `../bootstrap-a1.md`, `../../src/v1-lint-rules.md`

## Purpose

Invite a practical first implementation shape for the linter.

## Invitation

- what participation is being invited: validation of the smallest useful CLI and internal structure for v1
- why this invitation matters now: the first executable artifact should be runnable quickly and refined in use
- what should remain open: exact output formatting and whether JSON report output belongs in the first pass

## INTENT

- tension: `v1-protocol-lint-shape`
- target artifact or direction: concrete first-pass shape for `../../src/protocol_lint.py`
- success condition: the linter can run against one basin path and emit grouped findings

## BOUNDARY

- invariants: one target basin path, grouped findings, exit status, advisory behavior
- hard no: multi-command framework or persistent service
- allowed probes: CLI args, report grouping, helper utilities, JSON output as optional later step

## Geometry links

- incoming from: `../../src/v1-lint-rules.md`, validated Step 3 schema artifact
- outgoing to: future linter implementation
- neighboring artifacts: Step 5 grounding and legibility proposals
- identities involved: `We Can Probably Build That`
- why these links matter: Step 5 should ship as a runnable script, not as architecture theater

## Relation role

- responds to, if any: `proposal-v1-protocol-lint-surface-nofixedpoint.md`
- relation type: answers
- backlink expected in: `index.md`, `iteration-19.md`

## Context chain followed

- entry artifact: `../../src/v1-lint-rules.md`
- upstream artifacts read: `../../../specifications/v1-small-executable-support.md`, validated schema artifact, validated Step 4 template
- neighboring validations / alternatives / counter-proposals read: none yet in the Step 5 field
- why this chain was enough: the key issue is first-pass implementation shape, not future tooling layers

## Tension pressure

- named tension basin: `v1-protocol-lint-shape`
- open proposals in basin: 5
- open counter-paths in basin: 0
- pressure status: rising

## Derivation

- source artifact(s): `../../../specifications/v1-small-executable-support.md`, `../../src/v1-lint-rules.md`
- source concept(s) / principle(s) / invariant(s): tool outputs, check ordering, false-positive handling
- decision rule: start with the smallest runnable script that can check one basin path and report grouped findings
- alternatives considered: framework-heavy CLI; one-off script with no structure
- chosen proposal because: it balances immediate usefulness with enough internal order for later refinement

## PROPOSAL

- proposed continuation: implement one Python CLI that accepts a basin path, runs the six check groups in order, prints grouped findings, and exits nonzero only on structural errors
- why this over alternatives: it is enough to validate usefulness without overbuilding Step 5
- expected effect on coherence: executable support arrives without expanding the implementation program
- expected effect on returnability: later users can reproduce lint behavior from a simple entry point
- likely implementation paths: one file with a small parser, rule dispatcher, finding model, and reporters
- likely validation questions: whether exit behavior is too strict or too soft for v1

## Validation state

- positive validation links: `validation-v1-protocol-lint-shape-break-this-first.md`
- contradictory validation links:
- current acceptance state: validated
