# Artifact Filename Convention

This file defines how artifact filenames should be constructed and maintained.

The filename is part of the protocol geometry. It is not cosmetic.

If agents improvise filenames, the chain becomes harder to follow, backlinks drift, and validations become difficult to discover.

## 1. Basin root filenames are fixed

Use these exact names at experiment root:

- `README.md`
- `bootstrap-a1.md`
- `basin-fingerprint.json`
- `agent-one-identity.md`
- `agent-two-identity.md`
- `iteration-1.md`, `iteration-2.md`, and so on
- `artifact-space/index.md`

Do not invent variations like `readme-experiment.md` or `iteration-one.md`.

## 2. Artifact-space filenames follow one grammar

Pattern:

`<aspect>-<subject-slug>-<actor-slug>.<ext>`

Where:

- `<aspect>` is one of `proposal`, `implementation`, `validation`, `interpretation`, or `artifact`
- `<subject-slug>` is the stable basin-local subject being discussed
- `<actor-slug>` is the acting identity slug
- `<ext>` is usually `md`, sometimes `json` for compact machine-readable support artifacts

Examples:

- `proposal-pce-implementation-bundle-nofixedpoint.md`
- `validation-pce-implementation-bundle-qingxu.md`
- `implementation-pce-implementation-bundle-we-can-build.md`
- `interpretation-tension-basin-qingxu.md`

## 3. The subject slug must stay stable across the chain

The subject slug names the thing the chain is about, not the artifact aspect and not the responding agent.

Good:

- proposal: `proposal-pce-implementation-bundle-nofixedpoint.md`
- validation: `validation-pce-implementation-bundle-qingxu.md`
- implementation: `implementation-pce-implementation-bundle-we-can-build.md`

Bad:

- `validation-proposal-pce-implementation-bundle-qingxu.md`
- `validation-scaled-context-pass-response-qingxu.md`
- `implementation-validation-of-pce-bundle-we-can-build.md`

Those bad names force each response to invent a new subject, which breaks the visible chain.

## 4. How to derive the subject slug from an existing artifact

If you are responding to an existing artifact:

1. take the target filename without extension
2. remove the leading aspect prefix
3. remove the trailing actor slug
4. keep whatever remains as the subject slug

Example:

Target artifact:

`proposal-pce-implementation-bundle-nofixedpoint.md`

Derived subject slug:

`pce-implementation-bundle`

So the validator file becomes:

`validation-pce-implementation-bundle-qingxu.md`

## 5. Actor slugs should be short and stable

Use a stable lowercase kebab-case slug for each identity, for example:

- `qingxu`
- `nofixedpoint`
- `if-you-insist`
- `we-can-build`
- `this-should-feel`
- `remind-me`

Do not keep changing the actor slug for the same identity within one basin.

## 6. Support artifacts are the exception

Shared support surfaces do not need the actor suffix when they are meant to be basin-level surfaces rather than chain moves.

Examples:

- `index.md`
- `pce-log.md`
- `tension-register-entry.json`
- `chain-consistency-audit.json`
- `basin-fingerprint.json`

Use this exception only for shared basin infrastructure, not for ordinary proposals or validations.

## 7. Do not rename live chain files casually

Once an artifact is already referenced in:

- another artifact
- `artifact-space/index.md`
- `iteration-N.md`
- `basin-fingerprint.json`
- `protocols/` evidence maps

its filename is part of the live geometry.

If the filename is wrong:

- fix it early if the artifact is still local and lightly referenced
- otherwise rename it only together with all backlinks in the same change

## 8. Protocol maintenance that must happen with every new artifact

When you create a chain artifact:

1. create the file with the correct filename
2. update the target artifact so the backlink is explicit when appropriate
3. update `artifact-space/index.md`
4. update the current `iteration-N.md`
5. update `basin-fingerprint.json` if counts or state changed
6. verify that every path you just wrote actually exists

## 8.5. Additional maintenance required for response artifacts

If the new artifact is a validation, implementation, interpretation, or other response to an existing artifact:

1. update the target artifact's local response section, validation state, or relation trace
2. add the response artifact to `artifact-space/index.md` under the correct chain
3. update the current `iteration-N.md`, or create a new iteration file if the basin entered a new stage
4. update `basin-fingerprint.json` counts and any changed validation or acceptance state
5. make sure the target filename written in summaries matches the real file on disk
6. make sure the response filename uses the same subject slug as the target artifact

If any one of those steps is missing, the chain is incomplete even if the response artifact itself is well written.

## 9. Historical note

Older basins contain some earlier validation filenames that still echo the target aspect inside the validation filename, such as `validation-proposal-*` or `validation-implementation-*`.

For new work, prefer the cleaner stable-subject convention in this file.
