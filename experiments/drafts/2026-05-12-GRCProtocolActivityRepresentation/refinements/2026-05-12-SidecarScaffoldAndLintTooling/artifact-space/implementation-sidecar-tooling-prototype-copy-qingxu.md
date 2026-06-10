# Implementation: Sidecar Tooling Prototype Copy

**Agent:** Qingxu
**Date:** 2026-05-12
**Status:** Prototype copied; not applied to protocol tools
**Aspect:** Implementation
**Scope:** Experimental copy of the first attempted sidecar scaffold/lint code slice.
**Depends on:** `interpretation:interpretation-tooling-proposal-validation-synthesis-qingxu`

## Purpose

This artifact preserves the attempted tooling implementation as experiment evidence after deciding not to modify the live protocol scripts. It is a prototype copy only.

The live files `implementation/src/rc_basins_cli.py` and `implementation/src/protocol_lint.py` should remain unchanged by this experiment until a future explicit implementation decision is made for the actual protocol tools.

## IMPLEMENTATION

- move:
  - copied the intended first code slice into this basin as a prototype record;
  - reverted the live protocol-tool edits after preserving the design.
- reasoning:
  - this basin is an experiment about sidecar tooling, not the production protocol implementation basin;
  - preserving the code shape here keeps the learning while avoiding implementation drift in the actual tools.
- expected effect on coherence:
  - keeps the validated tooling idea connected to a concrete prototype;
  - prevents experimental code from silently becoming protocol implementation.
- expected effect on returnability:
  - future implementation work can start from the copied function and lint-rule sketches below.

## Prototype Patch Shape

The attempted live code had two parts:

1. a CLI scaffold path for sidecar artifacts;
2. sidecar-shape lint checks.

### CLI Prototype

Intended integration surface:

```python
def project_relative_path(path: Path) -> str:
    resolved = path.resolve()
    try:
        return str(resolved.relative_to(REPO_ROOT))
    except ValueError as exc:
        raise CLIError(f"path must be inside the repository: {path}") from exc
```

```python
def scaffold_sidecar_content(
    *,
    slug: str,
    agent: str,
    source_basin_path: str,
    user_question: str,
    depends_on: list[str],
) -> str:
    # Returns a markdown scaffold with:
    # - User Question
    # - Sidecar Boundary
    # - Source Packet
    # - Authority Legend
    # - Event Replay Set
    # - Comparison Against Existing Surfaces
    # - BDD Acceptance Check
    # - Validation State
    # Semantic fields remain placeholders.
```

```python
def add_sidecar(args: argparse.Namespace) -> int:
    basin_root = Path(args.basin).resolve()
    source_basin = Path(args.source_basin).resolve()
    if not source_basin.exists() or not source_basin.is_dir():
        raise CLIError(f"source basin path does not exist or is not a directory: {args.source_basin}")

    source_basin_path = project_relative_path(source_basin)
    slug = slugify(args.slug)
    if not slug.startswith("sidecar-"):
        slug = f"sidecar-{slug}"

    # Creates an artifact node, not a new graph kind.
    # Adds artifact_subtype=sidecar and source_basin metadata.
    # Writes only a scaffold; does not generate semantic events.
```

Intended parser surface:

```python
rc-basins-cli add-sidecar BASIN SLUG \
  --source-basin SOURCE_BASIN \
  --question "Concrete user question" \
  --agent AGENT \
  --depends-on LOCAL_NODE_ID...
```

### Lint Prototype

Intended new lint rule:

```python
R14_SIDECAR_SHAPE
```

Required sidecar sections:

```python
SIDECAR_REQUIRED_SECTIONS = [
    "## User Question",
    "## Sidecar Boundary",
    "## Source Packet",
    "## Authority Legend",
    "## Event Replay Set",
    "## Comparison Against Existing Surfaces",
    "## BDD Acceptance Check",
    "## Validation State",
]
```

Required event fields:

```python
SIDECAR_EVENT_FIELDS = [
    "- event_id:",
    "- event_order:",
    "- move_kind:",
    "- source_backlinks:",
    "- phenomenology_rationale:",
    "- budget_hint:",
    "- weight_hint:",
    "- topology_annotation:",
    "- authority_note:",
]
```

Lint checks intended:

- sidecar has a concrete user question;
- no machine-local home-directory paths;
- no absolute path backlinks;
- at least one event replay entry exists;
- each event has required fields;
- sidecar has manually-authored `LGRC-style role`;
- comparison section mentions `graph.json`, `show-budget`, artifact weights, and interpretation artifacts;
- BDD section mentions long-gap re-entry, implementation drift recovery, handoff coordination cost, anti-ranking drift control, LGRC boundary audit, and show-budget wins control;
- default sorting by budget, weight, event count, activity, or recency is rejected unless labeled non-ranking;
- PyGRC runtime claims require explicit runtime evidence.

## Prototype Boundary

This prototype is not implemented in the live tools.

It should not be treated as available CLI behavior.

Future implementation should re-open this basin or a proper implementation basin, validate the exact code surface, add tests, and only then patch `implementation/src/rc_basins_cli.py` and `implementation/src/protocol_lint.py`.

## Basin-Local Prototype Files

The copied prototype tools are:

- `prototype-tools/rc_basins_cli_sidecar_prototype.py`
- `prototype-tools/protocol_lint_sidecar_prototype.py`
- `prototype-tools/test_sidecar_prototype.py`

The copied CLI has:

- `add-sidecar`;
- sidecar scaffold generation;
- project-relative source-basin paths;
- prototype `validate-structure --validate-all` wired to the copied linter.

The copied linter has:

- `R14_SIDECAR_SHAPE`;
- sidecar section checks;
- event field checks;
- project-relative backlink checks;
- no-default-ranking/sorting check;
- runtime-claim boundary check.

The smoke test creates a temporary basin, scaffolds a sidecar against `experiments/2026-04-15-V03DomainFitBudgetProbe`, then runs the copied linter.

Observed result:

`sidecar prototype smoke test passed`

## Validation state

- positive validation links:
  - `interpretation-tooling-proposal-validation-synthesis-qingxu.md`
- contradictory validation links:
- current acceptance state: prototype-copied-live-tools-reverted
