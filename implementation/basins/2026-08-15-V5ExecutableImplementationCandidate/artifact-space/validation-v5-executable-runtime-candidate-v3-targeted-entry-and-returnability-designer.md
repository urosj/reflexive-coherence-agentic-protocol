# Validation: V5 Executable Runtime Candidate V3 Targeted

**Agent:** entry-and-returnability-designer
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Independent targeted review of frozen candidate V3 for safe entry, result-claim legibility, rejection authority, pause/reopen behavior, question and handoff returnability, and caller-visible judgment boundaries
**Depends on:** `implementation-v5-executable-runtime-candidate-v3-codex.md`, `artifact-v5-executable-runtime-candidate-v3-freeze.md`, `artifact-v5-executable-runtime-candidate-v3-acceptance-contract.md`, `validation-v5-executable-runtime-candidate-v3-local-gate-codex.md`, `validation-v5-executable-runtime-successor-v2-targeted-entry-and-returnability-designer.md`

## Purpose

Re-answer independently whether accepted protocol specification V3 is a
correct and sufficient oracle for the bounded record-and-transition kernel,
and whether frozen executable candidate V3 implements every one of the 22
pre-frozen acceptance requirements. This lens concentrates on whether callers
can enter safely, understand what a result does and does not claim, recover
from rejection, pause without losing authority, and return through questions,
handoffs, escalation, closure, and explicit reopening.

## Validation stance

- strongest axes: Flow, primary; Phase and Boundary, secondary;
- method bias: state-recovery replay, caller-visible claim inspection, and
  adversarial negative transitions and contract initialization;
- admission boundary: a blocker is recorded only against a frozen requirement
  id, a repository regression, or an exact accepted-V3 contradiction;
- independence boundary: the required predecessor UX report and author-side
  local gate were read, but no same-round V3 targeted report was read and no
  cross-role reconciliation was performed;
- mutation boundary: candidate, acceptance, normative, predecessor, graph,
  index, fingerprint, and other reports were not edited; only this report was
  filled.

## Frozen-object and execution check

All 23 file hashes listed by
`artifact-v5-executable-runtime-candidate-v3-freeze.md` matched exactly:

- seven candidate V3 hashes;
- two pre-candidate acceptance-oracle hashes;
- seven accepted V3 normative-source hashes;
- seven frozen predecessor V2 hashes.

`git rev-parse 39927d6` resolved to
`39927d66fdad7abb1735e686f548fb46c1efaebf`. The canonical candidate contract
digest recomputed as
`21897c29d443563e8d0f61212640800e942b41a36c4dbf031b052440000ed9e0`,
and conformance initialization reported that same digest with
`verified: true`, `digest_matches_reviewed: true`, and `mode: conformance`.

Commands run from the repository root included:

```sh
sha256sum \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/specifications/v5-executable-runtime.md \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src/v5_contract.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src/v5_runtime.py \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src/tests/fixtures/v5_records.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src/tests/test_v5_runtime.py \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/live-check/pre-question.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/live-check/post-question.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/acceptance-contract-v1/candidate-v3-acceptance.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/acceptance-contract-v1/test_acceptance_contract.py \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v2/implementation/specifications/v5-executable-runtime.md \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v2/implementation/src/v5_contract.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v2/implementation/src/v5_runtime.py \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v2/implementation/src/tests/fixtures/v5_records.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v2/implementation/src/tests/test_v5_runtime.py \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v2/live-check/pre-question.json \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v2/live-check/post-question.json \
  experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ImplementationAuthorizationPacket/refinements/2026-08-15-V5ProtocolSpecificationCandidate/specification-candidate-v3/protocols/v5/{README.md,boundary-examples.md,promotion-evidence.md,protocol-fingerprint.json,record-floor.md,route-action-table.md,runner-card.md}

git rev-parse 39927d6
```

Read-only execution evidence:

```sh
python implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/acceptance-contract-v1/test_acceptance_contract.py
# Ran 8 tests ... OK

python implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src/tests/test_v5_runtime.py
# Ran 66 tests ... OK

python -m unittest discover -s implementation/src/tests -p 'test_*.py'
# Ran 98 tests ... OK
```

The acceptance self-check resolved every frozen source anchor and all 22
requirement ids. The candidate suite covered 27 fixtures, the complete
authored source-state/event matrix, protected lifecycle ingress, result
identity, strict JSON, rejection authority, and the candidate's authored
contract mutation matrix. The repository suite produced its expected noisy
diagnostic fixtures but no failure.

