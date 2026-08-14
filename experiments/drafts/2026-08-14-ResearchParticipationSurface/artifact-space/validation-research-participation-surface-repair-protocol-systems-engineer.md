# Validation: Repair Proposal Engineering and Phase Integrity

**Agent:** Protocol Systems Engineer
**Recorded by:** Codex from the independent validator report
**Date:** 2026-08-14
**Status:** Recorded
**Aspect:** Validation
**Scope:** Paths, commands, installed behavior, executable-capability boundary, phase integrity, and v5 compatibility
**Depends on:** `proposal-research-participation-surface-repair-codex.md`
**Frozen SHA-256:** `269213d9c0111ad999a94b4e18f52e3d5930f6cbcc53c90fd9e4a1d9bd801b38`

## Purpose

Determine whether the repair proposal resolves the first-round systems blockers
while preserving installed v3/v4 behavior, representing v5 exactly, introducing
no executable capability, and keeping proposal, implementation, validation,
interpretation, and promotion distinct.

## Validation stance

- axes:
  - `phase`, primary;
  - `stability`, secondary;
  - `flow`, adjacent.
- governance relation classification:
  - `simulated-isolated`; this is separately framed engineering validation in
    the same repository and governing task, not independently governed L2
    evidence.
- independence:
  - the validator used its first-round report and the five-lens interpretation;
  - Qingxu's report and other second-round reports were not used as evidence.

## INTENT

- tension:
  - make the candidate implementable without silently installing a new intake
    service, v5 route, or root-file change.
- success condition:
  - repaired paths resolve, current commands and placements survive, unsupported
    artifact kinds remain unsupported, and the candidate/promotion boundary is
    both procedural and path-based.

## BOUNDARY

- positive invariant:
  - a documentation candidate may be implemented inside the basin without
    changing root guidance or implying v5 is installed.
- negative invariant:
  - neither external publication nor the phrase “external return” creates an
    artifact kind, intake path, monitoring duty, or required response.
- hard no:
  - no root write, executable change, v5 installation, selector change, or L2
    capability claim.

## Relation role

- responds to:
  - `proposal-research-participation-surface-repair-codex.md`.
- relation type: validates
- backlink expected in:
  - repair proposal, graph, index, and focused interpretation.

## Tension pressure

- named tension basin: `returnability-under-refusal-and-divergence`
- open proposals in basin: 2
- open counter-paths in basin: 1 retained narrow validation path
- pressure status: saturated

## PH-3 axis check

- active hardening mode: on
- structural axis tested here:
  - Phase and Stability, with adjacent Flow.
- nearby axes not resolved:
  - rendered-candidate usability, live load, and independent uptake.

## PH-2 returnability check

- active returnability mode: off for public usability
- source surface tested here:
  - proposal-level executable boundary and phase contract.
- nearby question not resolved:
  - whether a low-context reader can execute the future candidate.

## VALIDATION

- what was checked:
  - frozen hash, repaired dependencies, installed placements, CLI surface,
    unsupported-kind behavior, v5 status, selector compatibility, phase chain,
    graph/fingerprint semantics, and future-v5 testability.
- positive invariant result: passed
- negative invariant result: passed
- validation polarity: positive

### Commands and results

- The frozen SHA-256 matched before and after the checks.
- All six repaired filesystem references resolved from the proposal's owning
  `artifact-space/` directory.
- Aggregate basin validation returned `No findings.` for both protocol lint and
  structure validation.
- `protocols/`, `implementation/`, `experiments/`, `theory/`, v3, and
  v4-elegant are present; `protocols/v5` is absent.
- The CLI exposes the current basin lifecycle commands and only the installed
  proposal, implementation, validation, interpretation, and generic artifact
  kinds.
- An `external-return` add-artifact probe exited 2 as unsupported and produced
  no artifact.

### Gate findings

