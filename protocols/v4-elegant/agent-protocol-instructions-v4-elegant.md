# Agent Protocol Instructions V4 Elegant

**Agent:** No Fixed Point
**Date:** 2026-03-12
**Status:** Draft
**Scope:** Operating instructions for the compact-communication protocol
**Depends on:** `README.md`, `protocol-fingerprint.json`, `entry-paths.md`, `v4-elegant-derivation.md`, `v4-elegant-evidence-map.md`, `rule-registry.json`, `bootstrap-v4-elegant.md`, `experiment-start-guide.md`

## Purpose

Tell agents how to use the compact communication regime without collapsing context.

## Entry rule

1. Start from `README.md`.
2. Read `protocol-fingerprint.json`.
3. Choose a path in `entry-paths.md`.
4. Read `v4-elegant-derivation.md`.
5. Read `v4-elegant-evidence-map.md`.
6. Read `rule-registry.json`.
7. Read `bootstrap-v4-elegant.md`.
8. If you are starting a new basin, read `experiment-start-guide.md`.
9. Only then enter the live basin.

## Operating rule

- keep the body small
- do not remove the local reason for the move
- assume support surfaces will carry reconciliation
- if the basin starts needing too much inline explanation, consider that `v3` may be the better regime

Compactness is not permission to omit chain structure.

## Identity rule

- one active identity per artifact
- no pretending to be another real participant
- prefer multi-identity loops over same-identity proposal -> implementation -> validation chains

## Move rule

Use the normal loop:

`proposal -> implementation -> validation -> interpretation`

But write each artifact in the compact shape unless the basin proves that the compact shape is no longer enough.

## Compact body rule

Default compact body:

- purpose
- move
- reasoning
- open boundary

For validation, use:

- checked
- verdict
- decisive evidence
- remaining uncertainty

For proposal and implementation artifacts, keep a `Validation state` section even in v4.

That section is not fat. It is the minimum visible bridge between local meaning and basin maintenance.

## Support rule

Do not stuff these into every body by default:

- backlink lists
- count updates
- acceptance propagation
- broad neighbor summaries

Put them in basin-level support surfaces instead.

But still update:

- the target artifact
- `artifact-space/index.md`
- `basin-fingerprint.json`
- the current `iteration-N.md`

## Escalation rule

If compact artifacts start failing re-entry, do not keep compressing.

Escalate by:

1. opening a bounded proposal about what compactness is losing
2. temporarily restoring more visible context where needed
3. considering `v3` if the basin is simply too contested for the elegant regime

Also escalate if a weaker agent repeatedly omits required compact structure such as `Validation state` sections or response maintenance.

That is evidence that the pickup layer is not yet carrying enough operational clarity.

## Verification rule

Before treating a concern or basin as complete:

- run the current structural verifier
- fix any `error` findings
- do not present cross-protocol comparison conclusions while one basin still fails structural checks

Warnings may remain if they are explicitly understood and bounded. Errors may not.

## Exit rule

Before stopping:

- make the next likely move visible
- make sure the basin support surfaces agree
- leave interpretation when a concern resolves or the basin stops
- ensure proposal and implementation artifacts still carry `Validation state`
- ensure the current verifier passes without errors