## VALIDATION

- what was checked:
  - ordinary entry and the one-question consumption boundary;
  - closure, ordinary preservation, protected handoff, and protected
    escalation return paths;
  - receiver acceptance, refusal/incompleteness, source-authority continuity,
    and terminal V3/V4 execution exit;
  - exact-repeat rejection, raw rejected-input retention, and last-valid
    authority;
  - `contract_accepted`, `event_assertion_verified`, `state_advanced`,
    reviewed/development identity, and digest-match semantics;
  - all 22 frozen requirements, including contract-shape and trace behavior in
    both conformance and development modes.
- how it was checked:
  - exact hash and canonical-digest comparison, direct reading of all frozen
    normative and candidate surfaces, 172 supplied tests, real CLI question
    success and rejection, direct state-release probes, and adversarial
    authority-evidence and nested-contract mutations not present in the
    candidate suite.
- observed effect on coherence:
  - accepted V3 remains coherent and sufficiently determinate for the bounded
    kernel. Candidate V3 closes the predecessor UX result-claim and idempotent-
    advance defects and correctly enforces the central transition matrix, but
    it accepts two classes of input forbidden by frozen requirements
    `A-AUTHORITY-DISPOSITION` and `A-CONTRACT-SHAPE`.
- observed effect on returnability:
  - normal question, preservation, handoff, escalation, closure, reopening,
    rejection, and execution-exit paths are legible and returnable. The
    authority-evidence gap permits a caller-supplied pending handoff with no
    recorded source authority to become authoritative and then transfer, so
    the strongest handoff returnability guarantee is not yet complete.
- observed fit or mismatch:
  - architecture, vocabulary, and claim boundary fit accepted V3; both
    mismatches are localized runtime-validation and negative-test omissions,
    not reasons to reopen accepted V3 or the pre-frozen oracle.
- returnability result: strong ordinary recovery; bounded handoff-authority and development-contract-shape defects remain
- validation polarity: mixed
- verdict:
  - `accept_after_bounded_repair`

## V3 oracle answer

Accepted protocol specification V3 is correct and sufficient for this bounded
record-and-transition kernel.

Its plain entry surface, six-field returnable floor, closed route/action/owner
values, compatibility tables, action consumption, one-question rule,
preservation release, refusal and closure priority, handoff lifecycle,
escalation release, rejection behavior, and V3/V4 terminal execution exit form
a coherent implementation oracle. `record-floor.md#timing-rule`,
`route-action-table.md#event-and-postcondition-rules`,
`route-action-table.md#no-downgrade-rules`, and the matching boundary examples
are mutually usable without an implementation-specific policy choice.

The apparent silence/incomplete-handoff edge does not require a specification
reopen. Silence and elapsed time do not mechanically generate an event; a
caller can explicitly assert `receiver_refused_or_incomplete`, after which the
closed postconditions are checkable. The runtime must not decide whether that
assertion is true.

Nothing in this review requires authentication of an event, receiver, or
authority, semantic interpretation of source-authority prose, automatic route
selection, persistence, timeout behavior, or deployment safety. Those remain
open caller or integration judgments. No genuine V3 requirement omitted from
the acceptance contract was found, so `closure_oracle_reopen_required` is not
warranted.

## Requirement closure result

