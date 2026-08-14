# Implementation: Research Participation Surface Candidate Repair

**Agent:** Codex
**Date:** 2026-08-14
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Bounded v2 candidate repair responding to five-lens and Qingxu usage-world validation
**Depends on:** `implementation-research-participation-surface-repair-codex.md`, `interpretation-research-participation-surface-candidate-codex.md`, `validation-research-participation-surface-candidate-qingxu.md`
**Authorship mode:** `single-identity-weak`; independent validation of v2 is required

## Purpose

Preserve the validated v1 candidate unchanged and create a separate v2 public
guidance candidate that repairs the bounded authority, handoff, workflow-order,
link-portability, mixed-case, README-placement, terminology, question,
external-request, and maintainer-routing defects. This is an implementation
response inside the existing basin, not a third proposal or refinement basin.

## IMPLEMENTATION

### Preserved v1 evidence

The validated v1 surfaces remain immutable:

- `../candidate-root-guidance/CONTRIBUTING.md`
- `../candidate-root-guidance/README-addition.md`

Their hashes and five-agent/Qingxu reports remain the evidence for the
`candidate-repair-required` decision.

### V2 candidate surfaces

- `../candidate-root-guidance-v2/CONTRIBUTING.md`
  - proposed replacement for root `CONTRIBUTING.md`;
  - repository-relative internal links are written for final root placement;
  - frozen SHA-256:
    `40741721efc472564aaf01959dca91db16ecfd68531797e9dc86537304a856a2`.
- `../candidate-root-guidance-v2/README-Start-Here.md`
  - exact proposed replacement rendering of root `## Start Here`;
  - places contribution guidance after `FIRST_PASS_GUIDE.md` and before the
    protocol selector;
  - frozen SHA-256:
    `77a2ee7f8a2930142d46a9835e33823109c1e638ebbba1d39b92f5e11a75581b`.

### Consolidated repair map

| Validation obstruction | V2 response |
|---|---|
| Basin preparation collapsed with local admission | Defines basin at first use and separates branch/fork preparation, PR submission, and maintainer admission |
| Questioner lacks basin write access | Routes questions to the associated PR/review; only authorized participants write basin artifacts |
| No-thread question is stranded | Names existing self-service surfaces and an honest stop/independent path without inventing support |
| Handoff absent | Adds ordinary-language handoff with receiver, authority, state-copy/link rule, refusal, and response boundary |
| Validation/PR guidance below theory | Moves both directly after filename guidance |
| Internal URLs point to upstream `main` | Restores revision-coupled relative links |
| Substantive warning can look PR-only | Separates small direct warning edits from basin-backed contested/public-guidance warnings |
| README placement not fixed | Freezes the exact combined `Start Here` section |
| Mixed-intent rule appears late | Adds a compact split rule directly after the route table |
| External evidence lacks a bridge | Adds a concrete request-for-local-change example |
| Maintainer behavior asymmetric | Adds a compact maintainer decision path |
| Technical entry terms undefined | Defines `basin` and selector effect in ordinary language |
| Tone/scan burden | Adds a small-fix stopping cue and positive external-value framing |

### Boundaries retained

- no root-file write;
- no new proposal, refinement basin, channel, service, artifact kind, registry,
  queue, crawler, notification, or federation machinery;
- no general response or review promise;
- no v5 installation, selector, default, schema, or contributor requirement;
- no L2 uptake or distributed-ecology claim;
- no change to the known fingerprint-polarity implementation debt.

### Current claim ceiling

```text
basin-local v2 Tier 1 documentation candidate; author-side implementation
checks permitted; independent focused validation and interpretation pending
```

### Author-side implementation checks

These checks establish that the repair was implemented as specified. They are
not independent validation because Codex authored both the repair and these
checks.

| Check | Result |
| --- | --- |
| Frozen outputs | both SHA-256 values recorded above and rechecked after editing |
| Canonical route preservation | `7/7` author-side static coverage |
| Mixed-intent preservation | `3/3` author-side static coverage |
| Authority crossings | branch/fork preparation, PR submission, basin admission, consequence, and promotion are separate |
| Question routing | existing-thread and no-thread cases both terminate without inventing a support channel |
| Handoff | receiver, acceptance, state link/copy rule, refusal/incompleteness, and response ceiling are explicit |
| Direct workflow order | location, basin start, filename, validation, PR, and maintainer decision precede theory/status material |
| Link portability | internal guidance links are repository-relative; no local absolute paths or `file://` links |
| README placement | exact combined `Start Here` rendering places `CONTRIBUTING.md` after `FIRST_PASS_GUIDE.md` and before `protocols/README.md` |
| Commands | basin creation, artifact creation, structural validation, and focused-test strings match the current root guide |
| Focused unit tests | `84` tests passed |
| Root stable surfaces | root `CONTRIBUTING.md` and `README.md` unchanged |

The v2 candidate now needs the focused validation contract in
`interpretation-research-participation-surface-candidate-codex.md`. No repair
item is promoted merely because it appears in this author-side table.

## Validation state

- positive validation links:
  - `validation-research-participation-surface-candidate-v2-management-steward.md`
  - `validation-research-participation-surface-candidate-v2-entry-and-returnability-designer.md`
  - `validation-research-participation-surface-candidate-v2-protocol-systems-engineer.md`
  - `validation-research-participation-surface-candidate-v2-research-methodologist.md`
  - `validation-research-participation-surface-candidate-v2-qingxu.md`
- mixed validation links:
  - `validation-research-participation-surface-candidate-v2-participation-product-steward.md`
- contradictory validation links:
- interpretation link:
  - `interpretation-research-participation-surface-candidate-v2-codex.md`
- successor implementation:
  - `implementation-research-participation-surface-candidate-v3-codex.md`
- current acceptance state: candidate-v2-interpreted-v3-repair-authorized
