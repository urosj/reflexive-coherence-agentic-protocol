# Validation: V2 Candidate Engineering and Phase Integrity

**Agent:** Protocol Systems Engineer  
**Actor slug:** `protocol-systems-engineer`  
**Runtime:** `/root/candidate_engineering_validation`  
**Date:** 2026-08-14  
**Status:** Recorded  
**Aspect:** Validation  
**Scope:** Immutable v2 candidate repair, installed compatibility, phase integrity, relative-link stability, and static v5 design fit  
**Depends on:** `implementation-research-participation-surface-candidate-repair-codex.md`; `../candidate-root-guidance-v2/CONTRIBUTING.md`; `../candidate-root-guidance-v2/README-Start-Here.md`

**Frozen targets:**

- `candidate-root-guidance-v2/CONTRIBUTING.md`
  - SHA-256: `40741721efc472564aaf01959dca91db16ecfd68531797e9dc86537304a856a2`
- `candidate-root-guidance-v2/README-Start-Here.md`
  - SHA-256: `77a2ee7f8a2930142d46a9835e33823109c1e638ebbba1d39b92f5e11a75581b`

Both hashes matched before and after validation.

## Purpose

Determine whether the immutable v2 candidate satisfies the focused eleven-item repair contract without regressing the v1 engineering passes, changing root guidance prematurely, installing v5, or creating executable external-return machinery.

## Validation stance

- **Primary axes:** Phase and Stability
- **Adjacent axis:** Flow
- **Additional checks:** Boundary, Scale, and selective candidate-only PH-2
- **Governance relation:** `simulated-isolated`
  - Separately framed engineering judgment inside the same repository and governing task.
  - Not independently governed L2 evidence.
- **Independence boundary:**
  - Read the v2 candidate, v2 repair implementation, prior candidate interpretation, my v1 validation, installed v3/v4 surfaces, and exact authorized-but-uninstalled v5 surfaces.
  - Did not read any other new v2 validator report.
  - Did not reconcile findings across validators.
  - Made no repository edits.

## Validation question and method

**Question:** Can the two exact v2 renderings be promoted into root guidance while preserving installed behavior, correct authority crossings, executable commands, phase separation, and the Tier 1/v5 claim ceiling?

**Method:**

1. Verify hashes and root immutability.
2. Diff v2 against v1 and the exact root README section.
3. Resolve every relative link from its intended root location.
4. Replay the focused eleven-item contract.
5. Compare commands, filename rules, placement guidance, and PR expectations with current root guidance.
6. Run focused unit and structural tests.
7. Inspect the CLI/linter artifact-kind boundary.
8. Replay seven canonical and three mixed-intent cases.
9. Test the hundred-link boundary.
10. Compare current v3/v4 placement with authorized future-v5 placement.
11. Inspect graph, backlinks, index, fingerprint, and iteration state directly.

## INTENT

- **Tension:** repair v1’s authority, handoff, ordering, portability, mixed-case, and README-rendering defects without reopening proposal architecture.
- **Success condition:** all eleven repair gates pass; v1’s command, phase, evidence, external-state, and v5 invariants remain intact.
- **Relation role:** validates the v2 repair implementation.
- **Expected graph relation:** `validates`, polarity `positive`.

## BOUNDARY

### Positive invariants

1. Branch/fork preparation, PR submission, maintainer admission, inquiry consequence, and stable promotion remain distinct.
2. Direct contribution and basin workflows remain executable.
3. V3 and v4-elegant remain installed execution paths.
4. V5 remains implementation-authorized but absent and optional.
5. Independent work may remain outside repository governance.
6. Candidate implementation remains separate from root promotion.

**Result:** all pass.

### Negative invariants

The candidate must create no:

- new artifact kind;
- intake, registry, crawler, queue, monitoring, notification, or federation capability;
- general support or response promise;
- silent basin admission or handoff;
- installed-v5 or L2 capability claim;
- root mutation before explicit promotion.

**Result:** all pass.

## VALIDATION

### Commands and mechanical evidence

### Root immutability

```text
git rev-parse HEAD
git diff --quiet -- CONTRIBUTING.md README.md
sha256sum CONTRIBUTING.md README.md
```

Results:

- repository baseline: `37ab0de790fc68522f8805324dda32c7ee479a96`
- root guidance diff exit: `0`
- root `CONTRIBUTING.md`: `c180c94b4fea71f990b06c0bbe21cf38de5248c401103d58ccb25fb690c4b6a9`
- root `README.md`: `3467d313c37e97e2da402e861e2c11a61fb11621feb30a6b21c30841452fec40`
- root files remained unchanged.

### Focused tests

