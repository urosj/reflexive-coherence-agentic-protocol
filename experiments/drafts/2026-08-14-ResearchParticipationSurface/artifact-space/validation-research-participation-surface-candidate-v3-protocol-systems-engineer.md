# Validation: Candidate Revision 3 Engineering and Phase Integrity

**Agent:** Protocol Systems Engineer  
**Actor slug:** `protocol-systems-engineer`  
**Runtime:** `/root/candidate_engineering_validation`  
**Date:** 2026-08-14  
**Status:** Recorded  
**Aspect:** Validation  
**Scope:** Immutable candidate revision 3 presentation repair, installed compatibility, phase integrity, relative-link stability, and static v5 design fit  
**Depends on:** `implementation-research-participation-surface-candidate-v3-codex.md`

**Frozen targets:**

- `candidate-root-guidance-v3/CONTRIBUTING.md`
  - SHA-256: `de934ba5ec7791a58fa66bc4486902548b6cd9848c7fccba2194d48071456b6e`
- `candidate-root-guidance-v3/README-Start-Here.md`
  - SHA-256: `77a2ee7f8a2930142d46a9835e33823109c1e638ebbba1d39b92f5e11a75581b`

Both hashes matched at entry and final verification.

## Purpose

Determine whether candidate revision 3 closes the bounded opening-presentation obstruction without changing revision 2’s validated semantics, executable workflow, installed-protocol boundaries, claim ceiling, or phase separation.

Candidate revision 3 means the third contribution-guide candidate, not protocol v3.

## Validation stance

- **Primary axis:** Phase
- **Secondary axis:** Stability
- **Adjacent axis:** Flow
- **Additional checks:** Boundary, Scale, and selective candidate-only PH-2
- **Governance relation:** `simulated-isolated`
  - Separately framed engineering judgment inside the same repository and governing task.
  - Not independently governed L2 evidence.
- **Independence boundary:**
  - Read candidate revision 3 first.
  - Then read the revision-2 interpretation, revision-3 implementation, and my own revision-2 validation.
  - Read installed v3/v4 and exact authorized-but-uninstalled v5 surfaces as needed.
  - Did not open Product’s revision-3 report or any other new revision-3 validator report.
  - Did not use other roles’ findings or graph polarities to form this verdict.
  - Did not reconcile across roles.
  - Made no repository edits during validation.

## Validation question and method

**Question:** Does the immutable revision-3 bundle preserve every validated revision-2 engineering invariant while making only the authorized presentation repair, such that it is supportable for Tier 1 root promotion on this lens?

**Method:**

1. Verify frozen hashes and root immutability.
2. Diff revision 2 against revision 3.
3. Byte-compare everything from `## Direct Local Contributions` onward.
4. Byte-compare the README candidates.
5. Compare the README rendering with current root.
6. Resolve all internal links as if the candidates were promoted to root.
7. Verify exact commands, filename convention, PR expectations, and maintainer path.
8. Run focused CLI/linter tests and command help surfaces.
9. Probe the unsupported artifact-kind boundary without creating a path.
10. Replay all eleven repairs, seven canonical routes, three mixed cases, handoff, and hundred-link behavior.
11. Compare installed and authorized future-v5 configurations.
12. Inspect graph, index, fingerprint, iteration, and structural-validation state without reading other validator reports.
13. Perform a static 48-column candidate-only replay.

## INTENT

- **Tension:** close the opening-density and progressive-orientation obstruction without reopening the supported participation architecture.
- **Success condition:** the authorized opening presentation changes, while all downstream semantics and executable surfaces remain unchanged.
- **Relation role:** validates the revision-3 implementation.
- **Expected graph relation:** `validates`, polarity `positive`.

## BOUNDARY

### Positive invariants

1. Small corrections remain direct and may stop immediately.
2. Branch/fork preparation, pull-request submission, maintainer admission, inquiry consequence, and stable promotion remain separate.
3. Direct contribution and basin workflows remain executable.
4. V3 and v4-elegant remain the installed execution paths.
5. V5 remains implementation-authorized but absent and optional.
6. Independent work may remain outside repository governance.
7. Candidate implementation remains separate from validation, interpretation, and root promotion.

