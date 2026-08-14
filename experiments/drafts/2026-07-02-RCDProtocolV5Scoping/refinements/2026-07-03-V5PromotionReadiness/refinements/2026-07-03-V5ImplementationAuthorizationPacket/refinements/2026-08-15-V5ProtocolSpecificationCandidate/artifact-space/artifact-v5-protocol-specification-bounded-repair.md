# Artifact: V5 Protocol Specification Bounded Repair

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Artifact
**Scope:** `specification-candidate-v2/protocols/v5`
**Depends on:** `interpretation:interpretation-v5-protocol-specification-five-lens-repair-synthesis-codex`, `artifact:artifact-v5-promotion-ready-protocol-specification-codex`

## Purpose

Record the smallest coherent revision that answers all five independent
`accept_after_bounded_repair` validations while preserving the superseded v1
candidate—which was not acceptable or promotable as-is—as an immutable
comparison surface. This artifact records a specification repair, not stable
installation or executable implementation.

## Artifact

The repaired candidate is staged at:

```text
specification-candidate-v2/protocols/v5/
```

The seven-file inventory is unchanged. The original candidate remains at
`specification-candidate/protocols/v5/` with its recorded hashes unchanged.

## Reopened Invariants

Two v1 invariants were explicitly reopened because retaining them would leave
central transitions inexpressible:

- the closed `next_allowed_action` enum expands from six to seven values with
  `enter_execution`;
- the global record floor expands from four to six fields with
  `execution_route` and `action_owner`.

These are bounded contract repairs, not a conceptual reopening of V5.

## Repair Applied

1. **Execution exits:** all ten routes now have total route/action
   compatibility. V3 and V4 exits use `enter_execution`, end V5 content, and
   begin a new execution phase.
2. **Ownership and handoff:** every returnable record persists a closed
   `action_owner` value. A handoff offer creates no receiver duty; source
   authority remains until explicit acceptance.
3. **Record and lifecycle determinacy:** the specification defines required
   field types, allowed triggered fields, action/owner compatibility,
   question-response timing, reopening, escalation release, and rejection
   behavior without silent defaults or state advance.
4. **Entry and returnability:** both reset blocks require selection of one
   question, the redirect example is explicitly handoff-only, and shaped work
   is defined in plain language.
5. **Specification boundary:** current candidate state, target
   post-promotion state, and absent executable enforcement are separated on
   the entry surface, evidence ledger, and fingerprint.
6. **Evidence calibration:** evidence types now carry governance, scenario
   count, exact repository-relative source pointers, and observation limits.
   Reviews and authorizations are not presented as behavioral observations.

## Candidate Hashes

| File | Frozen v1 SHA-256 | Repaired v2 SHA-256 |
| --- | --- | --- |
| `README.md` | `cb5331908d0278110570b2f22d3e6919204cbe85b213e6e0f7f751ffe8d77785` | `30e098bedde1c08934dbbedd17748b52a045079f20f57324c165e3cd4b7f5db2` |
| `runner-card.md` | `1770e30b3d5a208d66cab6b3a39042bb60c75270fad5684593031897d7631acc` | `a1013829bf08abc8867d26fb7e5fe79f400bc357de937dc51e1647a967de6557` |
| `route-action-table.md` | `23cb498e0f471090d21e3360f76f7d82494397d343f053dbf25688bb2bc419f9` | `7172e1e8ef186e37f1f59deb86e6134e920b303d562e0e237f60bb5a47fe1ec4` |
| `record-floor.md` | `8b5df9d049828615c039fb8ebb5b3a202617a4bb5ef27337a362caca01fb2eb0` | `f83a432c908edd81349e05f4af34252ddc05c88d2b65cc4bc1a7ac4ff4377c21` |
| `boundary-examples.md` | `9e1f98cddad6cfad4f32f0cfa4b54667902a462ec1f825f0254aebc0d08fe796` | `3e528d9c9b8e71f5d9708234a9359ea91042eb75ffab29850c2e835dddd18059` |
| `promotion-evidence.md` | `a23f1121a5b719489da282c39687ddedc884748c967b87ddf3248be05390bbd8` | `cfd0fb995af673c4feefca5b308381de0a73976139ec2fe759c13b2cecf872bc` |
| `protocol-fingerprint.json` | `b37eb9e2404bf06d40e7c32b327b863ce54a4a81401e479428e1446219bca668` | `50a3c45086256d2f3a399841abf1a8abe38d3e2116ab460b1cf89b2cf84d9505` |

## Scope Boundary

No stable repository surface was changed. In particular, this repair does not
create `protocols/v5`, update selectors or onboarding, or supply a router,
validator, transition engine, CLI, API, or executable conformance suite.

## Validation State

The repair has passed local inventory, JSON, enum-pair, example-record, path,
and basin-structure checks. Independent targeted revalidation remains required
before specification acceptance. Stable promotion, if later authorized, must
be a separate atomic bundle that refreshes every current status-owning surface.