```text
PYTHONDONTWRITEBYTECODE=1 python -m unittest \
  implementation.src.tests.test_rc_basins_cli \
  implementation.src.tests.test_protocol_lint
```

Result:

```text
Ran 84 tests in 4.540s
OK
```

### Basin validation

```text
PYTHONDONTWRITEBYTECODE=1 python implementation/src/rc_basins_cli.py \
  validate-structure \
  experiments/drafts/2026-08-14-ResearchParticipationSurface \
  --validate-all
```

Result:

- `0` errors
- `0` warnings
- one expected historical `R7_WEAK_CHAIN_DETECTION` note for the declared Codex `single-identity-weak` proposal-to-implementation chain
- `No rc-basins-cli structure findings.`

### Unsupported-kind probe

```text
PYTHONDONTWRITEBYTECODE=1 python implementation/src/rc_basins_cli.py \
  add-artifact /tmp/rc-participation-v2-readonly-probe \
  external-return probe --scaffold
```

Result:

- exit `2`
- `unsupported artifact kind: external-return`
- no path or artifact created.

CLI and linter kinds remain exactly:

```text
proposal
implementation
validation
interpretation
artifact
```

### Exact command preservation

All operational strings remain byte-for-byte identical to current root guidance:

```text
python implementation/src/rc_basins_cli.py create-basin experiments/YYYY-MM-DD-ShortTopic --title "Short Topic"
python implementation/src/rc_basins_cli.py add-artifact experiments/YYYY-MM-DD-ShortTopic proposal first-move --scaffold
python implementation/src/rc_basins_cli.py validate-structure experiments/YYYY-MM-DD-ShortTopic --validate-all
python -m unittest implementation.src.tests.test_rc_basins_cli implementation.src.tests.test_protocol_lint
python implementation/src/rc_basins_cli.py validate-structure path/to/basin --validate-all
```

All three CLI subcommands parse through their help surfaces. The real test and basin-validation forms executed successfully.

The filename rule and direct-small-fix PR sentence remain exact:

```text
<aspect>-<subject-slug>-<actor-slug>.md
```

## Focused eleven-item revalidation contract

| Item | Result | Finding |
|---|---|---|
| 1. Branch/fork preparation vs admission | Pass | Preparation remains contributor-governed; PR records submission; only maintainer admission/opening creates a repository-local basin |
| 2. Questioner without basin write access | Pass | Questions route to the associated PR/review thread; only authorized participants write admitted basin artifacts; no-thread uncertainty has self-service and stop/independent exits |
| 3. Handoff and refused/incomplete handoff | Pass | Handoff requires existing local state, a named receiver/surface, receiver acceptance, and retained source authority; refusal/incompletion remains on the source surface and creates no response guarantee |
| 4. Relative internal links | Pass | All repository-internal links are relative, root-valid, branch/fork/tag coupled, and resolve locally; no `/home/`, `/Users/`, or `file://` paths |
| 5. Direct workflow before theory/status | Pass | Basin placement, commands, filename rule, validation, PR requirements, and maintainer routing all finish before `Independent and External Participation` and well before capability theory |
| 6. Failed replication plus warning variants | Pass | External failure remains externally governed; a small obvious warning may be direct; a contested/public-guidance warning requires basin-backed reasoning in its PR |
| 7. Exact README rendering | Pass | The proposed section differs from current root `Start Here` only by the three-line `CONTRIBUTING.md` bullet, placed after `FIRST_PASS_GUIDE.md` and before `protocols/README.md` |
| 8. Seven routes and three mixed cases | Pass | `7/7` canonical routes and `3/3` mixed-intent separations remain present |
| 9. Exact commands/tests | Pass | Strings preserved; 84 tests pass; structural validation has no errors or warnings |
| 10. Hundred-link boundary | Pass | Unselected external links require no placeholder, intake, investigation, response, or protocol action; possible platform/human noise is not denied |
| 11. Tier 1/v5 ceilings and two configurations | Pass | Installed L1, same-steward L1, proposed L2, authorized-but-uninstalled v5, and wider horizon remain distinct; both static configurations preserve rights and authority |

## Relative-link and README semantics

All relative targets were evaluated from their intended promoted root locations. Targets include:

- `QUICK_START.md`
- `FIRST_PASS_GUIDE.md`
- root `CONTRIBUTING.md`
- `protocols/README.md`
- v3/v4 guides and README
- the v5 scoping README
- `VISION-Qingxu.md`
- CLI specification
- `protocol_lint.py`
- `CODE_OF_CONDUCT.md`

All exist locally.

