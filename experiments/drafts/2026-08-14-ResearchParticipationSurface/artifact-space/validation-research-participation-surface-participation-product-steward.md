# Validation: Participation Product Surface

**Agent:** Participation Product Steward
**Recorded by:** Codex from the independent validator report
**Date:** 2026-08-14
**Status:** Recorded
**Aspect:** Validation
**Scope:** Actor value, minimum useful release, compatibility, and product claims
**Depends on:** `proposal-research-participation-surface-codex.md`

## Purpose

Test whether the proposal defines a useful, adoptable participation surface
that preserves ordinary direct contribution, gives independent and external
participants honest routes, protects maintainer attention, and avoids implying
nonexistent cross-world capability or unnecessary federation machinery.

## VALIDATION

- axes tested:
  - `stability`, primary;
  - `scale`, secondary;
  - `flow`, adjacent guardrail.
- what was checked:
  - the proposal, basin entry surfaces, current contribution and quick-start
    guidance, `Protocol-Becoming`, PH-3, Research as Participation, and three
    sibling contribution boundaries;
  - existing CLI, linter, test, and experiment-start paths;
  - all seven routing cases for ordinary contributors, protocol researchers,
    independent continuers, external publishers, and maintainers.
- how it was checked:
  - actor/job fit, backward-compatibility pressure, minimum-release shaping,
    source-path resolution, and success/failure signals.
- returnability result: improved in concept, incomplete in the current proposal
- validation polarity: mixed
- verdict:
  - repair, then implement; no new federation machinery is the right first
    release boundary.

The canonical PH-3 hardening record was used because
`protocols/Protocol-Heuristics-PH3.md` does not exist at the frozen commit.

## Positive invariant

Expanding participation beyond merge must leave the current direct contribution
path behaviorally intact.

**Result:** provisional pass. The proposal preserves small direct repairs,
substantive basin-backed changes, focused tool tests, structural validation, and
pull-request expectations. Exact compatibility waits for a candidate diff.

## Negative invariant

External publication or deliberate non-encounter must not create local state, a
required intake record, or an obligation to investigate or respond.

**Result:** mixed. The infrastructure prohibitions strongly protect this
invariant, but the universal “returnable non-response” language could be read
as requiring a record for every ignored publication. Returnability should
begin only after local work has actually opened.

## Actor and adoption fit

| Actor | Job | Proposal-level result |
|---|---|---|
| Ordinary direct contributor | Distinguish a tiny repair from basin work quickly | Valuable, but a 12-section surface could bury the short route |
| Protocol researcher | Change behavior with reasoning, tests, and promotion discipline | Strong fit; current machinery is enough |
| Independent continuer | Continue without merge, permission, or conformance | Clear and useful |
| External publisher | Publish contradiction or relation without claiming admission | Sound if no discovery, review, or notification promise is implied |
| Maintainer | Preserve local authority and selectively open inquiry | Strong fit; the no-federation boundary limits burden |

## Seven routing cases

| Case | Assessment |
|---|---|
| Typo, broken link, metadata correction | Pass: direct edit and small pull request |
| Protocol behavior or public guidance | Pass: local recoverable chain before promotion |
| CLI, schema, linter, artifact behavior | Pass if exact commands remain prominent |
| External failed replication | Mixed until no-discovery/no-response boundary is explicit |
| Independent continuation seeking no merge | Pass under its own governance and vocabulary |
| External semantic relation using other vocabulary | Pass if later local mapping is experimental, not installed L2 |
| Interesting result deliberately not investigated | Mixed until no-local-record is explicit |

## Findings

### Stability

The proposal preserves the correct behavior, but twelve public sections exceed
the minimum useful surface and risk turning participation into compliance
ceremony. The first screen should route the contributor; depth should follow
only after the route is chosen.

Two proposal-relative paths are one level short:

- `../../../CONTRIBUTING.md` resolves under `experiments/`;
- `../../../protocols/Protocol-Becoming.md` also resolves under `experiments/`.

### Scale

The proposal correctly separates local L1 practice from proposed L2
participation and rejects theory-shaped infrastructure as installed capability.
The candidate must retain the source's Draft 1 status and must not describe
relation basins, discovery, notification, or external-return intake as shipped
features.

### Flow

The sound first-release flow is:

```text
external publication
→ optional local encounter
→ locally opened experimental inquiry
→ validation and interpretation
→ possible local consequence
```

Git/Web publication plus existing local basin machinery is sufficient for the
current documentation experiment. Registries, schemas, remote identifiers, and
automated intake would add maintenance burden before a demonstrated need.

## Minimum useful first release

1. A short participation orientation with Draft 1 and capability boundaries.
2. One four-path routing table: direct contribution, independent continuation,
   external publication/return, and independent use.
3. Existing direct workflow, commands, tests, and PR expectations prominently
   preserved.
4. A compact external-publication provenance checklist.
5. An explicit statement that no dedicated intake or response promise exists.
6. A statement that external return is a pattern, not an artifact kind.
7. Quick guidance covering the seven cases.
8. One restrained README link to the routing surface.

## Success and failure signals

Success means low-context readers route all seven cases, no basin is opened for
an obvious typo, tool tests remain findable, independent continuers understand
that merge and conformance are optional, publishers expect no guaranteed
discovery or response, maintainers infer no external logging duty, and all
stable links and commands resolve.

Failure means added steps for direct contributors, `external-return` being read
as an artifact kind, publication being treated as submission, semantic
resemblance being treated as accepted relation, ignored work creating records,
or Draft 1 theory being read as an installed federation layer.

## Blocker repairs

1. Correct the two proposal paths.
2. Recast the 12-section outline around the minimum release and keep the direct
   path first.
3. State that publication provides no guaranteed discovery, review, response,
   or endorsement.
4. State that deliberate non-encounter requires no local artifact and
   returnability starts only after local work opens.
5. State that external return is not an artifact kind.
6. Preserve exact current commands, destinations, filename rule, validation
   expectations, and pull-request requirements.

## Non-blocking repairs

- Specify the README sentence and placement before promotion.
- Reuse a compact provenance checklist from sibling surfaces.
- Label the source by frozen commit and Draft 1 status.
- Put conceptual detail below the routing table or behind links.
- Test the candidate with representatives of all five actor groups.

## What this does not establish

This does not establish candidate usability, demonstrated L2 participation,
external discovery or review, a notification channel, stable cross-repository
relation basins, reduced live maintainer burden, terminology adoption, or exact
backward compatibility.

## Consensus notes

This was an independent product pass. Shared product direction and remaining
disagreements are interpreted only after all five artifacts are recorded.

## Suggested next move

Record a mixed interpretation that accepts the boundary and no-federation
direction, shapes a minimum-release candidate brief, and then drafts the
basin-local candidate. Run all seven cases plus direct command and path checks
before considering root promotion.
