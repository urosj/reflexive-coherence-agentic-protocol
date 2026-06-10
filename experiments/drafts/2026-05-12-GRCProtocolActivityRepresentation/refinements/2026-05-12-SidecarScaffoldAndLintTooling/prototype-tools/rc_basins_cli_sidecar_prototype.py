#!/usr/bin/env python3
"""
RC Basins CLI

Structural support tooling for large basin families.

Authority split:
- markdown: local semantic meaning
- graph: global structure
- cli: structural mutation, rebuild, and validation support
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable


CLI_VERSION = "0.1.0"
GRAPH_VERSION = "0.1"
SUPPORTED_GRAPH_VERSIONS = {"0.1", "0.2", "0.3"}
LOCK_FILENAME = ".rc-basins.lock"
GRAPH_FILENAME = "artifact-space/graph.json"
INDEX_FILENAME = "artifact-space/index.md"
FINGERPRINT_FILENAME = "basin-fingerprint.json"
MTIME_SLACK_SECONDS = 1.0
DEFAULT_AGENT = "Qingxu"
DEFAULT_SCHEMA_VERSION = "0.1"
DEFAULT_CAPABILITIES = ["core-structure"]
UPGRADE_CAPABILITIES = {
    "0.1": ["core-structure"],
    "0.2": ["core-structure", "capability-negotiation"],
    "0.3": ["core-structure", "capability-negotiation", "dynamic-geometry"],
}
BUDGET_EPSILON = 1e-9
DYNAMIC_GEOMETRY_LEDGER_VERSION = "0.3-first-slice"
DYNAMIC_GEOMETRY_ALLOCATION_MODE = "subtract-from-basin-balance"
DYNAMIC_GEOMETRY_SPLIT_LEDGER_VERSION = "0.3-basin-budget-artifact-weight"
DYNAMIC_GEOMETRY_SPLIT_ALLOCATION_MODE = "artifact-weight-guidance"
DYNAMIC_GEOMETRY_SPLIT_WEIGHT_MODE = "basin-local-guidance"
REFINEMENT_REGIME_CHOICES = ("inherit", "0.1", "0.3")
REFINEMENT_V03_EXCEPTION_REASONS = (
    "semantic-narrowing-only",
    "temporary-design-scratchpad",
    "historical-record-only",
    "non-ledger-sidecar",
)

def find_repo_root(start: Path) -> Path:
    for candidate in [start.resolve().parent, *start.resolve().parents]:
        if (candidate / "implementation" / "src" / "rc_basins_cli.py").exists():
            return candidate
    raise CLIError(f"could not locate repository root from {start}")


REPO_ROOT = find_repo_root(Path(__file__))
PROTOCOL_LINT_PATH = Path(__file__).resolve().with_name("protocol_lint_sidecar_prototype.py")
RC_BASINS_SPEC_PATH = "implementation/specifications/rc-basins-cli-v0.1.md"
RC_BASINS_V02_SPEC_PATH = "implementation/specifications/rc-basins-cli-v0.2.md"
RC_BASINS_V03_SPEC_PATH = "implementation/specifications/rc-basins-cli-v0.3.md"
RC_BASINS_IMPL_BASIN_PATH = "implementation/basins/2026-03-18-RCBasinsCliV01/README.md"
V3_START_GUIDE_PATH = "protocols/v3/experiment-start-guide.md"

ARTIFACT_KINDS = {"proposal", "implementation", "validation", "interpretation", "artifact"}
EDGE_TYPES = {
    "depends-on",
    "responds-to",
    "implements",
    "validates",
    "interprets",
    "refines",
    "supports",
    "contradicts",
}


class CLIError(RuntimeError):
    pass


def now_epoch() -> float:
    return time.time()


def now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def slugify(value: str) -> str:
    chars = []
    prev_dash = False
    for ch in value.lower():
        if ch.isalnum():
            chars.append(ch)
            prev_dash = False
        else:
            if not prev_dash:
                chars.append("-")
                prev_dash = True
    result = "".join(chars).strip("-")
    return result or "untitled"


def ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def read_json(path: Path) -> Any:
    return json.loads(read_text(path))


def atomic_write_text(path: Path, content: str) -> None:
    ensure_parent(path)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=str(path.parent), delete=False) as handle:
        handle.write(content)
        handle.flush()
        try:
            os.fsync(handle.fileno())
        except OSError:
            pass
        tmp_name = handle.name
    os.replace(tmp_name, path)


def atomic_write_json(path: Path, data: Any) -> None:
    atomic_write_text(path, json.dumps(data, indent=2) + "\n")


def command_hash(argv: Iterable[str]) -> str:
    joined = "\0".join(argv)
    return hashlib.sha256(joined.encode("utf-8")).hexdigest()


@dataclass
class LockHandle:
    path: Path
    payload: dict[str, Any]
    acquired: bool = False

    def release(self) -> None:
        if self.acquired and self.path.exists():
            self.path.unlink()
        self.acquired = False

    def mark_recovery_needed(self, reason: str, files: list[str]) -> None:
        self.payload["recovery_needed"] = True
        self.payload["recovery_reason"] = reason
        self.payload["files_maybe_inconsistent"] = files
        self.payload["updated_at"] = now_iso()
        atomic_write_json(self.path, self.payload)


def lock_path_for_basin(basin_root: Path) -> Path:
    return basin_root / LOCK_FILENAME


def read_lock(lock_path: Path) -> dict[str, Any] | None:
    if not lock_path.exists():
        return None
    try:
        return read_json(lock_path)
    except Exception:
        return {"invalid_lock": True}


def acquire_lock(
    basin_root: Path,
    command: str,
    *,
    locker_identity: str = DEFAULT_AGENT,
    retry: int = 0,
    retry_delay: float = 0.1,
) -> LockHandle:
    lock_path = lock_path_for_basin(basin_root)
    payload = {
        "locker_identity": locker_identity,
        "pid": os.getpid(),
        "hostname": socket.gethostname(),
        "start_time": now_iso(),
        "start_epoch": now_epoch(),
        "target_command": command,
        "command_hash": command_hash(sys.argv),
        "recovery_needed": False,
    }
    handle = LockHandle(lock_path, payload)
    attempts = retry + 1
    last_error: Exception | None = None
    for _ in range(attempts):
        try:
            fd = os.open(lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump(payload, f, indent=2)
                f.write("\n")
                f.flush()
                try:
                    os.fsync(f.fileno())
                except OSError:
                    pass
            handle.acquired = True
            return handle
        except FileExistsError as exc:
            last_error = exc
            if retry <= 0:
                break
            time.sleep(retry_delay)
    existing = read_lock(lock_path)
    raise CLIError(
        f"structure lock already held for basin '{basin_root}': "
        f"{json.dumps(existing, ensure_ascii=True)}"
    ) from last_error


def unlock_basin(basin_root: Path, *, force: bool = False) -> dict[str, Any]:
    lock_path = lock_path_for_basin(basin_root)
    if not lock_path.exists():
        raise CLIError("no lock present")
    payload = read_lock(lock_path) or {}
    if not force:
        raise CLIError(
            "lock present; rerun with --force to unlock explicitly: "
            + json.dumps(payload, ensure_ascii=True)
        )
    lock_path.unlink()
    return payload


def default_graph(basin_root: Path, *, title: str) -> dict[str, Any]:
    basin_slug = basin_root.name
    return {
        "version": GRAPH_VERSION,
        "basin_id": basin_slug,
        "nodes": [
            {
                "id": f"basin:{basin_slug}",
                "kind": "basin",
                "path": ".",
                "status": "in-use",
                "agent": DEFAULT_AGENT,
                "date": time.strftime("%Y-%m-%d"),
            }
        ],
        "edges": [],
        "metadata": {
            "title": title,
            "schema_version": DEFAULT_SCHEMA_VERSION,
            "capabilities": DEFAULT_CAPABILITIES.copy(),
            "cli_version": CLI_VERSION,
            "last_cli_write": now_iso(),
            "last_cli_write_epoch": now_epoch(),
        },
    }


def default_fingerprint(basin_root: Path, *, title: str) -> dict[str, Any]:
    return {
        "artifact": {
            "name": "basin-fingerprint",
            "file": "basin-fingerprint.json",
            "agent": DEFAULT_AGENT,
            "date": time.strftime("%Y-%m-%d"),
            "status": "in-use",
            "scope": title,
        },
        "depends_on": [
            "bootstrap-a1.md",
            "artifact-space/index.md",
            "artifact-space/graph.json",
        ],
        "purpose": f"Primary re-entry surface for {basin_root.name}.",
        "structural_regime": {
            "schema_version": DEFAULT_SCHEMA_VERSION,
            "capabilities": DEFAULT_CAPABILITIES.copy(),
        },
        "iterations_run": 1,
        "counts": {
            "iterations": 1,
            "proposals": 0,
            "implementations": 0,
            "validations": 0,
            "interpretations": 0,
        },
        "active_identities": [DEFAULT_AGENT],
        "resolved_concerns": [],
        "active_tension_basins": [],
        "directional_summary": {
            "most_recent_validated_direction": "",
            "stopping_reason": "",
            "next_move_if_reopened": "",
        },
        "simple_reasoning_entries": [],
        "validation_state": {
            "positive_validation_links": [],
            "contradictory_validation_links": [],
            "current_acceptance_state": "open",
        },
    }


def seed_graph_regime(graph: dict[str, Any], version: str) -> None:
    graph["version"] = version
    metadata = graph.setdefault("metadata", {})
    metadata["schema_version"] = version
    metadata["capabilities"] = UPGRADE_CAPABILITIES[version].copy()
    if version == "0.3":
        metadata["dynamic_geometry"] = {
            "ledger_version": DYNAMIC_GEOMETRY_LEDGER_VERSION,
            "reserves_enabled": False,
            "artifact_allocation_mode": DYNAMIC_GEOMETRY_ALLOCATION_MODE,
        }
        for node in graph.get("nodes", []):
            if node.get("kind") == "basin":
                node.setdefault("budget", 0.0)
    else:
        metadata.pop("dynamic_geometry", None)
        for node in graph.get("nodes", []):
            node.pop("budget", None)


def refinement_regime_trace(
    *,
    parent_regime: str,
    child_regime: str,
    selection_mode: str,
    exception_reason: str | None = None,
) -> dict[str, Any]:
    trace = {
        "parent_regime": parent_regime,
        "child_regime": child_regime,
        "selection_mode": selection_mode,
    }
    if exception_reason:
        trace["exception_reason"] = exception_reason
    return trace


def default_readme(basin_root: Path, *, title: str) -> str:
    return f"""# {title}

Structural basin scaffold generated by `rc-basins-cli`.

## Purpose

State, in one short paragraph, what this basin is trying to establish and why it needs a distinct basin rather than a note in an existing one.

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

- `{DEFAULT_AGENT}`

## Initial completion checklist

- replace placeholder purpose text with the local semantic goal
- name the first real tension or question under pressure
- decide whether this basin starts with a proposal, a validation, or a comparison setup
- add the first semantic artifact through `rc-basins-cli add-artifact ... --scaffold`
- record the first real structural move in an `iteration-N.md` note once it happens

## Initial open questions

1. What is the actual claim, comparison, or implementation move under pressure here?
2. What should count as success for this basin, and what would still remain unproven if it succeeds?
"""


def default_bootstrap(basin_root: Path, *, title: str) -> str:
    return f"""# Bootstrap A1: {title}

**Agent:** {DEFAULT_AGENT}
**Date:** {time.strftime("%Y-%m-%d")}
**Status:** In use
**Scope:** `{basin_root}`

## Purpose

State the semantic purpose of this basin and the bounded reason it is being opened now.

## Source surfaces

- `basin-fingerprint.json`
- `artifact-space/index.md`
- `artifact-space/graph.json`

## Local rules

### 1. Markdown keeps semantic authority

Use markdown artifacts for purpose, reasoning, validation logic, and interpretation.

### 2. Graph keeps structural authority

Use `artifact-space/graph.json` for cross-artifact relations and basin-family topology.

### 3. Iterations should record structural progression

After meaningful structural changes, add an `iteration-N.md` note that says what moved and why.

## Active tensions

- `replace-with-local-tension`

## Expected outcome

A successful run should leave:

- coherent markdown artifacts
- coherent graph structure
- synchronized support surfaces
- a readable local interpretation of what changed and what remains open

## First likely steps

1. Replace the placeholder tension with the real local pressure.
2. Decide whether this basin should begin with a proposal artifact, a validation artifact, or a comparison setup.
3. Add the first semantic artifact through `rc-basins-cli add-artifact ... --scaffold`.
4. After that structural move lands, add the next `iteration-N.md` note.
"""


def default_iteration() -> str:
    return """# Iteration 1

