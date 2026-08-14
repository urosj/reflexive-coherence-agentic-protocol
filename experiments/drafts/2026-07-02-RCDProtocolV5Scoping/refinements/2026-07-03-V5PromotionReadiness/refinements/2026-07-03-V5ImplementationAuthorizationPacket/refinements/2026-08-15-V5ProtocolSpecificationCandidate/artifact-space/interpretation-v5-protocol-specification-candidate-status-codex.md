# Interpretation: V5 Protocol Specification Candidate Status

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Local synthesis of the basin-staged V5 protocol specification and
its integrity gate.
**Depends on:** `artifact-v5-promotion-ready-protocol-specification-codex.md`,
`validation-v5-promotion-ready-protocol-specification-local-gate-codex.md`

## Purpose

Consolidate what the specification candidate now establishes, what remains
outside its claim, and which decision should come next.

## Interpretation

### 1. What changed

The accepted experiment-local source candidate was converted into a stable-form
seven-file protocol specification under
`specification-candidate/protocols/v5/`.

Four authorized adaptations were applied:

- promoted experimental status and stable selector wording in `README.md`;
- action-owner labels in `runner-card.md`;
- post-authorization installation/evidence language in
  `promotion-evidence.md`;
- promoted target identity and claim ceiling in
  `protocol-fingerprint.json`.

The route/action table, record floor, and boundary examples remain
byte-identical to the accepted source. The local specification-integrity gate
passed the inventory, invariant, claim, path, and scope checks.

The specification-to-validation chain is explicitly `single-identity-weak`:
the same `codex` identity performed both steps. That is adequate for a local
integrity gate, but it is why the conclusion stops at independent
specification-validation readiness.

The basin CLI has no rename or node-reclassification operation. Because this
new basin was still uncommitted, its directory, artifact files, and graph nodes
were renamed in place as a bounded structural recovery, then its index and
fingerprint were rebuilt. Structural validation reports no graph findings; the
CLI's manual-edit warning remains as an honest trace of that recovery.

### 2. What this means

The protocol pocket is now specified as a promotion-ready candidate. Its
document content no longer needs another author-side design pass before
independent specification validation.

Current state:

```text
v5_protocol_specification_staged
ready_for_independent_specification_validation_before_promotion
```

Executable software and stable installation are deliberately not part of this
conclusion. The repository's public selector and onboarding surfaces changed
after the original authorization packet, so their exact promotion diffs must
be derived from the current files rather than replayed mechanically.

### 3. What this does not prove

This does not prove:

- that independent reviewers accept the four adapted files;
- that an executable router, validator, transition engine, CLI/API integration,
  or test suite exists;
- that current root/protocol onboarding wording is ready for V5 insertion;
- that `protocols/v5` exists;
- that V5 is default, mature, replacement-grade, or supported by final safety
  evidence.

### 4. Next likely move

Run independent specification validation of the staged seven-file pocket. If
that validation is positive, prepare a protocol-document promotion candidate
against the current versions of:

- `protocols/README.md`;
- `protocols/ProtocolGuide.md`;
- `FIRST_PASS_GUIDE.md`;
- root `README.md`.

Keep `QUICK_START.md` under explicit drift review because it now carries a V5
status statement, but do not edit it or `CONTRIBUTING.md` without a separate
scope decision. Promote the seven files and the accepted current-surface diffs
only after that review.

If executable V5 behavior is desired, open a separate
`V5ExecutableImplementation` basin. Its starting surface should treat this
specification as a normative source and define code interfaces, enforcement
boundaries, and executable acceptance tests before implementation begins.
