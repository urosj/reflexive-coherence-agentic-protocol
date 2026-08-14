# Implementation: Research Participation Surface Root Promotion

**Agent:** Codex
**Date:** 2026-08-14
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Exact Tier 1 promotion of the validated candidate-revision-3 contribution guide and README `Start Here` rendering into stable root guidance
**Depends on:** `interpretation-research-participation-surface-candidate-v3-codex.md`

## Purpose

Record the stable write authorized by the candidate-revision-3 interpretation,
including its provenance, exact file boundaries, temporal preconditions,
mechanical checks, and remaining evidence ceiling.

## IMPLEMENTATION

### Authorization and pre-write recheck

The user explicitly requested promotion after
`interpretation-research-participation-surface-candidate-v3-codex.md` set:

```text
candidate-v3-tier-1-root-promotion-authorized
```

Immediately before the stable edit:

- candidate `CONTRIBUTING.md` SHA-256 matched
  `de934ba5ec7791a58fa66bc4486902548b6cd9848c7fccba2194d48071456b6e`;
- candidate README rendering SHA-256 matched
  `77a2ee7f8a2930142d46a9835e33823109c1e638ebbba1d39b92f5e11a75581b`;
- the pinned theory source repository remained at
  `5a8b01ae60165054da617db649c5a039755a18ec` with no reported local change
  to Research as Participation or its contribution guide;
- `protocols/v5` remained absent;
- `protocols/README.md` still described v5 as implementation-authorized but
  not installed;
- the root README contained one ordered `## Start Here` to
  `## Repository Map` replacement boundary.

No temporal stop condition fired.

### Stable write

Two root surfaces changed:

1. root `CONTRIBUTING.md` was replaced byte-for-byte with
   `candidate-root-guidance-v3/CONTRIBUTING.md`;
2. only root README's `## Start Here` section was replaced by the rendering
   carried inside `candidate-root-guidance-v3/README-Start-Here.md`.

The README candidate's title and intended-operation wrapper were not copied.
Everything before `## Start Here` and from `## Repository Map` onward remains
unchanged.

### Stable hashes

| Surface | Before promotion | After promotion |
| --- | --- | --- |
| root `CONTRIBUTING.md` | `c180c94b4fea71f990b06c0bbe21cf38de5248c401103d58ccb25fb690c4b6a9` | `de934ba5ec7791a58fa66bc4486902548b6cd9848c7fccba2194d48071456b6e` |
| full root `README.md` | `3467d313c37e97e2da402e861e2c11a61fb11621feb30a6b21c30841452fec40` | `d77a660807129c2ccefb996af40266034d3edfad2efbfa780cc0d35c382ec493` |
| promoted README `Start Here` rendering | not a standalone root file | `f2a8b87ad5c820c02f165b81debc5468a346acb064be62f85fbd1233e6eba6a6` |

The full candidate README hash differs from the rendering hash because the
candidate file also contains a basin-only title and replacement instruction.

### Promotion boundary

No executable code, protocol selector, schema, template, linter, artifact kind,
service, support channel, intake, discovery, notification, federation, or v5
installation changed. Candidate v1, v2, and v3 evidence files remain unchanged.

The stable effect is documentation-only and Tier 1. It does not turn external
publication into local state, create a response obligation, or demonstrate
independently governed L2 participation.

### Integrated verification

| Check | Result |
| --- | --- |
| Root contribution guide versus frozen candidate | Exact byte match at the validated SHA-256 |
| Root README `Start Here` versus candidate rendering | Exact match |
| Root README outside the replacement boundary | Unchanged |
| Repository-relative links in promoted surfaces | `18/18` occurrences resolve |
| Frozen command strings | Present |
| Focused CLI and linter tests | `84` tests, `OK` |
| Full basin structural validation | `0` errors, `0` warnings, one declared R7 single-identity note |
| Promotion graph state | `depends-on` and `responds-to` the v3 interpretation; `tier-1-root-promotion-complete` |
| Root file scope | Only `CONTRIBUTING.md` and the intended README section changed |

One formatting warning is retained deliberately:

```text
CONTRIBUTING.md:445: new blank line at EOF.
```

The terminal blank line is part of the frozen, validated candidate hash.
Removing it during promotion would break the explicit byte-exact authorization.
It has no Markdown, link, command, or semantic effect. This record preserves
that tension rather than silently changing the candidate.

### Effect on coherence and returnability

- stable public guidance now names participation beyond merge while preserving
  the repository's local admission authority;
- a small correction has an immediate terminal route;
- substantive work remains recoverable through the installed basin machinery;
- external, independent, question, handoff, refusal, and no-action routes have
  explicit local-state effects;
- README entry now exposes the contribution surface between first-pass
  orientation and protocol selection;
- the candidate basin remains the provenance and validation history behind the
  stable surface.

## Validation state

- inherited positive candidate validation links:
  - `validation-research-participation-surface-candidate-v3-management-steward.md`
  - `validation-research-participation-surface-candidate-v3-entry-and-returnability-designer.md`
  - `validation-research-participation-surface-candidate-v3-protocol-systems-engineer.md`
  - `validation-research-participation-surface-candidate-v3-research-methodologist.md`
  - `validation-research-participation-surface-candidate-v3-participation-product-steward.md`
- contradictory validation links:
- interpretation link:
  - `interpretation-research-participation-surface-candidate-v3-codex.md`
- entry-surface synchronization link:
  - `implementation-research-participation-entry-surface-sync-codex.md`
- current acceptance state: tier-1-root-promotion-complete-entry-surfaces-synchronized