Initialized basin root and structural support surfaces.
"""


def artifact_filename(kind: str, slug: str, agent: str | None) -> str:
    agent_slug = slugify(agent) if agent else None
    if kind == "artifact":
        return f"artifact-{slug}.md" if not agent_slug else f"artifact-{slug}-{agent_slug}.md"
    if agent_slug:
        return f"{kind}-{slug}-{agent_slug}.md"
    return f"{kind}-{slug}.md"


def reject_redundant_agent_in_slug(kind: str, slug: str, agent: str | None) -> None:
    if kind == "artifact" or not agent:
        return
    agent_slug = slugify(agent)
    if not agent_slug:
        return
    if slug == agent_slug or slug.endswith(f"-{agent_slug}"):
        raise CLIError(
            f"artifact slug '{slug}' already includes agent '{agent_slug}'; "
            "pass the semantic slug only and let --agent control the filename suffix"
        )


def artifact_title(kind: str, slug: str) -> str:
    return f"{kind.title()}: {slug.replace('-', ' ').title()}"


def scaffold_artifact_content(kind: str, slug: str, agent: str, depends_on: list[str]) -> str:
    deps = ", ".join(f"`{d}`" for d in depends_on) if depends_on else ""
    heading = artifact_title(kind, slug)
    header = (
        f"# {heading}\n\n"
        f"**Agent:** {agent}\n"
        f"**Date:** {time.strftime('%Y-%m-%d')}\n"
        f"**Status:** Recorded\n"
        f"**Aspect:** {kind.title()}\n"
        f"**Scope:** Fill in scope.\n"
        f"**Depends on:** {deps}\n\n"
    )

    if kind == "proposal":
        body = """## Purpose

State the local purpose of this proposal in one or two sentences.

## PROPOSAL

- proposed continuation:
  - fill in the concrete next move
- why this over alternatives:
  - fill in the justification
- expected effect on coherence:
  - fill in expected structural effect
- expected effect on returnability:
  - fill in expected pickup/re-entry effect
- likely validation questions:
  - fill in one or two likely checks

## Validation state

- implementation links:
- positive validation links:
- contradictory validation links:
- current acceptance state: open
"""
    elif kind == "implementation":
        body = """## Purpose

State what implementation move this artifact records.

## IMPLEMENTATION

- move:
  - fill in what was built or changed
- reasoning:
  - fill in why this was the right bounded move
- expected effect on coherence:
  - fill in expected structural effect
- expected effect on returnability:
  - fill in expected pickup/re-entry effect

## Validation state

- positive validation links:
- contradictory validation links:
- current acceptance state: open
"""
    elif kind == "validation":
        body = """## Purpose

State what this validation is checking and why it matters now.

## VALIDATION

- what was checked:
  - fill in the concrete target of validation
- how it was checked:
  - fill in the validation method
- observed effect on coherence:
  - fill in the result
- observed effect on returnability:
  - fill in the result
- observed fit or mismatch:
  - fill in the key fit or failure point
- returnability result: undecided
- validation polarity: positive|mixed|negative
- verdict:
  - fill in the local verdict
"""
    elif kind == "interpretation":
        body = """## Purpose

State what this interpretation consolidates.

## Interpretation

### 1. What changed

Fill in what changed in the basin.

### 2. What this means

Fill in the main local conclusion.

### 3. What this does not prove

Fill in the main remaining boundary.

### 4. Next likely move

Fill in the next bounded step if reopened.
"""
    else:
        body = """## Purpose

State the local purpose of this artifact.

## Artifact

Fill in local semantic content.
"""

    return header + body


def project_relative_path(path: Path) -> str:
    resolved = path.resolve()
    try:
        return str(resolved.relative_to(REPO_ROOT))
    except ValueError as exc:
        raise CLIError(f"path must be inside the repository: {path}") from exc


def scaffold_sidecar_content(
    *,
    slug: str,
    agent: str,
    source_basin_path: str,
    user_question: str,
    depends_on: list[str],
) -> str:
    deps = ", ".join(f"`{d}`" for d in depends_on) if depends_on else ""
    title = f"Artifact: Sidecar {slug.replace('-', ' ').title()}"
    return f"""# {title}

**Agent:** {agent}
**Date:** {time.strftime('%Y-%m-%d')}
**Status:** Sidecar scaffold
**Aspect:** Artifact
**Scope:** Read-only LGRC-style protocol activity sidecar for `{source_basin_path}`.
**Depends on:** {deps}

## User Question

{user_question}

## Purpose

State what replay or returnability question this sidecar answers, and why existing `README.md`, `graph.json`, `show-budget`, artifact weights, or interpretation artifacts are not sufficient by themselves.

## Sidecar Boundary

This sidecar is:

- read-only relative to the source basin;
- source-backed replay evidence;
- subordinate to `graph.json`, `show-budget`, artifact weights, and interpretation artifacts;
- LGRC-style vocabulary applied to recorded protocol moves.

This sidecar is not:

- not PyGRC runtime output;
- semantic generation;
- automatic LGRC role assignment;
- phenomenology inference from graph shape;
- visualization, routing, ranking, dashboarding, or replacement authority.

## Source Packet

- target basin path: `{source_basin_path}`
- source `README.md`: `{source_basin_path}/README.md`
- source `basin-fingerprint.json`: `{source_basin_path}/basin-fingerprint.json`
- source `artifact-space/graph.json`: `{source_basin_path}/artifact-space/graph.json`
- source `artifact-space/index.md`: `{source_basin_path}/artifact-space/index.md`
- decisive proposal artifacts:
  - `fill-in-project-relative-source.md`
- decisive validation artifacts:
  - `fill-in-project-relative-source.md`
- decisive interpretation artifacts:
  - `fill-in-project-relative-source.md`
- relevant implementation artifacts:
  - `fill-in-project-relative-source.md`
- relevant child or descendant basin READMEs:
  - `fill-in-project-relative-source.md`
- command surfaces used:
  - `python3 implementation/src/rc_basins_cli.py show-budget {source_basin_path}`

## Authority Legend

- structural authority:
  - `graph.json`, basin relations, CLI ledger state, and validation-compatible graph structure.
- semantic authority:
  - proposal, validation, interpretation, implementation, README, and fingerprint text.
- budget/weight traces:
  - diagnostic hints only; not rank, merit, truth, consensus, reward, or priority.
- replay evidence:
  - this sidecar's reconstruction only; not authority.
- phenomenology labels:
  - explanatory roles grounded in source artifacts, not runtime claims.

## Event Replay Set

### Event E01: Fill In Event Name

- event_id: `E01`
- event_order: `1`
- move_kind: `fill-in-move-kind`
- source_backlinks:
  - `fill-in-project-relative-source.md`
- LGRC-style role: `fill-in-role-manually`
- phenomenology_rationale:
  - fill in source-backed rationale manually.
- budget_hint:
  - `none`
- weight_hint:
  - `none`
- topology_annotation:
  - fill in topology note or `not applicable`.
- authority_note:
  - fill in what source authorizes and what this sidecar does not authorize.

## Comparison Against Existing Surfaces

### Compared with `graph.json`

State where `graph.json` is better, and what causal replay this sidecar adds.

### Compared with `show-budget`

State where `show-budget` is better. If the question is current allocation, `show-budget` should win.

### Compared with Artifact Weights

State where artifact weights are better, and why weights are local guidance rather than truth or rank.

### Compared with Interpretation Artifacts

State where interpretation artifacts are the semantic authority, and what handoff compression this sidecar adds.

## BDD Acceptance Check

### Common Meta-Gate

Result: `fill-in pass locally | mixed | fail | not applicable with reason`

### Long-Gap Re-Entry

Result: `fill-in pass locally | mixed | fail | not applicable with reason`

### Implementation Drift Recovery

Result: `fill-in pass locally | mixed | fail | not applicable with reason`

### Handoff Coordination Cost

Result: `fill-in pass locally | mixed | fail | not applicable with reason`

### Anti-Ranking Drift Control

Result: `fill-in pass locally | mixed | fail | not applicable with reason`

### LGRC Boundary Audit

Result: `fill-in pass locally | mixed | fail | not applicable with reason`

### Show-Budget Wins Control

Result: `fill-in pass locally | mixed | fail | not applicable with reason`

## Validation State

