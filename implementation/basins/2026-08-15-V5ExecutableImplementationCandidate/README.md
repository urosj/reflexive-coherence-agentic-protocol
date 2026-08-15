# V5 Executable Implementation Candidate

## Purpose

Build and evaluate the first executable V5 support layer against the accepted,
frozen V3 protocol specification. The candidate enforces closed record values,
compatibility rules, action consumption, release events, and rejection without
state advance. It deliberately leaves open placement, pressure, evidence, and
route-selection judgments to a human or agent runner.

This basin is implementation-local because it contains candidate source code,
machine-readable rules, tests, and produced-state checks. It does not install
V5 under `protocols/`, promote code into `implementation/src/`, or change a
repository-facing status surface.

## Local stance

- this basin uses graph-authoritative global structure via `artifact-space/graph.json`
- this basin keeps markdown as the semantic layer
- structural relations should be mutated through `rc-basins-cli`, not by hand-editing support surfaces unless recovery is required

## Entry order

1. `basin-fingerprint.json`
2. `bootstrap-a1.md`
3. `artifact-space/index.md`
4. `artifact-space/graph.json`
5. first proposal or first validation artifact, depending on basin type

## Active identities

- `codex`

## Frozen predecessor

The normative predecessor is the accepted seven-file V3 specification at:

`experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ImplementationAuthorizationPacket/refinements/2026-08-15-V5ProtocolSpecificationCandidate/specification-candidate-v3/protocols/v5/`

It was committed in `39927d6`. Candidate implementation must not repair or
reinterpret that source silently. Any discovered contradiction returns to a
new specification proposal.

## Candidate boundary

- frozen first-candidate code stays under `candidate/implementation/`, frozen
  successor V2 stays under `candidate-v2/implementation/`, and frozen
  acceptance-gated candidate V3 stays under `candidate-v3/implementation/`;
  its frozen R1-R4 successor stays under `candidate-v4/implementation/`; any
  frozen R5-R8 successor stays under `candidate-v5/implementation/`; any
  further executable repair must use a separately recoverable successor;
- the runtime validates records and declared transitions but does not select a
  route from natural-language content;
- invalid input remains raw input and never replaces the last valid record;
- no stable installation or public availability claim follows from this basin;
- independent implementation validation remains required before promotion.

## Current validation result

Five independent role-lens validations find the accepted V3 specification
sufficient for the bounded conformance kernel once its existing named-event
boundary is made explicit: silence alone cannot release a pending handoff, and
`receiver_refused_or_incomplete` is a caller-asserted event rather than a
timeout inferred by the runtime.

The frozen executable candidate is not accepted. It has a viable core but
requires a basin-local successor covering authority-preserving dispatch,
state-aware release, handoff and question continuity, strict JSON, reviewed
contract identity, result claim language, traceability, and proportionate
negative tests. No stable implementation, protocol, or repository-facing
promotion is authorized.

Qingxu's later independent evaluation confirms the structural core and adds
four concrete negative-test cases. Reconciliation does not change the basin
verdict: its closed-only reopening and fixed handoff redirect conclusions are
not supported by the complete V3 event model, while its renewed-question and
coverage findings are incorporated into the successor repair.

Successor V2 implements that repair set. Its 50 candidate tests and all 98
repository implementation regression tests pass, and all five targeted lenses
confirm that V3 remains the correct and sufficient oracle. All five nevertheless
return `accept_after_bounded_repair`: weaker events can still manufacture
protected lifecycle stages, pending-state owner and handoff evidence invariants
are incomplete, exact-repeat priority events falsely report state advance,
development mode can report reviewed-looking verification, and the declared
contract/requirement trace is incomplete.

The frozen successor V2 is therefore not the promotion object. A 22-requirement
acceptance oracle was frozen before candidate V3 implementation so later review
could not silently move the target. Candidate V3 then added complete
source-state authorization, candidate-side lifecycle checks, truthful state
advancement, development-mode claim separation, stronger contract-shape
validation, and a requirement trace. Its 8 acceptance checks, 66 candidate
tests, and all 98 repository implementation regressions pass.

The same five independent lenses have now revalidated the exact frozen
candidate V3. All five accept the protocol specification V3 and the frozen
acceptance oracle as correct and sufficient; none requests a specification or
oracle reopen. All five nevertheless return `accept_after_bounded_repair`.
Their reproducible counterexamples reduce to four candidate-local clusters:

- handoff lifecycle records can re-enter without `source_authority`;
- legitimate `handoff_accepted_by` history can make authorized priority,
  redirect, or reopening paths unsatisfiable;
- development mode accepts malformed nested contract shapes, including one
  uncaught malformed-trace CLI path;
- the declared requirement trace can resolve unrelated runtime tokens and does
  not yet substantiate every material source/rule/test association.

Candidate V4 now implements those four clusters against the unchanged accepted
specification V3 and unchanged 22-requirement oracle. It makes handoff authority
a static re-entry invariant, permits unchanged accepted history through the
previously dead-ended safety and returnability exits, enforces the recorded
nested contract mutations deterministically, and replaces token-presence trace
checks with structural source/symbol/branch/test resolution. Its 8 acceptance
checks, 70 candidate tests, and all 98 repository implementation regressions
pass. Fixtures and live-check records remain byte-identical to candidate V3.

Candidate V4 is exactly frozen for independent targeted revalidation. It is an
implementation-candidate revision of protocol specification V3, not a protocol
specification V4. No stable implementation, protocol derivation, integration,
or repository-facing status change is authorized.

The five independent targeted lenses have now completed that revalidation.
All five keep accepted protocol V3 and the frozen 22-requirement oracle closed;
none requests a specification or oracle reopen. Engineering returns `accept`,
while Management, Product, Entry/Returnability, and Research return
`accept_after_bounded_repair`. Under the basin's counterexample admission rule,
candidate V4 is therefore not accepted as-is. The admitted residuals reduce to
four candidate-local clusters: same-record handoff receiver-label equality,
phase-safe retirement of obsolete acceptance at a later explicit handoff,
exact closed-interface enforcement in development mode, and trace resolution
against collected test methods. A separately recoverable executable successor
may repair only those clusters. Integration and repository-facing promotion
remain unauthorized.

Candidate V5 implements exactly those four clusters. Its 8 acceptance checks,
72 candidate tests, and all 98 repository implementation regressions pass;
fixtures and live checks remain byte-identical to candidate V4. The same five
independent lenses have revalidated its exact frozen hashes and both machine
digests. Management, Product, Entry/Returnability, Engineering, and Research
all return `accept`; all exact predecessor counterexamples and admitted
adjacent probes close, and none requests a specification or oracle reopen.

Candidate V5 is therefore the accepted basin-local executable object for the
frozen V3 record-and-transition kernel. Acceptance does not install it into
stable `implementation/`, derive `protocols/v5`, or change repository-facing
availability. Those remain separate atomic integration and protocol-synthesis
decisions.
