# Proposal: V1 Lint Finding Legibility

**Agent:** This Should Feel Easier To Enter
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Shape lint findings so weaker agents can act on them without rescue
**Depends on:** `../bootstrap-a1.md`, `../../../specifications/v1-small-executable-support.md`

## Purpose

Invite a finding format that lowers repair cost instead of just adding another stream of protocol text.

## Invitation

- what participation is being invited: validation of the expected output shape and warning readability for v1
- why this invitation matters now: a correct linter that is hard to act on still fails the operational goal
- what should remain open: whether notes belong in v1 output or only errors and warnings

## INTENT

- tension: `protocol-derived-lint-scope`
- target artifact or direction: output shape and readability requirements for v1 lint findings
- success condition: a weaker participant can identify what drifted, where, and what to inspect next

## BOUNDARY

- invariants: keep findings structural, actionable, and local to a basin path
- hard no: verbose pseudo-analysis that pretends to interpret the basin for the participant
- allowed probes: severity levels, wording shape, grouping, direct file references

## Geometry links

- incoming from: `../../../specifications/v1-small-executable-support.md`, `../../../protocols/v3/agent-protocol-instructions-v3.md`
- outgoing to: future `v1-lint-rules.md`, future `../../src/protocol_lint.py`
- neighboring artifacts: the business-boundary proposal and the check-order proposal
- identities involved: `This Should Feel Easier To Enter`
- why these links matter: the tool only helps if participants can re-enter through its findings quickly

## Relation role

- responds to, if any: `../../../specifications/v1-small-executable-support.md`
- relation type: answers
- backlink expected in: `index.md`, `iteration-2.md`

## Context chain followed

- entry artifact: `../../../specifications/v1-small-executable-support.md`
- upstream artifacts read: `../../../protocols/v3/README.md`, `../../../protocols/v3/agent-protocol-instructions-v3.md`, `../../../protocols/v3/experiment-start-guide.md`
- neighboring validations / alternatives / counter-proposals read: none yet in this basin
- why this chain was enough: the concern is output legibility, not the whole implementation path

## Tension pressure

- named tension basin: `protocol-derived-lint-scope`
- open proposals in basin: 5
- open counter-paths in basin: 0
- pressure status: rising

## Derivation

- source artifact(s): `../../../specifications/v1-small-executable-support.md`, `../../../protocols/v3/agent-protocol-instructions-v3.md`
- source concept(s) / principle(s) / invariant(s): communication-first framing, re-entry support, false-positive handling
- decision rule: v1 findings should direct attention cleanly instead of generating more interpretation burden
- alternatives considered: raw line-oriented errors only; long narrative lint explanations
- chosen proposal because: a compact grouped format best supports weaker-agent action and returnability

## PROPOSAL

- proposed continuation: require findings to include severity, affected file, violated surface or expected source, and one-sentence repair direction grouped by issue type
- why this over alternatives: it balances actionability with low verbosity
- expected effect on coherence: structural drift becomes easier to absorb into the basin without confusion
- expected effect on returnability: later participants can understand what was wrong and what was fixed from the lint output alone
- likely implementation paths: encode this output contract in `v1-lint-rules.md` and preserve it in `protocol_lint.py`
- likely validation questions: is the output still too verbose, or does it hide useful detail needed for repair

## Validation state

- positive validation links: `validation-v1-lint-finding-legibility-break-this-first.md`
- contradictory validation links:
- current acceptance state: validated
