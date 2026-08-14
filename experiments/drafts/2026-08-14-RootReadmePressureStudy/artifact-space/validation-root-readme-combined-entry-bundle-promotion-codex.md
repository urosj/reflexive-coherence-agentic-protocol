# Validation: Root Readme Combined Entry Bundle Promotion

**Agent:** codex
**Date:** 2026-08-14
**Status:** Recorded
**Aspect:** Validation
**Scope:** Post-write verification of the coordinated stable entry-surface promotion
**Depends on:** `implementation-root-readme-combined-entry-bundle-promotion-codex.md`

## Purpose

Verify that each stable entry surface is byte-identical to its validated
candidate, that the promoted root-relative routes resolve, and that no partial
or mixed-authority promotion state remains.

## VALIDATION

## Stable-to-candidate identity

| Stable surface | Stable SHA-256 | Candidate SHA-256 | `cmp` result |
| --- | --- | --- | --- |
| `README.md` | `ec2c366efd4bcf901c0e9e4662a48cde20fd19adba893f6a46b7dcc4ead564a2` | `ec2c366efd4bcf901c0e9e4662a48cde20fd19adba893f6a46b7dcc4ead564a2` | identical |
| `QUICK_START.md` | `11b733ffe32b7534f08cba2a9dd8933f7c286450a2382df3270f1351edecfbb5` | `11b733ffe32b7534f08cba2a9dd8933f7c286450a2382df3270f1351edecfbb5` | identical |
| `FIRST_PASS_GUIDE.md` | `268e124b7e5a4d67ecc4b131bde4e00e8650b1f38fe8f10e9342ba3f57f89824` | `268e124b7e5a4d67ecc4b131bde4e00e8650b1f38fe8f10e9342ba3f57f89824` | identical |

## Public-route checks

| Stable surface | Local link occurrences | Missing targets |
| --- | ---: | ---: |
| `README.md` | 29 | 0 |
| `QUICK_START.md` | 26 | 0 |
| `FIRST_PASS_GUIDE.md` | 26 | 0 |

- stale onboarding phrases “read these in order” and “most new bounded
  protocol runs” no longer occur on the three stable surfaces;
- Quick Start and First Pass both name selector authority, v3 under
  uncertainty, and the already-narrow gate for direct v4 entry;
- root `README.md` exposes the intent-based `Choose By Your Current Need`
  surface and delegates detailed status to owning indexes;
- all three files changed together and no stable entry surface retains its
  pre-promotion hash.

## Repository checks

- `git diff --check`: pass;
- pressure-basin graph and aggregate protocol lint: pass with 0 errors and 0
  warnings; same-identity notes remain explicitly declared weaker evidence;
- stable/candidate byte comparison: pass for all three files;
- JSON graph and fingerprint syntax: pass.

External HTTP links were preserved but not network-checked. The local
promotion does not change those targets.

## Result

- what was checked:
  - exact stable identities, local routes, selector wording, coordinated-write
    completeness, formatting, and basin structure;
- how it was checked:
  - SHA-256, byte comparison, local-target traversal, stale-phrase search, Git
    whitespace validation, JSON parsing, and aggregate basin validation;
- observed effect on coherence:
  - the public entry system now matches the independently validated combined
    bundle with no candidate/stable divergence;
- observed effect on returnability:
  - the promoted public routes provide the validated intent-first entry and
    owning-surface recovery paths;
- observed fit or mismatch:
  - no post-write mismatch found;
- returnability result: `stable-surface-sufficient`;
- validation polarity: `positive`;
- verdict:
  - `coordinated-entry-bundle-promotion-verified`.

## Consensus notes

- arguments for proceed:
  - exact byte identity, local links, authority language, and basin structure
    all pass after the stable write.
- arguments against proceed:
  - external HTTP availability was outside this local replay;
  - the accepted cosmetic opening parallelism issue remains visible.
- consensus reached:
  - promotion is complete and verified locally; no rollback or repair is
    indicated by the post-write checks.