**Result:** all pass.

### Negative invariants

The candidate creates no:

- new artifact kind;
- intake, registry, crawler, queue, monitoring, notification, or federation machinery;
- general support or response promise;
- silent basin admission or handoff;
- installed-v5, default-v5, L2, or distributed-ecology claim;
- root mutation before explicit promotion;
- change to CLI, schema, linter, protocol selector, or installed protocol files.

**Result:** all pass.

## VALIDATION

### Root immutability

```text
git rev-parse HEAD
git diff --quiet -- CONTRIBUTING.md README.md
sha256sum CONTRIBUTING.md README.md
```

Results:

- repository baseline: `37ab0de790fc68522f8805324dda32c7ee479a96`
- root-guidance diff exit: `0`
- root `CONTRIBUTING.md`: `c180c94b4fea71f990b06c0bbe21cf38de5248c401103d58ccb25fb690c4b6a9`
- root `README.md`: `3467d313c37e97e2da402e861e2c11a61fb11621feb30a6b21c30841452fec40`
- root files remained unchanged.

### Revision-2 to revision-3 bounded diff

```text
diff -u candidate-root-guidance-v2/CONTRIBUTING.md \
  candidate-root-guidance-v3/CONTRIBUTING.md
```

Observed change:

- removes the opening eleven-row, three-column table;
- places `## Small Obvious Correction` first;
- places the explicit stop cue immediately after it;
- converts the remaining ten routes into vertical intent/action/local-effect entries;
- makes no-thread orientation progressive;
- keeps the mixed-intent rule adjacent.

Size changed from:

```text
revision 2: 367 lines, 2695 words
revision 3: 445 lines, 2720 words
```

The additional 78 lines carry only 25 additional words, consistent with vertical reflow rather than semantic expansion.

### Downstream byte-equivalence

```text
cmp -s \
  <(sed -n '/^## Direct Local Contributions$/,$p' candidate-root-guidance-v2/CONTRIBUTING.md) \
  <(sed -n '/^## Direct Local Contributions$/,$p' candidate-root-guidance-v3/CONTRIBUTING.md)
```

Result: exit `0`.

Everything from `## Direct Local Contributions` onward is byte-equivalent.

### README identity

```text
cmp -s \
  candidate-root-guidance-v2/README-Start-Here.md \
  candidate-root-guidance-v3/README-Start-Here.md
```

Result: exit `0`.

The revision-3 README candidate is byte-identical to revision 2 at the same frozen hash.

Compared with current root `Start Here`, the rendering adds only the intended three-line `CONTRIBUTING.md` bullet after `FIRST_PASS_GUIDE.md` and before `protocols/README.md`.

The five-line candidate operation wrapper must not be copied into root README.

### Relative links

All candidate links were interpreted from their intended promoted root location.

Result:

```text
18 local link occurrences checked
18 resolved
0 missing
```

Resolved targets include:

- `QUICK_START.md`
- `FIRST_PASS_GUIDE.md`
- root `CONTRIBUTING.md`
- `protocols/README.md`
- v3/v4 guides and README
- the v5 scoping README
- `VISION-Qingxu.md`
- CLI v0.2 specification
- `protocol_lint.py`
- `CODE_OF_CONDUCT.md`

The local-path leak check:

```text
rg -n "(/home/|/Users/|file://)" <both revision-3 candidates>
```

returned no matches.

### Exact command preservation

These strings remain exact in revision 3 and current root guidance:

```text
python implementation/src/rc_basins_cli.py create-basin experiments/YYYY-MM-DD-ShortTopic --title "Short Topic"
python implementation/src/rc_basins_cli.py add-artifact experiments/YYYY-MM-DD-ShortTopic proposal first-move --scaffold
python implementation/src/rc_basins_cli.py validate-structure experiments/YYYY-MM-DD-ShortTopic --validate-all
python -m unittest implementation.src.tests.test_rc_basins_cli implementation.src.tests.test_protocol_lint
python implementation/src/rc_basins_cli.py validate-structure path/to/basin --validate-all
```

