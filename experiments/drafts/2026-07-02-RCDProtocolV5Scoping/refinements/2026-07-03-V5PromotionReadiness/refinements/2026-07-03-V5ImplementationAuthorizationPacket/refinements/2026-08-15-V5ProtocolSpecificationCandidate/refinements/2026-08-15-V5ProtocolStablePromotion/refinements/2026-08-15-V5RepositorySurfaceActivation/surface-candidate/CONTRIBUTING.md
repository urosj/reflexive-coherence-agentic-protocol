# Contributing

This repository is an open laboratory for basin-based multi-agent protocols.
Your work can be valuable even if this repository never encounters or admits
it. Participation is wider than having a change merged here: you may contribute
directly, develop the work independently, publish results elsewhere, request a
specific local change, or decide that no local action is needed.

Choose the smallest route that fits what you are trying to do. You do not need
to learn the wider research model or use an experimental protocol before making
an ordinary contribution.

## Small Obvious Correction

If you are fixing only a typo, broken link, formatting problem, or obvious
metadata error, edit the affected file and submit the ordinary change. The
normal contribution surface records the submission; no basin is required.

That is the complete route. You can stop reading here.

## Choose Another Route

If the small-correction route does not fit, use the first entry below that
matches your intent. Each entry separates the action from its local effect so
it remains readable without a wide table.

### Change Protocol, Tooling, Guidance, or a Contested Claim

**Action:** Prepare a basin—a structured, recoverable inquiry and evidence
record—in your branch or fork. Use the selector to choose the appropriate
working depth, then submit it in a pull request.

**Local effect:** Preparation remains under your governance. It becomes a
repository-local basin only when a maintainer admits or opens it.

### Ask About a Concrete Proposed Change

**Action:** Ask in its pull request or review thread. Authorized participants
may also record the question in an admitted basin.

**Local effect:** The question stays with existing local work. No answer or
response time is promised.

### Choose a Route When You Have No Existing Thread

**Action:** Start with [QUICK_START.md](QUICK_START.md) for basic orientation.
If your uncertainty is specifically about working depth, use the
[protocol selector](protocols/README.md). Read
[FIRST_PASS_GUIDE.md](FIRST_PASS_GUIDE.md) only if you want a deeper structured
pass through the repository. If a concrete repository change emerges, submit
it through a pull request.

**Local effect:** No general support channel is advertised. Without a concrete
change, you may stop or continue independently.

### Request Local Consideration of External Work

**Action:** Submit a pull request that states the concrete repository change
you want considered and links the external work with provenance.

**Local effect:** Maintainers decide whether and how to review or admit it. No
outcome or response time is guaranteed.

### Continue the Research Independently

**Action:** Continue under your own governance and preserve useful provenance.

**Local effect:** No permission, local artifact, notification, review, or
response is required here.

### Publish a Replication, Contradiction, or Continuation Elsewhere

**Action:** Publish it where it belongs, with source and claim information.

**Local effect:** Publication alone creates no local notice, receipt, relation,
endorsement, or response obligation.

### Explore External Work Written in Different Vocabulary

**Action:** If a concrete local inquiry is wanted, request it through a pull
request. A maintainer may admit basin work.

**Local effect:** The external source keeps its governance. Any local relation
is experimental and locally formed.

### Preserve an External Reference in Existing Local Work

**Action:** An authorized participant records it in the existing pull request
or admitted basin's provenance or dependency section.

**Local effect:** The reference becomes recoverable without automatically
becoming accepted local semantics.

### Hand Off Existing Local Work

**Action:** Propose the handoff in its existing pull request or admitted basin
and name the receiving participant or surface.

**Local effect:** No transfer occurs until the receiver accepts. The original
state remains authoritative and linked.

### Take No Local Action

**Action:** Stop.

**Local effect:** No record or explanation is owed.

## Mixed Intentions

If more than one route fits, split the intentions. Keep the small fix direct,
route substantive work through recoverable inquiry, and preserve external
evidence as evidence. Do not make every part inherit the heaviest route, and do
not let a small fix downgrade a substantive part.

Direct contributions and bounded questions attached to real local work are
welcome. Independent and external work can also matter even if this repository
never encounters, reviews, or admits it. Absence of a response is not a judgment
about scientific merit.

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

A basin is a structured local record that keeps a substantive inquiry, its
evidence, validation, interpretation, and unresolved state recoverable. You may
prepare one in your branch or fork. It becomes repository-local only when a
maintainer admits it through a pull request or opens it directly.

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

Follow the [current protocol selector](protocols/README.md). The selector is a
short layered decision surface:

- use optional experimental [V5](protocols/v5/README.md) when the unresolved
  task is placement, pressure, cultivation, or the smallest adequate next
  move;
- use V3 when accepted execution needs explicit shaping, validation, or
  stronger visible maintenance;
- use V4-elegant when execution is already bounded enough for compact
  continuation.

Entry surfaces:

- [V5 runner card](protocols/v5/runner-card.md)
- [v4-elegant experiment start guide](protocols/v4-elegant/experiment-start-guide.md)
- [v3 experiment start guide](protocols/v3/experiment-start-guide.md)

V3 and V4-elegant are the installed execution paths. V5 is a selectable
placement layer around them, not a third execution peer or a required
contribution step. If the route is clear, skip it. A V5 continuation record
does not authorize repository writes, external action, ownership transfer, or
maintainer decisions; the actor who owns that surface must still act or
accept.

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

Keep the same `<subject-slug>` across the chain. The aspect changes; the subject
stays stable.

### Validation Expectations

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

### Pull Requests

A substantive pull request should usually include:

- the stable file edits;
- basin artifacts or experiment records when the change has protocol meaning;
- validation notes, including commands run;
- explicit claim limits;
- unresolved tensions or follow-up work.

Direct pull requests to stable files are fine for small, obvious corrections.
Preparing or submitting basin artifacts does not itself admit them as
repository-local inquiry; maintainers govern that crossing.

### Maintainer Decision Path

When a contribution arrives, maintainers may:

- handle a small obvious correction through ordinary review;
- ask substantive work to include a basin-style record;
- admit or open basin work and name its authorized participants;
- request provenance or narrower claims;
- redirect, decline, close, or leave a request pending;
- promote a supported result through a separate explicit stable-file change.

External evidence without a concrete local request requires no action. These
choices create no general investigation, review, acceptance, or response-time
promise.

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

For example:

```text
Requested change: add a bounded warning to <repository path or claim>
External evidence: <URL, source identity, revision, and date>
Relation: failed replication / contradiction / continuation
Claim limit: what the evidence does and does not establish
Requested disposition: direct correction or basin-backed review
```

A small obvious warning correction may remain direct. A warning that changes
public guidance, protocol behavior, or a contested claim requires basin-backed
reasoning submitted through a pull request.

A pull request creates a local submission surface. It does not guarantee
investigation, review, response, admission, endorsement, or a response time.
Maintainers may accept, request changes, redirect, decline, close, or leave a
request pending.

Before admission, preserve the request and provenance in the pull request
description and review thread. After admission into basin work, authorized
participants use its normal dependency, geometry, or provenance sections. A
preserved reference does not automatically become accepted local meaning.

### Separate Mixed Intentions

Use the smallest route for each part of a request. Do not make every part inherit
the heaviest route.

- `typo + protocol proposal + external evidence` becomes a direct correction,
  a recoverable local proposal, and an evidence reference.
- `route question + concrete documentation change` keeps the bounded question
  in the PR/review thread and submits the concrete edit normally.
- `external failed replication + requested local warning` keeps the external
  result under its own governance; a small obvious warning can be direct, while
  a substantive or contested warning uses basin-backed reasoning in its PR.

Bundling a small fix with substantive work does not downgrade the substantive
part. Split unrelated authority paths when that keeps ownership and expectations
clear.

### Hand Off Existing Local Work

Handoff is available only where an existing PR or admitted basin already holds
local state. The current participant proposes the handoff there and names an
existing receiving surface or participant. The receiver must accept; maintainers
retain admission and stable-write authority.

Unless an accepted handoff explicitly copies state and links both records, the
original surface remains authoritative. Handoff creates no response guarantee.
If it is refused or remains incomplete, record that status on the original
surface when local state exists; no transfer is inferred.

## What Creates Repository-Local State

| Event | Repository-local record? | Who governs the crossing? | Response expectation |
| --- | --- | --- | --- |
| External publication only | No | External publisher | None |
| A person notices external work but does not select it | No | The person controlling their attention | None |
| Basin work is prepared in a branch or fork | No repository-local record | The contributor or external maintainer | None from this repository |
| Basin work or a direct change is submitted in a pull request | The PR records the submission | Contributor initiates; maintainers govern review and admission | Existing process; no general response time |
| A reference is deliberately preserved | Yes, on an existing PR or admitted basin surface | A participant authorized to write there | No general response promise |
| A maintainer admits or opens a basin | Yes, in admitted basin artifacts | Maintainer authorizes admission; declared participants govern working artifacts | Refusal, redirection, unresolved state, or closure may be recorded |
| An admitted inquiry has a consequence | Existing local artifacts record supported, contradicted, redirected, unresolved, or closed state | Declared participants interpret; maintainers govern stable effects | Consequence need not be positive and is not automatically promotion |
| A supported result is promoted | Yes, in stable files and the supporting chain | Maintainers through explicit promotion | The repository's stable continuation changes |

Returnability begins where repository-local state exists. An external
publication or branch/fork basin that is never submitted and admitted does not
need a repository placeholder. A large number of external links may create
human or platform noise, but creates zero required protocol action.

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

| Status | What may be claimed |
| --- | --- |
| Installed local L1 | V3/V4 basin execution machinery and the experimental V5 placement pocket are available locally |
| Same-steward L1 | Sibling repositories and coordinated work provide local design evidence, not independent-world uptake |
| Proposed L2 | Independently governed encounter, consequential continuation, and return remain experimental |
| V5 selectable experimental | V5 is implemented, installed, and selectable for placement/routing/cultivation; it is not required, default, mature, autonomous, or a replacement for V3/V4 |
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
[protocols/README.md](protocols/README.md). V5 is available when action-first
placement or smallest-route guidance is genuinely useful, but contributors do
not need its enums, record fields, or Arc/RCD taxonomy. Recheck current status
rather than copying this paragraph if the selector changes.

## Ownership, Maintenance, and Conduct

Root `CONTRIBUTING.md` is the maintained local participation boundary. Project
maintainers own its stable wording and local admission decisions. Recheck this
guide when:

- a protocol is installed, promoted, removed, or changes selector position;
- a contribution or question channel is created or removed;
- commands, tests, paths, filename rules, or artifact behavior change;
- Research as Participation changes status;
- admission, ownership, or response expectations change.

This guide is versioned with the repository. Use its file history to determine
when the wording changed, and use `protocols/README.md` as the live authority
for installed protocol status.

The absence of a general contribution response-time promise does not alter the
separate acknowledgement and assessment commitments for conduct reports. See
the [Code of Conduct](CODE_OF_CONDUCT.md).