External canonical links remain absolute. The Research as Participation source remains pinned to commit `5a8b01ae60165054da617db649c5a039755a18ec`, which exists in the sibling checkout.

Promotion must:

1. replace root `CONTRIBUTING.md` with the exact frozen v2 file; and
2. replace only root README’s `## Start Here` section up to—but not including—`## Repository Map` with the rendering beginning at line 7 of `README-Start-Here.md`.

The five-line candidate operation wrapper must not be copied into root README.

## Seven canonical route replay

| Case | Route and state result |
|---|---|
| 1. Small correction | Direct ordinary submission; no basin; maintainer review governs admission; no general response time |
| 2. Protocol/public-guidance change | Prepare basin in branch/fork, submit through PR, maintainer admits; validation/interpretation precede separate promotion |
| 3. CLI/schema/linter/artifact behavior | Same authority path with implementation-local placement and exact focused tests |
| 4. External failed replication | Publish externally with provenance; no automatic local record, discovery, investigation, or reply |
| 5. Independent continuation | Continue under independent governance without permission, merge, local conformance, or support entitlement |
| 6. External semantics in different vocabulary | External language remains valid; any local mapping begins only through a concrete PR and maintainer-authorized inquiry |
| 7. Deliberate non-investigation | Stop; no local record or explanation is owed |

**Result:** `7/7` pass.

## Three mixed-intent cases

1. **Typo + protocol proposal + external evidence**
   - Direct correction, basin-backed substantive proposal, and evidence reference remain separate.
   - **Pass.**

2. **Route question + concrete documentation change**
   - Question stays in the PR/review thread; concrete edit uses the ordinary route.
   - No support service is implied.
   - **Pass.**

3. **External failed replication + requested warning**
   - External evidence retains external governance.
   - Small obvious warning remains direct.
   - Substantive, protocol-changing, or contested warning uses basin-backed reasoning in its PR.
   - **Pass.**

## Handoff replay

- No handoff exists without an existing PR or admitted basin.
- The current participant proposes it on that surface.
- A receiver or receiving surface is named.
- No transfer occurs before acceptance.
- State remains authoritative at the source unless an accepted handoff explicitly copies and links it.
- Refusal or incomplete handoff is recorded only where local state exists.
- Handoff creates no response promise.

**Result:** pass. The ordinary-language rule is compatible with future v5 `handoff_only` semantics without exposing that enum publicly.

## Two-configuration static v5 comparison

### Configuration A: installed repository today

- Plain-language guide performs route recognition.
- Clear work goes directly to its current route.
- Contested/shaping work uses v3.
- Already-bounded compact continuation may use v4-elegant.
- External, independent, and no-action paths create no v5 or local-record obligation.
- Handoff remains on an existing PR or admitted basin.

### Configuration B: exact authorized future v5 placement

- V5 may provide one light pre-execution placement pass only when the execution path is unclear.
- Clear execution routes skip v5.
- V3/v4 remain downstream execution paths.
- Handoff may map internally to `handoff_only`, but receiver acceptance, local authority, source-state preservation, and response ceilings remain unchanged.
- No contributor must learn route enums, record-floor fields, `next_allowed_action`, or Arc/RCD taxonomy.

Across both configurations, these remain invariant:

- participation rights;
- repository-local state threshold;
- initiator and admitting authority;
- response expectation;
- claim ceiling;
- direct-workflow behavior;
- stop, refusal, redirect, incomplete-handoff, and promotion boundaries.

**Result:** static design-fit pass. This is not v5 installation or runtime interoperability evidence.

## PH-3 findings

- **Boundary — pass:** branch/fork preparation, PR submission, maintainer admission, authorized participation, consequence, handoff, and promotion have explicit authority boundaries.
- **Flow — pass:** external publication, notice, submission, admission, consequence, handoff, and stable write form distinct transitions.
- **Phase — pass:** v1 candidate, v1 validation/interpretation, v2 repair implementation, v2 validation, later interpretation, and root promotion remain separate.
- **Scale — pass at Tier 1:** local L1, same-steward evidence, proposed L2, authorized-but-uninstalled v5, and wider ecology are not collapsed.
- **Stability — pass:** exact commands, tests, placements, filename convention, PR requirements, installed selector behavior, relative links, conduct commitments, ownership, and staleness triggers survive.

No PH-3 blocker was found on this lens.

## Selective candidate-only PH-2

From the v2 public surfaces alone, a bounded reader can recover:

- what a basin is;
- what the selector does;
- the smallest direct or substantive route;
- whether branch/fork work is repository-local;
- who admits basin work;
- where a non-participant may ask;
- what happens on handoff or refusal;
- whether external work creates state or response duties;
- the Tier 1 claim ceiling.