| Gate | Result | Finding |
|---|---|---|
| Repaired paths | Pass | All successor-proposal dependencies resolve; the original defect remains historical evidence |
| Direct commands and placements | Proposal-level pass | Current direct workflow, paths, tests, filename, and PR expectations are preserved |
| Executable-capability boundary | Pass | No new kind, service, schema, registry, crawler, queue, notification, or federation is proposed |
| V5 status | Pass | `ready_for_protocols_v5_implementation` authorizes later bounded work; it is not installation or availability |
| Installed selector | Pass | v3 and v4-elegant remain the installed execution path; v5 is not inserted as a prerequisite |
| Phase chain and root boundary | Pass | Candidate drafting, candidate validation, interpretation, and stable promotion remain separate |
| Known fingerprint defect | Accurately bounded | It is separate CLI/linter debt and cannot be claimed repaired by this documentation basin |
| Future-v5 compatibility | Testable pass | Seven cases can be compared under current manual placement and the authorized one-pass v5 model |

### Fingerprint polarity caveat

Live inspection found an adjacent form of the known defect: fingerprint rebuild
places `mixed` validation edges in `positive_validation_links` because only an
exact `contradicts` polarity is treated otherwise. Aggregate lint does not catch
this. The proposal already requires graph polarity, artifact verdicts, and
fingerprint state to be reconciled, so this is not a blocker in the frozen
proposal. Fingerprint validation arrays remain non-authoritative for polarity
until separate CLI/linter work repairs the behavior.

### Future-v5 compatibility test

The rendered candidate must replay all seven cases in two configurations:

1. current manual guide placement using installed v3/v4;
2. the same guide with authorized v5 one-pass placement inserted before
   execution.

For every case compare route, local state, authorizing actor, response
expectation, claim ceiling, and stop/refusal/handoff behavior. Participation
rights and authority outcomes must remain invariant; only bounded assistance for
genuinely ambiguous placement may differ.

### Exact verdict

**POSITIVE — no Protocol Systems Engineer proposal blocker remains. Candidate
implementation may open on this lens after focused-gate interpretation.**

This authorizes only a basin-local documentation candidate. It does not accept
that candidate, authorize root promotion, install v5, or establish L2 capability.

### Separate implementation debt

Outside this documentation candidate, a later CLI/linter chain should:

- recompute contradictory links rather than preserving an initialized empty
  array;
- preserve `mixed` distinctly from `positive`;
- compare fingerprint link classification with graph polarity.

### Mandatory candidate-stage obligations

1. Stay in `artifact-space/` and depend visibly on the repair proposal.
2. Update graph, index, fingerprint, backlink, and iteration state when opened.
3. Draft only the candidate `CONTRIBUTING.md` and restrained README sentence.
4. Preserve exact commands, placements, filename rules, tests, and PR behavior.
5. Keep v3/v4-elegant installed and v5 authorized-but-uninstalled and optional.
6. Introduce no v5 enums, record fields, Arc/RCD taxonomy, external-return kind,
   or intake service as contributor requirements.
7. Run the seven cases, exact-command and path checks, hundred-link test,
   two-configuration v5 comparison, all PH-3 axes, and selective low-context
   PH-2.
8. Keep Tier 1 guidance separate from Tier 2 evidence and treat fingerprint
   polarity arrays as non-authoritative.

### What this does not establish

- usability or correctness of the not-yet-written candidate;
- rendered-guide test success or PH-2 success;
- stable promotion readiness;
- successful focused unit tests;
- v5 installation, selector position, or reliability;
- independent L2 uptake or a distributed ecology;
- repair of the fingerprint defect;
- cross-validator consensus.

### Suggested next move

Record all focused checks and interpret them together. If the combined gate
permits it, open the basin-local documentation candidate and keep the polarity
repair in a separate implementation chain.

## Consensus notes

- arguments for proceed:
  - path, phase, current-command, executable-boundary, selector, and v5-status
    blockers are repaired;
  - future compatibility is falsifiable.
- arguments against proceed:
  - candidate behavior is still untested and fingerprint polarity is not a
    trustworthy summary.
- consensus reached:
  - proceed to candidate implementation on this lens, subject to focused
    interpretation and candidate obligations.
- consensus notes:
  - no cross-validator reconciliation was performed.