All three CLI subcommand help surfaces parsed successfully.

The filename convention remains exact:

```text
<aspect>-<subject-slug>-<actor-slug>.md
```

The substantive-PR checklist, direct-small-fix sentence, maintainer decisions, and failure-disclosure requirement are unchanged through downstream byte-equivalence.

### Focused tests

```text
PYTHONDONTWRITEBYTECODE=1 python -m unittest \
  implementation.src.tests.test_rc_basins_cli \
  implementation.src.tests.test_protocol_lint
```

Result:

```text
Ran 84 tests in 4.489s
OK
```

### Artifact-kind boundary

CLI and linter kinds remain exactly:

```text
proposal
implementation
validation
interpretation
artifact
```

The CLI checks `ARTIFACT_KINDS` before mutation.

A bounded unsupported-kind probe returned:

```text
exit 2
unsupported artifact kind: external-return
```

The target path was absent before and after the probe. No artifact or directory was created.

### Structural checks

Graph-only validation:

```text
PYTHONDONTWRITEBYTECODE=1 python implementation/src/rc_basins_cli.py \
  validate-structure \
  experiments/drafts/2026-08-14-ResearchParticipationSurface
```

Result:

```text
No rc-basins-cli structure findings.
```

Full validation at the final concurrent snapshot:

```text
PYTHONDONTWRITEBYTECODE=1 python implementation/src/rc_basins_cli.py \
  validate-structure \
  experiments/drafts/2026-08-14-ResearchParticipationSurface \
  --validate-all
```

Result:

- exit `1`;
- `3` R6 errors;
- `3` R5 lightweight-validation warnings;
- `1` historical R7 single-identity-weak note.

The three R6 errors concern other concurrently recorded revision-3 validation artifacts using graph-ID-style `Depends on` strings that the linter cannot resolve as artifact files. I did not open those reports. This is a support-recording defect and current promotion-phase blocker, not a defect in either frozen candidate file.

## Focused eleven-item replay

| Item | Result | Finding |
|---|---|---|
| 1. Branch/fork preparation vs admission | Pass | Preparation remains contributor-governed; PR records submission; only a maintainer admits or opens a repository-local basin |
| 2. Questioner without basin write access | Pass | Questions attach to an existing PR/review thread; only authorized participants write admitted basin artifacts; no-thread uncertainty has progressive self-service and stop/independent exits |
| 3. Handoff and refused/incomplete handoff | Pass | Handoff requires existing local state, a named receiver or surface, receiver acceptance, and retained source authority; refusal/incompletion creates no inferred transfer or response guarantee |
| 4. Relative internal links | Pass | `18/18` local link occurrences resolve from intended root placement; no absolute local filesystem paths |
| 5. Direct workflow before theory/status | Pass | Placement, commands, filenames, validation, PR expectations, and maintainer routing remain complete before external-participation theory and capability status |
| 6. Failed replication and warning variants | Pass | External failure remains externally governed; an obvious warning may be direct; a substantive, protocol-changing, or contested warning requires basin-backed reasoning in its PR |
| 7. Exact README rendering | Pass | README is byte-identical to revision 2 and differs from current root only by the intended contribution-guide bullet |
| 8. Seven routes and three mixed cases | Pass | `7/7` canonical routes and `3/3` mixed cases remain recoverable |
| 9. Exact commands and tests | Pass | Five command strings remain exact; help surfaces parse; `84/84` tests pass |
| 10. Hundred-link boundary | Pass | Unselected links create no placeholder, intake, investigation, response, or protocol-action duty; human/platform noise is acknowledged |
| 11. Tier 1 and v5 ceilings | Pass with explicit maintenance boundary | Current installed and authorized-future semantics preserve rights, execution routes, and claim ceilings; literal installed-status wording must be rechecked when v5 is installed |

**Result:** `11/11` candidate repairs pass.

## Opening-presentation replay

Mechanical heading count before `## Direct Local Contributions`:

```text
11 routes
```

The small-correction heading begins at line 13 and its stop cue at line 19.

At a static 48-column fold:

- the small-fix exit remains visible before the route collection;
- each remaining route retains an independent heading;
- `Action` and `Local effect` remain visually distinguishable;
- no table column becomes an implicit dependency;
- no-thread orientation remains ordered as `QUICK_START`, selector when depth is the question, optional `FIRST_PASS_GUIDE`, then PR only if a concrete change emerges.

Long headings wrap, but they do not lose route identity or authority semantics.

## Seven canonical routes

| Case | Route and state result |
|---|---|
| 1. Small correction | Ordinary direct submission; no basin required; explicit stop cue |
| 2. Protocol or public-guidance change | Prepare in branch/fork, submit by PR, maintainer governs admission, interpretation precedes separate promotion |
| 3. CLI/schema/linter/artifact behavior | Implementation-local placement, exact focused tests, basin-backed substantive path |
| 4. External failed replication | Publish externally with provenance; no automatic local record, discovery, investigation, or reply |
| 5. Independent continuation | Continue under independent governance without permission, merge, local conformance, or support entitlement |
| 6. External work in different vocabulary | External language remains valid; local mapping begins only through a concrete PR and maintainer-authorized inquiry |
| 7. Deliberate non-investigation | Stop; no local record or explanation is owed |

**Result:** `7/7` pass.

## Three mixed-intent cases

1. **Typo + protocol proposal + external evidence**
   - Direct correction, recoverable substantive proposal, and evidence reference remain separate.
   - **Pass.**

2. **Route question + concrete documentation change**
   - The bounded question stays in the PR/review thread; the concrete edit uses the ordinary route.
   - No support service is implied.
   - **Pass.**

3. **External failed replication + requested warning**
   - External evidence retains external governance.
   - A small obvious warning may remain direct.
   - A substantive or contested warning uses basin-backed reasoning in its PR.
   - **Pass.**

## Handoff replay

- Handoff requires an existing PR or admitted basin.
- The current participant proposes it on that source surface.
- A receiving participant or surface is named.
- Transfer waits for receiver acceptance.
- Maintainers retain admission and stable-write authority.
- Original state remains authoritative unless accepted handoff explicitly copies and links it.
- Refusal or incompletion remains recorded at the source when local state exists.
- No response promise is created.

**Result:** pass.

## Hundred-link behavior

Static replay:

- 100 unselected external links create zero required protocol action.
- They require no placeholder, intake record, investigation, acknowledgement, or response.
- Human or platform noise may still exist and is not denied.
- If one link is deliberately selected for a concrete local change, only that selected request follows the PR/admission route.
- The remaining 99 links remain external and unselected.

**Result:** pass.

## Installed and authorized-future v5 configurations

### Configuration A: repository installed state today

- `protocols/v3/` exists.
- `protocols/v4-elegant/` exists.
- `protocols/v5/` does not exist.
- The selector routes shaping or contested work to v3 and bounded compact continuation to v4-elegant.
- Candidate revision 3 accurately says v5 is implementation-authorized, absent, non-selectable, non-default, and unnecessary for contributors.

**Result:** pass.

### Configuration B: exact authorized future-v5 placement

The accepted authorization packet permits one narrow implementation that:

- creates exactly seven `protocols/v5` files;
- changes only four named selector/guide surfaces;
- keeps v5 a promoted experimental, non-default pre-execution placement pass;
- preserves v3/v4 as execution surfaces;
- allows clear work to skip v5;
- preserves route/action enums, four-field record floor, action ownership, pressure safeguards, and stop conditions.

Candidate revision 3’s behavioral semantics fit that configuration:

- clear direct work remains direct;
- contested work still reaches v3;
- bounded continuation still reaches v4-elegant;
- handoff and refusal retain current authority;
- contributors need not learn v5 enums or Arc/RCD taxonomy.

However, the exact frozen wording is not timeless after installation:

- `V5 implementation-authorized, not installed` would become false;
- the README’s `current v5 extension draft` wording would need status review;
- the authorization packet explicitly excludes `CONTRIBUTING.md` from the first v5 implementation move.

Candidate revision 3 already carries a maintenance trigger to recheck this guide when a protocol is installed or changes selector position. Therefore this is a temporal maintenance obligation, not a blocker for promotion while v5 remains absent.