**Returnability result:** passed for bounded candidate-only static replay.

This does not establish live human-outsider performance, reading time, or maintainer-load reduction.

## Phase and structural state

At inspection:

- graph: `25` nodes, `65` edges, `24` artifact nodes;
- fingerprint: `2` proposals, `2` implementations, `17` validations, `3` interpretations, `13` iterations;
- the v2 repair implementation has:
  - dependencies on the v1 implementation, candidate interpretation, and Qingxu validation;
  - a `refines` edge to the v1 implementation;
  - `responds-to` edges to the prior interpretation and Qingxu validation;
- v1 implementation, prior interpretation, and Qingxu validation backlink to the v2 repair;
- basin README includes both v2 renderings in entry order;
- iteration 13 records the implementation and frozen candidate files;
- index correctly says to validate v2 and interpret before promotion;
- fingerprint accurately states:
  `candidate-v2-implemented-validation-pending`.

V2 validation nodes are absent at this pre-recording snapshot, as expected. Recording this and the other focused reports must update graph, backlinks, index, fingerprint, and iteration before interpretation.

## Fingerprint-polarity boundary

The known defect remains unchanged:

- every validation polarity other than exact `contradicts` is placed into `positive_validation_links`;
- `contradictory_validation_links` is retained through `setdefault` rather than reliably recomputed.

The current fingerprint therefore lists historical `mixed` v1 validations as positive. Artifact verdicts and graph edge polarities remain authoritative.

This report’s exact polarity is:

```text
positive
```

It must be recorded as a positive `validates` edge to the v2 repair implementation. No interpretation may claim the polarity defect was repaired.

## Gate summary

| Gate | Result |
|---|---|
| Frozen hashes | Pass |
| Root immutability | Pass |
| Eleven-item repair contract | `11/11` pass |
| Relative root-link semantics | Pass |
| Exact README replacement | Pass |
| Exact commands and tests | Pass |
| Installed v3/v4 behavior | Pass |
| V5 authorized but absent | Pass |
| No external-return kind/capability | Pass |
| Seven routes | `7/7` pass |
| Three mixed cases | `3/3` pass |
| Handoff/refusal behavior | Pass |
| Hundred-link boundary | Pass |
| Five PH-3 axes | Pass |
| Selective PH-2 | Pass |
| Static v5 configurations | Pass |
| V2 implementation structural state | Pass |
| Fingerprint polarity synchronization | Known separate debt |

## Blockers, debt, and obligations

### Candidate blockers

None on the Protocol Systems Engineer lens.

### Mandatory phase gate before root promotion

The focused v2 reports must be recorded and interpreted, support surfaces rebuilt, and a separate explicit promotion decision made. This is a phase requirement, not a defect in the frozen candidate.

### Separate implementation debt

- recompute contradictory validation links;
- preserve `mixed` separately from `positive`;
- lint fingerprint classifications against graph polarity.

This debt blocks mechanical-synchronization claims, not an honestly reconciled Tier 1 documentation promotion.

### Non-blocking promotion obligations

- recheck both frozen hashes immediately before promotion;
- apply only the exact v2 `CONTRIBUTING.md` replacement and rendered README section;
- do not copy the README candidate wrapper;
- recheck installed v5 and Research as Participation status;
- preserve owner/staleness triggers;
- record candidate validations and interpretation with exact graph polarities;
- keep root promotion separate from the authorized future v5 implementation.

## Exact polarity and verdict

**Validation polarity:** `positive`

**Verdict:**

> **POSITIVE — the immutable v2 candidate passes the focused engineering revalidation contract and is supportable for Tier 1 root promotion on the Protocol Systems Engineer lens. No candidate-content, command, link, phase, stability, flow, installed-selector, executable-boundary, or static-v5-design blocker remains.**

This report does not itself perform or independently authorize the root write.

## What this does not establish

- findings or consensus from other v2 validators;
- independently governed L2 uptake;
- repeated or stable distributed ecology;
- a general support or question service;
- live discovery, intake, federation, or semantic integration;
- v5 installation, default status, or runtime behavior;
- human-outsider behavioral usability;
- live maintainer capacity or response time;
- repair of fingerprint polarity synchronization;
- permission to widen promotion beyond the two exact frozen root renderings.

## Consensus notes

No cross-validator consensus was performed. This report preserves the Protocol
Systems Engineer's independently returned positive judgment.

## Suggested next move

Record this validation against the v2 repair implementation with positive graph polarity. Complete the remaining focused validations without cross-report contamination, interpret their exact artifact and graph verdicts, reconcile support surfaces, and promote only if no orthogonal blocker remains.