| Frozen requirement | Result | Evidence on this lens |
| --- | --- | --- |
| `A-RECORD-FLOOR` | Pass | Exact floor, triggered strings, enums, unknown fields, and compatibility pairs reject without coercion |
| `A-SOURCE-STATE-AUTHORIZATION` | Pass | Nine-class authorization matches the frozen matrix; protected and closed bypass probes reject |
| `A-CANDIDATE-HANDOFF-INGRESS` | Pass | Weaker events cannot manufacture pending handoff; named receiver before offer remains valid |
| `A-CANDIDATE-ESCALATION-INGRESS` | Pass | Only escalation start enters pending escalation; only preservation can retain it |
| `A-PENDING-OWNER-INVARIANT` | Pass | Both human waiting owners work; session-close owner rejects in pending states |
| `A-HANDOFF-PHASE-EVIDENCE` | Pass | Acceptance/refusal phases and exact receiver labels are mechanically separated |
| `A-AUTHORITY-DISPOSITION` | **Fail** | Authority-less pending source validates and can transfer successfully |
| `A-QUESTION-CONSUMPTION` | Pass | Question consumes permission; unanswered repeat and stale renewed reason reject |
| `A-LIGHT-STEP-CONSUMPTION` | Pass | One changed candidate consumes one light step |
| `A-HANDOFF-POSTCONDITIONS` | Pass for valid lineage | Offer, acceptance, generic closure, and refusal postconditions pass; the authority-source precondition defect is classified above |
| `A-ESCALATION-POSTCONDITIONS` | Pass | Start parks; resolution requires a decision source and exits review |
| `A-PRESERVATION-CHANGE` | Pass for valid lineage | Exact repeats reject; route/action and protected receiver evidence remain |
| `A-CLOSURE-REOPEN-REDIRECT` | Pass | Closed and ordinary preservation reopen explicitly; redirects require both evidence fields |
| `A-PRIORITY-POSTCONDITIONS` | Pass | Hidden context and pressure require changed exact structural postconditions |
| `A-EXECUTION-TERMINAL` | Pass | V3/V4 execution accepts no candidate, clears active authority, and retains history |
| `A-NO-IDEMPOTENT-ADVANCE` | Pass | Every nonterminal mapping-equal candidate rejects with no advance |
| `A-REJECTION-AUTHORITY` | Pass | Tested rejections preserve the conforming previous record and raw candidate |
| `A-STRICT-JSON` | Pass | CLI rejects all three non-finite tokens with status 2 |
| `A-RESULT-CLAIMS` | Pass | Mechanical acceptance is distinct from event truth; development verification is always false |
| `A-CONTRACT-SHAPE` | **Fail** | Development initialization accepts a coordinated 14-event contract, weakened protected matrix, non-string judgment entry, and numeric trace id |
| `A-REQUIREMENT-TRACE` | Pass for the frozen contract | All 22 canonical entries resolve to anchors, runtime symbols/branches, and positive/negative test methods |
| `A-JUDGMENT-BOUNDARY` | Pass | Results expose assertion non-verification and documentation leaves semantic decisions with the caller |

## Entry, pause, and return-path evidence

The real CLI question transition was run as:

```sh
python implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src/v5_runtime.py \
  transition \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/live-check/pre-question.json \
  --event question_asked \
  --candidate implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/live-check/post-question.json
```

It exited `0` with `contract_accepted: true`,
`event_assertion_verified: false`, `state_advanced: true`, and a
`preserve_only` / `waiting_for_human_content` authoritative record. Repeating
`question_asked` from the post-question file with the pre-question file as the
candidate exited `1`, returned `event_not_authorized`, retained the full raw
candidate, and left the waiting record authoritative with
`state_advanced: false`.

A direct state-recovery matrix produced:

```text
closed + explicit_reopen                         accepted / advanced
ordinary preserve + explicit_reopen              accepted / advanced
pending handoff + explicit_reopen                 event_not_authorized / no advance
pending handoff + human_response                  event_not_authorized / no advance
pending escalation + explicit_reopen              event_not_authorized / no advance
pending escalation + human_response               event_not_authorized / no advance
generic pending handoff + receiver_accepted       accepted / advanced
waiting + human_response -> ask_one, stale reason missing_new_question_reason / no advance
```

These results give a caller a useful distinction: ordinary parked work can be
explicitly reopened, while protected handoff or escalation waiting cannot be
bypassed through a generic response or reopening. Rejection diagnostics name
the currently authorized events, which is a concrete return path rather than
a dead end.

Development-mode result wording also closes the predecessor defect. This
command:

```sh
python implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src/v5_runtime.py \
  --contract implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src/v5_contract.json \
  --development-contract validate-record \
  implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/live-check/pre-question.json
```

returned `mode: development`, `verified: false`, and
`digest_matches_reviewed: true`. A caller therefore cannot confuse explicitly
selected development mode with reviewed conformance merely because the digest
happens to match.

## Blocking finding 1: authority-less pending state can transfer

**Frozen authority:** `A-AUTHORITY-DISPOSITION`.

That requirement says offer, pending, acceptance, and refusal records carry
`source_authority`, and that receiver acceptance changes it from its pending
value. Candidate V3 enforces source authority when it creates a pending record
through `handoff_offered`, and it requires authority text in acceptance and
refusal candidates. It does not enforce the invariant when a pending handoff
is supplied as the authoritative input.

The reproducible repository-root probe removed only `source_authority` from
the accepted V3 pending fixture, validated it, and then submitted the unchanged
accepted V3 fixture under `receiver_accepted`:

