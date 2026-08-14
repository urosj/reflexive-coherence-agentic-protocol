# Artifact: V5 Protocol Specification V3 Closure Repair

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Artifact
**Scope:** `specification-candidate-v3/protocols/v5`
**Depends on:** `interpretation-v5-protocol-specification-v2-targeted-revalidation-synthesis-codex.md`, `artifact-v5-protocol-specification-bounded-repair.md`

## Purpose

Record the successor that applies only the residual UX, Engineering, and
Research repairs authorized by the targeted-revalidation synthesis. V2 remains
immutable as the target of the five recorded revalidation reports.

## Artifact

The closure candidate is staged at:

```text
specification-candidate-v3/protocols/v5/
```

Its inventory remains exactly seven files.

## V2 To V3 Changes

1. `boundary-examples.md` now represents Artifact Capture with a conforming
   `ask_one` pre-question record and `preserve_only` post-question record.
2. `record-floor.md` declares all triggered values non-empty strings and routes
   wrong-type, null, empty, or otherwise constraint-invalid fields through
   rejection without coercion or state advance.
3. `route-action-table.md` adds `handoff_only` to response outcomes, consumes
   `continue_light` after one bounded step and a fresh record, and keeps
   `preserve_only` authoritative until a named release event.
4. `promotion-evidence.md` records eight prior scripted boundary/pressure cases,
   seventeen V2 fixture sections, the direct V2 fixture pointer, and the
   two-accept/three-bounded-repair V2 gate.
5. `protocol-fingerprint.json` records V3 candidate state, V2 lineage, global
   value constraints, and the complete thirty-three-field triggered allow-list.
6. The prior repair artifact's V1 description now reflects the actual
   conditional result rather than calling V1 rejected.

No route, action, owner, compatibility map, global record field, selector rule,
product identity, claim ceiling, stable surface, or executable-software claim
changed. `runner-card.md` is byte-identical between V2 and V3.

## Candidate Hashes

| File | Frozen V2 SHA-256 | V3 SHA-256 |
| --- | --- | --- |
| `README.md` | `30e098bedde1c08934dbbedd17748b52a045079f20f57324c165e3cd4b7f5db2` | `d80400e8bd07d346f07583ca426ebc1e8a4a08f891fe14c1bdea5b6e6dd0b9a3` |
| `runner-card.md` | `a1013829bf08abc8867d26fb7e5fe79f400bc357de937dc51e1647a967de6557` | `a1013829bf08abc8867d26fb7e5fe79f400bc357de937dc51e1647a967de6557` |
| `route-action-table.md` | `7172e1e8ef186e37f1f59deb86e6134e920b303d562e0e237f60bb5a47fe1ec4` | `0b77aec92bdf2509b457643a95dedbd43c1310dc3420559786bbaf9b8b2aafd5` |
| `record-floor.md` | `f83a432c908edd81349e05f4af34252ddc05c88d2b65cc4bc1a7ac4ff4377c21` | `93e4a2f2619400a5bb937185cf179981d280ef823770b73c977eab981584a250` |
| `boundary-examples.md` | `3e528d9c9b8e71f5d9708234a9359ea91042eb75ffab29850c2e835dddd18059` | `0125839e5b43dc7e27f4c1365452864922bb63ee9111c680e80e71d3c9c81548` |
| `promotion-evidence.md` | `cfd0fb995af673c4feefca5b308381de0a73976139ec2fe759c13b2cecf872bc` | `471ac133eada068cc1fc66cd2eb1a564cc8259d16167a0d90e051a6098a0c26c` |
| `protocol-fingerprint.json` | `50a3c45086256d2f3a399841abf1a8abe38d3e2116ab460b1cf89b2cf84d9505` | `cab597af2d6efdaa40119a07deba4c4bab166ca68a62464fa678bc773044436e` |

## Verification State

Local checks pass for inventory, JSON parsing, record/field allow-lists,
non-empty string fixtures, route/action and action/owner compatibility, event
wording, evidence paths, and frozen V2 hashes. Focused UX, Engineering, and
Research rechecks remain required before specification acceptance.

## Scope Boundary

This artifact does not install `protocols/v5`, alter public/status surfaces,
authorize promotion, or create executable routing, validation, enforcement,
CLI, API, or conformance software.
