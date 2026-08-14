# Validation: Root Readme Onboarding Authority Repair Replay

**Agent:** codex
**Date:** 2026-08-14
**Status:** Recorded
**Aspect:** Validation
**Scope:** Author-side entry-case and boundary replay for the basin-local Quick Start and First Pass repair candidates
**Depends on:** `implementation-root-readme-onboarding-authority-repair-candidate-codex.md`

## Purpose

Check whether the two repaired onboarding candidates resolve the diagnosed
authority conflict without erasing legitimate direct-v4 entry, changing v5
status, or widening into a stable-surface redesign.

## VALIDATION

### Entry-case replay

| Case | Required route | Quick Start candidate | First Pass candidate | Result |
| --- | --- | --- | --- | --- |
| new participant or first run | v3 | names newness/uncertainty as v3 conditions | explicitly routes a first run to v3 | pass |
| unfamiliar or contested issue | v3 | explicitly routes both to v3 | explicitly routes both to v3 | pass |
| issue still being shaped | v3 | explicitly routes shaping to v3 | explicitly routes shaping to v3 | pass |
| participant cannot classify the issue | v3 | “or you are unsure” | “If you are unsure ... stay with v3” | pass |
| issue already narrow and support upkeep reliable | direct v4 permitted | states both conditions | states both conditions | pass |
| reader only wants to inspect compact communication | v4 demonstration without execution default | separates inspection from execution choice | selector route remains primary | pass |
| v3 basin becomes honestly compressible | transition to v4 | v4 described as bounded continuation | links the v3-to-v4 transition guide | pass |
| tooling user | implementation owner chooses structural regime | routes to implementation overview; smoke test remains neutral | implementation sequence remains descriptive | pass |
| v5 reader | draft only, not installed selector guidance | wording unchanged | wording unchanged | pass |
| ordinary contributor | smallest contribution route remains available | contribution wording unchanged | contribution wording unchanged | pass |

### Authority and scope check

- both candidates identify `protocols/README.md` as the selector and
  installed-status authority;
- neither candidate changes the selector, installed pockets, stable root
  README, or root README candidate;
- the Quick Start change from direct CLI v0.3 routing to the implementation
  overview agrees with the implementation owner's current v0.2-default,
  v0.3-explicit-need distinction;
- the stable contribution, evidence, theory, claim-boundary, and V5 passages
  remain semantically unchanged;
- no repaired wording asserts that every basin must pass through v3: direct
  v4 remains available under the already-narrow and reliable-upkeep gate.

### Mechanical checks

- complete candidate identities:
  - Quick Start SHA-256
    `11b733ffe32b7534f08cba2a9dd8933f7c286450a2382df3270f1351edecfbb5`;
  - First Pass SHA-256
    `268e124b7e5a4d67ecc4b131bde4e00e8650b1f38fe8f10e9342ba3f57f89824`;
- candidate links were resolved relative to their intended repository-root
  location:
  - Quick Start: 26 local link occurrences, 0 missing;
  - First Pass: 26 local link occurrences, 0 missing;
- the stale phrases “read these in order” followed by unconditional v4 and
  “most new bounded protocol runs” no longer occur in the candidates;
- stable `QUICK_START.md`, `FIRST_PASS_GUIDE.md`, and root `README.md` were not
  changed by this repair.

### Result

- what was checked:
  - selection authority, representative reader states, direct-v4 preservation,
    tool routing, draft-status preservation, link resolution, and scope;
- how it was checked:
  - direct candidate/stable diffs, case replay against the installed selector
    and implementation overview, SHA-256 identity, and local-target checks;
- observed effect on coherence:
  - both onboarding surfaces now expose the same conditional selector rule as
    the owning protocol surfaces;
- observed effect on returnability:
  - later participants can recover why a run entered v3 or directly entered
    v4 from the public entry guidance itself;
- observed fit or mismatch:
  - no remaining author-side mismatch found in the bounded repair;
- returnability result: `surface-sufficient`;
- validation polarity: `positive`;
- verdict:
  - `onboarding-repair-candidates-ready-for-independent-validation`.

## Consensus notes

- arguments for proceed: the diagnosed authority inversion is removed, direct
  v4 remains legitimate under explicit conditions, and link/scope checks pass.
- arguments against proceed: this is an author-side replay and does not yet
  test whether independent readers interpret the conditions consistently.
- consensus reached: retain the candidates basin-locally and request
  independent validation before promotion.