```sh
python - <<'PY'
import copy, importlib.util, json, sys
from pathlib import Path
src = Path("implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src")
spec = importlib.util.spec_from_file_location("v5_authority_probe", src / "v5_runtime.py")
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)
runtime = module.V5Runtime(module.load_contract(src / "v5_contract.json"))
records = json.loads((src / "tests/fixtures/v5_records.json").read_text())["records"]
pending = copy.deepcopy(records["boundary_v3_handoff_pending"])
pending.pop("source_authority")
accepted = copy.deepcopy(records["boundary_v3_handoff_accepted"])
vr = runtime.validate_record(pending)
tr = runtime.transition(pending, "receiver_accepted", accepted)
print(json.dumps({
    "pending_without_source_authority_validation": {
        "valid": vr.valid,
        "diagnostic_codes": [d.code for d in vr.diagnostics],
    },
    "acceptance_from_authorityless_pending": {
        "contract_accepted": tr.contract_accepted,
        "state_advanced": tr.state_advanced,
        "diagnostic_codes": [d.code for d in tr.diagnostics],
    },
}, indent=2, sort_keys=True))
PY
```

Observed:

```json
{
  "pending_without_source_authority_validation": {
    "valid": true,
    "diagnostic_codes": []
  },
  "acceptance_from_authorityless_pending": {
    "contract_accepted": true,
    "state_advanced": true,
    "diagnostic_codes": []
  }
}
```

The transition therefore treats adding authority text to an authority-less
pending record as a changed disposition, even though there is no pending
authority value from which to transfer. Separate validation probes also
returned `valid: true` after removing `source_authority` from the pending,
accepted, and refused fixtures. The accepted/refused event transitions catch
missing authority in their candidates, but the public record validator's
lifecycle claim remains wider than the frozen invariant.

Required bounded repair:

- reject any recognizable handoff offer/pending/accepted/refused lifecycle
  record that omits `source_authority`;
- at minimum, make every pending handoff without `source_authority` invalid as
  an authoritative record, and make receiver acceptance require an actual
  prior authority value before checking that the disposition changed;
- add direct validation tests for authority-less lifecycle fixtures and
  transition tests beginning from an authority-less pending source;
- retain the existing open-text boundary: check presence and declared change,
  not whether authority prose is true or legally effective.

## Blocking finding 2: nested development-contract shape is under-validated

**Frozen authority:** `A-CONTRACT-SHAPE`.

That requirement applies in both conformance and development modes and calls
for complete nested shape, exact event and source-state totality, value types,
unique identifiers, referenced events, and required result fields. The
reviewed conformance contract is protected by its digest. The independent
probe shows that `_validate_contract_shape` does not itself enforce several
of the frozen nested rules in development mode.

The exact repository-root probe was:

```sh
python - <<'PY'
import copy, importlib.util, json, sys
from pathlib import Path
src = Path("implementation/basins/2026-08-15-V5ExecutableImplementationCandidate/candidate-v3/implementation/src")
spec = importlib.util.spec_from_file_location("v5_matrix_probe", src / "v5_runtime.py")
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)
base = module.load_contract(src / "v5_contract.json")
cases = {}
changed = copy.deepcopy(base)
changed["source_state_event_matrix"]["pending_handoff"].append("human_response")
cases["weakened_pending_handoff_matrix"] = changed
missing = copy.deepcopy(base)
missing["events"].remove("human_response")
missing["action_events"]["preserve_only"].remove("human_response")
missing["source_state_event_matrix"]["ordinary_preserve"].remove("human_response")
missing["transition_rules"].pop("human_response")
cases["coordinated_14_event_contract"] = missing
bad_boundary = copy.deepcopy(base)
bad_boundary["judgment_boundary"]["runner_decides"] = [None]
cases["non_string_judgment_boundary"] = bad_boundary
bad_trace = copy.deepcopy(base)
bad_trace["requirement_trace"][0]["id"] = 7
cases["non_string_trace_identifier"] = bad_trace
out = {}
for name, candidate in cases.items():
    try:
        identity = module.V5Runtime(candidate, verify_contract=False).contract_identity.to_dict()
        out[name] = {"initialized": True, "mode": identity["mode"], "verified": identity["verified"]}
    except Exception as exc:
        out[name] = {"initialized": False, "error": f"{type(exc).__name__}: {exc}"}
print(json.dumps(out, indent=2, sort_keys=True))
PY
```

