# Artifact: V5 Promotion-Ready Protocol Specification

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Specification
**Scope:** Basin-local specification of the seven-file, promotion-ready V5
protocol pocket; executable software, stable installation, and public selector
edits are excluded.
**Depends on:** parent
`../../../artifact-space/interpretation-v5-implementation-authorization-packet-seven-role-synthesis-consensus-steward.md`;
source candidate
`../../../../2026-07-03-V5ExperimentLocalCandidateDraft/candidate-protocol-v5/`

## Purpose

Record the exact normative V5 document set that would be installed at
`protocols/v5/`, while keeping executable implementation out of scope and the
specification inside the authorization lineage until changed public selector
surfaces receive a fresh promotion pass.

## SPECIFICATION

### 1. Staged Target

The promotion-ready tree is:

```text
specification-candidate/protocols/v5/
├── README.md
├── boundary-examples.md
├── promotion-evidence.md
├── protocol-fingerprint.json
├── record-floor.md
├── route-action-table.md
└── runner-card.md
```

The staged path mirrors the future repository target. The wrapper
`specification-candidate/` is basin-local evidence and is not part of the
future installation.

### 2. Authorized Adaptations

Applied only the adaptations allowed by the authorization packet:

- `README.md`: changed candidate status and replay-only wording to the
  promoted experimental claim ceiling and bounded stable selector wording;
- `runner-card.md`: inserted the accepted action-owner labels after the first
  loop;
- `promotion-evidence.md`: changed the target install state and historical
  gates to reflect the later protocol-installation authorization while retaining the
  experimental evidence ceiling and future maintenance needs;
- `protocol-fingerprint.json`: changed identity, scope, status, claim ceiling,
  and future-evidence fields for the intended stable location;
- `route-action-table.md`, `record-floor.md`, and `boundary-examples.md` remain
  byte-identical to the accepted source candidate.

No stable repository surface was changed. In particular, this move does not
create `protocols/v5/` and does not edit root `README.md`, `QUICK_START.md`,
`FIRST_PASS_GUIDE.md`, `CONTRIBUTING.md`, `protocols/README.md`, or
`protocols/ProtocolGuide.md`.

### 3. Preserved Invariants

The specification preserves:

- the ten-value closed route enum;
- the six-value closed `next_allowed_action` enum;
- the four-field global record floor;
- action-consumption timing and no-downgrade rules;
- rejection rather than normalization of invalid route/action values;
- affected-party, cost-bearer, dissent/refusal, authority-pressure,
  hidden-context, handoff, closure, and high-stakes safeguards;
- the non-default, non-replacement, non-mature claim ceiling.

### 4. Provenance Hashes

| File | Accepted source SHA-256 | Staged SHA-256 | Relation |
| --- | --- | --- | --- |
| `README.md` | `a560982c7e24db2d1548015890a212ed36dfb839d14c7840ad643f31cbfc725c` | `cb5331908d0278110570b2f22d3e6919204cbe85b213e6e0f7f751ffe8d77785` | authorized status/selector adaptation |
| `runner-card.md` | `b9ebf71a1770faf933f1611e26ab7514cd89c1666209160ed9d95c335af4b45f` | `1770e30b3d5a208d66cab6b3a39042bb60c75270fad5684593031897d7631acc` | authorized action-owner insertion |
| `route-action-table.md` | `23cb498e0f471090d21e3360f76f7d82494397d343f053dbf25688bb2bc419f9` | `23cb498e0f471090d21e3360f76f7d82494397d343f053dbf25688bb2bc419f9` | byte-identical |
| `record-floor.md` | `8b5df9d049828615c039fb8ebb5b3a202617a4bb5ef27337a362caca01fb2eb0` | `8b5df9d049828615c039fb8ebb5b3a202617a4bb5ef27337a362caca01fb2eb0` | byte-identical |
| `boundary-examples.md` | `9e1f98cddad6cfad4f32f0cfa4b54667902a462ec1f825f0254aebc0d08fe796` | `9e1f98cddad6cfad4f32f0cfa4b54667902a462ec1f825f0254aebc0d08fe796` | byte-identical |
| `promotion-evidence.md` | `ddb35cd70f35f0d0161216545c1b8592804519a7750fe2a8b2935b0e8a323c97` | `a23f1121a5b719489da282c39687ddedc884748c967b87ddf3248be05390bbd8` | authorized install/evidence-state and terminology adaptation |
| `protocol-fingerprint.json` | `085e0bd90a140a2f84292460c62361b76f99f852add7ac7f7f6d0e21847b63d8` | `b37eb9e2404bf06d40e7c32b327b863ce54a4a81401e479428e1446219bca668` | authorized promoted-scope adaptation |

### 5. Expected Effects

- **coherence:** separates specification correctness, executable behavior, and
  public selector freshness, so none can silently stand in for another;
- **returnability:** a later promotion move can copy exactly seven verified
  files from one bounded tree and can review only the currently owned public
  surfaces;
- **claim integrity:** the staged content describes its intended installed
  state, while this specification record makes clear that installation and
  executable implementation have not occurred.

### 6. Executable Boundary

This artifact does not contain or claim:

- an executable router or state machine;
- record-schema validation code;
- transition or no-downgrade enforcement code;
- CLI or API integration;
- executable tests derived from the boundary examples.

Those belong in a separate `V5ExecutableImplementation` basin after the
software interface and acceptance criteria are proposed.

## Validation state

- positive validation links:
  `validation-v5-promotion-ready-protocol-specification-local-gate-codex.md`
- contradictory-to-acceptance-as-is validation links:
  - `validation-v5-protocol-specification-management-management-steward.md`;
  - `validation-v5-protocol-specification-entry-returnability-entry-and-returnability-designer.md`;
  - `validation-v5-protocol-specification-engineering-protocol-systems-engineer.md`;
  - `validation-v5-protocol-specification-research-research-methodologist.md`;
  - `validation-v5-protocol-specification-product-participation-product-steward.md`.
- current acceptance state: five independent lenses returned
  `accept_after_bounded_repair`; interpretation pending