- positive validation links:
- contradictory validation links:
- current acceptance state: sidecar-scaffold-open
"""


def parse_depends_on(markdown_path: Path) -> list[str]:
    if not markdown_path.exists():
        return []
    lines = read_text(markdown_path).splitlines()
    for line in lines:
        if line.startswith("**Depends on:**"):
            refs = []
            start = 0
            text = line
            while True:
                first = text.find("`", start)
                if first == -1:
                    break
                second = text.find("`", first + 1)
                if second == -1:
                    break
                refs.append(text[first + 1 : second])
                start = second + 1
            return refs
    return []


def load_graph(basin_root: Path) -> dict[str, Any]:
    graph_path = basin_root / GRAPH_FILENAME
    if not graph_path.exists():
        raise CLIError(f"missing graph registry: {graph_path}")
    graph = read_json(graph_path)
    version = graph.get("version")
    if version not in SUPPORTED_GRAPH_VERSIONS:
        raise CLIError(
            f"graph version mismatch for '{graph_path}': found '{version}', supported versions are {sorted(SUPPORTED_GRAPH_VERSIONS)}"
        )
    return graph


def save_graph(basin_root: Path, graph: dict[str, Any]) -> None:
    graph.setdefault("metadata", {})
    graph["metadata"].setdefault("schema_version", graph.get("version", DEFAULT_SCHEMA_VERSION))
    graph["metadata"].setdefault("capabilities", DEFAULT_CAPABILITIES.copy())
    graph["metadata"]["last_cli_write"] = now_iso()
    graph["metadata"]["last_cli_write_epoch"] = now_epoch()
    graph["metadata"]["cli_version"] = CLI_VERSION
    atomic_write_json(basin_root / GRAPH_FILENAME, graph)


def protected_basin_paths(basin_root: Path) -> list[Path]:
    return [
        basin_root / GRAPH_FILENAME,
        basin_root / INDEX_FILENAME,
        basin_root / FINGERPRINT_FILENAME,
    ]


def snapshot_paths(paths: Iterable[Path]) -> dict[Path, bytes | None]:
    return {path: path.read_bytes() if path.exists() else None for path in paths}


def restore_snapshot(backups: dict[Path, bytes | None]) -> None:
    for path, previous in backups.items():
        if previous is None:
            if path.exists():
                path.unlink()
        else:
            ensure_parent(path)
            with tempfile.NamedTemporaryFile("wb", dir=str(path.parent), delete=False) as handle:
                handle.write(previous)
                handle.flush()
                try:
                    os.fsync(handle.fileno())
                except OSError:
                    pass
                tmp_name = handle.name
            os.replace(tmp_name, path)


def detect_manual_graph_edit(basin_root: Path) -> str | None:
    graph_path = basin_root / GRAPH_FILENAME
    graph = load_graph(basin_root)
    expected = graph.get("metadata", {}).get("last_cli_write_epoch")
    if expected is None:
        return None
    mtime = graph_path.stat().st_mtime
    if mtime > float(expected) + MTIME_SLACK_SECONDS:
        return (
            "graph appears manually edited since last CLI write; "
            "run validate-structure before overwriting"
        )
    return None


def graph_node_path_to_abs(basin_root: Path, node_path: str) -> Path:
    return (basin_root / node_path).resolve()


def graph_node_id_for_file(kind: str, file_path: str) -> str:
    return f"{kind}:{Path(file_path).stem}"


def node_id_for_artifact_path(rel_path: str) -> str | None:
    name = Path(rel_path).name
    kind = classify_kind_from_filename(name)
    if not kind:
        return None
    return graph_node_id_for_file(kind, rel_path)


def get_node(graph: dict[str, Any], node_id: str) -> dict[str, Any]:
    for node in graph.get("nodes", []):
        if node.get("id") == node_id:
            return node
    raise CLIError(f"unknown node id: {node_id}")


def add_node(graph: dict[str, Any], node: dict[str, Any]) -> None:
    try:
        get_node(graph, node["id"])
    except CLIError:
        graph.setdefault("nodes", []).append(node)
        return
    raise CLIError(f"duplicate node id: {node['id']}")


def add_edge(graph: dict[str, Any], edge: dict[str, Any]) -> None:
    if edge["type"] not in EDGE_TYPES:
        raise CLIError(f"unsupported edge type: {edge['type']}")
    graph.setdefault("edges", []).append(edge)


def ensure_dynamic_geometry(graph: dict[str, Any]) -> dict[str, Any]:
    if graph.get("version") != "0.3":
        raise CLIError("budget commands require graph version 0.3")
    metadata = graph.setdefault("metadata", {})
    capabilities = metadata.get("capabilities", [])
    if "dynamic-geometry" not in capabilities:
        raise CLIError("budget commands require the dynamic-geometry capability")
    dynamic = metadata.setdefault("dynamic_geometry", {})
    dynamic.setdefault("ledger_version", DYNAMIC_GEOMETRY_LEDGER_VERSION)
    dynamic.setdefault("reserves_enabled", False)
    dynamic.setdefault("artifact_allocation_mode", DYNAMIC_GEOMETRY_ALLOCATION_MODE)
    return dynamic


def dynamic_geometry_ledger_version(graph: dict[str, Any]) -> str | None:
    if graph.get("version") != "0.3":
        return None
    metadata = graph.get("metadata", {})
    dynamic = metadata.get("dynamic_geometry", {})
    if not isinstance(dynamic, dict):
        return None
    return str(dynamic.get("ledger_version", DYNAMIC_GEOMETRY_LEDGER_VERSION))


def split_artifact_weight_mode(graph: dict[str, Any]) -> bool:
    return dynamic_geometry_ledger_version(graph) == DYNAMIC_GEOMETRY_SPLIT_LEDGER_VERSION


def budget_tracked_node(graph: dict[str, Any], node: dict[str, Any]) -> bool:
    if node.get("kind") == "basin":
        return True
    if split_artifact_weight_mode(graph):
        return False
    return node.get("kind") in ARTIFACT_KINDS


def node_budget(node: dict[str, Any]) -> float:
    value = node.get("budget", 0.0)
    try:
        return float(value)
    except (TypeError, ValueError):
        raise CLIError(f"invalid budget value on node {node.get('id')}: {value}")


def set_node_budget(node: dict[str, Any], amount: float) -> None:
    if amount < -BUDGET_EPSILON:
        raise CLIError(f"negative budget not allowed for node {node.get('id')}: {amount}")
    node["budget"] = round(max(amount, 0.0), 9)


def local_budget_total(graph: dict[str, Any]) -> float:
    return round(sum(node_budget(node) for node in graph.get("nodes", []) if budget_tracked_node(graph, node)), 9)


def artifact_weight(node: dict[str, Any]) -> float:
    value = node.get("weight", 0.0)
    try:
        return float(value)
    except (TypeError, ValueError):
        raise CLIError(f"invalid weight value on node {node.get('id')}: {value}")


def has_artifact_weight(node: dict[str, Any]) -> bool:
    return "weight" in node


def set_artifact_weight(node: dict[str, Any], amount: float) -> None:
    if amount < -BUDGET_EPSILON:
        raise CLIError(f"negative weight not allowed for node {node.get('id')}: {amount}")
    node["weight"] = round(max(amount, 0.0), 9)


def artifact_weight_rows(graph: dict[str, Any]) -> list[dict[str, Any]]:
    rows = [
        {
            "id": node["id"],
            "has_weight": has_artifact_weight(node),
            "weight": round(artifact_weight(node), 9),
            "last_weight_update_at": node.get("last_weight_update_at"),
            "last_weight_update_by": node.get("last_weight_update_by"),
        }
        for node in graph.get("nodes", [])
        if node.get("kind") in ARTIFACT_KINDS
    ]
    rows.sort(key=lambda row: row["id"])
    rows.sort(key=lambda row: row.get("last_weight_update_at") or "", reverse=True)
    rows.sort(key=lambda row: row["weight"], reverse=True)
    return rows


def root_basin_node(graph: dict[str, Any]) -> dict[str, Any]:
    for node in graph.get("nodes", []):
        if node.get("kind") == "basin" and node.get("path") == ".":
            return node
    raise CLIError("graph is missing the root basin node")


def child_refines_edge(graph: dict[str, Any], child_node_id: str, root_node_id: str) -> dict[str, Any]:
    for edge in graph.get("edges", []):
        if (
            edge.get("type") == "refines"
            and edge.get("source") == child_node_id
            and edge.get("target") == root_node_id
        ):
            return edge
    raise CLIError(f"missing refines edge between child basin {child_node_id} and root {root_node_id}")


def child_basin_root(parent_root: Path, child_node: dict[str, Any]) -> Path | None:
    child_path = str(child_node.get("path", "")).strip()
    if not child_path or child_path == ".":
        return None
    return (parent_root / child_path).resolve()


def sync_child_basin_ledger_after_transfer(
    parent_root: Path,
    child_node: dict[str, Any],
    *,
    amount: float,
    inbound_to_child: bool,
    agent: str,
) -> None:
    child_root = child_basin_root(parent_root, child_node)
    if child_root is None:
        return
    if not (child_root / GRAPH_FILENAME).exists():
        return

    child_graph = load_graph(child_root)
    if str(child_graph.get("version", DEFAULT_SCHEMA_VERSION)) != "0.3":
        return

    child_lock = acquire_lock(child_root, "transfer-budget-child-ledger-sync", locker_identity=agent)
    child_backups = snapshot_paths(protected_basin_paths(child_root))
    try:
        child_graph = load_graph(child_root)
        if str(child_graph.get("version", DEFAULT_SCHEMA_VERSION)) != "0.3":
            child_lock.release()
            return
        dynamic = ensure_dynamic_geometry(child_graph)
        child_root_node = root_basin_node(child_graph)
        current_initial = dynamic.get("initial_budget")
        current_root_budget = node_budget(child_root_node)

        if inbound_to_child:
            if current_initial is None:
                dynamic["initial_budget"] = round(amount, 9)
            else:
                dynamic["initial_budget"] = round(float(current_initial) + amount, 9)
            set_node_budget(child_root_node, current_root_budget + amount)
        else:
            if current_initial is None:
                raise CLIError("cannot pull budget from a child basin whose local ledger is not initialized")
            if current_root_budget + BUDGET_EPSILON < amount:
                raise CLIError("cannot pull more budget than the child basin's local root balance")
            next_initial = float(current_initial) - amount
            if next_initial < -BUDGET_EPSILON:
                raise CLIError("cannot reduce child basin initial budget below zero")
            dynamic["initial_budget"] = round(max(next_initial, 0.0), 9)
            set_node_budget(child_root_node, current_root_budget - amount)

        save_graph(child_root, child_graph)
        rebuild_index(child_root, child_graph)
        rebuild_fingerprint(child_root, child_graph)
    except Exception:
        restore_snapshot(child_backups)
        child_lock.release()
        raise
    else:
        child_lock.release()


def dynamic_geometry_summary(graph: dict[str, Any]) -> dict[str, float | str | bool] | None:
    if graph.get("version") != "0.3":
        return None
    metadata = graph.get("metadata", {})
    dynamic = metadata.get("dynamic_geometry")
    if not isinstance(dynamic, dict):
        return None
    root_node = root_basin_node(graph)
    ledger_version = dynamic_geometry_ledger_version(graph) or DYNAMIC_GEOMETRY_LEDGER_VERSION
    artifact_budget_total = round(
        sum(node_budget(node) for node in graph.get("nodes", []) if node.get("kind") in ARTIFACT_KINDS),
        9,
    )
    child_basin_budget_total = round(
        sum(
            node_budget(node)
            for node in graph.get("nodes", [])
            if node.get("kind") == "basin" and node.get("path") != "."
        ),
        9,
    )
    summary: dict[str, float | str | bool | None] = {
        "initial_budget": round(float(dynamic.get("initial_budget", 0.0)), 9)
        if dynamic.get("initial_budget") is not None
        else None,
        "current_root_budget": round(node_budget(root_node), 9),
        "child_basin_budget_total": child_basin_budget_total,
        "tracked_total": local_budget_total(graph),
        "ledger_version": ledger_version,
        "reserves_enabled": bool(dynamic.get("reserves_enabled", False)),
    }
    if ledger_version == DYNAMIC_GEOMETRY_SPLIT_LEDGER_VERSION:
        summary["artifact_weight_total"] = round(
            sum(artifact_weight(node) for node in graph.get("nodes", []) if node.get("kind") in ARTIFACT_KINDS),
            9,
        )
        summary["artifact_weight_mode"] = str(dynamic.get("artifact_weight_mode", DYNAMIC_GEOMETRY_SPLIT_WEIGHT_MODE))
    else:
        summary["artifact_budget_total"] = artifact_budget_total
    return summary


def edge_budget_transfer_rows(graph: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for edge in graph.get("edges", []):
        if edge.get("type") != "refines":
            continue
        current_transfer = edge.get("current_budget_transfer")
        accumulated_transfer = edge.get("accumulated_budget_transfer")
        transfer_count = edge.get("transfer_count")
        if current_transfer is None and accumulated_transfer is None and transfer_count is None:
            continue
        rows.append(
            {
                "source": edge.get("source"),
                "target": edge.get("target"),
                "current_budget_transfer": round(float(edge.get("current_budget_transfer", 0.0)), 9),
                "accumulated_budget_transfer": round(float(edge.get("accumulated_budget_transfer", 0.0)), 9),
                "transfer_count": int(edge.get("transfer_count", 0)),
                "weight": round(float(edge["weight"]), 9) if "weight" in edge else None,
            }
        )
    return rows


def classify_kind_from_filename(name: str) -> str | None:
    stem = Path(name).stem
    for kind in ("proposal", "implementation", "validation", "interpretation"):
        if stem.startswith(f"{kind}-"):
            return kind
    return None


def misplaced_artifact_paths(basin_root: Path) -> list[Path]:
    misplaced: list[Path] = []
    for path in basin_root.rglob("*.md"):
        if not path.is_file():
            continue
        if classify_kind_from_filename(path.name) and path.parent.name != "artifact-space":
            misplaced.append(path)
    return sorted(misplaced)


def misplaced_iteration_paths(basin_root: Path) -> list[Path]:
    misplaced: list[Path] = []
    for path in basin_root.rglob("iteration-*.md"):
        if not path.is_file():
            continue
        rel = path.relative_to(basin_root)
        # Child refinement basins own their own root-level iterations.
        if rel.parts and rel.parts[0] == "refinements":
            continue
        if path.parent != basin_root:
            misplaced.append(path)
    return sorted(misplaced)


def artifact_counts(basin_root: Path) -> dict[str, int]:
    artifact_space = basin_root / "artifact-space"
    counts = {
        "proposals": 0,
        "implementations": 0,
        "validations": 0,
        "interpretations": 0,
    }
    if artifact_space.exists():
        for path in artifact_space.glob("*.md"):
            kind = classify_kind_from_filename(path.name)
            if kind == "proposal":
                counts["proposals"] += 1
            elif kind == "implementation":
                counts["implementations"] += 1
            elif kind == "validation":
                counts["validations"] += 1
            elif kind == "interpretation":
                counts["interpretations"] += 1
    return counts


def iteration_sort_key(path: Path) -> tuple[int, str]:
    stem = path.stem
    suffix = stem.removeprefix("iteration-")
    try:
        return (int(suffix), path.name)
    except ValueError:
        return (10**9, path.name)


def next_iteration_number(basin_root: Path) -> int:
    existing = [iteration_sort_key(path)[0] for path in basin_root.glob("iteration-*.md")]
    existing = [n for n in existing if n >= 0 and n < 10**9]
    if not existing:
        return 1
    return max(existing) + 1


def build_iteration_content(iteration_number: int, summary: str, outputs: list[str]) -> str:
    lines = [f"# Iteration {iteration_number}", "", summary.strip()]
    if outputs:
        lines.extend(["", "## Outputs", ""])
        for output in outputs:
            lines.append(f"- `{output}`")
    lines.append("")
    return "\n".join(lines)


def normalize_iteration_output(basin_root: Path, output: str) -> str:
    raw = Path(output)
    candidates: list[Path] = []
    if raw.is_absolute():
        candidates.append(raw)
    else:
        candidates.append((basin_root / raw).resolve())
        candidates.append((Path.cwd() / raw).resolve())

    for candidate in candidates:
        if candidate.exists():
            return os.path.relpath(candidate, basin_root)

    raise CLIError(
        f"iteration output does not exist from basin root or current working directory: {output}"
    )


def rebuild_index_content(basin_root: Path, graph: dict[str, Any]) -> str:
    title = graph.get("metadata", {}).get("title", basin_root.name)
    schema_version = graph.get("metadata", {}).get("schema_version", graph.get("version", DEFAULT_SCHEMA_VERSION))
    capabilities = graph.get("metadata", {}).get("capabilities", DEFAULT_CAPABILITIES.copy())
    nodes = graph.get("nodes", [])
    edges = graph.get("edges", [])
    artifact_nodes = [n for n in nodes if n.get("kind") in ARTIFACT_KINDS]
    basin_nodes = [n for n in nodes if n.get("kind") == "basin" and n.get("path") != "."]

    lines = [
        f"# Local Index: {title}",
        "",
        f"**Agent:** {DEFAULT_AGENT}",
        f"**Date:** {time.strftime('%Y-%m-%d')}",
        "**Status:** Recorded",
        "**Aspect:** Mixed",
        "**Scope:** Local structural map rebuilt from graph registry",
        "**Depends on:** `../bootstrap-a1.md`, `../basin-fingerprint.json`, `graph.json`",
        "",
        "## Purpose",
        "",
        "Map the current basin structure from the graph-authoritative registry.",
        "",
        "## Current state",
        "",
        f"- graph nodes: {len(nodes)}",
        f"- graph edges: {len(edges)}",
        f"- artifact nodes: {len(artifact_nodes)}",
        f"- schema version: {schema_version}",
    ]
    lines.append(f"- capabilities: {', '.join(capabilities) if capabilities else 'none'}")
    if basin_nodes:
        lines.append(f"- refinement basin nodes: {len(basin_nodes)}")
    budget_summary = dynamic_geometry_summary(graph)
    if budget_summary is not None:
        lines.append(f"- dynamic geometry ledger: {budget_summary['ledger_version']}")
        if budget_summary["initial_budget"] is not None:
            lines.append(f"- initial budget: {budget_summary['initial_budget']}")
        lines.append(f"- current root budget: {budget_summary['current_root_budget']}")
        if budget_summary["ledger_version"] == DYNAMIC_GEOMETRY_SPLIT_LEDGER_VERSION:
            lines.append(f"- artifact weight total: {budget_summary['artifact_weight_total']}")
            lines.append(f"- artifact weight mode: {budget_summary['artifact_weight_mode']}")
        else:
            lines.append(f"- artifact budget total: {budget_summary['artifact_budget_total']}")
        lines.append(f"- child basin budget total: {budget_summary['child_basin_budget_total']}")
        lines.append(f"- tracked budget total: {budget_summary['tracked_total']}")
        lines.append(f"- reserves enabled: {str(budget_summary['reserves_enabled']).lower()}")
    lines.extend(
        [
            "",
            "## Structural nodes",
            "",
        ]
    )
    for node in sorted(nodes, key=lambda n: n["id"]):
        lines.append(f"- `{node['id']}` -> `{node['path']}`")
    lines.extend(["", "## Neighboring surfaces", "", "- `../basin-fingerprint.json`", "- `../bootstrap-a1.md`"])
    iteration_files = [p.name for p in sorted(basin_root.glob("iteration-*.md"), key=iteration_sort_key)]
    if iteration_files:
        lines.append(f"- `../{iteration_files[-1]}`")
    lines.append("- `graph.json`")
    lines.extend(["", "## Open next steps", ""])
    for step in infer_next_steps(basin_root, graph):
        lines.append(f"- {step}")
    return "\n".join(lines) + "\n"


def rebuild_index(basin_root: Path, graph: dict[str, Any]) -> None:
    atomic_write_text(basin_root / INDEX_FILENAME, rebuild_index_content(basin_root, graph))


def rebuild_fingerprint_content(basin_root: Path, graph: dict[str, Any]) -> dict[str, Any]:
    fp_path = basin_root / FINGERPRINT_FILENAME
    if fp_path.exists():
        fp = read_json(fp_path)
    else:
        fp = default_fingerprint(basin_root, title=graph.get("metadata", {}).get("title", basin_root.name))

    counts = artifact_counts(basin_root)
    iterations = len(list(basin_root.glob("iteration-*.md")))
    fp["iterations_run"] = iterations
    fp.setdefault("counts", {})
    fp["counts"].update(
        {
            "iterations": iterations,
            "proposals": counts["proposals"],
            "implementations": counts["implementations"],
            "validations": counts["validations"],
            "interpretations": counts["interpretations"],
        }
    )
    fp.setdefault("depends_on", [])
    for required in ["bootstrap-a1.md", "artifact-space/index.md", "artifact-space/graph.json"]:
        if required not in fp["depends_on"]:
            fp["depends_on"].append(required)

    positive = []
    contradictory = []
    path_by_id = {node["id"]: node["path"] for node in graph.get("nodes", [])}
    for edge in graph.get("edges", []):
        if edge.get("type") == "validates":
            source_path = path_by_id.get(edge.get("source"))
            if source_path and source_path.endswith(".md"):
                if edge.get("polarity") == "contradicts":
                    contradictory.append(source_path)
                else:
                    positive.append(source_path)
    fp.setdefault("validation_state", {})
    fp["structural_regime"] = {
        "schema_version": graph.get("metadata", {}).get("schema_version", graph.get("version", DEFAULT_SCHEMA_VERSION)),
        "capabilities": graph.get("metadata", {}).get("capabilities", DEFAULT_CAPABILITIES.copy()),
    }
    budget_summary = dynamic_geometry_summary(graph)
    if budget_summary is not None:
        fp["dynamic_geometry"] = {
            "ledger_version": budget_summary["ledger_version"],
            "initial_budget": budget_summary["initial_budget"],
            "current_root_budget": budget_summary["current_root_budget"],
            "child_basin_budget_total": budget_summary["child_basin_budget_total"],
            "tracked_total": budget_summary["tracked_total"],
            "reserves_enabled": budget_summary["reserves_enabled"],
        }
        if budget_summary["ledger_version"] == DYNAMIC_GEOMETRY_SPLIT_LEDGER_VERSION:
            fp["dynamic_geometry"]["artifact_weight_total"] = budget_summary["artifact_weight_total"]
            fp["dynamic_geometry"]["artifact_weight_mode"] = budget_summary["artifact_weight_mode"]
        else:
            fp["dynamic_geometry"]["artifact_budget_total"] = budget_summary["artifact_budget_total"]
    if positive:
        fp["validation_state"]["positive_validation_links"] = sorted(set(positive))
    fp["validation_state"].setdefault("contradictory_validation_links", sorted(set(contradictory)))
    fp["validation_state"].setdefault("current_acceptance_state", "open")
    return fp


def rebuild_fingerprint(basin_root: Path, graph: dict[str, Any]) -> None:
    atomic_write_json(basin_root / FINGERPRINT_FILENAME, rebuild_fingerprint_content(basin_root, graph))


def _latest_mtime(paths: Iterable[Path]) -> float:
    mtimes = [path.stat().st_mtime for path in paths if path.exists()]
    return max(mtimes) if mtimes else 0.0


def infer_next_steps(basin_root: Path, graph: dict[str, Any]) -> list[str]:
    counts = artifact_counts(basin_root)
    steps: list[str] = []
    child_basin_count = len(
        [
            node
            for node in graph.get("nodes", [])
            if node.get("kind") == "basin" and node.get("path") not in {None, "."}
        ]
    )

    if counts["proposals"] == 0 and counts["implementations"] == 0 and counts["validations"] == 0:
        steps.append("add a proposal artifact to start semantic work in this basin")
    elif counts["proposals"] > 0 and counts["implementations"] == 0 and counts["validations"] == 0:
        steps.append("after the proposal, add an implementation artifact or open at least one validation path")

    if counts["implementations"] > 0 and counts["validations"] == 0:
        steps.append("after the implementation, add at least one validation artifact")

    if counts["validations"] > 0 and counts["interpretations"] == 0:
        steps.append("after the validations, add an interpretation artifact to consolidate the current basin state")

    if counts["interpretations"] > 0 and child_basin_count == 0:
        steps.append(
            "after the interpretation, decide whether a refinement basin is needed; if not, close locally on the current validation and interpretation state"
        )

    latest_iteration = _latest_mtime(basin_root.glob("iteration-*.md"))
    structural_paths = [
        basin_root / GRAPH_FILENAME,
        *list((basin_root / "artifact-space").glob("*.md")),
    ]
    latest_structural = _latest_mtime(structural_paths)
    if latest_structural > latest_iteration + MTIME_SLACK_SECONDS:
        steps.append("record the latest structural move in a new iteration note")

    if not steps:
        steps.append("no open structural next steps inferred from the current graph state")
    return steps


def print_next_step_hints(basin_root: Path, *, include_iteration_hint: bool = False) -> None:
    graph = load_graph(basin_root)
    steps = infer_next_steps(basin_root, graph)
    if include_iteration_hint:
        iteration_hint = "record the latest structural move in a new iteration note"
        if iteration_hint not in steps:
            steps = steps + [iteration_hint]
    print("next-step hints:")
    for step in steps:
        print(f"- {step}")


def validate_graph(graph: dict[str, Any], basin_root: Path) -> list[str]:
    findings: list[str] = []
    version = graph.get("version")
    if version not in SUPPORTED_GRAPH_VERSIONS:
        findings.append("graph version mismatch")
    metadata = graph.get("metadata", {})
    schema_version = metadata.get("schema_version")
    if version == "0.2":
        if schema_version != "0.2":
            findings.append("graph metadata schema_version must be 0.2 for graph version 0.2")
        capabilities = metadata.get("capabilities")
        if not isinstance(capabilities, list) or not all(isinstance(item, str) for item in capabilities):
            findings.append("graph metadata capabilities must be a list of strings for graph version 0.2")
    if version == "0.3":
        if schema_version != "0.3":
            findings.append("graph metadata schema_version must be 0.3 for graph version 0.3")
        capabilities = metadata.get("capabilities")
        if not isinstance(capabilities, list) or not all(isinstance(item, str) for item in capabilities):
            findings.append("graph metadata capabilities must be a list of strings for graph version 0.3")
        elif "dynamic-geometry" not in capabilities:
            findings.append("graph metadata capabilities must include dynamic-geometry for graph version 0.3")
        dynamic = metadata.get("dynamic_geometry")
        if not isinstance(dynamic, dict):
            findings.append("graph metadata dynamic_geometry must be present for graph version 0.3")
        else:
            ledger_version = dynamic.get("ledger_version")
            if ledger_version not in {DYNAMIC_GEOMETRY_LEDGER_VERSION, DYNAMIC_GEOMETRY_SPLIT_LEDGER_VERSION}:
                findings.append(
                    "graph metadata dynamic_geometry.ledger_version must be 0.3-first-slice or 0.3-basin-budget-artifact-weight"
                )
            if dynamic.get("reserves_enabled") is not False:
                findings.append("graph metadata dynamic_geometry.reserves_enabled must be false in the first v0.3 slice")
            if ledger_version == DYNAMIC_GEOMETRY_SPLIT_LEDGER_VERSION:
                if dynamic.get("artifact_allocation_mode") != DYNAMIC_GEOMETRY_SPLIT_ALLOCATION_MODE:
                    findings.append(
                        "graph metadata dynamic_geometry.artifact_allocation_mode must be artifact-weight-guidance in artifact-weight split mode"
                    )
                if dynamic.get("artifact_weight_mode") != DYNAMIC_GEOMETRY_SPLIT_WEIGHT_MODE:
                    findings.append(
                        "graph metadata dynamic_geometry.artifact_weight_mode must be basin-local-guidance in artifact-weight split mode"
                    )
            else:
                if dynamic.get("artifact_allocation_mode") != DYNAMIC_GEOMETRY_ALLOCATION_MODE:
                    findings.append(
                        "graph metadata dynamic_geometry.artifact_allocation_mode must be subtract-from-basin-balance"
                    )
            initial_budget = dynamic.get("initial_budget")
            if initial_budget is not None:
                try:
                    if float(initial_budget) < -BUDGET_EPSILON:
                        findings.append("graph metadata dynamic_geometry.initial_budget must be non-negative")
                except (TypeError, ValueError):
                    findings.append("graph metadata dynamic_geometry.initial_budget must be numeric")
    for misplaced in misplaced_artifact_paths(basin_root):
        rel = misplaced.relative_to(basin_root)
        findings.append(f"artifact file is outside artifact-space: {rel}")
    for misplaced in misplaced_iteration_paths(basin_root):
        rel = misplaced.relative_to(basin_root)
        findings.append(f"iteration file is outside basin root: {rel}")
    node_ids = set()
    for node in graph.get("nodes", []):
        node_id = node.get("id")
        if not node_id:
            findings.append("node missing id")
            continue
        if node_id in node_ids:
            findings.append(f"duplicate node id: {node_id}")
        node_ids.add(node_id)
        if not node.get("kind"):
            findings.append(f"node missing kind: {node_id}")
        node_path = node.get("path")
        if not node_path:
            findings.append(f"node missing path: {node_id}")
        elif not graph_node_path_to_abs(basin_root, node_path).exists():
            findings.append(f"node path missing: {node_id} -> {node_path}")
        if version == "0.3":
            if budget_tracked_node(graph, node):
                try:
                    if node_budget(node) < -BUDGET_EPSILON:
                        findings.append(f"negative node budget: {node_id}")
                except CLIError as exc:
                    findings.append(str(exc))
            elif split_artifact_weight_mode(graph) and node.get("kind") in ARTIFACT_KINDS:
                if "budget" in node:
                    findings.append(f"artifact node budget must be absent in artifact-weight split mode: {node_id}")
                if "weight" not in node:
                    findings.append(f"artifact node weight missing in artifact-weight split mode: {node_id}")
                else:
                    try:
                        if artifact_weight(node) < -BUDGET_EPSILON:
                            findings.append(f"negative artifact weight: {node_id}")
                    except CLIError as exc:
                        findings.append(str(exc))
    for edge in graph.get("edges", []):
        if edge.get("source") not in node_ids:
            findings.append(f"edge source missing: {edge}")
        if edge.get("target") not in node_ids:
            findings.append(f"edge target missing: {edge}")
        edge_type = edge.get("type")
        if edge_type not in EDGE_TYPES:
            findings.append(f"unsupported edge type: {edge_type}")
        if version == "0.3" and edge_type == "refines":
            current_transfer = edge.get("current_budget_transfer", 0.0)
            accumulated_transfer = edge.get("accumulated_budget_transfer", 0.0)
            try:
                current_transfer = float(current_transfer)
                accumulated_transfer = float(accumulated_transfer)
            except (TypeError, ValueError):
                findings.append(f"budget transfer fields must be numeric on edge: {edge}")
                continue
            if current_transfer < -BUDGET_EPSILON:
                findings.append(f"negative current_budget_transfer on edge: {edge}")
            if accumulated_transfer < -BUDGET_EPSILON:
                findings.append(f"negative accumulated_budget_transfer on edge: {edge}")
            if accumulated_transfer + BUDGET_EPSILON < current_transfer:
                findings.append(f"accumulated transfer must be >= current transfer on edge: {edge}")
            if "weight" in edge:
                try:
                    if float(edge["weight"]) < -BUDGET_EPSILON:
                        findings.append(f"negative refines edge weight: {edge}")
                except (TypeError, ValueError):
                    findings.append(f"refines edge weight must be numeric: {edge}")
    if version == "0.3":
        dynamic = metadata.get("dynamic_geometry", {})
        initial_budget = dynamic.get("initial_budget")
        if initial_budget is not None:
            try:
                initial_budget = float(initial_budget)
            except (TypeError, ValueError):
                initial_budget = None
            if initial_budget is not None:
                tracked_total = local_budget_total(graph)
                if abs(tracked_total - initial_budget) > BUDGET_EPSILON:
                    findings.append(
                        f"local budget conservation failed: initial_budget={round(initial_budget, 9)} tracked_total={tracked_total}"
                    )
    return findings


def build_graph_from_existing_basin(basin_root: Path) -> dict[str, Any]:
    title = basin_root.name
    graph = default_graph(basin_root, title=title)
    root_id = f"basin:{basin_root.name}"
    artifact_space = basin_root / "artifact-space"

    for path in sorted(artifact_space.glob("*.md")):
        kind = classify_kind_from_filename(path.name)
        if not kind:
            continue
        rel_path = str(path.relative_to(basin_root))
        node_id = graph_node_id_for_file(kind, rel_path)
        add_node(
            graph,
            {
                "id": node_id,
                "kind": kind,
                "path": rel_path,
                "status": "recorded",
                "agent": DEFAULT_AGENT,
                "date": time.strftime("%Y-%m-%d"),
            },
        )
        add_edge(graph, {"source": node_id, "target": root_id, "type": "supports", "weight": 0.5})
        for dep in parse_depends_on(path):
            dep_node = node_id_for_artifact_path(dep)
            if dep_node:
                add_edge(graph, {"source": node_id, "target": dep_node, "type": "depends-on"})

    refinements_root = basin_root / "refinements"
    if refinements_root.exists():
        for child in sorted(refinements_root.iterdir()):
            if not child.is_dir():
                continue
            child_id = f"basin:{child.name}"
            rel = str(child.relative_to(basin_root)) + "/"
            add_node(
                graph,
                {
                    "id": child_id,
                    "kind": "basin",
                    "path": rel,
                    "status": "recorded",
                    "agent": DEFAULT_AGENT,
                    "date": time.strftime("%Y-%m-%d"),
                },
            )
            add_edge(graph, {"source": child_id, "target": root_id, "type": "refines", "weight": 1.0})
    return graph


def transaction(
    basin_root: Path,
    command_name: str,
    mutate,
    *,
    locker_identity: str = DEFAULT_AGENT,
) -> None:
    if not basin_root.exists() or not basin_root.is_dir():
        raise CLIError(f"basin root does not exist: {basin_root}")
    lock = acquire_lock(basin_root, command_name, locker_identity=locker_identity)
    protected = [
        basin_root / GRAPH_FILENAME,
        basin_root / INDEX_FILENAME,
        basin_root / FINGERPRINT_FILENAME,
    ]
    backups: dict[Path, bytes | None] = {}
    for path in protected:
        backups[path] = path.read_bytes() if path.exists() else None

    try:
        manual_warning = detect_manual_graph_edit(basin_root) if (basin_root / GRAPH_FILENAME).exists() else None
        if manual_warning:
            print(f"warning: {manual_warning}", file=sys.stderr)
        mutate()
    except Exception as exc:
        restored_files: list[str] = []
        rollback_ok = True
        for path, previous in backups.items():
            try:
                if previous is None:
                    if path.exists():
                        path.unlink()
                else:
                    ensure_parent(path)
                    with tempfile.NamedTemporaryFile("wb", dir=str(path.parent), delete=False) as handle:
                        handle.write(previous)
                        handle.flush()
                        try:
                            os.fsync(handle.fileno())
                        except OSError:
                            pass
                        tmp_name = handle.name
                    os.replace(tmp_name, path)
                restored_files.append(str(path))
            except Exception:
                rollback_ok = False
        if not rollback_ok:
            lock.mark_recovery_needed(str(exc), restored_files)
            raise
        lock.release()
        raise
    else:
        lock.release()


def create_basin(args: argparse.Namespace) -> int:
    basin_root = Path(args.path).resolve()
    title = args.title or basin_root.name
    if args.parent:
        return add_refinement(
            argparse.Namespace(
                basin=str(Path(args.parent).resolve()),
                name=basin_root.name,
                title=title,
                agent=args.agent,
            )
        )
    if basin_root.exists() and any(basin_root.iterdir()):
        raise CLIError(f"basin root already exists and is not empty: {basin_root}")
    (basin_root / "artifact-space").mkdir(parents=True, exist_ok=True)
    atomic_write_text(basin_root / "README.md", default_readme(basin_root, title=title))
    atomic_write_text(basin_root / "bootstrap-a1.md", default_bootstrap(basin_root, title=title))
    atomic_write_text(basin_root / "iteration-1.md", default_iteration())
    graph = default_graph(basin_root, title=title)
    save_graph(basin_root, graph)
    rebuild_index(basin_root, graph)
    rebuild_fingerprint(basin_root, graph)
    print(f"created basin: {basin_root}")
    print_next_step_hints(basin_root)
    return 0


def init_graph(args: argparse.Namespace) -> int:
    basin_root = Path(args.basin).resolve()
    graph_path = basin_root / GRAPH_FILENAME
    if graph_path.exists() and not args.force:
        raise CLIError(f"graph registry already exists: {graph_path}")

    def mutate() -> None:
        misplaced = misplaced_artifact_paths(basin_root)
        if misplaced:
            rendered = ", ".join(str(path.relative_to(basin_root)) for path in misplaced)
            raise CLIError(
                "refusing to initialize graph while artifact-like files are outside artifact-space: "
                + rendered
            )
        graph = build_graph_from_existing_basin(basin_root)
        save_graph(basin_root, graph)
        if args.rebuild_support:
            rebuild_index(basin_root, graph)
            rebuild_fingerprint(basin_root, graph)

    transaction(basin_root, "init-graph", mutate, locker_identity=args.agent or DEFAULT_AGENT)
    print(f"initialized graph registry: {graph_path}")
    print_next_step_hints(basin_root, include_iteration_hint=True)
    return 0


def upgrade_basin(args: argparse.Namespace) -> int:
    basin_root = Path(args.basin).resolve()
    target_version = args.to

    def mutate() -> None:
        graph = load_graph(basin_root)
        current_version = graph.get("version", DEFAULT_SCHEMA_VERSION)
        if current_version == target_version:
            graph.setdefault("metadata", {})
            graph["metadata"]["schema_version"] = target_version
            graph["metadata"]["capabilities"] = UPGRADE_CAPABILITIES[target_version].copy()
            if target_version == "0.3":
                graph["metadata"]["dynamic_geometry"] = {
                    "ledger_version": DYNAMIC_GEOMETRY_LEDGER_VERSION,
                    "reserves_enabled": False,
                    "artifact_allocation_mode": DYNAMIC_GEOMETRY_ALLOCATION_MODE,
                }
                for node in graph.get("nodes", []):
                    if budget_tracked_node(graph, node):
                        node.setdefault("budget", 0.0)
                for edge in graph.get("edges", []):
                    if edge.get("type") == "refines":
                        edge.setdefault("current_budget_transfer", 0.0)
                        edge.setdefault("accumulated_budget_transfer", 0.0)
                        edge.setdefault("transfer_count", 0)
                        edge["weight"] = 0.0
        elif current_version == "0.1" and target_version in {"0.2", "0.3"}:
            graph["version"] = target_version
            graph.setdefault("metadata", {})
            graph["metadata"]["schema_version"] = target_version
            graph["metadata"]["capabilities"] = UPGRADE_CAPABILITIES[target_version].copy()
            graph["metadata"]["upgraded_from"] = "0.1"
            graph["metadata"]["upgraded_at"] = now_iso()
            if target_version == "0.3":
                graph["metadata"]["dynamic_geometry"] = {
                    "ledger_version": DYNAMIC_GEOMETRY_LEDGER_VERSION,
                    "reserves_enabled": False,
                    "artifact_allocation_mode": DYNAMIC_GEOMETRY_ALLOCATION_MODE,
                }
                for node in graph.get("nodes", []):
                    if budget_tracked_node(graph, node):
                        node.setdefault("budget", 0.0)
                for edge in graph.get("edges", []):
                    if edge.get("type") == "refines":
                        edge.setdefault("current_budget_transfer", 0.0)
                        edge.setdefault("accumulated_budget_transfer", 0.0)
                        edge.setdefault("transfer_count", 0)
                        edge["weight"] = 0.0
        elif current_version == "0.2" and target_version == "0.3":
            graph["version"] = "0.3"
            graph.setdefault("metadata", {})
            graph["metadata"]["schema_version"] = "0.3"
            graph["metadata"]["capabilities"] = UPGRADE_CAPABILITIES["0.3"].copy()
            graph["metadata"]["dynamic_geometry"] = {
                "ledger_version": DYNAMIC_GEOMETRY_LEDGER_VERSION,
                "reserves_enabled": False,
                "artifact_allocation_mode": DYNAMIC_GEOMETRY_ALLOCATION_MODE,
            }
            graph["metadata"]["upgraded_from"] = "0.2"
            graph["metadata"]["upgraded_at"] = now_iso()
            for node in graph.get("nodes", []):
                if budget_tracked_node(graph, node):
                    node.setdefault("budget", 0.0)
            for edge in graph.get("edges", []):
                if edge.get("type") == "refines":
                    edge.setdefault("current_budget_transfer", 0.0)
                    edge.setdefault("accumulated_budget_transfer", 0.0)
                    edge.setdefault("transfer_count", 0)
                    edge["weight"] = 0.0
        else:
            raise CLIError(f"unsupported basin upgrade path: {current_version} -> {target_version}")
        save_graph(basin_root, graph)
        rebuild_index(basin_root, graph)
        rebuild_fingerprint(basin_root, graph)

    transaction(basin_root, "upgrade-basin", mutate, locker_identity=args.agent or DEFAULT_AGENT)
    print(f"upgraded basin: {basin_root} -> {target_version}")
    print_next_step_hints(basin_root, include_iteration_hint=True)
    return 0


def adopt_artifact_weight_split(args: argparse.Namespace) -> int:
    basin_root = Path(args.basin).resolve()

    def mutate() -> None:
        graph = load_graph(basin_root)
        dynamic = ensure_dynamic_geometry(graph)
        if dynamic_geometry_ledger_version(graph) == DYNAMIC_GEOMETRY_SPLIT_LEDGER_VERSION:
            save_graph(basin_root, graph)
            rebuild_index(basin_root, graph)
            rebuild_fingerprint(basin_root, graph)
            return
        for node in graph.get("nodes", []):
            if node.get("kind") in ARTIFACT_KINDS and abs(node_budget(node)) > BUDGET_EPSILON:
                raise CLIError("cannot adopt artifact-weight split while artifact node budgets are non-zero")
        dynamic["ledger_version"] = DYNAMIC_GEOMETRY_SPLIT_LEDGER_VERSION
        dynamic["artifact_allocation_mode"] = DYNAMIC_GEOMETRY_SPLIT_ALLOCATION_MODE
        dynamic["artifact_weight_mode"] = DYNAMIC_GEOMETRY_SPLIT_WEIGHT_MODE
        for node in graph.get("nodes", []):
            if node.get("kind") in ARTIFACT_KINDS:
                node.pop("budget", None)
                node.setdefault("weight", 0.0)
        save_graph(basin_root, graph)
        rebuild_index(basin_root, graph)
        rebuild_fingerprint(basin_root, graph)

    transaction(basin_root, "adopt-artifact-weight-split", mutate, locker_identity=args.agent or DEFAULT_AGENT)
    print_next_step_hints(basin_root, include_iteration_hint=True)
    return 0


def init_budget(args: argparse.Namespace) -> int:
    basin_root = Path(args.basin).resolve()
    amount = float(args.amount)
    if amount < 0:
        raise CLIError("initial budget must be non-negative")

    def mutate() -> None:
        graph = load_graph(basin_root)
        dynamic = ensure_dynamic_geometry(graph)
        if dynamic.get("initial_budget") is not None:
            raise CLIError("initial budget already set for this basin")
        if abs(local_budget_total(graph)) > BUDGET_EPSILON:
            raise CLIError("cannot initialize budget after tracked node budgets already exist")
        dynamic["initial_budget"] = round(amount, 9)
        root_node = root_basin_node(graph)
        set_node_budget(root_node, amount)
        save_graph(basin_root, graph)
        rebuild_index(basin_root, graph)
        rebuild_fingerprint(basin_root, graph)

    transaction(basin_root, "init-budget", mutate, locker_identity=args.agent or DEFAULT_AGENT)
    print_next_step_hints(basin_root, include_iteration_hint=True)
    return 0


def allocate_budget(args: argparse.Namespace) -> int:
    basin_root = Path(args.basin).resolve()
    amount = float(args.amount)
    if amount <= 0:
        raise CLIError("allocated budget must be greater than zero")

    def mutate() -> None:
        graph = load_graph(basin_root)
        ensure_dynamic_geometry(graph)
        if split_artifact_weight_mode(graph):
            raise CLIError("allocate-budget is not available in artifact-weight split mode; use set-artifact-weight instead")
        root_node = root_basin_node(graph)
        target_node = get_node(graph, args.node)
        if target_node.get("kind") not in ARTIFACT_KINDS:
            raise CLIError("allocate-budget currently supports proposal/implementation/validation/interpretation/artifact nodes only")
        root_budget = node_budget(root_node)
        if root_budget + BUDGET_EPSILON < amount:
            raise CLIError("insufficient root basin budget for artifact allocation")
        set_node_budget(root_node, root_budget - amount)
        set_node_budget(target_node, node_budget(target_node) + amount)
        target_node["last_budget_allocation_at"] = now_iso()
        target_node["last_budget_allocation_by"] = args.agent or DEFAULT_AGENT
        save_graph(basin_root, graph)
        rebuild_index(basin_root, graph)
        rebuild_fingerprint(basin_root, graph)

    transaction(basin_root, "allocate-budget", mutate, locker_identity=args.agent or DEFAULT_AGENT)
    print_next_step_hints(basin_root, include_iteration_hint=True)
    return 0


def set_artifact_weight_cmd(args: argparse.Namespace) -> int:
    basin_root = Path(args.basin).resolve()
    amount = float(args.amount)
    if amount < 0:
        raise CLIError("artifact weight must be non-negative")

    def mutate() -> None:
        graph = load_graph(basin_root)
        dynamic = ensure_dynamic_geometry(graph)
        if dynamic.get("ledger_version") != DYNAMIC_GEOMETRY_SPLIT_LEDGER_VERSION:
            raise CLIError("set-artifact-weight requires artifact-weight split mode")
        target_node = get_node(graph, args.node)
        if target_node.get("kind") not in ARTIFACT_KINDS:
            raise CLIError("set-artifact-weight currently supports proposal/implementation/validation/interpretation/artifact nodes only")
        set_artifact_weight(target_node, amount)
        target_node["last_weight_update_at"] = now_iso()
        target_node["last_weight_update_by"] = args.agent or DEFAULT_AGENT
        save_graph(basin_root, graph)
        rebuild_index(basin_root, graph)
        rebuild_fingerprint(basin_root, graph)

    transaction(basin_root, "set-artifact-weight", mutate, locker_identity=args.agent or DEFAULT_AGENT)
    print_next_step_hints(basin_root, include_iteration_hint=True)
    return 0


def normalize_artifact_weights(args: argparse.Namespace) -> int:
    basin_root = Path(args.basin).resolve()

    def mutate() -> None:
        graph = load_graph(basin_root)
        dynamic = ensure_dynamic_geometry(graph)
        if dynamic.get("ledger_version") != DYNAMIC_GEOMETRY_SPLIT_LEDGER_VERSION:
            raise CLIError("normalize-artifact-weights requires artifact-weight split mode")
        artifact_nodes = [node for node in graph.get("nodes", []) if node.get("kind") in ARTIFACT_KINDS]
        total_weight = round(sum(artifact_weight(node) for node in artifact_nodes), 9)
        if total_weight <= BUDGET_EPSILON:
            for node in artifact_nodes:
                node["weight"] = 0.0
        else:
            for node in artifact_nodes:
                node["weight"] = round(artifact_weight(node) / total_weight, 9)
        dynamic["last_artifact_weight_normalization_at"] = now_iso()
        dynamic["last_artifact_weight_normalization_by"] = args.agent or DEFAULT_AGENT
        save_graph(basin_root, graph)
        rebuild_index(basin_root, graph)
        rebuild_fingerprint(basin_root, graph)

    transaction(basin_root, "normalize-artifact-weights", mutate, locker_identity=args.agent or DEFAULT_AGENT)
    print_next_step_hints(basin_root, include_iteration_hint=True)
    return 0


def transfer_budget(args: argparse.Namespace) -> int:
    basin_root = Path(args.basin).resolve()
    amount = float(args.amount)
    if amount <= 0:
        raise CLIError("transferred budget must be greater than zero")

    def mutate() -> None:
        graph = load_graph(basin_root)
        dynamic = ensure_dynamic_geometry(graph)
        source_node = get_node(graph, args.source)
        target_node = get_node(graph, args.target)
        ledger_version = dynamic.get("ledger_version", DYNAMIC_GEOMETRY_LEDGER_VERSION)
        if ledger_version not in {
            DYNAMIC_GEOMETRY_LEDGER_VERSION,
            DYNAMIC_GEOMETRY_SPLIT_LEDGER_VERSION,
        }:
            raise CLIError(f"transfer-budget is not supported for ledger mode: {ledger_version}")
        if source_node.get("kind") != "basin" or target_node.get("kind") != "basin":
            raise CLIError("transfer-budget only supports basin-to-basin root-child transfers")
        source_is_root = source_node.get("path") == "."
        target_is_root = target_node.get("path") == "."
        if source_is_root == target_is_root:
            raise CLIError("transfer-budget requires exactly one root basin endpoint and one child basin endpoint")
        child_node = target_node if source_is_root else source_node
        root_node = source_node if source_is_root else target_node
        edge = child_refines_edge(graph, child_node["id"], root_node["id"])
        source_budget = node_budget(source_node)
        if source_budget + BUDGET_EPSILON < amount:
            raise CLIError("insufficient source basin budget for transfer")
        set_node_budget(source_node, source_budget - amount)
        set_node_budget(target_node, node_budget(target_node) + amount)
        current_transfer = float(edge.get("current_budget_transfer", 0.0))
        if source_is_root:
            current_transfer += amount
        else:
            if current_transfer + BUDGET_EPSILON < amount:
                raise CLIError("cannot return more budget than is currently transferred along the parent-child edge")
            current_transfer -= amount
        previous_accumulated = round(float(edge.get("accumulated_budget_transfer", 0.0)), 9)
        previous_weight = edge.get("weight")
        edge["current_budget_transfer"] = round(max(current_transfer, 0.0), 9)
        edge["accumulated_budget_transfer"] = round(previous_accumulated + amount, 9)
        edge["transfer_count"] = int(edge.get("transfer_count", 0)) + 1
        if previous_weight is None or abs(float(previous_weight) - previous_accumulated) <= BUDGET_EPSILON:
            edge["weight"] = edge["accumulated_budget_transfer"]
        edge["last_budget_transfer_at"] = now_iso()
        edge["last_budget_transfer_by"] = args.agent or DEFAULT_AGENT
        save_graph(basin_root, graph)
        rebuild_index(basin_root, graph)
        rebuild_fingerprint(basin_root, graph)
        sync_child_basin_ledger_after_transfer(
            basin_root,
            child_node,
            amount=amount,
            inbound_to_child=source_is_root,
            agent=args.agent or DEFAULT_AGENT,
        )

    transaction(basin_root, "transfer-budget", mutate, locker_identity=args.agent or DEFAULT_AGENT)
    print_next_step_hints(basin_root, include_iteration_hint=True)
    return 0


def show_budget(args: argparse.Namespace) -> int:
    basin_root = Path(args.basin).resolve()
    graph = load_graph(basin_root)
    summary = dynamic_geometry_summary(graph)
    if summary is None:
        raise CLIError("show-budget requires a v0.3 basin with dynamic_geometry enabled")

    metadata = graph.get("metadata", {})
    dynamic = metadata.get("dynamic_geometry", {})

    print(f"Basin: {basin_root.name}")
    print(f"Ledger Version: {dynamic.get('ledger_version', DYNAMIC_GEOMETRY_LEDGER_VERSION)}")
    print(f"Reserves Enabled: {str(bool(dynamic.get('reserves_enabled', False))).lower()}")
    print()
    print("Budget Summary:")
    print(f"  Initial Budget: {summary['initial_budget']}")
    print(f"  Root Basin: {summary['current_root_budget']}")
    if split_artifact_weight_mode(graph):
        print(f"  Artifact Weights: {summary.get('artifact_weight_total', 0.0)}")
    else:
        print(f"  Artifact Allocations: {summary['artifact_budget_total']}")
        artifact_rows = [
            node
            for node in graph.get("nodes", [])
            if node.get("kind") in ARTIFACT_KINDS and abs(node_budget(node)) > BUDGET_EPSILON
        ]
        if artifact_rows:
            for node in sorted(artifact_rows, key=lambda item: item.get("id", "")):
                print(f"    - {node['id']}: {round(node_budget(node), 9)}")
        else:
            print("    - none")
    print(f"Child Basins: {summary['child_basin_budget_total']}")
    child_rows = [
        node
        for node in graph.get("nodes", [])
        if node.get("kind") == "basin" and node.get("path") != "." and abs(node_budget(node)) > BUDGET_EPSILON
    ]
    if child_rows:
        for node in sorted(child_rows, key=lambda item: item.get("id", "")):
            print(f"    - {node['id']}: {round(node_budget(node), 9)}")
    else:
        print("    - none")

    tracked_total = float(summary["tracked_total"])
    initial_budget = summary["initial_budget"]
    if initial_budget is None:
        print(f"Total Tracked: {tracked_total}")
    else:
        conserved = abs(float(initial_budget) - tracked_total) <= BUDGET_EPSILON
        print(f"Total Tracked: {tracked_total} {'✓' if conserved else '!'} ({'conserved' if conserved else 'not conserved'})")

    if split_artifact_weight_mode(graph):
        print()
        print("Artifact Weight Surface:")
        rows = artifact_weight_rows(graph)
        if not rows:
            print("  - none")
        else:
            for row in rows:
                if row["has_weight"]:
                    line = f"  - {row['id']}: weight={row['weight']}"
                else:
                    line = f"  - {row['id']}: weight=<missing>"
                if row["last_weight_update_at"]:
                    line += f", updated={row['last_weight_update_at']}"
                print(line)

    print()
    print("Edge Transfers:")
    print("  legend: weight = edge-local budget trace when present")
    rows = edge_budget_transfer_rows(graph)
    if not rows:
        print("  - none")
        return 0
    for row in rows:
        line = (
            f"  [{row['source']}] -> [{row['target']}]: "
            f"current={row['current_budget_transfer']}, "
            f"accumulated={row['accumulated_budget_transfer']}, "
            f"count={row['transfer_count']}"
        )
        if row["weight"] is not None:
            line += f", weight={row['weight']}"
            if abs(float(row["weight"]) - float(row["accumulated_budget_transfer"])) > BUDGET_EPSILON:
                line += " (diverged)"
        print(line)
    return 0


def add_artifact(args: argparse.Namespace) -> int:
    basin_root = Path(args.basin).resolve()
    kind = args.kind
    if kind not in ARTIFACT_KINDS:
        raise CLIError(f"unsupported artifact kind: {kind}")
    slug = slugify(args.slug)
    agent = args.agent or DEFAULT_AGENT
    reject_redundant_agent_in_slug(kind, slug, agent)
    filename = artifact_filename(kind, slug, agent if kind != "artifact" else None)
    rel_path = f"artifact-space/{filename}"
    file_path = basin_root / rel_path
    node_id = graph_node_id_for_file(kind, rel_path)

    def mutate() -> None:
        graph = load_graph(basin_root)
        node = {
            "id": node_id,
            "kind": kind,
            "path": rel_path,
            "status": "recorded",
            "agent": agent,
            "date": time.strftime("%Y-%m-%d"),
        }
        if split_artifact_weight_mode(graph):
            node["weight"] = 0.0
        add_node(
            graph,
            node,
        )
        if args.depends_on:
            for target in args.depends_on:
                target_node = get_node(graph, target)
                target_path = target_node.get("path")
                if not target_path or not graph_node_path_to_abs(basin_root, target_path).exists():
                    raise CLIError(f"depends-on target has no existing file on disk: {target}")
                add_edge(graph, {"source": node_id, "target": target, "type": "depends-on"})
        if args.scaffold and not file_path.exists():
            atomic_write_text(file_path, scaffold_artifact_content(kind, slug, agent, args.depends_on or []))
        save_graph(basin_root, graph)
        rebuild_index(basin_root, graph)
        rebuild_fingerprint(basin_root, graph)

    transaction(basin_root, "add-artifact", mutate, locker_identity=agent)
    print(node_id)
    print_next_step_hints(basin_root, include_iteration_hint=True)
    return 0


def add_sidecar(args: argparse.Namespace) -> int:
    basin_root = Path(args.basin).resolve()
    source_basin = Path(args.source_basin).resolve()
    if not source_basin.exists() or not source_basin.is_dir():
        raise CLIError(f"source basin path does not exist or is not a directory: {args.source_basin}")
    source_basin_path = project_relative_path(source_basin)
    slug = slugify(args.slug)
    if not slug.startswith("sidecar-"):
        slug = f"sidecar-{slug}"
    agent = args.agent or DEFAULT_AGENT
    kind = "artifact"
    filename = artifact_filename(kind, slug, None)
    rel_path = f"artifact-space/{filename}"
    file_path = basin_root / rel_path
    node_id = graph_node_id_for_file(kind, rel_path)
    user_question = args.question.strip()
    if not user_question:
        raise CLIError("sidecar question must not be empty")

    def mutate() -> None:
        graph = load_graph(basin_root)
        node = {
            "id": node_id,
            "kind": kind,
            "path": rel_path,
            "status": "recorded",
            "agent": agent,
            "date": time.strftime("%Y-%m-%d"),
            "artifact_subtype": "sidecar",
            "source_basin": source_basin_path,
        }
        if split_artifact_weight_mode(graph):
            node["weight"] = 0.0
        add_node(graph, node)
        if args.depends_on:
            for target in args.depends_on:
                target_node = get_node(graph, target)
                target_path = target_node.get("path")
                if not target_path or not graph_node_path_to_abs(basin_root, target_path).exists():
                    raise CLIError(f"depends-on target has no existing file on disk: {target}")
                add_edge(graph, {"source": node_id, "target": target, "type": "depends-on"})
        if not file_path.exists():
            atomic_write_text(
                file_path,
                scaffold_sidecar_content(
                    slug=slug,
                    agent=agent,
                    source_basin_path=source_basin_path,
                    user_question=user_question,
                    depends_on=args.depends_on or [],
                ),
            )
        save_graph(basin_root, graph)
        rebuild_index(basin_root, graph)
        rebuild_fingerprint(basin_root, graph)

    transaction(basin_root, "add-sidecar", mutate, locker_identity=agent)
    print(node_id)
    print_next_step_hints(basin_root, include_iteration_hint=True)
    return 0


def relate(args: argparse.Namespace) -> int:
    basin_root = Path(args.basin).resolve()

    def mutate() -> None:
        graph = load_graph(basin_root)
        get_node(graph, args.source)
        get_node(graph, args.target)
        edge = {"source": args.source, "target": args.target, "type": args.type}
        if args.weight is not None:
            edge["weight"] = args.weight
        if args.polarity:
            edge["polarity"] = args.polarity
        add_edge(graph, edge)
        save_graph(basin_root, graph)
        rebuild_index(basin_root, graph)
        rebuild_fingerprint(basin_root, graph)

    transaction(basin_root, "relate", mutate, locker_identity=args.agent or DEFAULT_AGENT)
    print_next_step_hints(basin_root, include_iteration_hint=True)
    return 0


def add_refinement(args: argparse.Namespace) -> int:
    parent_root = Path(args.basin).resolve()
    child_name = args.name
    child_root = parent_root / "refinements" / child_name
    title = args.title or child_name
    agent = args.agent or DEFAULT_AGENT

    def mutate() -> None:
        if child_root.exists() and any(child_root.iterdir()):
            raise CLIError(f"refinement basin already exists and is not empty: {child_root}")
        parent_graph = load_graph(parent_root)
        parent_version = str(parent_graph.get("version", DEFAULT_SCHEMA_VERSION))
        requested_regime = args.regime or "inherit"
        child_version = parent_version if requested_regime == "inherit" else requested_regime
        exception_reason = args.regime_exception_reason
        if parent_version == "0.3" and child_version == "0.1":
            if not exception_reason:
                raise CLIError(
                    "creating a 0.1 child under a 0.3 parent requires --regime-exception-reason"
                )
        elif exception_reason:
            raise CLIError(
                "--regime-exception-reason is only valid when creating a 0.1 child under a 0.3 parent"
            )
        selection_mode = "inherit" if requested_regime == "inherit" else "explicit"
        regime_trace = refinement_regime_trace(
            parent_regime=parent_version,
            child_regime=child_version,
            selection_mode=selection_mode,
            exception_reason=exception_reason,
        )
        (child_root / "artifact-space").mkdir(parents=True, exist_ok=True)
        atomic_write_text(child_root / "README.md", default_readme(child_root, title=title))
        atomic_write_text(child_root / "bootstrap-a1.md", default_bootstrap(child_root, title=title))
        atomic_write_text(child_root / "iteration-1.md", default_iteration())
        child_graph = default_graph(child_root, title=title)
        seed_graph_regime(child_graph, child_version)
        child_graph.setdefault("metadata", {})["refinement_regime_trace"] = regime_trace
        save_graph(child_root, child_graph)
        rebuild_index(child_root, child_graph)
        child_fp = default_fingerprint(child_root, title=title)
        child_fp["depends_on"].insert(0, "../../basin-fingerprint.json")
        child_fp["regime_trace"] = regime_trace
        atomic_write_json(child_root / FINGERPRINT_FILENAME, child_fp)
        rebuild_fingerprint(child_root, child_graph)

        graph = parent_graph
        child_node_id = f"basin:{child_name}"
        add_node(
            graph,
            {
                "id": child_node_id,
                "kind": "basin",
                "path": f"refinements/{child_name}/",
                "status": "in-use",
                "agent": agent,
                "date": time.strftime("%Y-%m-%d"),
            },
        )
        root_id = f"basin:{parent_root.name}"
        add_edge(graph, {"source": child_node_id, "target": root_id, "type": "refines", "weight": 1.0})
        if graph.get("version") == "0.3":
            get_node(graph, child_node_id)["budget"] = 0.0
            refines_edge = child_refines_edge(graph, child_node_id, root_id)
            refines_edge["current_budget_transfer"] = 0.0
            refines_edge["accumulated_budget_transfer"] = 0.0
            refines_edge["transfer_count"] = 0
            refines_edge["weight"] = 0.0
        save_graph(parent_root, graph)
        rebuild_index(parent_root, graph)
        rebuild_fingerprint(parent_root, graph)

    transaction(parent_root, "add-refinement", mutate, locker_identity=agent)
    print(str(child_root))
    print_next_step_hints(parent_root, include_iteration_hint=True)
    return 0


def add_iteration(args: argparse.Namespace) -> int:
    basin_root = Path(args.basin).resolve()
    summary = args.summary.strip()
    if not summary:
        raise CLIError("iteration summary must not be empty")
    outputs = [normalize_iteration_output(basin_root, output) for output in (args.output or [])]

    def mutate() -> None:
        graph = load_graph(basin_root)
        iteration_number = next_iteration_number(basin_root)
        iteration_path = basin_root / f"iteration-{iteration_number}.md"
        atomic_write_text(iteration_path, build_iteration_content(iteration_number, summary, outputs))
        rebuild_index(basin_root, graph)
        rebuild_fingerprint(basin_root, graph)

    transaction(basin_root, "add-iteration", mutate, locker_identity=args.agent or DEFAULT_AGENT)
    print_next_step_hints(basin_root)
    return 0


def rebuild_index_cmd(args: argparse.Namespace) -> int:
    basin_root = Path(args.basin).resolve()

    def mutate() -> None:
        graph = load_graph(basin_root)
        rebuild_index(basin_root, graph)

    transaction(basin_root, "rebuild-index", mutate, locker_identity=args.agent or DEFAULT_AGENT)
    print_next_step_hints(basin_root, include_iteration_hint=True)
    return 0


def rebuild_fingerprint_cmd(args: argparse.Namespace) -> int:
    basin_root = Path(args.basin).resolve()

    def mutate() -> None:
        graph = load_graph(basin_root)
        rebuild_fingerprint(basin_root, graph)

    transaction(basin_root, "rebuild-fingerprint", mutate, locker_identity=args.agent or DEFAULT_AGENT)
    print_next_step_hints(basin_root, include_iteration_hint=True)
    return 0


def validate_structure(args: argparse.Namespace) -> int:
    basin_root = Path(args.basin).resolve()
    graph = load_graph(basin_root)
    errors = validate_graph(graph, basin_root)
    warnings: list[str] = []
    manual_warning = detect_manual_graph_edit(basin_root)
    if manual_warning:
        warnings.append(f"warning: {manual_warning}")

    if args.validate_all:
        result = subprocess.run(
            [sys.executable, str(PROTOCOL_LINT_PATH), str(basin_root)],
            capture_output=True,
            text=True,
            check=False,
        )
        print("== protocol_lint ==")
        print(result.stdout.strip())
        if result.stderr.strip():
            print(result.stderr.strip(), file=sys.stderr)
        if result.returncode != 0:
            errors.append("protocol_lint reported findings")

    for warning in warnings:
        print(warning)
    if errors:
        for finding in errors:
            print(finding)
        return 1
    print("No rc-basins-cli structure findings.")
    return 0


def unlock_cmd(args: argparse.Namespace) -> int:
    basin_root = Path(args.basin).resolve()
    payload = unlock_basin(basin_root, force=args.force)
    print(json.dumps(payload, indent=2))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="rc-basins-cli",
        description=(
            "Graph-authoritative structural CLI for large basin families. "
            "Use this tool to create basins, register artifacts and relations, "
            "rebuild support surfaces, and validate structural coherence while "
            "leaving semantic content in markdown."
        ),
        epilog=(
            "Typical flow:\n"
            "  1. rc-basins-cli create-basin PATH --title TITLE\n"
            "  2. rc-basins-cli add-artifact PATH proposal SLUG --agent AGENT --scaffold\n"
            "  3. rc-basins-cli add-artifact PATH validation SLUG --agent AGENT --depends-on NODE --scaffold\n"
            "  4. rc-basins-cli add-iteration PATH \"what changed\"\n"
            "  5. rc-basins-cli rebuild-index PATH\n"
            "  6. rc-basins-cli validate-structure PATH --validate-all\n\n"
            "V0.2 entry:\n"
            "  - rc-basins-cli upgrade-basin PATH --to 0.2\n"
            "  - then confirm schema/capabilities in the basin index or fingerprint\n\n"
            "V0.3 entry:\n"
            "  - rc-basins-cli upgrade-basin PATH --to 0.3\n"
            "  - rc-basins-cli init-budget PATH AMOUNT\n"
            "  - then use transfer-budget / show-budget, and choose either:\n"
            "    - first slice: allocate-budget\n"
            "    - split mode: adopt-artifact-weight-split + set-artifact-weight\n\n"
            "Docs:\n"
            f"  - Stable CLI spec: {RC_BASINS_SPEC_PATH}\n"
            f"  - V0.2 shaping spec: {RC_BASINS_V02_SPEC_PATH}\n"
            f"  - V0.3 shaping spec: {RC_BASINS_V03_SPEC_PATH}\n"
            f"  - Live implementation basin: {RC_BASINS_IMPL_BASIN_PATH}\n"
            f"  - Protocol startup guide: {V3_START_GUIDE_PATH}"
        ),
        formatter_class=argparse.RawTextHelpFormatter,
    )
    sub = parser.add_subparsers(dest="command", required=True)

    create = sub.add_parser(
        "create-basin",
        help="create a new basin root with graph, fingerprint, README, bootstrap, and index surfaces",
        description="Create a new basin root and initialize its structural support surfaces.",
        epilog=(
            "See also:\n"
            f"  - {RC_BASINS_SPEC_PATH}\n"
            f"  - {V3_START_GUIDE_PATH}"
        ),
        formatter_class=argparse.RawTextHelpFormatter,
    )
    create.add_argument("path", help="filesystem path for the new basin root")
    create.add_argument("--title", help="human-readable basin title; defaults to the directory name")
    create.add_argument("--parent", help="optional parent basin root to register this basin under")
    create.add_argument("--agent", default=DEFAULT_AGENT, help="agent identity to record on the structural mutation")
    create.set_defaults(func=create_basin)

    initg = sub.add_parser(
        "init-graph",
        help="bootstrap a graph registry for an existing basin family",
        description="Create `artifact-space/graph.json` for a pre-existing basin and optionally rebuild support surfaces.",
    )
    initg.add_argument("basin", help="existing basin root that should gain a graph registry; refuses to proceed if artifact-like files are outside `artifact-space/`")
    initg.add_argument("--agent", default=DEFAULT_AGENT, help="agent identity to record on the structural mutation")
    initg.add_argument("--force", action="store_true", help="replace an existing graph registry if one is already present")
    initg.add_argument("--rebuild-support", action="store_true", help="also rebuild index and fingerprint from the new graph state")
    initg.set_defaults(func=init_graph)

    add = sub.add_parser(
        "add-artifact",
        help="register a proposal, implementation, validation, interpretation, or generic artifact node",
        description="Create a markdown artifact file, add it to the graph, and rebuild basin support surfaces.",
        epilog=(
            "See also:\n"
            f"  - {RC_BASINS_SPEC_PATH}\n"
            f"  - {RC_BASINS_IMPL_BASIN_PATH}"
        ),
        formatter_class=argparse.RawTextHelpFormatter,
    )
    add.add_argument("basin", help="basin root that owns the artifact")
    add.add_argument("kind", help="artifact kind: proposal, implementation, validation, interpretation, or artifact")
    add.add_argument("slug", help="artifact slug used in the filename and graph node id")
    add.add_argument("--agent", default=DEFAULT_AGENT, help="agent identity to embed in the scaffold header and graph node")
    add.add_argument("--depends-on", nargs="*", default=[], help="one or more existing node ids or artifact-relative references")
    add.add_argument("--scaffold", action="store_true", help="create a template-backed markdown file instead of an empty stub")
    add.set_defaults(func=add_artifact)

    sidecar = sub.add_parser(
        "add-sidecar",
        help="create a graph-registered LGRC-style sidecar scaffold artifact",
        description=(
            "Create a read-only sidecar scaffold as an `artifact:` node. "
            "The scaffold records a source basin and concrete user question, "
            "but leaves semantic event selection, LGRC-style roles, and phenomenology rationales manual."
        ),
        epilog=(
            "Prototype command in a basin-local copied CLI. "
            "It scaffolds shape only and does not generate semantic conclusions, "
            "infer LGRC roles, run PyGRC, visualize, route, rank, or replace authority surfaces."
        ),
        formatter_class=argparse.RawTextHelpFormatter,
    )
    sidecar.add_argument("basin", help="basin root that owns the sidecar artifact")
    sidecar.add_argument("slug", help="sidecar artifact slug; 'sidecar-' is added if omitted")
    sidecar.add_argument("--source-basin", required=True, help="project-local source basin being replayed")
    sidecar.add_argument("--question", required=True, help="concrete user question the sidecar answers")
    sidecar.add_argument("--agent", default=DEFAULT_AGENT, help="agent identity to embed in the scaffold header and graph node")
    sidecar.add_argument("--depends-on", nargs="*", default=[], help="one or more existing local node ids to link with depends-on edges")
    sidecar.set_defaults(func=add_sidecar)

    init_budget_p = sub.add_parser(
        "init-budget",
        help="initialize the local root budget for a v0.3 basin",
        description="Set the first-slice initial budget on the local root basin node and dynamic-geometry metadata.",
        epilog=(
            "This command is one-time initialization for the local conservation ledger.\n"
            "Use it only after upgrading the basin to 0.3.\n\n"
            "See also:\n"
            f"  - {RC_BASINS_V03_SPEC_PATH}"
        ),
        formatter_class=argparse.RawTextHelpFormatter,
    )
    init_budget_p.add_argument("basin", help="v0.3 basin root that owns the local budget ledger")
    init_budget_p.add_argument("amount", type=float, help="non-negative initial budget for the local root basin")
    init_budget_p.add_argument("--agent", default=DEFAULT_AGENT, help="agent identity to record on the structural mutation")
    init_budget_p.set_defaults(func=init_budget)

    adopt_split_p = sub.add_parser(
        "adopt-artifact-weight-split",
        help="switch a v0.3 basin into the basin-budget / artifact-weight split mode",
        description="Adopt the bounded artifact-weight split ledger mode for a v0.3 basin while preserving basin-local budget conservation on basin nodes only.",
        epilog=(
            "This command does not widen governance. It only switches the local ledger mode.\n"
            "Artifact node budgets must already be zero.\n\n"
            "See also:\n"
            f"  - {RC_BASINS_V03_SPEC_PATH}"
        ),
        formatter_class=argparse.RawTextHelpFormatter,
    )
    adopt_split_p.add_argument("basin", help="v0.3 basin root that should use artifact weights instead of artifact budgets")
    adopt_split_p.add_argument("--agent", default=DEFAULT_AGENT, help="agent identity to record on the structural mutation")
    adopt_split_p.set_defaults(func=adopt_artifact_weight_split)

    allocate_budget_p = sub.add_parser(
        "allocate-budget",
        help="allocate part of the local root budget onto an artifact node",
        description="Decrease the local root basin budget and increase the selected artifact node budget within the first-slice local conservation model.",
        epilog=(
            "This command only supports local artifact nodes in the current basin.\n"
            "Use it only after upgrading the basin to 0.3 and initializing a root budget.\n\n"
            "See also:\n"
            f"  - {RC_BASINS_V03_SPEC_PATH}"
        ),
        formatter_class=argparse.RawTextHelpFormatter,
    )
    allocate_budget_p.add_argument("basin", help="v0.3 basin root that owns the local budget ledger")
    allocate_budget_p.add_argument("node", help="artifact node id that should receive budget")
    allocate_budget_p.add_argument("amount", type=float, help="positive amount to allocate from the root basin budget")
    allocate_budget_p.add_argument("--agent", default=DEFAULT_AGENT, help="agent identity to record on the structural mutation")
    allocate_budget_p.set_defaults(func=allocate_budget)

    set_artifact_weight_p = sub.add_parser(
        "set-artifact-weight",
        help="set a basin-local artifact weight in artifact-weight split mode",
        description="Set a non-negative local exploratory guidance weight on one artifact node. This is basin-local ordering guidance, not truth, merit, consensus, or cross-basin value.",
        epilog=(
            "Use this only after switching the basin into artifact-weight split mode.\n\n"
            "See also:\n"
            f"  - {RC_BASINS_V03_SPEC_PATH}"
        ),
        formatter_class=argparse.RawTextHelpFormatter,
    )
    set_artifact_weight_p.add_argument("basin", help="v0.3 basin root that owns the local artifact weight surface")
    set_artifact_weight_p.add_argument("node", help="artifact node id whose local weight should be set")
    set_artifact_weight_p.add_argument("amount", type=float, help="non-negative local artifact weight")
    set_artifact_weight_p.add_argument("--agent", default=DEFAULT_AGENT, help="agent identity to record on the structural mutation")
    set_artifact_weight_p.set_defaults(func=set_artifact_weight_cmd)

    normalize_artifact_weights_p = sub.add_parser(
        "normalize-artifact-weights",
        help="normalize current artifact weights into a partition view in artifact-weight split mode",
        description="Normalize the current non-negative local artifact weights proportionally. If every weight is zero, normalization leaves them all at zero.",
        epilog=(
            "This is an explicit local CLI operation. It does not introduce a separate closure state.\n\n"
            "See also:\n"
            f"  - {RC_BASINS_V03_SPEC_PATH}"
        ),
        formatter_class=argparse.RawTextHelpFormatter,
    )
    normalize_artifact_weights_p.add_argument("basin", help="v0.3 basin root whose artifact weights should be normalized")
    normalize_artifact_weights_p.add_argument("--agent", default=DEFAULT_AGENT, help="agent identity to record on the structural mutation")
    normalize_artifact_weights_p.set_defaults(func=normalize_artifact_weights)

    transfer_budget_p = sub.add_parser(
        "transfer-budget",
        help="transfer budget between the local root basin node and one child basin node",
        description="Move budget across a parent-child basin relation, updating parent transfer history and, when the child basin is itself v0.3, synchronizing the child's local ledger by seeding or adjusting its root-balance state.",
        epilog=(
            "The first slice allows only local root <-> child basin transfers.\n"
            "Sibling transfer and reserves remain out of scope.\n"
            "Child-ledger sync is bounded by child root balance on pull; it does not drain descendants implicitly.\n\n"
            "See also:\n"
            f"  - {RC_BASINS_V03_SPEC_PATH}"
        ),
        formatter_class=argparse.RawTextHelpFormatter,
    )
    transfer_budget_p.add_argument("basin", help="v0.3 basin root that owns the local budget ledger")
    transfer_budget_p.add_argument("source", help="source basin node id; must be the root basin or one child basin node")
    transfer_budget_p.add_argument("target", help="target basin node id; must be the root basin or one child basin node")
    transfer_budget_p.add_argument("amount", type=float, help="positive amount to transfer")
    transfer_budget_p.add_argument("--agent", default=DEFAULT_AGENT, help="agent identity to record on the structural mutation")
    transfer_budget_p.set_defaults(func=transfer_budget)

    show_budget_p = sub.add_parser(
        "show-budget",
        help="show the current local budget ledger state for a v0.3 basin",
        description="Display the current local dynamic-geometry state: root budget, artifact allocations, child basin balances, conservation status, and edge transfer history, including weight as an edge-local budget trace when present.",
        epilog=(
            "This is a read-only operator surface for the current v0.3 slice.\n"
            "It does not mutate the basin.\n"
            "In artifact-weight split mode it also shows the basin-local artifact weight surface.\n"
            "When shown, edge `weight` should be read as an edge-local budget trace,\n"
            "not as score, merit, ranking, or reinforcement policy.\n\n"
            "See also:\n"
            f"  - {RC_BASINS_V03_SPEC_PATH}"
        ),
        formatter_class=argparse.RawTextHelpFormatter,
    )
    show_budget_p.add_argument("basin", help="v0.3 basin root that owns the local budget ledger")
    show_budget_p.set_defaults(func=show_budget)

    relate_p = sub.add_parser(
        "relate",
        help="add an explicit structural edge between two existing nodes",
        description="Add a graph edge between two existing nodes and rebuild the owning basin support surfaces.",
    )
    relate_p.add_argument("basin", help="basin root that owns the graph registry")
    relate_p.add_argument("source", help="source node id")
    relate_p.add_argument("target", help="target node id")
    relate_p.add_argument("--type", required=True, help="edge type such as validates, responds-to, depends-on, or refines")
    relate_p.add_argument("--weight", type=float, help="optional structural edge weight")
    relate_p.add_argument("--polarity", help="optional polarity marker, for example positive or contradicts")
    relate_p.add_argument("--agent", default=DEFAULT_AGENT, help="agent identity to record on the structural mutation")
    relate_p.set_defaults(func=relate)

    refine = sub.add_parser(
        "add-refinement",
        help="create and register a child refinement basin under a parent basin family",
        description="Create a child basin under `PARENT/refinements/`, register it in the parent graph, and rebuild the parent support surfaces.",
        epilog=(
            "This command creates a child below the parent basin, not a sibling beside it.\n"
            "Resulting path shape:\n"
            "  PARENT/refinements/CHILD/\n\n"
            "See also:\n"
            f"  - {V3_START_GUIDE_PATH}\n"
            "  - protocols/V3-to-V4-Transition.md"
        ),
        formatter_class=argparse.RawTextHelpFormatter,
    )
    refine.add_argument("basin", help="parent basin root")
    refine.add_argument("name", help="directory name for the child refinement basin")
    refine.add_argument("--title", help="human-readable title for the child basin")
    refine.add_argument("--agent", default=DEFAULT_AGENT, help="agent identity to record on the structural mutation")
    refine.add_argument(
        "--regime",
        choices=REFINEMENT_REGIME_CHOICES,
        default="inherit",
        help="child structural regime: inherit parent regime by default; explicit 0.1 under a 0.3 parent requires an exception reason",
    )
    refine.add_argument(
        "--regime-exception-reason",
        choices=REFINEMENT_V03_EXCEPTION_REASONS,
        help="structured reason for creating a 0.1 child under a 0.3 parent",
    )
    refine.set_defaults(func=add_refinement)

    add_iteration_p = sub.add_parser(
        "add-iteration",
        help="create the next root-level iteration note for a basin",
        description="Create the next `iteration-N.md` at the basin root, then rebuild the basin index and fingerprint.",
        epilog=(
            "This command writes only to the basin root.\n"
            "Iterations do not belong in `artifact-space/`.\n\n"
            "See also:\n"
            f"  - {V3_START_GUIDE_PATH}\n"
            f"  - {RC_BASINS_SPEC_PATH}"
        ),
        formatter_class=argparse.RawTextHelpFormatter,
    )
    add_iteration_p.add_argument("basin", help="basin root that owns the iteration note")
    add_iteration_p.add_argument("summary", help="short summary of what changed in this iteration")
    add_iteration_p.add_argument("--output", action="append", default=[], help="optional existing output path; accepts basin-relative, cwd-relative, or absolute paths and records them relative to the basin root")
    add_iteration_p.add_argument("--agent", default=DEFAULT_AGENT, help="agent identity to record on the structural mutation")
    add_iteration_p.set_defaults(func=add_iteration)

    rebuild_index_p = sub.add_parser(
        "rebuild-index",
        help="rebuild `artifact-space/index.md` from graph state",
        description="Regenerate the local index from the graph-authoritative registry.",
    )
    rebuild_index_p.add_argument("basin", help="basin root to rebuild")
    rebuild_index_p.add_argument("--agent", default=DEFAULT_AGENT, help="agent identity to record on the structural mutation")
    rebuild_index_p.set_defaults(func=rebuild_index_cmd)

    rebuild_fp_p = sub.add_parser(
        "rebuild-fingerprint",
        help="rebuild `basin-fingerprint.json` from graph state and current files",
        description="Regenerate the basin fingerprint from graph state, artifact counts, and iteration files.",
    )
    rebuild_fp_p.add_argument("basin", help="basin root to rebuild")
    rebuild_fp_p.add_argument("--agent", default=DEFAULT_AGENT, help="agent identity to record on the structural mutation")
    rebuild_fp_p.set_defaults(func=rebuild_fingerprint_cmd)

    upgrade_p = sub.add_parser(
        "upgrade-basin",
        help="upgrade a basin family to a newer declared structural regime",
        description="Upgrade basin-owned graph metadata to a newer supported schema version and rebuild support surfaces.",
        epilog=(
            "See also:\n"
            f"  - {RC_BASINS_SPEC_PATH}\n"
            f"  - {RC_BASINS_V02_SPEC_PATH}\n"
            f"  - {RC_BASINS_V03_SPEC_PATH}\n"
            f"  - {RC_BASINS_IMPL_BASIN_PATH}"
        ),
        formatter_class=argparse.RawTextHelpFormatter,
    )
    upgrade_p.add_argument("basin", help="basin root to upgrade")
    upgrade_p.add_argument("--to", required=True, choices=["0.2", "0.3"], help="target schema version")
    upgrade_p.add_argument("--agent", default=DEFAULT_AGENT, help="agent identity to record on the structural mutation")
    upgrade_p.set_defaults(func=upgrade_basin)

    validate_p = sub.add_parser(
        "validate-structure",
        help="check graph coherence and optionally aggregate protocol lint output",
        description="Validate the graph registry, referenced paths, misplaced artifact files, and optional protocol-level lint status for a basin family.",
        epilog=(
            "See also:\n"
            f"  - {RC_BASINS_SPEC_PATH}\n"
            f"  - {RC_BASINS_V02_SPEC_PATH}\n"
            f"  - {RC_BASINS_V03_SPEC_PATH}\n"
            "  - implementation/src/protocol_lint.py"
        ),
        formatter_class=argparse.RawTextHelpFormatter,
    )
    validate_p.add_argument("basin", help="basin root to validate")
    validate_p.add_argument("--validate-all", action="store_true", help="also run `protocol_lint.py` and aggregate the result")
    validate_p.set_defaults(func=validate_structure)

    unlock_p = sub.add_parser(
        "unlock",
        help="remove a basin-family structure lock explicitly",
        description="Inspect and explicitly remove an existing `.rc-basins.lock` file for a basin family.",
    )
    unlock_p.add_argument("basin", help="basin root that owns the lock")
    unlock_p.add_argument("--force", action="store_true", help="required to actually remove the lock")
    unlock_p.set_defaults(func=unlock_cmd)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except CLIError as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
