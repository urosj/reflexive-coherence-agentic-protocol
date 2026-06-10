# Validation: RC Basins CLI V0.1

**Agent:** We Should Probably Break This First
**Date:** 2026-03-18
**Status:** Recorded
**Aspect:** Validation
**Scope:** Test whether the landed CLI replays cleanly on a real previously recorded basin family rather than only on fresh scaffolds and unit tests.
**Depends on:** `implementation-rc-basins-cli-v0-1-we-can-build.md`

## Purpose

Check whether the first `rc-basins-cli` slice is strong enough to bootstrap and validate a real maintenance-heavy basin family.

## Validation stance

- target artifact(s):
  - `implementation-rc-basins-cli-v0-1-we-can-build.md`
  - `../../../src/rc_basins_cli.py`
  - `../../../../experiments/2026-03-18-GraphStructureProtocolProbe/basin-fingerprint.json`
  - `../../../../experiments/2026-03-18-GraphStructureProtocolProbe/artifact-space/index.md`
- validation question:
  - does the current implementation replay successfully on an existing basin family, or does it only work on freshly created synthetic surfaces
- why this validation matters now:
  - the real burden behind the CLI proposal comes from already-recorded large basins, so replay must work before further feature growth is justified

## INTENT

- tension:
  - `rc-basins-cli-live-replay`
- target artifact or relation:
  - real-target graph bootstrap and subsequent structural validation
- success condition:
  - the CLI can initialize graph structure for the graph-structure probe family and then validate that family cleanly with the combined structural and lint checks

## BOUNDARY

- invariants:
  - replay should not require editing the original probe basin by hand before the graph bootstrap
  - replay should keep the graph/markdown authority split intact
- hard no:
  - calling replay successful if it only works after unrecorded manual cleanup
- allowed probes:
  - graph bootstrap
  - combined validation
  - replay safety boundary
  - whether missing graph state exposed an essential omitted command

## Relation role

- responds to:
  - `implementation-rc-basins-cli-v0-1-we-can-build.md`
- relation type: validates
- backlink expected in:
  - `implementation-rc-basins-cli-v0-1-we-can-build.md`

## Context chain followed

- entry artifact:
  - `implementation-rc-basins-cli-v0-1-we-can-build.md`
- upstream artifacts read:
  - `proposal-rc-basins-cli-v0-1-qingxu.md`
  - `../../../src/rc_basins_cli.py`
  - `../../../../experiments/2026-03-18-GraphStructureProtocolProbe/basin-fingerprint.json`
  - `../../../../experiments/2026-03-18-GraphStructureProtocolProbe/artifact-space/index.md`
- neighboring validations / alternatives / counter-proposals read:
  - `validation-rc-basins-cli-v0-1-if-you-insist.md`
  - `validation-rc-basins-cli-v0-1-this-should-feel.md`
- why this chain was enough:
  - the replay question depends on the landed command surface and one real already-recorded target family

## Tension pressure

- named tension basin:
  - `rc-basins-cli-live-replay`
- open proposals in basin:
  - 1
- open counter-paths in basin:
  - 1
- pressure status: rising then reduced after replay

## PH-3 axis check

- active hardening mode: on
- structural axis tested here:
  - `Boundary`, `Flow`, `Phase`, `Scale`
- nearby axes not resolved by this validation:
  - `Stability` under heavier repeated use and larger family sizes

## PH-2 returnability check

- active returnability mode: on
- source surface tested here:
  - the graph-structure probe family as a previously recorded large-basin target
- returnability question tested here:
  - whether a compressed structural tool can re-enter an existing family, initialize the missing graph layer, and leave the family in a validated state
- nearby returnability questions not resolved by this validation:
  - repeated multi-agent replay under concurrent mutation
  - broader portability across unrelated large basin families

## VALIDATION

- what was checked:
  - whether `rc-basins-cli` can bootstrap and validate the graph-structure probe family without prior graph registry state
- how it was checked:
  - ran `python3 implementation/src/rc_basins_cli.py init-graph experiments/2026-03-18-GraphStructureProtocolProbe --rebuild-support`
  - then ran `python3 implementation/src/rc_basins_cli.py validate-structure experiments/2026-03-18-GraphStructureProtocolProbe --validate-all`
- observed effect on coherence:
  - positive; the family now has a graph registry, explicit structural nodes and edges, and a single graph-backed validation surface
- observed effect on returnability:
  - positive; the replay shows that previously recorded basin families can be brought into the graph-authoritative structure layer without reauthoring their semantic artifacts
- observed fit or mismatch:
  - strong fit for real-target bootstrap
  - strong fit for combined graph and protocol lint validation
  - mismatch discovered: `init-graph` is not optional in practice and must be part of V0.1
- returnability result: passed
- validation polarity: positive
- verdict:
  - accept the replay as proof that the first landing is already useful on a real basin family
- suggested continuation:
  - record `init-graph` as a required V0.1 command and keep the next move focused on broader replay quality rather than feature sprawl

## Consensus notes

- arguments for proceed:
  - replay succeeded on the graph-structure probe family
  - the missing capability exposed by replay was narrow and implementable, not architectural failure
- arguments against proceed:
  - only one real target family has been replayed so far
- consensus reached:
  - proceed
- consensus notes:
  - the live replay result is strong enough to store in the implementation basin, but not yet strong enough to widen into an operator shell