All four runtimes initialized successfully in `mode: development` with
`verified: false`. The verification label is truthful, but verification
wording does not satisfy the separate frozen requirement to reject malformed
contract shape in development mode. The first mutation leaves only 14 events;
the second changes the exact protected-state matrix; the latter two admit
values outside the declared nested string/identifier shape. The authored
`test_contract_shape_mutation_matrix` does not exercise these coordinated or
deep value mutations, so its passing result is not a complete mutation family.

Required bounded repair:

- validate the exact 15-event vocabulary and the exact nine-class event sets,
  independently of the reviewed digest and in development mode;
- require every nested judgment-boundary entry and trace identifier to be a
  non-empty string, with uniqueness wherever declared;
- audit the remaining nested arrays and per-event rule fields against the
  specification's stated complete shape rather than validating only selected
  keys;
- add the four mutations above, plus adjacent missing/unknown/wrong-type
  variants, to `test_contract_shape_mutation_matrix`.

## Diagnostic, rejection, and judgment result

Outside the two mapped defects, the caller-facing result is disciplined:

- every conforming transition says `contract_accepted`, never bare
  `accepted`;
- every transition says `event_assertion_verified: false`;
- conformance/development mode, reviewed verification, actual digest, and
  digest equality are separate fields;
- tested transition rejection returns `state_advanced: false`, the unchanged
  last-valid record, raw candidate input, and a diagnostic naming the failed
  rule;
- exact-repeat priority events reject rather than claiming an advance;
- terminal execution removes active V5 authority and retains the source as
  `historical_record`;
- the documented judgment boundary accurately leaves event truth, semantic
  route fit, meaningfulness, evidence adequacy, receiver authenticity,
  persistence, and execution behavior to the caller or later integration.

Safe entry is also properly bounded. The runtime validates a proposed record;
it does not claim to implement the normative runner card's natural-language
opening or to choose a semantic route. That is a deliberate claim ceiling, not
an omitted kernel feature.

## Full-implementation answer

Candidate V3 does not yet fully implement all 22 frozen acceptance
requirements. It passes the supplied acceptance, candidate, and repository
suites and fully repairs the two predecessor UX defects rechecked here, but
the authority-less pending transfer violates `A-AUTHORITY-DISPOSITION` and the
accepted malformed development contracts violate `A-CONTRACT-SHAPE`.

Both defects are narrowly repairable within record lifecycle validation,
contract-shape initialization, and focused negative tests. No accepted-V3
source change, acceptance-oracle widening, integration work, or new feature is
required. After that bounded repair, this UX lens should rerun the two direct
counterexamples, all 172 supplied tests, the real CLI question replay, and the
frozen hashes before acceptance.

## Non-blocking observations and limitations

- Literal non-empty strings intentionally include whitespace-only open text;
  this follows the frozen rule and is not a normalization request.
- Receiver labels and source-authority text are mechanically compared only
  where declared. Their truth and legitimacy remain outside scope.
- This is same-repository agent evidence, not an unbriefed human usability
  study or an independently governed deployment.
- No downstream application, authentication, persistence, concurrency,
  assistive-technology surface, or live event source was tested. These are
  nonblocking under the frozen admission rule.
- This lens does not authorize installation, integration, protocol promotion,
  or stronger safety or maturity claims.

## Suggested next move

Apply one bounded candidate repair covering handoff authority evidence at
record-entry and transition-source boundaries and complete nested development-
contract shape enforcement. Add the direct counterexamples above, freeze the
new hashes, and target recheck UX and engineering before acceptance. Do not
reopen accepted V3 or widen the acceptance oracle.

## Consensus notes

- arguments for acceptance after bounded repair:
  - accepted V3 is correct and sufficient for the bounded kernel;
  - all 23 frozen file hashes and the canonical contract digest match;
  - all 172 supplied tests pass;
  - closure, ordinary reopening, protected waiting, question consumption,
    rejection authority, truthful advancement, and result-claim boundaries
    are materially strong;
  - both remaining failures cite frozen requirement ids and have small,
    local repair surfaces.
- arguments against immediate acceptance:
  - `A-AUTHORITY-DISPOSITION` is violated by a reproducible accepted transfer
    from an authority-less pending record;
  - `A-CONTRACT-SHAPE` is violated by four reproducible malformed development
    contracts that initialize successfully despite the both-modes rule.
- consensus reached:
  - this independent entry-and-returnability lens returns
    `accept_after_bounded_repair`; neither `closure_oracle_reopen_required` nor
    `specification_reopen_required` is supported.
