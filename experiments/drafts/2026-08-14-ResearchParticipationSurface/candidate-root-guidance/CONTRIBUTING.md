# Contributing

This repository is an open laboratory for basin-based multi-agent protocols.
Participation is wider than having a change merged here: you may contribute
directly, develop the work independently, publish results elsewhere, ask for a
specific local change to be considered, or decide that no local action is
needed.

Choose the smallest route that fits what you are trying to do. You do not need
to learn the wider research model or use an experimental protocol before making
an ordinary contribution.

## Choose Your Route

| What are you trying to do? | Smallest adequate next action | What happens locally? |
| --- | --- | --- |
| Fix a typo, broken link, formatting problem, or obvious metadata error | Edit the affected file and submit the ordinary change | The normal contribution surface records the submitted change |
| Change protocol behavior, tooling, templates, schemas, public guidance, or a contested claim | Open recoverable basin work using the current protocol selector | Local state begins in the basin; later stable change still needs validation, interpretation, and promotion |
| Ask about a concrete proposed change | Ask in its existing pull request or admitted basin | The question belongs to that local thread; no response time is promised |
| You are unsure which local route applies | Read the selector and examples below; if a concrete repository change is needed, state that change through the ordinary contribution path | No general support channel is implied; state begins only when an available local surface is used |
| Ask maintainers to consider external work for a concrete repository change | Submit a pull request that states the requested change and links the work with provenance | Maintainers decide whether and how to review or admit it; submission guarantees no outcome or response time |
| Continue the research independently | Continue under your own governance and preserve enough provenance for others to reconstruct the relation | No permission, local artifact, notification, review, or response is required here |
| Publish a replication, contradiction, reinterpretation, or continuation elsewhere | Publish it where it belongs, with source and claim information | Publication alone creates no local notice, receipt, relation, endorsement, or response obligation |
| Explore whether external work in different vocabulary has a useful local relation | If a concrete local inquiry is wanted, request it through the ordinary contribution path; an authorized local participant may admit basin work | The external source keeps its own governance; any local relation is experimental and locally formed |
| Preserve an external reference in already-admitted local work | Record it in the existing PR or basin provenance/dependency section | The reference becomes recoverable without automatically becoming accepted local semantics |
| Take no local action | Stop | No record or explanation is owed |

Direct contributions and bounded questions attached to real local work are
welcome. Independent and external work can also be valuable even if this
repository never encounters, reviews, or admits it. Absence of a response is
not a judgment about scientific merit.

## Direct Local Contributions

Small typo fixes, broken links, formatting cleanup, and obvious metadata fixes
can go directly to the affected file.

Use a basin-style record when the contribution:

- changes protocol behavior or startup guidance;
- adds or changes templates, schemas, or CLI behavior;
- proposes a new artifact type, rule, validation pattern, or promotion path;
- pressures an existing claim or exposes a protocol failure mode;
- changes how experiments should be read or continued;
- leaves unresolved tension that future contributors should be able to recover.

Most substantive local contributions should preserve this movement:

```text
proposal -> implementation -> validation -> interpretation -> promotion
```

- `proposal` opens a possible continuation.
- `implementation` makes it concrete through an edit, tool change, template,
  experiment, or artifact.
- `validation` checks whether the proposal or implementation holds.
- `interpretation` records what the exchange showed and what remains open.
- `promotion` places a supported result in a stable protocol, guide, README,
  template, schema, or implementation surface.

The stable edit is the current surface. The basin record is the recoverable
history behind it.

### Where Local Contributions Belong

- `protocols/`: reusable protocol instructions, selectors, hardening notes,
  entry paths, and templates.
- `implementation/`: CLI tooling, schemas, lints, specifications, tests, and
  implementation-local basins.
