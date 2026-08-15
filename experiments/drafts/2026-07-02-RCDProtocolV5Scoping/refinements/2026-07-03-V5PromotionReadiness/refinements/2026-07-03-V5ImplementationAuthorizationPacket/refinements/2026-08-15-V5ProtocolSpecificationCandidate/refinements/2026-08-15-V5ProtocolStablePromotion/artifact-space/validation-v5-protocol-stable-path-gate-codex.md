# Validation: V5 Protocol Stable Path Gate

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Stable protocol identity, source preservation, runtime alignment, evidence resolution, and activation boundary
**Depends on:** `implementation-v5-protocol-stable-installation-codex.md`

## Purpose

Check that `protocols/v5/` is a faithful stable form of accepted
specification V3, that its machine-readable contracts match the reviewed
runtime exactly, and that direct installation does not silently activate
repository selectors or stronger claims.

## VALIDATION

- what was checked:
  - the seven source/staged/destination manifest entries;
  - byte identity of the four normative payload files;
  - every route, action, owner, record-floor field, triggered field, and both
    compatibility maps against `implementation/src/v5_contract.json`;
  - reviewed contract and closed-interface digests;
  - stable JSON, pickup/evidence paths, V5 tests, full implementation
    regressions, and excluded status-surface scope.
- how it was checked:
  - ran `verify_promotion_candidate.py` after stable installation;
  - compared the four normative files directly with accepted candidate V3;
  - parsed the stable fingerprint as JSON;
  - resolved 35 local, implementation, experiment, and evidence pointers;
  - ran the installed 72-test V5 conformance suite and the complete 170-test
    implementation suite;
  - inspected the repository diff for excluded selectors/onboarding surfaces.
- observed effect on coherence:
  - all seven destinations are exact against the promotion manifest;
  - the four normative files retain accepted V3 hashes;
  - protocol/runtime alignment is exact;
  - reviewed contract digest remains
    `c0635f09d650200e73cbfcdf39c07606f8058a8a38f28f314ea66026b696f68b`;
  - closed-interface digest remains
    `d6418f100209aba6d04240fedf85bab4a6d75ee2dc6d91582f1feadebb22f7f1`.
- observed effect on returnability:
  - stable entry is `protocols/v5/README.md`, followed by the runner card;
  - the fingerprint names accepted source lineage, current installation state,
    runtime support, and the still-pending activation surfaces;
  - frozen candidate V3 and its five-lens chain remain unchanged.
- observed fit or mismatch:
  - 72/72 V5 tests and 170/170 full implementation tests pass;
  - all 35 checked pointers resolve;
  - root README, Quick Start, First Pass, Contributing, protocol selector/guide,
    and experiments index remain unchanged;
  - no stable-installation mismatch was found.
- returnability result: positive
- validation polarity: positive
- verdict:
  - `accept` the stable seven-file protocol installation;
  - do not infer selector activation, default recommendation, broad live
    robustness, mature safety, or semantic automation.

## Consensus notes

- arguments for acceptance:
  - the accepted normative kernel is byte-preserved;
  - destination adaptations are limited to truthful installed status,
    calibrated current evidence, stable fingerprint identity, and runtime
    linkage;
  - the stable protocol and reviewed runtime are mechanically identical on
    every closed interface axis;
  - the full test and path gates pass.
- arguments against overclaiming:
  - this gate is `single-identity-weak` mechanical evidence;
  - semantic specification acceptance belongs to the earlier five-lens chain;
  - executable semantic acceptance belongs to its separate five-lens chain;
  - direct installation is not repository-wide activation.
- consensus position from this gate:
  - accept the stable pocket and keep synchronized selector activation as the
    next separate decision.
