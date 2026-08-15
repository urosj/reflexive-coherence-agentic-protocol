# Validation: V5 Executable Runtime Stable Path Gate

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Stable destination identity, executable behavior, regression safety, and integration boundary
**Depends on:** `implementation-v5-executable-runtime-stable-installation-codex.md`

## Purpose

Check that atomic installation preserves the independently accepted V5 object,
that the two destination-only adaptations work from stable paths, and that the
installation does not disturb the pre-existing implementation suite or widen
into protocol/public-surface promotion.

## VALIDATION

- what was checked:
  - all five staged-to-destination mappings in
    `integration-candidate/manifest.json`;
  - accepted source hashes, staged hashes, destination hashes, reviewed
    contract digest, and closed-interface digest;
  - the frozen acceptance oracle, stable implementation discovery, module
    import, record-validation CLI, and transition CLI;
  - destination scope and absence of protocol or repository-facing edits.
- how it was checked:
  - ran `verify_integration_candidate.py` after installation;
  - ran 8 frozen acceptance-oracle tests;
  - ran stable discovery over `implementation/src/tests`;
  - imported `v5_runtime` through `PYTHONPATH=implementation/src`;
  - validated the accepted pre-question live record and executed its
    `question_asked` transition against the post-question record;
  - compared the staged specification and every stable destination through the
    manifest verifier.
- observed effect on coherence:
  - all five destinations report `exact`;
  - runtime SHA-256 remains
    `a2d1911bcb2ae5271ba2ebde937f4acbbf10d72ccc7ee8c5cac8f4a34add3bed`;
  - contract SHA-256 remains
    `85418eb649cc2b1311ee5feea772920812d55fbc4b840d490ed9a9fb40698feb`;
  - fixture SHA-256 remains
    `e82cf86b7a275da53bc74822d53eeda48689ae1d030b79426f2002fd14cc1edc`;
  - destination-adapted specification SHA-256 is
    `864036bc0f4972266c9ce0a3541f7227b0e8f6468c9c0c2f34b99ce599fe25ad`;
  - destination-portable test SHA-256 remains
    `f890fa6a086b8bb78f8a1c7cdf823125e82a5b06d727a06883ddb68ed005c954`;
  - reviewed contract digest remains
    `c0635f09d650200e73cbfcdf39c07606f8058a8a38f28f314ea66026b696f68b`;
  - closed-interface digest remains
    `d6418f100209aba6d04240fedf85bab4a6d75ee2dc6d91582f1feadebb22f7f1`.
- observed effect on returnability:
  - commit `5668a93` is a clean pre-install boundary;
  - accepted candidate V5 remains frozen in the parent basin;
  - manifest verification can detect divergence at every destination.
- observed fit or mismatch:
  - 8/8 frozen acceptance tests pass;
  - 170/170 stable implementation tests pass, comprising the previous 98 plus
    the installed V5 suite's 72;
  - import and both CLI probes pass in reviewed conformance mode;
  - `protocols/v5/` and repository-facing guidance remain outside the diff;
  - no residual mismatch was found.
- returnability result: positive
- validation polarity: positive
- verdict:
  - `accept` the atomic implementation-local integration;
  - do not infer protocol derivation or repository-facing V5 availability from
    this verdict.

## Consensus notes

- arguments for acceptance:
  - the independently accepted runtime, contract, and fixtures retain their
    frozen hashes;
  - both destination adaptations are declared, exact, and executable;
  - the frozen oracle, full stable suite, import path, and CLI probes pass;
  - all changed owning and evidence surfaces remain under `implementation/`.
- arguments against overclaiming:
  - stable code installation does not derive a normative protocol surface;
  - the runtime verifies caller-proposed records and consequences, not event
    truth or open semantic judgment;
  - repository-facing V5 availability still requires later protocol-level
    work and validation.
- consensus position from this gate:
  - accept and close this atomic implementation-local integration;
  - carry protocol derivation forward as a separate candidate.
