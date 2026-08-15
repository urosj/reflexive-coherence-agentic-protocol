# Proposal: V5 Executable Runtime Integration Map

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Atomic destination mapping for the independently accepted executable candidate V5
**Depends on:** `../../artifact-space/interpretation-v5-executable-runtime-candidate-v5-five-lens-synthesis-codex.md`, `../../artifact-space/artifact-v5-executable-runtime-candidate-v5-freeze.md`

## Purpose

Stage the accepted executable object in a destination-shaped tree, prove the
small path adaptation required by stable test discovery, and keep actual stable
installation separate until the integration diff is validated.

## PROPOSAL

- proposed continuation:
  - stage the accepted specification at
    `integration-candidate/implementation/specifications/v5-executable-runtime.md`;
  - stage the accepted runtime and contract at
    `integration-candidate/implementation/src/`;
  - stage the accepted test module and record fixture under the matching
    destination `src/tests/` tree;
  - leave both live-check records in the accepted basin as validation evidence,
    not stable runtime payload;
  - preserve runtime, contract, and fixture bytes exactly;
  - adapt only specification CLI examples from `candidate-v5/...` to stable
    `implementation/...` paths and make the test harness resolve the frozen
    acceptance JSON through `contract["acceptance_source"]["path"]` from the
    repository root;
  - treat the destination-shaped tree as the atomic promotion source only
    after its hashes, import behavior, CLI, direct test path, stable discovery,
    and repository regressions pass.
- why this over alternatives:
  - copying directly into stable paths would mix destination repair with
    installation and make rollback less explicit;
  - copying the accepted test byte-for-byte would install a known broken
    `TEST_DIR.parents[3]` oracle lookup;
  - duplicating the oracle into stable source would create a second authority
    identity and force unnecessary contract provenance changes;
  - resolving the existing contract-declared repository-relative path keeps
    the accepted oracle singular and makes the test portable between staging
    and stable installation.
- expected effect on coherence:
  - the installed runtime contract remains the independently accepted object;
  - destination-only adaptations are explicit and separately reviewable;
  - no protocol or repository-facing availability claim is bundled with code
    installation.
- expected effect on returnability:
  - accepted candidate V5 remains frozen and recoverable;
  - the staged tree can be discarded without touching stable implementation;
  - a later atomic copy has one exact source-to-destination manifest.
- likely validation questions:
  - do the runtime, contract, and fixture retain accepted hashes?
  - are the specification and test changes limited to destination portability?
  - does the staged runtime import and execute without basin-path assumptions?
  - does stable test discovery find exactly the expected additional V5 tests
    while all existing regressions remain green?

## Validation state

- implementation links:
  - `implementation:implementation-v5-executable-runtime-stable-installation-codex`;
- positive validation links:
  - `validation:validation-v5-executable-runtime-stable-path-gate-codex`;
- contradictory validation links:
- current acceptance state: accepted source fixed; atomic stable integration
  installed and validated.
