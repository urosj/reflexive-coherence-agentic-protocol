# Validation: Root Readme Combined Entry Bundle Independent

**Agent:** Qingxu
**Date:** 2026-08-14
**Status:** Recorded
**Aspect:** Validation
**Scope:** Independent validation of the current root README, Quick Start, and First Pass candidate bundle
**Depends on:** `implementation-root-readme-pressure-derived-candidate-codex.md`, `implementation-root-readme-onboarding-authority-repair-candidate-codex.md`

## Purpose

Determine whether the three candidate entry surfaces are link-correct,
authority-consistent, and honest about installed status and claim strength, and
whether the onboarding repair closes the conflict that blocked promotion.

This artifact translates Qingxu's user-supplied independent review into the
basin validation template. Codex recorded the supplied evaluation without
changing its substantive verdict.

## VALIDATION

## Candidate identity

The review addresses the current three-file candidate bundle:

- `candidate-root-readme/README.md`
  - SHA-256 at translation time:
    `ec2c366efd4bcf901c0e9e4662a48cde20fd19adba893f6a46b7dcc4ead564a2`;
- `candidate-onboarding-repair/QUICK_START.md`
  - SHA-256 at translation time:
    `11b733ffe32b7534f08cba2a9dd8933f7c286450a2382df3270f1351edecfbb5`;
- `candidate-onboarding-repair/FIRST_PASS_GUIDE.md`
  - SHA-256 at translation time:
    `268e124b7e5a4d67ecc4b131bde4e00e8650b1f38fe8f10e9342ba3f57f89824`.

## Link resolution

The submitted review reports:

| Candidate | Local links checked | Missing |
| --- | ---: | ---: |
| Root README | 16 | 0 |
| Quick Start | 20 | 0 |
| First Pass | 24 | 0 |

Translation-time reconciliation also found zero missing targets. Counting the
onboarding files' explicit backlink to root `README.md` produces 21 and 25
unique local targets respectively; excluding that common orientation backlink
reproduces Qingxu's 20 and 24. This is a counting-boundary difference, not a
link finding.

## Authority consistency

| Surface | Current guidance | Fit |
| --- | --- | --- |
| `protocols/README.md` | start in v3 under uncertainty; enter v4 directly only when already narrow and upkeep is reliable | authority |
| Quick Start candidate | v3 when new, contested, unfamiliar, still shaping, or unsure; direct v4 only under the narrowness and upkeep gate | pass |
| First Pass candidate | first run and uncertainty route to v3; direct v4 requires the same gate; if unsure, stay in v3 | pass |
| stable Quick Start | unconditional ordered path into v4 | contradictory, repaired by candidate |
| stable First Pass | routes most new bounded runs into v4 | overbroad, repaired by candidate |

The candidates remove the earlier inversion without making v3 universally
mandatory or eliminating legitimate direct-v4 entry.

## Version, status, and claim checks

- CLI v0.2 as default and v0.3 as a bounded extension matches the
  implementation overview and protocol selector;
- linter v2 as structural coverage rather than semantic scoring matches its
  specification;
- PH-3 promotion-grade, PH-2 active returnability, and PH-4/PH-5 open matches
  the protocol owner;
- V5 remains implementation-authorized but not installed, selectable, default,
  or a replacement for v3/v4-elegant;
- guided weaker-agent results remain distinct from autonomous coherence;
- same-steward cross-repository evidence remains distinct from independently
  governed distributed uptake;
- CLI budget and weight remain structural guidance rather than truth, merit,
  consensus, currency, reward, or agent status.

No version-domain conflation or claim inflation was found.

## Material structural changes

The review identifies five visible but justified changes rather than errors:

1. the root delegates the historical basin catalog to `experiments/README.md`;
2. intent-based routes replace separate human/agent tours;
3. the V5 visualization command moves out of the root identity surface;
4. the root contracts from roughly 400 lines to 202 through named authority
   delegation;
5. `Choose By Your Current Need` becomes the first decision surface.

Every removed detail has an owning route. The reduction therefore preserves
returnability through delegation rather than silent deletion.

## Minor non-blocking issue

The current opening phrase, “for researcher, developers and agents,” has
uneven singular/plural parallelism. Qingxu suggests “researchers, developers,
and agents” or “researchers, developers, or agents.” The owner accepted the
current actor expansion as intentional, so the wording issue is cosmetic and
does not block the substantive verdict.

## Result

- what was checked:
  - all three candidate entry surfaces, their local links, selection guidance,
    version/status claims, claim ceilings, and major delegated content;
- how it was checked:
  - local-link traversal and direct comparison with the protocol selector,
    implementation overview, linter specification, hardening status, v0.3
    guardrails, and V5 authorization boundary;
- observed effect on coherence:
  - the combined candidate bundle now gives compatible routes and preserves
    ownership instead of duplicating volatile authority;
- observed effect on returnability:
  - intent routing lowers first-entry cost while named owner surfaces preserve
    the removed detail;
- observed fit or mismatch:
  - substantive fit is positive; the only unresolved evidence mismatch is that
    the earlier author-side withdrawal replay froze the pre-edit root hash;
- returnability result: `surface-sufficient`;
- validation polarity: `positive`;
- verdict:
  - `promotion-ready-conditional-on-current-root-hash-author-side-replay`.

## Consensus notes

- arguments for proceed:
  - all local targets resolve;
  - the onboarding repair closes the authority conflict;
  - version, V5, evidence, and capability boundaries remain accurate;
  - the new intent router enacts the repository's progressive-disclosure and
    authority-delegation principles.
- arguments against proceed:
  - withdrawal validation SHA-256
    `095754cdb77ed41a8c27bf327c4c339a1b5e7845f08e423337d986ddcbf0f5ac`
    does not cover the current root candidate bytes;
  - the opening actor phrase has a cosmetic parallelism issue.
- consensus reached:
  - run one fresh author-side withdrawal replay on the current root candidate;
  - if positive, promote the root README, Quick Start, and First Pass together,
    then rerun repository-wide link and structural checks.