If v5 is installed before root promotion, the frozen revision-3 bundle must not be promoted without a new status-aware revision and new hashes. If revision 3 is promoted first, v5 installation requires a separate follow-up maintenance decision because the exact authorization packet does not permit changing `CONTRIBUTING.md` in that implementation move.

**Result:** semantic design-fit pass; literal future-status wording requires explicit sequencing and maintenance.

## PH-3 findings

- **Boundary — pass:** contributor preparation, PR submission, maintainer admission, authorized basin participation, inquiry consequence, handoff, and stable promotion remain distinct.
- **Flow — pass:** common direct work exits first; substantive, question, external, independent, reference, handoff, and stop flows preserve their local effects.
- **Phase — pass at candidate level:** revision 2 remains immutable evidence; interpretation authorizes a separate revision-3 implementation; revision-3 validation remains separate; root files are unchanged; interpretation and promotion remain later moves.
- **Scale — pass at Tier 1:** installed L1, same-steward evidence, proposed L2, authorized-but-uninstalled v5, and wider ecology remain distinct.
- **Stability — pass:** downstream byte-equivalence preserves commands, tests, placements, filenames, PR requirements, selector behavior, evidence tiers, ownership, conduct, and maintenance triggers.

No candidate-level PH-3 blocker was found.

Current basin support errors and the absent revision-3 interpretation prevent immediate phase closure, but they do not change the frozen candidate’s PH-3 result.

## Selective candidate-only PH-2

From the two candidate surfaces alone, a bounded reader can recover:

- the smallest direct route and permission to stop;
- what a basin is;
- when a substantive basin path is required;
- whether branch/fork preparation is repository-local;
- who admits basin work;
- where a concrete question belongs;
- what to do without an existing thread;
- what handoff, refusal, and incomplete handoff mean;
- whether external publication creates local state or response duties;
- the installed v3/v4 route and Tier 1 claim ceiling.

The 48-column static replay preserves route labels and action/effect separation.

**Returnability result:** passed for bounded candidate-only static replay.

This does not establish live human-outsider performance, mobile usability, reading time, or reduced maintainer load.

## Phase and structural state

The support surfaces changed during this read-only run as other artifacts were recorded. I did not open those artifacts or use their findings.

Final structural snapshot:

- graph: `37` nodes, `95` edges, `36` artifact nodes;
- fingerprint counts:
  - `2` proposals;
  - `3` implementations;
  - `27` validations;
  - `4` interpretations;
  - `17` iterations;
- revision-3 implementation correctly:
  - depends on the revision-2 interpretation;
  - depends on and refines the revision-2 repair implementation;
  - responds to the revision-2 interpretation;
- no candidate-revision-3 interpretation node exists;
- fingerprint acceptance state remains:
  `candidate-v3-product-gate-passed-remaining-validation-pending`;
- this Protocol Systems Engineer report was absent, as expected before recording;
- root promotion remains a later explicit phase.

Graph-only structure was clean. Full lint was not clean because of the three unrelated R6 dependency-reference errors described above.

## Fingerprint-polarity boundary

The known defect remains:

```python
if edge.get("polarity") == "contradicts":
    contradictory.append(source_path)
else:
    positive.append(source_path)
```

and:

```python
fp["validation_state"].setdefault(
    "contradictory_validation_links",
    sorted(set(contradictory)),
)
```

Therefore:

- any validation polarity other than exact `contradicts` is mechanically placed in `positive_validation_links`;
- contradictory links are not reliably recomputed after initialization;
- graph-edge polarity and artifact verdict remain authoritative.

This validation’s exact polarity is:

```text
positive
```

It should be recorded as a positive `validates` edge to the revision-3 implementation. No interpretation may claim the fingerprint defect was repaired.

## Gate summary

