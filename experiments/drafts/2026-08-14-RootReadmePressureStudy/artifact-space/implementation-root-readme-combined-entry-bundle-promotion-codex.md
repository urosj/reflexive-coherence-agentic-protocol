# Implementation: Root Readme Combined Entry Bundle Promotion

**Agent:** codex
**Date:** 2026-08-14
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Coordinated promotion of the validated root README, Quick Start, and First Pass candidate bundle
**Depends on:** `validation-root-readme-current-hash-withdrawal-replay-codex.md`, `validation-root-readme-combined-entry-bundle-independent-qingxu.md`

## Purpose

Record the explicit stable-surface promotion authorized after Qingxu's
independent positive validation and the positive author-side replay of the
current root candidate hash.

## IMPLEMENTATION

- move:
  - promoted `candidate-root-readme/README.md` to root `README.md`;
  - promoted `candidate-onboarding-repair/QUICK_START.md` to root
    `QUICK_START.md`;
  - promoted `candidate-onboarding-repair/FIRST_PASS_GUIDE.md` to root
    `FIRST_PASS_GUIDE.md`;
  - performed the three writes as one coordinated bundle rather than exposing
    a temporary mixed-authority public state.
- reasoning:
  - the root candidate's routes depend on the repaired onboarding surfaces;
  - separate promotion could briefly send readers from the new root into the
    old selector-inverting instructions;
  - all independent and exact-hash validation conditions were closed before
    the stable write.
- expected effect on coherence:
  - repository orientation, protocol selection, and systematic first-pass
    guidance now express one authority hierarchy;
  - uncertain or still-shaping work enters v3, while already-narrow work with
    reliable structural upkeep may enter v4 directly;
  - volatile protocol, implementation, experiment, and contribution details
    remain delegated to their owning surfaces.
- expected effect on returnability:
  - readers choose an entry route by present need rather than traversing a
    shared long tour;
  - removed root detail remains recoverable through named owners;
  - the exact promoted bytes remain available in the basin-local candidate
    copies and their validation lineage.

## Promoted identities

| Stable surface | Candidate source | SHA-256 after promotion | Byte-identical |
| --- | --- | --- | --- |
| `README.md` | `candidate-root-readme/README.md` | `ec2c366efd4bcf901c0e9e4662a48cde20fd19adba893f6a46b7dcc4ead564a2` | yes |
| `QUICK_START.md` | `candidate-onboarding-repair/QUICK_START.md` | `11b733ffe32b7534f08cba2a9dd8933f7c286450a2382df3270f1351edecfbb5` | yes |
| `FIRST_PASS_GUIDE.md` | `candidate-onboarding-repair/FIRST_PASS_GUIDE.md` | `268e124b7e5a4d67ecc4b131bde4e00e8650b1f38fe8f10e9342ba3f57f89824` | yes |

Promotion changed 225 lines and removed 549 lines across the three stable
surfaces according to Git's diff statistic. The reduction is the validated
authority-delegation redesign, not an unreviewed deletion pass.

## Validation state

- positive validation links:
  - `validation-root-readme-combined-entry-bundle-promotion-codex.md`
- contradictory validation links:
- current acceptance state: `promoted-and-post-write-verified`
