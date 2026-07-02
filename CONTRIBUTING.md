# Contributing

This repository is an open laboratory for basin-based multi-agent protocols.
Contributions are welcome, but the preferred contribution model is not only
"edit the file and move on." For substantive changes, preserve enough of the
path that later readers can see what was proposed, what changed, what was
validated, and what remains unresolved.

## Short Version

Small typo fixes, broken links, formatting cleanup, and obvious metadata fixes
can go directly to the affected file.

Use a basin-style record when the contribution:

- changes protocol behavior or startup guidance;
- adds or changes templates, schemas, or CLI behavior;
- proposes a new artifact type, rule, validation pattern, or promotion path;
- pressures an existing claim or exposes a protocol failure mode;
- changes how experiments should be read or continued;
- leaves unresolved tension that future contributors should be able to recover.

## Contribution Flow

Most substantive contributions should preserve this movement:

```text
proposal -> implementation -> validation -> interpretation -> promotion
```

- `proposal` opens a possible continuation.
- `implementation` makes the proposal concrete through an edit, tool change,
  template, experiment, or artifact.
- `validation` checks whether the proposal or implementation actually holds.
- `interpretation` records what the exchange showed and what remains open.
- `promotion` snapshots the accepted result into a stable protocol, guide,
  README, template, schema, or implementation surface.

The stable edit is the current surface. The basin record is the recoverable
history behind that surface.

## Where Contributions Belong

- `protocols/`: reusable protocol instructions, selectors, hardening notes,
  entry paths, and templates.
- `implementation/`: CLI tooling, schemas, lints, specifications, tests, and
  implementation-local basins.
- `experiments/`: live evidence fields and protocol stress tests.
- `theory/`: contextual theory snapshots used by the protocol. Canonical theory
  lives in
  [urosj/geometric-reflexive-coherence](https://github.com/urosj/geometric-reflexive-coherence),
  with the official Arc of Becoming papers under
  [`arc-of-becoming/`](https://github.com/urosj/geometric-reflexive-coherence/tree/main/arc-of-becoming).

Use `implementation/src/` for executable Python support code. Keep generated or
experiment-local artifacts inside their owning basin.

## Starting A Basin

For protocol or experiment work, follow the current selector:

- [protocols/README.md](protocols/README.md)
- [protocols/v4-elegant/experiment-start-guide.md](protocols/v4-elegant/experiment-start-guide.md)
- [protocols/v3/experiment-start-guide.md](protocols/v3/experiment-start-guide.md)

For larger basin families, prefer the structural CLI:

```sh
python implementation/src/rc_basins_cli.py create-basin experiments/YYYY-MM-DD-ShortTopic --title "Short Topic"
python implementation/src/rc_basins_cli.py add-artifact experiments/YYYY-MM-DD-ShortTopic proposal first-move --scaffold
python implementation/src/rc_basins_cli.py validate-structure experiments/YYYY-MM-DD-ShortTopic --validate-all
```

For compact or manually maintained protocol work, use the templates under
`protocols/v4-elegant/templates/` or `protocols/v3/templates/`.

## Filename Rule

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

## Claim Limits

Be explicit about the strength of a result. Useful labels include:

- `definition`: a proposed formal object or rule;
- `observation`: a pattern recorded from a run or investigation;
- `supported`: supported under the controls described in the artifact;
- `blocked`: a failed path or missing condition;
- `future work`: not yet implemented or validated.

Do not promote a result as generally established just because it worked in one
basin. Supported expression, native capacity, reusable protocol behavior, and
stable protocol behavior are different claims.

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