| Gate | Result |
|---|---|
| Frozen hashes | Pass |
| Root immutability | Pass |
| Bounded revision-2 to revision-3 diff | Pass |
| Byte-equivalence after `Direct Local Contributions` | Pass |
| README identity | Pass |
| Exact README root delta | Pass |
| Root-relative links | `18/18` pass |
| Local-path leak check | Pass |
| Exact commands and help surfaces | Pass |
| Focused tests | `84/84` pass |
| Artifact-kind/external-return boundary | Pass |
| Eleven repairs | `11/11` pass |
| Seven canonical routes | `7/7` pass |
| Three mixed cases | `3/3` pass |
| Handoff/refusal behavior | Pass |
| Hundred-link boundary | Pass |
| 48-column static replay | Pass |
| Installed v3/v4 boundary | Pass |
| Authorized-but-uninstalled v5 boundary | Pass |
| Future-v5 semantic design fit | Pass with temporal maintenance obligation |
| Five PH-3 axes | Pass |
| Selective candidate-only PH-2 | Pass |
| Graph-only validation | Pass |
| Full basin validation | Fails on separate concurrent report-recording defects |
| Fingerprint polarity synchronization | Known separate debt |

## Blockers, debt, and obligations

### Candidate blockers

None on the Protocol Systems Engineer lens.

### Current phase blockers before root promotion

1. Record this validation with a file-relative dependency and exact positive polarity.
2. Complete the revision-3 validation phase without cross-role contamination.
3. Repair the three current R6 validation dependency references.
4. Rebuild and recheck graph, backlinks, index, fingerprint, and iteration surfaces.
5. Obtain a clean full `validate-structure --validate-all` result.
6. Interpret the complete revision-3 validation pattern.
7. Make a separate explicit root-promotion decision.

These are phase/support blockers, not defects in the immutable candidate.

### Separate implementation debt

- distinguish `mixed` from `positive` in fingerprint buckets;
- recompute contradictory validation links;
- lint fingerprint classifications against authoritative graph polarity.

This debt blocks claims of perfect mechanical polarity synchronization, not an honestly interpreted Tier 1 documentation promotion.

### Non-blocking promotion obligations

- recheck both frozen hashes immediately before promotion;
- verify `protocols/v5` is still absent;
- if v5 is installed first, create and validate a new status-aware candidate instead of promoting these hashes;
- replace root `CONTRIBUTING.md` only with the exact frozen revision-3 file;
- replace only root README’s `Start Here` section, excluding the candidate wrapper;
- preserve owner, conduct, and staleness triggers;
- keep root promotion separate from future v5 implementation.

## Exact polarity and verdict

**Validation polarity:** `positive`

**Verdict:**

> **POSITIVE — immutable candidate revision 3 passes the Protocol Systems Engineer replay. The presentation repair is bounded, all eleven validated semantics survive, downstream workflow is byte-equivalent, commands and links remain executable, installed and future-v5 authority boundaries remain coherent, and no candidate-level Phase, Stability, Flow, Boundary, Scale, PH-2, or executable-boundary blocker remains.**

**Tier 1 answer:** Yes. Candidate revision 3 is supportable for Tier 1 root promotion on this lens.

It is not yet eligible for immediate root promotion because the revision-3 validation/interpretation phase is incomplete and the full basin lint at the validation snapshot had three separate support-recording errors.

## What this does not establish

- findings or consensus from any other revision-3 validator;
- live human, outsider, or mobile usability;
- reduced maintainer burden;
- a general support or question service;
- independently governed L2 uptake;
- repeated or stable distributed ecology;
- live discovery, intake, federation, or semantic integration;
- v5 installation or runtime interoperability;
- timeless correctness of v5 status wording after installation;
- repair of fingerprint polarity synchronization;
- permission to write root files or broaden promotion beyond the two frozen renderings.

## Consensus notes

No cross-validator consensus was performed. This report preserves the Protocol Systems Engineer’s independently returned positive judgment. Other revision-3 reports were not opened or interpreted; their concurrent presence was observed only through graph and linter support-state checks.

## Suggested next move

Record this report against `implementation-research-participation-surface-candidate-v3-codex.md` with exact positive graph polarity and a file-relative dependency. Repair the current R6 metadata errors, rebuild support surfaces, rerun full structural validation, then interpret the five revision-3 role judgments without treating report count as consensus. Promote only through a separate explicit move if no orthogonal blocker remains.
