# V5 Implementation Authorization Packet

## Purpose

This basin decides whether the experiment-local v5 candidate is ready for a
separate implementation move that creates `protocols/v5`.

It exists as a distinct basin because the remaining issue is no longer general
v5 design. The remaining issue is exact implementation authorization: file
inventory, selector/guide diffs, link/path checks, claim ceiling, and final
decision vocabulary.

## Local stance

- this basin uses graph-authoritative global structure via `artifact-space/graph.json`
- this basin keeps markdown as the semantic layer
- structural relations should be mutated through `rc-basins-cli`, not by hand-editing support surfaces unless recovery is required
- this basin does not create `protocols/v5`
- this basin does not edit stable selector surfaces
- this basin may authorize a later implementation move only after validation
  and synthesis

## Entry order

1. `basin-fingerprint.json`
2. `bootstrap-a1.md`
3. `artifact-space/index.md`
4. `artifact-space/graph.json`
5. `artifact-space/proposal-v5-implementation-authorization-packet-codex.md`

## Active identities

- `Qingxu`
- `codex`
- `basin-engineer`
- `conversation-ux`
- `invariant-math`
- `field-sociologist`
- `operating-viability`
- `learning-facilitator`
- `minimum-agent-runner`
- `consensus-steward`

## Current State

### Terminology clarification (2026-08-15)

In this July packet, `implementation` means installation of the protocol's
Markdown/JSON surfaces at `protocols/v5` plus bounded selector edits. It does
not mean executable software implementation. The staged seven-file result is
therefore a protocol specification candidate. Any router, record validator,
transition engine, CLI/API integration, or executable tests require a separate
software-implementation proposal and basin.

The proposal packet is validated, repaired, rechecked, and interpreted.

It makes concrete:

- exact future `protocols/v5` seven-file inventory;
- source candidate paths and required adaptations;
- stable selector wording;
- selector and guide-surface diff plan;
- link/path check plan;
- implementation stop conditions;
- final decision vocabulary.

Current state:

```text
ready_for_protocols_v5_implementation
```

`protocols/v5` is still not created.

Seven-role validation found repair needs and the packet was repaired in place.
Targeted recheck from the affected roles was positive.

Accepted implementation envelope:

- create exactly `protocols/v5/` with the seven named files;
- update only `protocols/README.md`, `protocols/ProtocolGuide.md`,
  `FIRST_PASS_GUIDE.md`, and root `README.md`;
- preserve action-owner labels, route/action invariants, record-floor
  invariants, pressure safeguards, and claim ceiling;
- run the packet's link/path checks;
- stop on any packet stop condition.

## Decision Options

The final interpretation for this basin must choose one:

```text
ready_for_protocols_v5_implementation
accepted_after_small_repair
not_ready
```

## Open Questions

1. Has the later implementation preserved the exact authorized file and
   selector/guide envelope?
2. Did link/path checks pass after implementation?
3. Did any implementation stop condition fire?