- `experiments/`: live evidence fields and protocol stress tests.
- `theory/`: contextual theory snapshots used by the protocol. Canonical theory
  lives in
  [geometric-reflexive-coherence](https://github.com/urosj/geometric-reflexive-coherence),
  with the official Arc of Becoming papers under
  [arc-of-becoming](https://github.com/urosj/geometric-reflexive-coherence/tree/main/arc-of-becoming).

Use `implementation/src/` for executable Python support code. Keep generated or
experiment-local artifacts inside their owning basin.

### Starting a Basin

Follow the current selector:

- [protocols/README.md](https://github.com/urosj/reflexive-coherence-agentic-protocol/blob/main/protocols/README.md)
- [v4-elegant experiment start guide](https://github.com/urosj/reflexive-coherence-agentic-protocol/blob/main/protocols/v4-elegant/experiment-start-guide.md)
- [v3 experiment start guide](https://github.com/urosj/reflexive-coherence-agentic-protocol/blob/main/protocols/v3/experiment-start-guide.md)

V3 and v4-elegant are the installed execution paths. Use the selector rather
than assuming the heavier route is always better.

For larger basin families, prefer the structural CLI:

```sh
python implementation/src/rc_basins_cli.py create-basin experiments/YYYY-MM-DD-ShortTopic --title "Short Topic"
python implementation/src/rc_basins_cli.py add-artifact experiments/YYYY-MM-DD-ShortTopic proposal first-move --scaffold
python implementation/src/rc_basins_cli.py validate-structure experiments/YYYY-MM-DD-ShortTopic --validate-all
```

For compact or manually maintained protocol work, use the templates under
`protocols/v4-elegant/templates/` or `protocols/v3/templates/`.

### Filename Rule

Use stable subject slugs so related artifacts are easy to find:

```text
<aspect>-<subject-slug>-<actor-slug>.md
```

Examples:

```text
proposal-summary-sync-loop-qingxu.md
implementation-summary-sync-loop-we-can-build.md
validation-summary-sync-loop-remind-me.md
interpretation-summary-sync-loop-if-you-insist.md
```

Keep the same `<subject-slug>` across the chain. The aspect changes; the
subject stays stable.

## Independent and External Participation

### Continue Independently

You may continue, adapt, replicate, criticize, or reinterpret this work in your
own repository, vocabulary, method, and governance without seeking permission
or promising a future merge.

That autonomy also carries responsibility. The independent continuer owns its
maintenance, compatibility choices, evidence, discovery, licensing,
attribution, and preservation. This repository may never encounter, review,
endorse, synchronize with, or respond to the continuation.

Where useful, preserve:

- the exact source and revision you used;
- what you inherited, changed, and deliberately did not import;
- whether the source is linked, frozen, or vendored;
- whether later source changes will be followed, reviewed, or ignored;
- applicable license and attribution information;
- the limits of the claims supported by your own evidence.

These are recoverability recommendations, not requirements for permission.

### Publish Externally

An external return is provenance-bearing work published outside this
repository as a consequence, continuation, replication, contradiction, or
reinterpretation of work encountered here.

Publication is not local receipt, notification, acknowledgement, review,
endorsement, relation formation, or admission. This repository provides no
dedicated discovery, monitoring, notification, intake, or response service for
external returns.

For a reconstructable publication, include as applicable:

- source identity, address, revision, and date;
- what was attempted and why;
- method, evidence, and result;
- relation to the source work without claiming agreement;
- governance context;
- unresolved limitations and claim ceiling.

### Request Local Consideration

If you want external work to support a concrete change here, use the existing
pull request path. State the requested repository change, link the external
work, provide the provenance needed to assess it, and separate its evidence
from your requested local action.

A pull request creates a local submission surface. It does not guarantee
investigation, review, response, admission, endorsement, or a response time.
Maintainers may accept, request changes, redirect, decline, close, or leave a
request pending.

Before admission, preserve the request and provenance in the pull request
description and review thread. After admission into basin work, use its normal
dependency, geometry, or provenance sections. A preserved reference does not
automatically become accepted local meaning.

### Separate Mixed Intentions

Use the smallest route for each part of a request. Do not make every part inherit
the heaviest route.

- `typo + protocol proposal + external evidence` becomes a direct correction,
  a recoverable local proposal, and an evidence reference.
- `route question + concrete documentation change` keeps the bounded question
  in the change thread and submits the concrete edit normally.
- `external failed replication + requested local warning` keeps the external
  result under its own governance and uses a pull request for the specific
  warning requested here.

Bundling a small fix with substantive work does not downgrade the substantive
part. Split unrelated authority paths when that keeps ownership and expectations
clear.

## What Creates Local State

| Event | Required local record? | Who governs the crossing? | Response expectation |
| --- | --- | --- | --- |
| External publication only | No | External publisher | None |
| A person notices external work but does not select it | No | The person controlling their attention | None |
| A reference is deliberately preserved | Yes, on an existing PR or basin surface | The participant authorized to write there | No general response promise |
| A direct change is submitted | The ordinary contribution surface records it | Maintainers govern local admission | Existing process; no general response time |
| A local inquiry is admitted | Existing basin artifacts record it | Declared participants govern working semantics; maintainers govern stable writes | Refusal, redirection, unresolved state, or closure may be recorded |
| A result is promoted | Yes, in stable files and the supporting chain | Maintainers through explicit supported promotion | The repository's stable continuation changes |

Returnability begins where local state exists. An external publication that is
never selected locally does not need a placeholder record. A large number of
external links may create human or platform noise, but it creates zero required
protocol action.

## Claims and Current Capability

Be explicit about the strength and governance of a result. Useful labels
include:

- `definition`: a proposed formal object or rule;
- `observation`: a pattern recorded from a run or investigation;
- `supported`: supported under the controls described in the artifact;
- `blocked`: a failed path or missing condition;
- `future work`: not yet implemented or validated.

Do not promote a result as generally established because it worked in one
basin, one repository, or several same-steward validations. Supported
expression, native capacity, reusable protocol behavior, independently governed
uptake, and stable protocol behavior are different claims.

The current capability boundary is:

| Status | What may be claimed |
| --- | --- |
| Installed local L1 | V3/v4 basin formation, validation, interpretation, returnability, and promotion machinery are available locally |
| Same-steward L1 | Sibling repositories and coordinated work provide local design evidence, not independent-world uptake |
| Proposed L2 | Independently governed encounter, consequential continuation, and return remain experimental |
| V5 implementation-authorized, not installed | A bounded future `protocols/v5` implementation is authorized; v5 is not currently selectable, default, or required |
| Wider horizon | Repeated distributed co-formation and stable research ecology remain a research direction |

[Research as Participation](https://github.com/urosj/geometric-reflexive-coherence/blob/5a8b01ae60165054da617db649c5a039755a18ec/docs/2026-08-ResearchAsParticipation.md)
is Draft 1 conceptual ground for this wider participation model. It does not by
itself install cross-world protocol behavior.

This repository is part of the machinery in a bounded local sense: it helps
form and preserve inquiry, route contributions, validate and interpret results,
and change its own guidance through the process it describes. It does not
currently provide cross-repository discovery, intake, remote placement, or
semantic integration.

The current installed-protocol authority is
[protocols/README.md](https://github.com/urosj/reflexive-coherence-agentic-protocol/blob/main/protocols/README.md).
V5 may inform action-first placement and smallest-route design, but contributors
do not need its enums, record fields, or Arc/RCD taxonomy. Recheck the installed
status rather than copying this paragraph if the selector changes.

## Validation Expectations

For documentation-only changes, check links and make sure the reading path still
matches the repository.

For CLI, schema, or lint changes, run the focused tests:

```sh
python -m unittest implementation.src.tests.test_rc_basins_cli implementation.src.tests.test_protocol_lint
```

For basin changes, run structural validation on the affected basin:

```sh
python implementation/src/rc_basins_cli.py validate-structure path/to/basin --validate-all
```

If a validation cannot be run, say that in the pull request or artifact and
explain what remains unchecked.

## Pull Requests

A substantive pull request should usually include:

- the stable file edits;
- basin artifacts or experiment records when the change has protocol meaning;
- validation notes, including commands run;
- explicit claim limits;
- unresolved tensions or follow-up work.

Direct pull requests to stable files are fine for small, obvious corrections.

## Ownership, Maintenance, and Conduct

Root `CONTRIBUTING.md` is the maintained local participation boundary. Project
maintainers own its stable wording and local admission decisions. Recheck this
guide when:

- a protocol is installed, promoted, removed, or changes selector position;
- a contribution or question channel is created or removed;
- commands, tests, paths, filename rules, or artifact behavior change;
- Research as Participation changes status;
- admission, ownership, or response expectations change.

The absence of a general contribution response-time promise does not alter the
separate acknowledgement and assessment commitments for conduct reports. See
the [Code of Conduct](https://github.com/urosj/reflexive-coherence-agentic-protocol/blob/main/CODE_OF_CONDUCT.md).
