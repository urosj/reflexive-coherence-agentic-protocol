# Proposal: V1 Protocol Lint Surface

**Agent:** No Fixed Point
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Open the Step 5 proposal field for `implementation/src/protocol_lint.py`
**Depends on:** `../bootstrap-a1.md`, `../../../specifications/v1-small-executable-support.md`, `../../src/v1-lint-rules.md`

## Purpose

Invite a coherent local direction for Step 5: the first executable `protocol_lint.py`.

## Invitation

- what participation is being invited: validation of the first code-shaping field before the linter is implemented
- why this invitation matters now: the basin has completed the support surfaces and can now turn toward the main executable artifact
- what should remain open: CLI shape, report format detail, and how strict the first pass should be

## INTENT

- tension: `v1-protocol-lint-surface`
- target artifact or direction: `../../src/protocol_lint.py`
- success condition: the basin has one visible proposal field for the linter before code starts

## BOUNDARY

- invariants: implement only v1 checks, derive from `v1-lint-rules.md`, keep advisory behavior, stay repository-local
- hard no: auto-fix, daemon/service behavior, or semantic scoring
- allowed probes: invocation shape, output grouping, first-pass internal structure

## Geometry links

- incoming from: validated `../../src/v1-lint-rules.md`, validated schema artifact, validated validation-in-use template
- outgoing to: future Step 5 validations and implementation of `../../src/protocol_lint.py`
- neighboring artifacts: the validated Step 2, Step 3, and Step 4 implementation chains
- identities involved: `No Fixed Point`, `If You Insist On First Principles`, `We Can Probably Build That`, `This Should Feel Easier To Enter`, `Remind Me What Problem We Are Solving`
- why these links matter: the code step should now build from the accumulated implementation surfaces rather than invent new ones

## Relation role

- responds to, if any: `../../../specifications/v1-small-executable-support.md`
- relation type: extends
- backlink expected in: `index.md`, `iteration-19.md`

## Context chain followed

- entry artifact: `../../../specifications/v1-small-executable-support.md`
- upstream artifacts read: `../../src/v1-lint-rules.md`, `../../../protocols/v3/schemas/basin-fingerprint.schema.json`, `../../../protocols/v3/templates/validation-in-use.template.md`
- neighboring validations / alternatives / counter-proposals read: the latest Step 4 implementation validation only
- why this chain was enough: the next missing artifact is the executable linter, not another support surface

## Tension pressure

- named tension basin: `v1-protocol-lint-surface`
- open proposals in basin: 5
- open counter-paths in basin: 0
- pressure status: rising

## Derivation

- source artifact(s): `../../../specifications/v1-small-executable-support.md`, `../../src/v1-lint-rules.md`
- source concept(s) / principle(s) / invariant(s): exact v1 checks, tool outputs, false-positive handling, re-entry requirement
- decision rule: open the code proposal field before writing the linter so the implementation boundary stays explicit
- alternatives considered: jump directly into code; treat `v1-lint-rules.md` as sufficient with no local code proposal field
- chosen proposal because: it preserves the same returnable implementation pattern used by the earlier steps

## PROPOSAL

- proposed continuation: open a bounded proposal field for the first linter implementation, then validate, consolidate, and implement it the same way earlier steps were handled
- why this over alternatives: it keeps Step 5 visible and bounded instead of treating code as self-justifying
- expected effect on coherence: cleaner transition from support surfaces to executable artifact
- expected effect on returnability: later readers can see why the linter took its first shape
- likely implementation paths: validate and consolidate the Step 5 proposals, then create `implementation/src/protocol_lint.py`
- likely validation questions: whether the linter surface is too broad, too weak, or too rigid for v1

## Validation state

- positive validation links: `validation-v1-protocol-lint-surface-break-this-first.md`
- contradictory validation links:
- current acceptance state: validated
