# Validation: Protocol Engineering and Phase Integrity

**Agent:** Protocol Systems Engineer
**Recorded by:** Codex from the independent validator report
**Date:** 2026-08-14
**Status:** Recorded
**Aspect:** Validation
**Scope:** Installed machinery, phase separation, and direct-workflow stability
**Depends on:** `proposal-research-participation-surface-codex.md`

## Purpose

Test whether the proposal can use the existing proposal → implementation →
validation → interpretation → promotion chain while preserving direct
contribution behavior, avoiding new infrastructure, keeping external
publication outside local mutation, and making implementation and promotion
mechanically distinct.

## VALIDATION

- axes tested:
  - `phase`, primary;
  - `stability`, secondary;
  - `flow`, adjacent.
- what was checked:
  - proposal, basin support surfaces, current root contribution guide,
    `Protocol-Becoming`, v3 startup guidance, CLI graph/rebuild behavior,
    protocol-lint response checks, and the frozen participation source;
  - current repository heads against the basin's frozen baselines;
  - rejection of an unsupported `external-return` artifact kind;
  - contradictory-validation fingerprint synchronization in memory.
- how it was checked:
  - aggregate structural and protocol lint;
  - direct path resolution;
  - CLI behavior and a no-write unsupported-kind probe;
  - in-memory fingerprint reconstruction with contradictory evidence.
- returnability result: mechanically partial
- validation polarity: mixed
- verdict:
  - repair, then proceed to a basin-local candidate; do not promote stable
    files.

## Checks executed

```text
PYTHONDONTWRITEBYTECODE=1 python implementation/src/rc_basins_cli.py \
  validate-structure \
  experiments/drafts/2026-08-14-ResearchParticipationSurface \
  --validate-all
```

The command reported no findings. An unsupported `external-return` kind exited
with code 2, reported `unsupported artifact kind: external-return`, and created
no artifact.

Frozen heads matched:

- Agentic Protocol: `37ab0de790fc68522f8805324dda32c7ee479a96`
- Geometric RC: `5a8b01ae60165054da617db649c5a039755a18ec`

## Positive invariant

A candidate public-guidance change remains basin-local until validated
interpretation supports explicit promotion.

**Result:** holds. Candidate implementation and root promotion target different
filesystem surfaces. Existing artifact kinds support the full local chain;
promotion remains a stable write-back action rather than a new artifact kind.

## Negative invariant

An external return must not become a new local artifact kind or mutate local
protocol state merely by being published.

**Result:** holds at the executable boundary. The live CLI rejects the kind,
and the proposal's optional encounter → local relation basin → possible
consequence path fits the current machinery.

## Findings

1. **Phase is supported.** Proposal, candidate implementation, validation,
   interpretation, and stable promotion are mechanically distinguishable. The
   root-write boundary is procedural and path-based, not a technical lock.
2. **Stability is supported with repair.** Existing small-fix, substantive
   basin, test, and pull-request routes remain intact.
3. **Flow is supported.** No registry, remote-ID layer, crawler, notification
   channel, universal relation schema, or new artifact kind is needed.
4. **Two proposal paths are broken.** From `artifact-space/`,
   `../../../CONTRIBUTING.md` resolves to nonexistent
   `experiments/CONTRIBUTING.md`; root guidance is
   `../../../../CONTRIBUTING.md`. The analogous `Protocol-Becoming` reference
   is also one level short. Aggregate lint does not inspect these general
   proposal references.
5. **Contradictory validation summaries drift.** Fingerprint rebuild assigns
   non-empty positive links but uses `setdefault` for contradictory links. An
   initialized empty contradictory array therefore remains empty after later
   contradictory graph evidence.
6. **Dependency representations differ.** `add-artifact --depends-on` resolves
   graph node IDs and writes those IDs into scaffold metadata, while lint
   response checks interpret metadata as filesystem paths. Operators must
   reconcile the semantic filename and graph relation separately.
7. The pre-validation graph was appropriately minimal: two nodes, zero edges,
   one proposal, schema `0.1`, and `core-structure`.

## Blocker repairs

Before treating the proposal as positively validated:

- correct the contribution-guide reference to
  `../../../../CONTRIBUTING.md`;
- correct the `Protocol-Becoming` reference to
  `../../../../protocols/Protocol-Becoming.md`.

Before stable promotion or claiming synchronized negative returnability:

- repair `rebuild_fingerprint_content` so contradictory links are recomputed,
  or establish and validate an explicit bounded reconciliation path in the
  proper implementation basin.

## Non-blocking repairs

- Document graph node IDs versus markdown-relative dependency references.
- Record response edges, polarities, backlinks, iterations, and support-surface
  rebuilds explicitly.
- Preserve and retest current direct commands in the candidate.
- State that phase separation is procedural and path-based.

## What this does not establish

No candidate guide exists, the seven low-context cases have not run against
one, no stable promotion is supported, and no L2 cross-world capability or
distributed discovery regime has been demonstrated.

## Consensus notes

This was an independent engineering pass. Other validators' conclusions were
not consulted; semantic synthesis remains the interpretation's responsibility.

## Suggested next move

Repair the two proposal paths and record this mixed response. Then draft the
basin-local implementation candidate. Treat the fingerprint synchronization
defect as separate implementation work without widening this proposal into new
federation machinery.
