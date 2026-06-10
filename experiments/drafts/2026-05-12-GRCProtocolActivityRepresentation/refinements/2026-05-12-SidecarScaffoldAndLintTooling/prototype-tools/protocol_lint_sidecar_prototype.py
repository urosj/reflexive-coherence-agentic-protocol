#!/usr/bin/env python3
"""V1/V2 protocol lint runner for implementation-local basins."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable


RULE_ORDER = [
    "R1_FILENAME_INTEGRITY",
    "R2_REFERENCED_FILE_EXISTENCE",
    "R3_FINGERPRINT_RECONCILIATION",
    "R4_FINGERPRINT_JSON_MINIMAL",
    "R5_REQUIRED_SECTION_PRESENCE",
    "R6_RESPONSE_MAINTENANCE_BASICS",
    "R7_WEAK_CHAIN_DETECTION",
    "R8_IMPLEMENTATION_RECONCILIATION",
    "R9_STRUCTURAL_COVERAGE",
    "R10_SURFACE_RECONCILIATION",
    "R11_NESTED_BASIN_CONSISTENCY",
    "R12_PH3_EVIDENCE_STATE",
    "R13_ITERATION_DISCIPLINE",
    "R14_SIDECAR_SHAPE",
]

ASPECTS = {"proposal", "implementation", "validation", "interpretation", "artifact"}
GRAPH_EDGE_TYPES = {
    "depends-on",
    "responds-to",
    "implements",
    "validates",
    "interprets",
    "refines",
    "supports",
    "contradicts",
}
CHAIN_FILENAME_RE = re.compile(
    r"^(proposal|implementation|validation|interpretation|artifact)-"
    r"[a-z0-9]+(?:-[a-z0-9]+)*-[a-z0-9]+(?:-[a-z0-9]+)*\.md$"
)
KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

FINGERPRINT_REQUIRED_KEYS = {
    "artifact",
    "depends_on",
    "purpose",
    "counts",
    "directional_summary",
    "validation_state",
}
FINGERPRINT_OPTIONAL_EXPECTED_KEYS = {
    "active_identities",
    "active_tension_basins",
    "resolved_concerns",
    "simple_reasoning_entries",
}
REFINEMENT_V03_EXCEPTION_REASONS = {
    "semantic-narrowing-only",
    "temporary-design-scratchpad",
    "historical-record-only",
    "non-ledger-sidecar",
}
LIGHTWEIGHT_VALIDATION_MESSAGE = "validation uses lightweight-valid form (accepted but abbreviated)"
CHAIN_ASPECT_ORDER = {
    "proposal": 0,
    "implementation": 1,
    "validation": 2,
    "interpretation": 3,
}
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
SIDECAR_COMPARISON_TERMS = [
    "graph.json",
    "show-budget",
    "artifact weight",
    "interpretation artifact",
]
SIDECAR_BDD_TERMS = [
    "long-gap re-entry",
    "implementation drift recovery",
    "handoff coordination cost",
    "anti-ranking drift control",
    "lgrc boundary audit",
    "show-budget wins control",
]


@dataclass(frozen=True)
class Finding:
    severity: str
    rule_id: str
    file: str
    message: str
    suggested_action: str


@dataclass(frozen=True)
class ChainArtifact:
    path: Path
    aspect: str
    agent: str
    depends_on: tuple[Path, ...]


class LintContext:
    def __init__(self, repo_root: Path, basin_path: Path):
        self.repo_root = repo_root.resolve()
        self.basin_path = basin_path.resolve()
        self.readme_path = self.basin_path / "README.md"
        self.artifact_space = self.basin_path / "artifact-space"
        self.graph_path = self.artifact_space / "graph.json"
        self.fingerprint_path = self.basin_path / "basin-fingerprint.json"
        self.index_path = self.artifact_space / "index.md"
        self.iteration_paths = sorted(
            self.basin_path.glob("iteration-*.md"),
            key=lambda p: _iteration_number(p.name),
        )
        self.latest_iteration_path = self.iteration_paths[-1] if self.iteration_paths else None

    def rel(self, path: Path) -> str:
        try:
            return str(path.resolve().relative_to(self.repo_root))
        except ValueError:
            return str(path.resolve())


def _iteration_number(filename: str) -> int:
    match = re.match(r"iteration-(\d+)\.md$", filename)
    if not match:
        return -1
    return int(match.group(1))


def _misplaced_iteration_paths(basin_root: Path) -> list[Path]:
    misplaced: list[Path] = []
    for path in basin_root.rglob("iteration-*.md"):
        if not path.is_file():
            continue
        rel = path.relative_to(basin_root)
        # Descendant refinement basins own their own root-level iterations.
        if rel.parts and rel.parts[0] == "refinements":
            continue
        if path.parent != basin_root:
            misplaced.append(path)
    return sorted(misplaced)


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _read_text_if_exists(path: Path) -> str:
    if not path.exists():
        return ""
    return _read_text(path)


def _is_within(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except ValueError:
        return False


def _extract_backticked_paths(text: str) -> list[str]:
    refs: list[str] = []
    for match in re.finditer(r"`([^`]+)`", text):
        ref = match.group(1).strip()
        if not ref:
            continue
        if ref.startswith("http://") or ref.startswith("https://"):
            continue
        if "*" in ref:
            continue
        refs.append(ref)
    return refs


def _extract_backticked_paths_from_section(text: str, heading: str) -> list[str]:
    lines = text.splitlines()
    in_section = False
    collected: list[str] = []
    for line in lines:
        if line.startswith(heading):
            in_section = True
            continue
        if in_section and line.startswith("## "):
            break
        if not in_section:
            continue
        if "`" not in line:
            continue
        collected.extend(_extract_backticked_paths(line))
    return collected


def _extract_output_paths(iteration_text: str) -> list[str]:
    lines = iteration_text.splitlines()
    in_outputs = False
    outputs: list[str] = []
    for line in lines:
        if line.startswith("## Outputs"):
            in_outputs = True
            continue
        if in_outputs and line.startswith("## "):
            break
        if not in_outputs:
            continue
        match = re.match(r"-\s+`([^`]+)`", line.strip())
        if match:
            outputs.append(match.group(1))
    return outputs


def _load_lintignore(ctx: LintContext) -> set[str]:
    ignore_path = ctx.basin_path / ".lintignore"
    if not ignore_path.exists():
        return set()
    ignored: set[str] = set()
    for line in _read_text(ignore_path).splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        ignored.add(stripped)
    return ignored


def _graph_node_paths(ctx: LintContext) -> set[str]:
    graph, error = _load_json(ctx.graph_path)
    if error or graph is None:
        return set()
    nodes = graph.get("nodes", [])
    if not isinstance(nodes, list):
        return set()
    paths: set[str] = set()
    for node in nodes:
        if not isinstance(node, dict):
            continue
        path = node.get("path")
        if isinstance(path, str):
            paths.add(path.rstrip("/"))
    return paths


def _canonical_root_support_file(path: Path) -> bool:
    name = path.name
    if name in {"README.md", "bootstrap-a1.md", "bootstrap-intent.md", "basin-fingerprint.json", ".lintignore"}:
        return True
    if re.match(r"^iteration-\d+\.md$", name):
        return True
    if re.match(r"^agent-[a-z0-9-]+-identity\.md$", name):
        return True
    return False


def _looks_structurally_relevant_root_markdown(path: Path) -> bool:
    if path.suffix != ".md":
        return False
    if _canonical_root_support_file(path):
        return False
    lowered = path.name.lower()
    markers = (
        "retrospective",
        "phase",
        "summary",
        "complete",
        "completion",
        "transformation",
        "migration",
        "handoff",
        "identity",
        "bootstrap",
    )
    return any(marker in lowered for marker in markers)


def _artifact_inventory(ctx: LintContext) -> dict[str, int]:
    return {
        "proposals": len(list(ctx.artifact_space.glob("proposal-*.md"))),
        "implementations": len(list(ctx.artifact_space.glob("implementation-*.md"))),
        "validations": len(list(ctx.artifact_space.glob("validation-*.md"))),
        "interpretations": len(list(ctx.artifact_space.glob("interpretation-*.md"))),
        "artifacts": len(list(ctx.artifact_space.glob("artifact-*.md"))),
    }


def _total_chain_artifacts(ctx: LintContext) -> int:
    counts = _artifact_inventory(ctx)
    return sum(counts.values())


def _parse_index_current_state_counts(index_text: str) -> dict[str, int]:
    parsed: dict[str, int] = {}
    for line in index_text.splitlines():
        normalized = line.replace("**", "")
        match = re.match(r"^\s*-\s*([^:]+):\s*(\d+)\s*$", normalized)
        if not match:
            continue
        key = match.group(1).strip().lower().replace(" ", "_")
        parsed[key] = int(match.group(2))
    return parsed


def _graph_kind_counts(graph: dict) -> dict[str, int]:
    counts: dict[str, int] = {}
    nodes = graph.get("nodes", [])
    if not isinstance(nodes, list):
        return counts
    for node in nodes:
        if not isinstance(node, dict):
            continue
        kind = node.get("kind")
        if not isinstance(kind, str):
            continue
        key = f"{kind.lower()}_nodes"
        counts[key] = counts.get(key, 0) + 1
    return counts


def _state_phrase_bucket(text: str) -> str:
    lowered = text.lower()
    if any(phrase in lowered for phrase in ("all phases complete", "ready for deployment", "phase 6", "ready for real-world deployment")):
        return "complete"
    if any(
        phrase in lowered
        for phrase in (
            "initial exploration",
            "waiting for human collaboration",
            "waiting for collaboration",
            "first probes ready to run",
            "initializing",
            "pending",
            "not started",
        )
    ):
        return "initial"
    return "other"


def _fingerprint_summary_bucket_details(fingerprint: dict) -> tuple[str, list[str]]:
    blobs: list[str] = []
    sources: list[tuple[str, str]] = []
    directional = fingerprint.get("directional_summary")
    if isinstance(directional, dict):
        for key, value in directional.items():
            if isinstance(value, str):
                blobs.append(value)
                sources.append((f"directional_summary.{key}", value))
    validation_state = fingerprint.get("validation_state")
    if isinstance(validation_state, dict):
        for key, value in validation_state.items():
            if isinstance(value, str):
                blobs.append(value)
                sources.append((f"validation_state.{key}", value))
    status = fingerprint.get("status")
    if isinstance(status, str):
        blobs.append(status)
        sources.append(("status", status))
    phase_status = fingerprint.get("phase_status")
    if isinstance(phase_status, dict):
        for key, value in phase_status.items():
            if isinstance(value, str):
                blobs.append(value)
                sources.append((f"phase_status.{key}", value))

    bucket = _state_phrase_bucket("\n".join(blobs))
    matching_fields = [field for field, value in sources if _state_phrase_bucket(value) == bucket]
    return bucket, matching_fields


def _fingerprint_internal_state_bucket_details(fingerprint: dict) -> dict[str, list[str]]:
    bucket_fields: dict[str, list[str]] = {}
    validation_state = fingerprint.get("validation_state")
    if isinstance(validation_state, dict):
        for key, value in validation_state.items():
            if isinstance(value, str):
                bucket = _state_phrase_bucket(value)
                if bucket != "other":
                    bucket_fields.setdefault(bucket, []).append(f"validation_state.{key}")

    for key in ("active_tensions", "active_tension_basins"):
        items = fingerprint.get(key)
        if not isinstance(items, list):
            continue
        for index, item in enumerate(items):
            if not isinstance(item, dict):
                continue
            for field in ("status", "pressure", "resolution_pathway"):
                value = item.get(field)
                if not isinstance(value, str):
                    continue
                bucket = _state_phrase_bucket(value)
                if bucket != "other":
                    bucket_fields.setdefault(bucket, []).append(f"{key}[{index}].{field}")

    phase_status = fingerprint.get("phase_status")
    if isinstance(phase_status, dict):
        for key, value in phase_status.items():
            if isinstance(value, str):
                bucket = _state_phrase_bucket(value)
                if bucket != "other":
                    bucket_fields.setdefault(bucket, []).append(f"phase_status.{key}")

    status = fingerprint.get("status")
    if isinstance(status, str):
        bucket = _state_phrase_bucket(status)
        if bucket != "other":
            bucket_fields.setdefault(bucket, []).append("status")

    phase = fingerprint.get("phase")
    if isinstance(phase, str):
        bucket = _state_phrase_bucket(phase)
        if bucket != "other":
            bucket_fields.setdefault(bucket, []).append("phase")

    return bucket_fields


def _extract_iteration_number_any(name: str) -> int | None:
    match = re.match(r"^iteration-(\d+)(?:-.*)?\.md$", name)
    if not match:
        return None
    return int(match.group(1))


def _extract_agent(text: str) -> str:
    for line in text.splitlines():
        if line.startswith("**Agent:**"):
            # Parse markdown metadata line without inheriting label punctuation.
            value = line[len("**Agent:**") :].strip()
            return value.strip("`* ").strip()
    return ""


def _extract_depends_on_paths(text: str) -> list[str]:
    refs: list[str] = []
    for line in text.splitlines():
        if line.startswith("**Depends on:**"):
            refs.extend(_extract_backticked_paths(line))
    return refs


def _extract_metadata_value(text: str, label: str) -> str:
    prefix = f"**{label}:**"
    for line in text.splitlines():
        if line.startswith(prefix):
            value = line[len(prefix) :].strip()
            return value.strip("`* ").strip()
    return ""


def _section_content(text: str, heading: str) -> str:
    lines = text.splitlines()
    in_section = False
    collected: list[str] = []
    for line in lines:
        if line.startswith(heading):
            in_section = True
            continue
        if in_section and line.startswith("## "):
            break
        if in_section:
            collected.append(line)
    return "\n".join(collected).strip()


def _looks_like_sidecar(text: str) -> bool:
    lowered = text.lower()
    return (
        "## user question" in lowered
        and "## sidecar boundary" in lowered
        and ("lgrc-style" in lowered or "sidecar" in lowered)
    )


def _sidecar_event_blocks(text: str) -> list[tuple[str, str]]:
    lines = text.splitlines()
    blocks: list[tuple[str, str]] = []
    current_heading: str | None = None
    current_lines: list[str] = []
    in_events = False
    for line in lines:
        if line.startswith("## Event Replay Set"):
            in_events = True
            continue
        if in_events and line.startswith("## ") and not line.startswith("### "):
            break
        if not in_events:
            continue
        if line.startswith("### Event "):
            if current_heading is not None:
                blocks.append((current_heading, "\n".join(current_lines)))
            current_heading = line
            current_lines = []
            continue
        if current_heading is not None:
            current_lines.append(line)
    if current_heading is not None:
        blocks.append((current_heading, "\n".join(current_lines)))
    return blocks


def find_repo_root(start: Path) -> Path:
    for candidate in [start.resolve().parent, *start.resolve().parents]:
        if (candidate / "implementation" / "src" / "protocol_lint.py").exists():
            return candidate
    return start.resolve().parents[2]


def _extract_current_acceptance_state(text: str) -> str:
    for line in text.splitlines():
        match = re.match(r"^\s*-\s*current acceptance state:\s*(.*)$", line, flags=re.IGNORECASE)
        if match:
            return match.group(1).strip()
    return ""


def _load_json(path: Path) -> tuple[dict | None, str | None]:
    try:
        raw = _read_text(path)
    except OSError as exc:
        return None, f"failed to read JSON file: {exc}"
    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError as exc:
        return None, f"invalid JSON: {exc}"
    if not isinstance(parsed, dict):
        return None, "top-level JSON value must be an object"
    return parsed, None


def check_r1_filename_integrity(ctx: LintContext) -> list[Finding]:
    findings: list[Finding] = []
    if not ctx.artifact_space.exists():
        return [
            Finding(
                severity="error",
                rule_id="R1_FILENAME_INTEGRITY",
                file=ctx.rel(ctx.artifact_space),
                message="artifact-space directory is missing",
                suggested_action="Create artifact-space and rerun lint.",
            )
        ]

    for iteration_path in _misplaced_iteration_paths(ctx.basin_path):
        findings.append(
            Finding(
                severity="error",
                rule_id="R1_FILENAME_INTEGRITY",
                file=ctx.rel(iteration_path),
                message="iteration file is outside the basin root",
                suggested_action="Move iteration-N.md to the basin root; iterations do not belong in artifact-space or other subdirectories.",
            )
        )

    for md_path in sorted(ctx.artifact_space.glob("*.md")):
        name = md_path.name
        if name == "index.md":
            continue

        prefix = name.split("-", 1)[0] if "-" in name else name.removesuffix(".md")
        if prefix not in ASPECTS:
            findings.append(
                Finding(
                    severity="error",
                    rule_id="R1_FILENAME_INTEGRITY",
                    file=ctx.rel(md_path),
                    message=f"unknown aspect prefix '{prefix}'",
                    suggested_action="Rename file to start with a supported aspect prefix.",
                )
            )
            continue

        if not CHAIN_FILENAME_RE.match(name):
            findings.append(
                Finding(
                    severity="error",
                    rule_id="R1_FILENAME_INTEGRITY",
                    file=ctx.rel(md_path),
                    message="filename does not match <aspect>-<subject-slug>-<actor-slug>.md",
                    suggested_action="Rename file to kebab-case subject and actor slugs.",
                )
            )
            continue

        # Heuristic warning for historical style where subject starts with another aspect marker.
        stem = name[:-3]
        tail = stem.split("-", 1)[1]
        if re.match(r"^(proposal|implementation|validation|interpretation|artifact)-", tail):
            findings.append(
                Finding(
                    severity="warning",
                    rule_id="R1_FILENAME_INTEGRITY",
                    file=ctx.rel(md_path),
                    message="subject slug appears to embed another aspect marker",
                    suggested_action="Prefer a subject slug without nested aspect naming.",
                )
            )

        actor_candidate = tail.split("-")[-1]
        if not KEBAB_RE.match(actor_candidate):
            findings.append(
                Finding(
                    severity="warning",
                    rule_id="R1_FILENAME_INTEGRITY",
                    file=ctx.rel(md_path),
                    message="actor slug is not lowercase kebab-case",
                    suggested_action="Normalize actor slug to lowercase kebab-case.",
                )
            )

    return findings


def check_r2_referenced_file_existence(ctx: LintContext) -> list[Finding]:
    findings: list[Finding] = []

    if not ctx.index_path.exists():
        findings.append(
            Finding(
                severity="error",
                rule_id="R2_REFERENCED_FILE_EXISTENCE",
                file=ctx.rel(ctx.index_path),
                message="index.md is missing",
                suggested_action="Restore index.md and rerun lint.",
            )
        )
    else:
        index_refs = _extract_backticked_paths_from_section(
            _read_text(ctx.index_path), "## Neighboring surfaces"
        )
        for ref in index_refs:
            target = (ctx.index_path.parent / ref).resolve()
            if not target.exists():
                findings.append(
                    Finding(
                        severity="error",
                        rule_id="R2_REFERENCED_FILE_EXISTENCE",
                        file=ctx.rel(ctx.index_path),
                        message=f"neighboring surface path does not exist: {ref}",
                        suggested_action="Fix the neighboring-surface reference or create the file.",
                    )
                )

    for source in ctx.iteration_paths:
        output_refs = _extract_output_paths(_read_text(source))
        for ref in output_refs:
            target = (source.parent / ref).resolve()
            if not target.exists():
                findings.append(
                    Finding(
                        severity="error",
                        rule_id="R2_REFERENCED_FILE_EXISTENCE",
                        file=ctx.rel(source),
                        message=f"output reference does not exist: {ref}",
                        suggested_action="Fix the output path or create the missing file.",
                    )
                )

    fingerprint, error = _load_json(ctx.fingerprint_path)
    if error:
        findings.append(
            Finding(
                severity="error",
                rule_id="R2_REFERENCED_FILE_EXISTENCE",
                file=ctx.rel(ctx.fingerprint_path),
                message=error,
                suggested_action="Fix basin-fingerprint.json format before checking references.",
            )
        )
        return findings

    assert fingerprint is not None
    fp_refs: list[str] = []
    fp_refs.extend([x for x in fingerprint.get("depends_on", []) if isinstance(x, str)])
    validation_state = fingerprint.get("validation_state", {})
    if isinstance(validation_state, dict):
        fp_refs.extend(
            [x for x in validation_state.get("positive_validation_links", []) if isinstance(x, str)]
        )
        fp_refs.extend(
            [x for x in validation_state.get("contradictory_validation_links", []) if isinstance(x, str)]
        )

    for ref in fp_refs:
        target = (ctx.fingerprint_path.parent / ref).resolve()
        if not target.exists():
            findings.append(
                Finding(
                    severity="error",
                    rule_id="R2_REFERENCED_FILE_EXISTENCE",
                    file=ctx.rel(ctx.fingerprint_path),
                    message=f"fingerprint reference does not exist: {ref}",
                    suggested_action="Update fingerprint links or create the referenced file.",
                )
            )

    return findings


def check_r3_fingerprint_reconciliation(ctx: LintContext) -> list[Finding]:
    findings: list[Finding] = []
    fingerprint, error = _load_json(ctx.fingerprint_path)
    if error:
        return [
            Finding(
                severity="error",
                rule_id="R3_FINGERPRINT_RECONCILIATION",
                file=ctx.rel(ctx.fingerprint_path),
                message=error,
                suggested_action="Fix basin-fingerprint.json so counts can be reconciled.",
            )
        ]

    assert fingerprint is not None
    counts = fingerprint.get("counts")
    if not isinstance(counts, dict):
        return [
            Finding(
                severity="error",
                rule_id="R3_FINGERPRINT_RECONCILIATION",
                file=ctx.rel(ctx.fingerprint_path),
                message="counts object is missing or not an object",
                suggested_action="Add a valid counts object with iteration/proposal/validation totals.",
            )
        ]

    actual_counts = {
        "proposals": len(list(ctx.artifact_space.glob("proposal-*.md"))),
        "implementations": len(list(ctx.artifact_space.glob("implementation-*.md"))),
        "validations": len(list(ctx.artifact_space.glob("validation-*.md"))),
        "interpretations": len(list(ctx.artifact_space.glob("interpretation-*.md"))),
        "iterations": len(ctx.iteration_paths),
    }

    for key, actual in actual_counts.items():
        recorded = counts.get(key)
        if recorded != actual:
            findings.append(
                Finding(
                    severity="error",
                    rule_id="R3_FINGERPRINT_RECONCILIATION",
                    file=ctx.rel(ctx.fingerprint_path),
                    message=f"counts.{key}={recorded!r} does not match actual {actual}",
                    suggested_action=f"Update counts.{key} to {actual}.",
                )
            )

    if fingerprint.get("iterations_run") != actual_counts["iterations"]:
        findings.append(
            Finding(
                severity="error",
                rule_id="R3_FINGERPRINT_RECONCILIATION",
                file=ctx.rel(ctx.fingerprint_path),
                message=(
                    f"iterations_run={fingerprint.get('iterations_run')!r} does not match "
                    f"actual {actual_counts['iterations']}"
                ),
                suggested_action=f"Update iterations_run to {actual_counts['iterations']}.",
            )
        )

    directional = fingerprint.get("directional_summary", {})
    if isinstance(directional, dict):
        most_recent = directional.get("most_recent_validated_direction")
        if actual_counts["validations"] > 0 and not (isinstance(most_recent, str) and most_recent.strip()):
            findings.append(
                Finding(
                    severity="warning",
                    rule_id="R3_FINGERPRINT_RECONCILIATION",
                    file=ctx.rel(ctx.fingerprint_path),
                    message="most_recent_validated_direction is empty while validations exist",
                    suggested_action="Summarize the most recent validated direction.",
                )
            )

    return findings


def check_r4_fingerprint_json_minimal(ctx: LintContext) -> list[Finding]:
    findings: list[Finding] = []
    fingerprint, error = _load_json(ctx.fingerprint_path)
    if error:
        return [
            Finding(
                severity="error",
                rule_id="R4_FINGERPRINT_JSON_MINIMAL",
                file=ctx.rel(ctx.fingerprint_path),
                message=error,
                suggested_action="Fix JSON syntax and rerun lint.",
            )
        ]

    assert fingerprint is not None
    missing_required = sorted(FINGERPRINT_REQUIRED_KEYS - set(fingerprint.keys()))
    for key in missing_required:
        findings.append(
            Finding(
                severity="error",
                rule_id="R4_FINGERPRINT_JSON_MINIMAL",
                file=ctx.rel(ctx.fingerprint_path),
                message=f"missing required top-level key: {key}",
                suggested_action=f"Add top-level key '{key}' to basin-fingerprint.json.",
            )
        )

    missing_optional = sorted(FINGERPRINT_OPTIONAL_EXPECTED_KEYS - set(fingerprint.keys()))
    for key in missing_optional:
        findings.append(
            Finding(
                severity="warning",
                rule_id="R4_FINGERPRINT_JSON_MINIMAL",
                file=ctx.rel(ctx.fingerprint_path),
                message=f"missing optional expected key: {key}",
                suggested_action=f"Consider adding optional key '{key}' for fuller re-entry context.",
            )
        )

    schema_path = ctx.repo_root / "protocols" / "schemas" / "basin-fingerprint.schema.json"
    if schema_path.exists():
        schema, schema_error = _load_json(schema_path)
        if schema_error:
            findings.append(
                Finding(
                    severity="error",
                    rule_id="R4_FINGERPRINT_JSON_MINIMAL",
                    file=ctx.rel(schema_path),
                    message=schema_error,
                    suggested_action="Fix schema JSON so fingerprint validation can run.",
                )
            )
            return findings

        try:
            import jsonschema  # type: ignore[import-not-found]
        except ModuleNotFoundError:
            findings.append(
                Finding(
                    severity="warning",
                    rule_id="R4_FINGERPRINT_JSON_MINIMAL",
                    file=ctx.rel(schema_path),
                    message="jsonschema dependency is missing, so schema validation could not run",
                    suggested_action="Install jsonschema (pip install jsonschema) to enable schema checks.",
                )
            )
            return findings

        try:
            jsonschema.Draft202012Validator(schema).validate(fingerprint)
        except Exception as exc:
            findings.append(
                Finding(
                    severity="error",
                    rule_id="R4_FINGERPRINT_JSON_MINIMAL",
                    file=ctx.rel(ctx.fingerprint_path),
                    message=f"schema validation failed: {exc}",
                    suggested_action="Update fingerprint structure to satisfy the schema.",
                )
            )

    return findings


def _has_sections(text: str, sections: Iterable[str]) -> bool:
    return all(section in text for section in sections)


def check_r5_required_section_presence(ctx: LintContext) -> list[Finding]:
    findings: list[Finding] = []
    for md_path in sorted(ctx.artifact_space.glob("*.md")):
        if md_path.name == "index.md":
            continue
        text = _read_text(md_path)
        aspect = md_path.name.split("-", 1)[0]

        if aspect == "proposal":
            if not _has_sections(text, ["## Purpose", "## PROPOSAL", "## Validation state"]):
                findings.append(
                    Finding(
                        severity="error",
                        rule_id="R5_REQUIRED_SECTION_PRESENCE",
                        file=ctx.rel(md_path),
                        message="proposal is missing one or more required sections",
                        suggested_action="Include Purpose, PROPOSAL, and Validation state sections.",
                    )
                )
        elif aspect == "implementation":
            if not _has_sections(text, ["## Purpose", "## IMPLEMENTATION", "## Validation state"]):
                findings.append(
                    Finding(
                        severity="error",
                        rule_id="R5_REQUIRED_SECTION_PRESENCE",
                        file=ctx.rel(md_path),
                        message="implementation is missing one or more required sections",
                        suggested_action="Include Purpose, IMPLEMENTATION, and Validation state sections.",
                    )
                )
        elif aspect == "validation":
            full_form = _has_sections(text, ["## Purpose", "## VALIDATION", "## Consensus notes"])
            lightweight = (
                "**Aspect:** Validation" in text
                and "**Depends on:**" in text
                and ("## Verdict" in text or "verdict:" in text.lower())
            )
            if not full_form and not lightweight:
                findings.append(
                    Finding(
                        severity="error",
                        rule_id="R5_REQUIRED_SECTION_PRESENCE",
                        file=ctx.rel(md_path),
                        message="validation is missing both full template sections and lightweight-valid minimum",
                        suggested_action=(
                            "Add full Validation template sections or include Depends-on + explicit verdict minimum."
                        ),
                    )
                )
            elif lightweight and not full_form:
                findings.append(
                    Finding(
                        severity="warning",
                        rule_id="R5_REQUIRED_SECTION_PRESENCE",
                        file=ctx.rel(md_path),
                        message=LIGHTWEIGHT_VALIDATION_MESSAGE,
                        suggested_action="Consider upgrading to full validation template when feasible.",
                    )
                )

    return findings


def check_r6_response_maintenance_basics(ctx: LintContext) -> list[Finding]:
    findings: list[Finding] = []

    index_text = _read_text(ctx.index_path) if ctx.index_path.exists() else ""
    latest_outputs: list[str] = []
    if ctx.latest_iteration_path and ctx.latest_iteration_path.exists():
        latest_outputs = _extract_output_paths(_read_text(ctx.latest_iteration_path))

    fingerprint, error = _load_json(ctx.fingerprint_path)
    if error:
        findings.append(
            Finding(
                severity="error",
                rule_id="R6_RESPONSE_MAINTENANCE_BASICS",
                file=ctx.rel(ctx.fingerprint_path),
                message=error,
                suggested_action="Fix basin-fingerprint.json to run response maintenance checks.",
            )
        )
        return findings
    assert fingerprint is not None
    validation_state = fingerprint.get("validation_state", {})
    positive_links = set(validation_state.get("positive_validation_links", [])) if isinstance(validation_state, dict) else set()
    contradictory_links = set(validation_state.get("contradictory_validation_links", [])) if isinstance(validation_state, dict) else set()

    # Validation target existence and backlink from target proposal.
    for validation_path in sorted(ctx.artifact_space.glob("validation-*.md")):
        text = _read_text(validation_path)
        depends_line = None
        for line in text.splitlines():
            if line.startswith("**Depends on:**"):
                depends_line = line
                break
        depends_refs = _extract_backticked_paths(depends_line or "")
        if not depends_refs:
            findings.append(
                Finding(
                    severity="error",
                    rule_id="R6_RESPONSE_MAINTENANCE_BASICS",
                    file=ctx.rel(validation_path),
                    message="validation artifact is missing a concrete Depends on target",
                    suggested_action="Add a target artifact in the Depends on metadata line.",
                )
            )
            continue

        for ref in depends_refs:
            target = (validation_path.parent / ref).resolve()
            if not target.exists():
                findings.append(
                    Finding(
                        severity="error",
                        rule_id="R6_RESPONSE_MAINTENANCE_BASICS",
                        file=ctx.rel(validation_path),
                        message=f"validation target does not exist: {ref}",
                        suggested_action="Fix the target path or create the referenced artifact.",
                    )
                )
                continue
            if target.name.startswith("proposal-"):
                target_text = _read_text(target)
                if validation_path.name not in target_text:
                    findings.append(
                        Finding(
                            severity="error",
                            rule_id="R6_RESPONSE_MAINTENANCE_BASICS",
                            file=ctx.rel(target),
                            message=f"target proposal does not link validation {validation_path.name}",
                            suggested_action="Add the validation filename to the proposal Validation state section.",
                        )
                    )

    # Latest-iteration outputs should be visible in index, and validation outputs should be in fingerprint links.
    for output_ref in latest_outputs:
        basename = Path(output_ref).name
        if not basename.endswith(".md"):
            continue
        if basename.startswith(("proposal-", "validation-", "implementation-", "interpretation-", "artifact-")):
            if basename not in index_text:
                findings.append(
                    Finding(
                        severity="warning",
                        rule_id="R6_RESPONSE_MAINTENANCE_BASICS",
                        file=ctx.rel(ctx.index_path),
                        message=f"latest response artifact not mentioned in index: {basename}",
                        suggested_action="Add the artifact to the index chain map.",
                    )
                )
            if basename.startswith("validation-"):
                fp_link = f"artifact-space/{basename}"
                if fp_link not in positive_links and fp_link not in contradictory_links:
                    findings.append(
                        Finding(
                            severity="warning",
                            rule_id="R6_RESPONSE_MAINTENANCE_BASICS",
                            file=ctx.rel(ctx.fingerprint_path),
                            message=f"latest validation output missing from fingerprint links: {fp_link}",
                            suggested_action="Add the validation link to fingerprint validation_state arrays.",
                        )
                    )

    return findings


def _declares_single_identity_weak(ctx: LintContext) -> bool:
    probe_paths = [ctx.basin_path / "bootstrap-a1.md", ctx.index_path, ctx.fingerprint_path]
    for path in probe_paths:
        if not path.exists():
            continue
        text = _read_text(path).lower()
        if "single-identity-weak" in text:
            return True
        if "single identity weak mode" in text:
            return True
    return False


def _collect_chain_artifacts(ctx: LintContext) -> dict[Path, ChainArtifact]:
    records: dict[Path, ChainArtifact] = {}
    for md_path in sorted(ctx.artifact_space.glob("*.md")):
        if md_path.name == "index.md":
            continue
        aspect = md_path.name.split("-", 1)[0]
        if aspect not in CHAIN_ASPECT_ORDER:
            continue

        text = _read_text(md_path)
        agent = _extract_agent(text)
        if not agent:
            stem = md_path.stem
            agent = stem.rsplit("-", 1)[-1]

        deps: list[Path] = []
        for ref in _extract_depends_on_paths(text):
            target = (md_path.parent / ref).resolve()
            if not target.exists():
                continue
            if target.parent != ctx.artifact_space.resolve():
                continue
            if target.suffix != ".md":
                continue
            deps.append(target)

        records[md_path.resolve()] = ChainArtifact(
            path=md_path.resolve(),
            aspect=aspect,
            agent=agent,
            depends_on=tuple(sorted(set(deps))),
        )
    return records


def check_r7_weak_chain_detection(ctx: LintContext) -> list[Finding]:
    findings: list[Finding] = []
    records = _collect_chain_artifacts(ctx)
    if not records:
        return findings

    weak_mode = _declares_single_identity_weak(ctx)
    severity = "note" if weak_mode else "warning"
    suggested_action = (
        "single-identity-weak mode is declared; keep weaker-evidence context explicit and seek independent validation when possible."
        if weak_mode
        else "Use a different identity or participant for the next chain step, or explicitly declare single-identity-weak mode and record weaker evidence in interpretation."
    )

    emitted: set[tuple[Path, Path]] = set()
    for next_artifact in records.values():
        next_step = CHAIN_ASPECT_ORDER.get(next_artifact.aspect)
        if next_step is None:
            continue
        for dep in next_artifact.depends_on:
            prev = records.get(dep)
            if prev is None:
                continue
            prev_step = CHAIN_ASPECT_ORDER.get(prev.aspect)
            if prev_step is None or next_step != prev_step + 1:
                continue
            if not prev.agent or not next_artifact.agent:
                continue
            if prev.agent != next_artifact.agent:
                continue

            edge = (prev.path, next_artifact.path)
            if edge in emitted:
                continue
            emitted.add(edge)
            findings.append(
                Finding(
                    severity=severity,
                    rule_id="R7_WEAK_CHAIN_DETECTION",
                    file=ctx.rel(next_artifact.path),
                    message=(
                        f"same identity '{next_artifact.agent}' carries consecutive "
                        f"{prev.aspect}->{next_artifact.aspect} chain steps"
                    ),
                    suggested_action=suggested_action,
                )
            )

    return findings


def _is_pre_implementation_state(status: str, acceptance_state: str) -> bool:
    status_l = status.strip().lower()
    acceptance_l = acceptance_state.strip().lower()

    # If either field explicitly records implemented state, treat as reconciled.
    if "implemented" in status_l or "implemented" in acceptance_l:
        return False

    combined = " ".join(part for part in (status_l, acceptance_l) if part)
    if not combined:
        return False

    pre_markers = (
        "proposed",
        "open",
        "validat",
        "selected-for-implementation",
        "awaiting-implementation",
        "preferred-candidate",
    )
    return any(marker in combined for marker in pre_markers)


def check_r8_implementation_reconciliation(ctx: LintContext) -> list[Finding]:
    findings: list[Finding] = []
    emitted_backlink_errors: set[tuple[Path, str]] = set()
    emitted_state_warnings: set[tuple[Path, str]] = set()

    for implementation_path in sorted(ctx.artifact_space.glob("implementation-*.md")):
        text = _read_text(implementation_path)
        depends_refs = _extract_depends_on_paths(text)
        if not depends_refs:
            continue

        for ref in depends_refs:
            target = (implementation_path.parent / ref).resolve()
            target_name = Path(ref).name
            if not target_name.startswith("proposal-"):
                continue

            if not target.exists():
                findings.append(
                    Finding(
                        severity="error",
                        rule_id="R8_IMPLEMENTATION_RECONCILIATION",
                        file=ctx.rel(implementation_path),
                        message=f"implementation target proposal does not exist: {ref}",
                        suggested_action="Fix the implementation Depends on proposal target path.",
                    )
                )
                continue

            if target.suffix != ".md" or target.parent != ctx.artifact_space.resolve():
                continue

            proposal_text = _read_text(target)
            if implementation_path.name not in proposal_text:
                key = (target, implementation_path.name)
                if key not in emitted_backlink_errors:
                    emitted_backlink_errors.add(key)
                    findings.append(
                        Finding(
                            severity="error",
                            rule_id="R8_IMPLEMENTATION_RECONCILIATION",
                            file=ctx.rel(target),
                            message=(
                                f"target proposal does not link implementation {implementation_path.name}"
                            ),
                            suggested_action=(
                                "Add the implementation filename to the proposal implementation links/state section."
                            ),
                        )
                    )
                continue

            status = _extract_metadata_value(proposal_text, "Status")
            acceptance_state = _extract_current_acceptance_state(proposal_text)
            if not _is_pre_implementation_state(status, acceptance_state):
                continue

            key = (target, implementation_path.name)
            if key in emitted_state_warnings:
                continue
            emitted_state_warnings.add(key)
            findings.append(
                Finding(
                    severity="warning",
                    rule_id="R8_IMPLEMENTATION_RECONCILIATION",
                    file=ctx.rel(target),
                    message=(
                        "proposal state appears pre-implementation after implementation landed "
                        f"(status={status!r}, acceptance={acceptance_state!r})"
                    ),
                    suggested_action=(
                        "Update proposal status/acceptance to an implemented-state label."
                    ),
                )
            )

    return findings


def check_r9_structural_coverage(ctx: LintContext) -> list[Finding]:
    findings: list[Finding] = []
    ignored = _load_lintignore(ctx)
    graph_paths = _graph_node_paths(ctx)
    index_text = _read_text_if_exists(ctx.index_path)
    graph, graph_error = _load_json(ctx.graph_path)

    for md_path in sorted(ctx.artifact_space.glob("*.md")):
        if md_path.name == "index.md":
            continue
        rel = str(md_path.relative_to(ctx.basin_path))
        prefix = md_path.name.split("-", 1)[0]
        if prefix in ASPECTS and rel.rstrip("/") not in graph_paths:
            findings.append(
                Finding(
                    severity="error",
                    rule_id="R9_STRUCTURAL_COVERAGE",
                    file=ctx.rel(md_path),
                    message="chain artifact exists on disk but is missing from graph coverage",
                    suggested_action="Register the artifact in graph.json or rebuild the graph/index surfaces.",
                )
            )

    for md_path in sorted(ctx.basin_path.glob("*.md")):
        if not _looks_structurally_relevant_root_markdown(md_path):
            continue
        rel = str(md_path.relative_to(ctx.basin_path))
        if rel in ignored:
            continue
        if md_path.name in index_text or rel in index_text:
            continue
        findings.append(
            Finding(
                severity="warning",
                rule_id="R9_STRUCTURAL_COVERAGE",
                file=ctx.rel(md_path),
                message="structurally relevant-looking root file is not represented in control surfaces",
                suggested_action="Add the file to index/graph/fingerprint coverage or list it in .lintignore if intentionally out of structure.",
            )
        )

    if not graph_error and graph is not None:
        nodes = graph.get("nodes", [])
        if isinstance(nodes, list):
            for node in nodes:
                if not isinstance(node, dict):
                    continue
                node_id = node.get("id")
                node_path = node.get("path")
                if not isinstance(node_id, str) or not isinstance(node_path, str):
                    continue
                target = (ctx.basin_path / node_path).resolve()
                if not target.exists():
                    findings.append(
                        Finding(
                            severity="error",
                            rule_id="R9_STRUCTURAL_COVERAGE",
                            file=ctx.rel(ctx.graph_path),
                            message=f"graph node path points to missing file on disk: {node_id} -> {node_path}",
                            suggested_action="Update graph.json so the node path points to an existing basin-local file.",
                        )
                    )
        edges = graph.get("edges", [])
        if isinstance(edges, list):
            for edge in edges:
                if not isinstance(edge, dict):
                    continue
                edge_type = edge.get("type")
                if not isinstance(edge_type, str):
                    continue
                if edge_type not in GRAPH_EDGE_TYPES:
                    findings.append(
                        Finding(
                            severity="error",
                            rule_id="R9_STRUCTURAL_COVERAGE",
                            file=ctx.rel(ctx.graph_path),
                            message=f"graph edge uses unsupported type: {edge_type}",
                            suggested_action=(
                                "Replace the edge type with one of: depends-on, responds-to, validates, refines, supports."
                            ),
                        )
                    )

    return findings


def check_r10_surface_reconciliation(ctx: LintContext) -> list[Finding]:
    findings: list[Finding] = []
    graph, graph_error = _load_json(ctx.graph_path)
    fingerprint, fp_error = _load_json(ctx.fingerprint_path)
    index_text = _read_text_if_exists(ctx.index_path)
    readme_text = _read_text_if_exists(ctx.readme_path)
    parsed_counts = _parse_index_current_state_counts(index_text) if index_text else {}

    if not graph_error and graph is not None and index_text:
        nodes = graph.get("nodes", [])
        if isinstance(nodes, list):
            actual_graph_nodes = len(nodes)
            actual_artifact_nodes = sum(
                1 for node in nodes if isinstance(node, dict) and node.get("kind") in ASPECTS
            )
            actual_kind_counts = _graph_kind_counts(graph)
            if "graph_nodes" in parsed_counts and parsed_counts["graph_nodes"] != actual_graph_nodes:
                findings.append(
                    Finding(
                        severity="error",
                        rule_id="R10_SURFACE_RECONCILIATION",
                        file=ctx.rel(ctx.index_path),
                        message=f"index graph node count {parsed_counts['graph_nodes']} does not match graph.json count {actual_graph_nodes}",
                        suggested_action="Rebuild or update index.md so Current state matches graph.json.",
                    )
                )
            if "artifact_nodes" in parsed_counts and parsed_counts["artifact_nodes"] != actual_artifact_nodes:
                findings.append(
                    Finding(
                        severity="error",
                        rule_id="R10_SURFACE_RECONCILIATION",
                        file=ctx.rel(ctx.index_path),
                        message=f"index artifact node count {parsed_counts['artifact_nodes']} does not match graph.json count {actual_artifact_nodes}",
                        suggested_action="Rebuild or update index.md so artifact-node reporting matches graph.json.",
                    )
                )
            for key, actual in sorted(actual_kind_counts.items()):
                if key in {"artifact_nodes", "graph_nodes"}:
                    continue
                if key not in parsed_counts:
                    continue
                if parsed_counts[key] != actual:
                    findings.append(
                        Finding(
                            severity="error",
                            rule_id="R10_SURFACE_RECONCILIATION",
                            file=ctx.rel(ctx.index_path),
                            message=f"index {key.replace('_', ' ')} count {parsed_counts[key]} does not match graph.json count {actual}",
                            suggested_action=f"Rebuild or update index.md so {key.replace('_', ' ')} reporting matches graph.json.",
                        )
                    )

    if not fp_error and fingerprint is not None:
        counts = fingerprint.get("counts")
        if isinstance(counts, dict):
            total_recorded = counts.get("total")
            actual_total = _total_chain_artifacts(ctx)
            if isinstance(total_recorded, int) and total_recorded != actual_total:
                findings.append(
                    Finding(
                        severity="error",
                        rule_id="R10_SURFACE_RECONCILIATION",
                        file=ctx.rel(ctx.fingerprint_path),
                        message=f"fingerprint counts.total={total_recorded} does not match actual chain artifact total {actual_total}",
                        suggested_action="Reconcile fingerprint total counts with the live artifact inventory.",
                    )
                )
            if (
                "artifact_nodes" in parsed_counts
                and isinstance(parsed_counts["artifact_nodes"], int)
                and isinstance(total_recorded, int)
                and parsed_counts["artifact_nodes"] != total_recorded
            ):
                findings.append(
                    Finding(
                        severity="error",
                        rule_id="R10_SURFACE_RECONCILIATION",
                        file=ctx.rel(ctx.index_path),
                        message=(
                            f"index artifact node count {parsed_counts['artifact_nodes']} does not match "
                            f"fingerprint counts.total {total_recorded}"
                        ),
                        suggested_action=(
                            "Rebuild or update index.md and basin-fingerprint.json so their artifact totals agree."
                        ),
                    )
                )
            iterations_recorded = counts.get("iterations")
            if (
                "latest_iteration" in parsed_counts
                and isinstance(parsed_counts["latest_iteration"], int)
                and isinstance(iterations_recorded, int)
                and parsed_counts["latest_iteration"] != iterations_recorded
            ):
                findings.append(
                    Finding(
                        severity="warning",
                        rule_id="R10_SURFACE_RECONCILIATION",
                        file=ctx.rel(ctx.index_path),
                        message=(
                            f"index latest iteration {parsed_counts['latest_iteration']} does not match "
                            f"fingerprint counts.iterations {iterations_recorded}"
                        ),
                        suggested_action=(
                            "Update index.md or basin-fingerprint.json so iteration state matches."
                        ),
                    )
                )

        structural_regime = fingerprint.get("structural_regime")
        fp_schema_version = None
        if isinstance(structural_regime, dict):
            fp_schema_version = structural_regime.get("schema_version")
        if fp_schema_version is None:
            fp_schema_version = fingerprint.get("schema_version")

        graph_schema_version = None
        graph_version = None
        if not graph_error and graph is not None:
            graph_version = graph.get("version")
            metadata = graph.get("metadata")
            if isinstance(metadata, dict):
                graph_schema_version = metadata.get("schema_version")
        if fp_schema_version is not None:
            if graph_schema_version is not None and fp_schema_version != graph_schema_version:
                findings.append(
                    Finding(
                        severity="error",
                        rule_id="R10_SURFACE_RECONCILIATION",
                        file=ctx.rel(ctx.fingerprint_path),
                        message=(
                            f"fingerprint structural_regime/schema_version {fp_schema_version!r} "
                            f"does not match graph metadata schema_version {graph_schema_version!r}"
                        ),
                        suggested_action="Reconcile fingerprint structural_regime and graph metadata schema versions.",
                    )
                )
            elif graph_schema_version is None and graph_version is not None and fp_schema_version != graph_version:
                findings.append(
                    Finding(
                        severity="error",
                        rule_id="R10_SURFACE_RECONCILIATION",
                        file=ctx.rel(ctx.fingerprint_path),
                        message=(
                            f"fingerprint structural_regime/schema_version {fp_schema_version!r} "
                            f"does not match graph version {graph_version!r}"
                        ),
                        suggested_action="Reconcile fingerprint structural_regime and graph version metadata.",
                    )
                )

        if readme_text:
            readme_bucket = _state_phrase_bucket(readme_text)
            fp_bucket, _ = _fingerprint_summary_bucket_details(fingerprint)
            if readme_bucket != "other" and fp_bucket != "other" and readme_bucket != fp_bucket:
                findings.append(
                    Finding(
                        severity="warning",
                        rule_id="R10_SURFACE_RECONCILIATION",
                        file=ctx.rel(ctx.readme_path),
                        message=f"README state reads as {readme_bucket!r} while fingerprint state reads as {fp_bucket!r}",
                        suggested_action="Reconcile README narrative state with fingerprint/index state so entry surfaces tell the same story.",
                    )
                )

        fp_bucket, fp_bucket_fields = _fingerprint_summary_bucket_details(fingerprint)
        internal_bucket_fields = _fingerprint_internal_state_bucket_details(fingerprint)
        if fp_bucket == "complete" and "initial" in internal_bucket_fields:
            complete_fields = ", ".join(fp_bucket_fields) if fp_bucket_fields else "summary fields"
            initial_fields = ", ".join(internal_bucket_fields["initial"])
            findings.append(
                Finding(
                    severity="warning",
                    rule_id="R10_SURFACE_RECONCILIATION",
                    file=ctx.rel(ctx.fingerprint_path),
                    message=(
                        "fingerprint summary reads as complete while internal status fields still read as initializing/pending "
                        f"(complete-like fields: {complete_fields}; initializing/pending fields: {initial_fields})"
                    ),
                        suggested_action="Reconcile the named summary and internal status fields so the fingerprint tells one maturity story.",
                    )
                )

        if not graph_error and graph is not None:
            metadata = graph.get("metadata")
            dynamic = metadata.get("dynamic_geometry", {}) if isinstance(metadata, dict) else {}
            ledger_version = dynamic.get("ledger_version") if isinstance(dynamic, dict) else None
            validation_state = fingerprint.get("validation_state", {})
            acceptance_state = ""
            if isinstance(validation_state, dict):
                raw_state = validation_state.get("current_acceptance_state", "")
                acceptance_state = str(raw_state).lower() if raw_state is not None else ""
            if ledger_version == "0.3-basin-budget-artifact-weight" and (
                "supported" in acceptance_state or "validated" in acceptance_state
            ):
                nodes = graph.get("nodes", [])
                if isinstance(nodes, list):
                    validation_nodes = [
                        node for node in nodes if isinstance(node, dict) and node.get("kind") == "validation"
                    ]
                    interpretation_nodes = [
                        node for node in nodes if isinstance(node, dict) and node.get("kind") == "interpretation"
                    ]
                    if validation_nodes and interpretation_nodes:
                        all_validation_zero = all(abs(float(node.get("weight", 0.0))) <= 1e-9 for node in validation_nodes)
                        all_interpretation_zero = all(abs(float(node.get("weight", 0.0))) <= 1e-9 for node in interpretation_nodes)
                        if all_validation_zero and all_interpretation_zero:
                            findings.append(
                                Finding(
                                    severity="warning",
                                    rule_id="R10_SURFACE_RECONCILIATION",
                                    file=ctx.rel(ctx.graph_path),
                                    message=(
                                        "split-mode weight surface may be stale: basin is already in a supported/validated state "
                                        "but all validation and interpretation artifacts still have weight 0"
                                    ),
                                    suggested_action=(
                                        "Reweight the currently live validation/interpretation surfaces, or explicitly confirm "
                                        "that they are intentionally archived despite the current basin state."
                                    ),
                                )
                            )

    return findings


def check_r11_nested_basin_consistency(ctx: LintContext) -> list[Finding]:
    findings: list[Finding] = []
    fingerprint, fp_error = _load_json(ctx.fingerprint_path)
    if fp_error or fingerprint is None:
        return findings
    parent_graph, parent_graph_error = _load_json(ctx.graph_path)
    parent_graph_version = None
    graph_nested: list[dict[str, str]] = []
    if not parent_graph_error and isinstance(parent_graph, dict):
        parent_graph_version = parent_graph.get("version")
        for node in parent_graph.get("nodes", []):
            if not isinstance(node, dict):
                continue
            if node.get("kind") != "basin":
                continue
            path_value = node.get("path")
            if not isinstance(path_value, str) or not path_value.startswith("refinements/"):
                continue
            graph_nested.append(
                {
                    "name": str(node.get("id", path_value)).replace("basin:", ""),
                    "path": path_value,
                    "status": str(node.get("status", "")),
                }
            )

    nested_basins = fingerprint.get("nested_basins")
    fingerprint_nested = nested_basins if isinstance(nested_basins, list) else []
    basin_refs: dict[str, dict[str, str]] = {}
    for nested in [*fingerprint_nested, *graph_nested]:
        if not isinstance(nested, dict):
            continue
        path_value = nested.get("path")
        if not isinstance(path_value, str):
            continue
        basin_refs.setdefault(path_value, nested)
    if not basin_refs:
        return findings

    for path_value, nested in basin_refs.items():
        child_root = (ctx.basin_path / path_value).resolve()
        child_fp_path = child_root / "basin-fingerprint.json"
        if not child_root.exists() or not child_fp_path.exists():
            findings.append(
                Finding(
                    severity="error",
                    rule_id="R11_NESTED_BASIN_CONSISTENCY",
                    file=ctx.rel(ctx.fingerprint_path),
                    message=f"nested basin reference is missing child surfaces: {path_value}",
                    suggested_action="Fix the nested basin path in the parent fingerprint or restore the child basin.",
                )
            )
            continue

        child_fp, child_error = _load_json(child_fp_path)
        if child_error or child_fp is None:
            continue
        child_graph_path = child_root / "artifact-space" / "graph.json"
        child_graph, child_graph_error = _load_json(child_graph_path)
        child_graph_version = None
        child_trace = None
        if not child_graph_error and isinstance(child_graph, dict):
            child_graph_version = child_graph.get("version")
            metadata = child_graph.get("metadata")
            if isinstance(metadata, dict):
                child_trace = metadata.get("refinement_regime_trace")

        parent_status = str(nested.get("status", "")).strip().lower()
        child_status = str(child_fp.get("status", "")).strip().lower()
        child_bucket = _fingerprint_summary_bucket_details(child_fp)[0]
        if "complete" in parent_status and child_status in {"active", "initializing", "open"} and child_bucket != "complete":
            findings.append(
                Finding(
                    severity="warning",
                    rule_id="R11_NESTED_BASIN_CONSISTENCY",
                    file=ctx.rel(ctx.fingerprint_path),
                    message=f"parent marks nested basin '{nested.get('name', path_value)}' complete while child state still reads as active/open",
                    suggested_action="Reconcile parent nested-basin summary with the child fingerprint state.",
                )
            )

        if parent_graph_version == "0.3" and child_graph_version == "0.1":
            exception_reason = None
            if isinstance(child_trace, dict):
                raw_reason = child_trace.get("exception_reason")
                if isinstance(raw_reason, str):
                    exception_reason = raw_reason
            if exception_reason not in REFINEMENT_V03_EXCEPTION_REASONS:
                findings.append(
                    Finding(
                        severity="error",
                        rule_id="R11_NESTED_BASIN_CONSISTENCY",
                        file=ctx.rel(ctx.fingerprint_path),
                        message=(
                            f"v0.3 parent basin contains 0.1 child '{nested.get('name', path_value)}' "
                            "without a valid recorded refinement-regime exception"
                        ),
                        suggested_action=(
                            "Either make the child basin v0.3 or record a valid 0.1 exception "
                            "reason in the child regime trace."
                        ),
                    )
                )

    return findings


def check_r12_ph3_evidence_state(ctx: LintContext) -> list[Finding]:
    findings: list[Finding] = []
    fingerprint, fp_error = _load_json(ctx.fingerprint_path)
    if fp_error or fingerprint is None:
        return findings

    hardening = fingerprint.get("hardening")
    if not isinstance(hardening, dict):
        return findings
    mode = hardening.get("mode")
    if mode != "PH-3":
        return findings

    axes = hardening.get("axes", [])
    tested = hardening.get("tested_axes", [])
    untested = hardening.get("untested_axes", [])
    if not all(isinstance(x, str) for x in axes + tested + untested):
        return findings
    axes_set = set(axes)
    tested_set = set(tested)
    untested_set = set(untested)

    if tested_set & untested_set:
        findings.append(
            Finding(
                severity="error",
                rule_id="R12_PH3_EVIDENCE_STATE",
                file=ctx.rel(ctx.fingerprint_path),
                message="PH-3 tested_axes and untested_axes overlap",
                suggested_action="Make tested_axes and untested_axes disjoint.",
            )
        )
    if not tested_set.issubset(axes_set) or not untested_set.issubset(axes_set):
        findings.append(
            Finding(
                severity="error",
                rule_id="R12_PH3_EVIDENCE_STATE",
                file=ctx.rel(ctx.fingerprint_path),
                message="PH-3 tested/untested axis sets are not subsets of declared axes",
                suggested_action="Keep tested_axes and untested_axes within the declared PH-3 axis set.",
            )
        )

    readme_text = _read_text_if_exists(ctx.readme_path).lower()
    mature_bucket = _fingerprint_summary_bucket_details(fingerprint)[0] == "complete"
    if axes_set and not tested_set and mature_bucket:
        findings.append(
            Finding(
                severity="warning",
                rule_id="R12_PH3_EVIDENCE_STATE",
                file=ctx.rel(ctx.fingerprint_path),
                message="PH-3 is declared active in a mature basin but tested_axes is still empty",
                suggested_action="Record which PH-3 axes were actually tested or lower the maturity claim.",
            )
        )

    if "boundary" in readme_text and "flow" in readme_text and "phase" in readme_text and not tested_set:
        findings.append(
            Finding(
                severity="warning",
                rule_id="R12_PH3_EVIDENCE_STATE",
                file=ctx.rel(ctx.readme_path),
                message="README presents PH-3 test axes, but fingerprint evidence-state remains effectively blank",
                suggested_action="Reconcile README PH-3 claims with fingerprint tested/untested axis state.",
            )
        )

    return findings


def check_r13_iteration_discipline(ctx: LintContext) -> list[Finding]:
    findings: list[Finding] = []
    number_to_files: dict[int, list[Path]] = {}
    canonical_numbers: list[int] = []

    for path in sorted(ctx.basin_path.glob("iteration-*.md")):
        extracted = _extract_iteration_number_any(path.name)
        if extracted is None:
            continue
        number_to_files.setdefault(extracted, []).append(path)
        if re.match(r"^iteration-\d+\.md$", path.name):
            canonical_numbers.append(extracted)
        else:
            findings.append(
                Finding(
                    severity="error",
                    rule_id="R13_ITERATION_DISCIPLINE",
                    file=ctx.rel(path),
                    message="iteration file uses noncanonical naming; expected exactly iteration-N.md",
                    suggested_action="Rename the file to the strict canonical iteration-N.md form.",
                )
            )

    for number, paths in sorted(number_to_files.items()):
        if len(paths) > 1:
            findings.append(
                Finding(
                    severity="error",
                    rule_id="R13_ITERATION_DISCIPLINE",
                    file=ctx.rel(paths[0]),
                    message=f"multiple iteration files share numeric slot {number}",
                    suggested_action="Keep exactly one file per iteration number.",
                )
            )

    if canonical_numbers:
        expected = list(range(min(canonical_numbers), max(canonical_numbers) + 1))
        gaps = sorted(set(expected) - set(canonical_numbers))
        if gaps:
            findings.append(
                Finding(
                    severity="warning",
                    rule_id="R13_ITERATION_DISCIPLINE",
                    file=ctx.rel(ctx.basin_path),
                    message=f"canonical iteration numbering has gaps: {', '.join(str(g) for g in gaps)}",
                    suggested_action="Check whether iterations are missing or misnamed.",
                )
            )

    return findings


def check_r14_sidecar_shape(ctx: LintContext) -> list[Finding]:
    findings: list[Finding] = []
    for md_path in sorted(ctx.artifact_space.glob("artifact-*.md")):
        text = _read_text(md_path)
        if not _looks_like_sidecar(text):
            continue
        lowered = text.lower()

        for section in SIDECAR_REQUIRED_SECTIONS:
            if section not in text:
                findings.append(
                    Finding(
                        severity="error",
                        rule_id="R14_SIDECAR_SHAPE",
                        file=ctx.rel(md_path),
                        message=f"sidecar is missing required section: {section}",
                        suggested_action="Use the prototype `add-sidecar` command or add the missing sidecar section.",
                    )
                )

        user_question = _section_content(text, "## User Question")
        if not user_question or "fill in" in user_question.lower():
            findings.append(
                Finding(
                    severity="error",
                    rule_id="R14_SIDECAR_SHAPE",
                    file=ctx.rel(md_path),
                    message="sidecar is missing a concrete user question",
                    suggested_action="State the concrete user question before the source packet or event table.",
                )
            )

        if re.search(r"`?/home/[^`\s]*", text):
            findings.append(
                Finding(
                    severity="error",
                    rule_id="R14_SIDECAR_SHAPE",
                    file=ctx.rel(md_path),
                    message="sidecar contains a machine-local home-directory path",
                    suggested_action="Replace local absolute paths with project-relative paths.",
                )
            )

        backticked_refs = _extract_backticked_paths(text)
        absolute_refs = [ref for ref in backticked_refs if ref.startswith("/")]
        if absolute_refs:
            findings.append(
                Finding(
                    severity="error",
                    rule_id="R14_SIDECAR_SHAPE",
                    file=ctx.rel(md_path),
                    message=f"sidecar contains absolute path references: {', '.join(sorted(set(absolute_refs)))}",
                    suggested_action="Use project-relative source backlinks only.",
                )
            )

        events = _sidecar_event_blocks(text)
        if not events:
            findings.append(
                Finding(
                    severity="error",
                    rule_id="R14_SIDECAR_SHAPE",
                    file=ctx.rel(md_path),
                    message="sidecar has no event replay entries",
                    suggested_action="Add at least one `### Event ...` block under Event Replay Set.",
                )
            )
        for heading, block in events:
            for field in SIDECAR_EVENT_FIELDS:
                if field not in block:
                    findings.append(
                        Finding(
                            severity="error",
                            rule_id="R14_SIDECAR_SHAPE",
                            file=ctx.rel(md_path),
                            message=f"{heading} is missing required field: {field}",
                            suggested_action="Fill the required sidecar event field; lint checks structure, not sidecar truth.",
                        )
                    )

        if "lgrc-style role:" not in lowered:
            findings.append(
                Finding(
                    severity="error",
                    rule_id="R14_SIDECAR_SHAPE",
                    file=ctx.rel(md_path),
                    message="sidecar has no LGRC-style role field",
                    suggested_action="Add manually-authored LGRC-style role fields; do not infer them from graph shape.",
                )
            )

        comparison_text = _section_content(text, "## Comparison Against Existing Surfaces").lower()
        for term in SIDECAR_COMPARISON_TERMS:
            if term not in comparison_text:
                findings.append(
                    Finding(
                        severity="error",
                        rule_id="R14_SIDECAR_SHAPE",
                        file=ctx.rel(md_path),
                        message=f"sidecar comparison section does not mention {term!r}",
                        suggested_action="State explicitly where the sidecar loses or adds value relative to existing surfaces.",
                    )
                )

        bdd_text = _section_content(text, "## BDD Acceptance Check").lower()
        for term in SIDECAR_BDD_TERMS:
            if term not in bdd_text:
                findings.append(
                    Finding(
                        severity="error",
                        rule_id="R14_SIDECAR_SHAPE",
                        file=ctx.rel(md_path),
                        message=f"sidecar BDD section does not mention {term!r}",
                        suggested_action="Add the required BDD acceptance scenario label.",
                    )
                )

        unsafe_sorting = re.search(
            r"(default[- ]sort|sort(?:ed|ing)? by)\s+"
            r"(budget|weight|event count|activity|recency)",
            lowered,
        )
        if unsafe_sorting and "non-ranking" not in lowered:
            findings.append(
                Finding(
                    severity="error",
                    rule_id="R14_SIDECAR_SHAPE",
                    file=ctx.rel(md_path),
                    message="sidecar appears to sort by budget/weight/activity without a non-ranking diagnostic label",
                    suggested_action="Use causal/source order by default, or explicitly label diagnostic sorting as non-ranking.",
                )
            )

        runtime_claim = re.search(r"\bpygrc runtime\b", lowered)
        if runtime_claim and "not pygrc runtime" not in lowered and "runtime evidence" not in lowered:
            findings.append(
                Finding(
                    severity="error",
                    rule_id="R14_SIDECAR_SHAPE",
                    file=ctx.rel(md_path),
                    message="sidecar appears to make a PyGRC runtime claim without explicit runtime evidence",
                    suggested_action="Remove the runtime claim or link explicit runtime evidence.",
                )
            )

    return findings


def run_lint(ctx: LintContext) -> list[Finding]:
    checks = [
        check_r1_filename_integrity,
        check_r2_referenced_file_existence,
        check_r3_fingerprint_reconciliation,
        check_r4_fingerprint_json_minimal,
        check_r5_required_section_presence,
        check_r6_response_maintenance_basics,
        check_r7_weak_chain_detection,
        check_r8_implementation_reconciliation,
        check_r9_structural_coverage,
        check_r10_surface_reconciliation,
        check_r11_nested_basin_consistency,
        check_r12_ph3_evidence_state,
        check_r13_iteration_discipline,
        check_r14_sidecar_shape,
    ]
    findings: list[Finding] = []
    for check in checks:
        try:
            findings.extend(check(ctx))
        except Exception as exc:  # pragma: no cover - defensive safety net
            findings.append(
                Finding(
                    severity="error",
                    rule_id="R10_SURFACE_RECONCILIATION",
                    file=ctx.rel(ctx.basin_path),
                    message=f"internal lint failure in {check.__name__}: {exc}",
                    suggested_action="Fix linter runtime error before trusting results.",
                )
            )
    return findings


def _print_grouped_r5_lightweight(
    group: list[Finding],
    *,
    show_grouped_details: bool,
) -> None:
    lightweight = [
        finding
        for finding in group
        if finding.severity == "warning" and finding.message == LIGHTWEIGHT_VALIDATION_MESSAGE
    ]
    others = [finding for finding in group if finding not in lightweight]

    rendered_count = len(others) + (1 if lightweight else 0)
    print(f"R5_REQUIRED_SECTION_PRESENCE ({rendered_count} findings)")

    for finding in others:
        print(f"- [{finding.severity}] {finding.file}: {finding.message}")
        print(f"  suggested_action: {finding.suggested_action}")

    if lightweight:
        print(f"- [warning] {len(lightweight)} files: {LIGHTWEIGHT_VALIDATION_MESSAGE}")
        print(f"  suggested_action: {lightweight[0].suggested_action}")
        if show_grouped_details:
            print("  grouped_files:")
            for finding in lightweight:
                print(f"  - {finding.file}")

    print("")


def print_findings(findings: list[Finding], *, show_grouped_details: bool = False) -> None:
    grouped: dict[str, list[Finding]] = {}
    for finding in findings:
        grouped.setdefault(finding.rule_id, []).append(finding)

    if not findings:
        print("No findings.")
        return

    for rule_id in RULE_ORDER:
        group = grouped.get(rule_id, [])
        if not group:
            continue
        if rule_id == "R5_REQUIRED_SECTION_PRESENCE":
            _print_grouped_r5_lightweight(group, show_grouped_details=show_grouped_details)
            continue
        print(f"{rule_id} ({len(group)} findings)")
        for finding in group:
            print(f"- [{finding.severity}] {finding.file}: {finding.message}")
            print(f"  suggested_action: {finding.suggested_action}")
        print("")

    for rule_id in sorted(set(grouped) - set(RULE_ORDER)):
        group = grouped[rule_id]
        print(f"{rule_id} ({len(group)} findings)")
        for finding in group:
            print(f"- [{finding.severity}] {finding.file}: {finding.message}")
            print(f"  suggested_action: {finding.suggested_action}")
        print("")

    error_count = sum(1 for f in findings if f.severity == "error")
    warning_count = sum(1 for f in findings if f.severity == "warning")
    note_count = sum(1 for f in findings if f.severity == "note")
    print(f"Summary: errors={error_count}, warnings={warning_count}, notes={note_count}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run v1/v2 protocol lint checks for an implementation-local basin."
    )
    parser.add_argument("basin_path", help="Path to the target basin directory.")
    parser.add_argument(
        "--json-output",
        help="Optional file path to write raw findings JSON.",
    )
    parser.add_argument(
        "--show-grouped-details",
        action="store_true",
        help="Show per-file details for grouped repeated warnings in text output.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    repo_root = find_repo_root(Path(__file__))
    basin_path = Path(args.basin_path)
    if not basin_path.exists():
        print(f"Target basin does not exist: {basin_path}", file=sys.stderr)
        return 2

    ctx = LintContext(repo_root=repo_root, basin_path=basin_path)
    findings = run_lint(ctx)
    print_findings(findings, show_grouped_details=args.show_grouped_details)

    if args.json_output:
        output_path = Path(args.json_output)
        payload = [asdict(f) for f in findings]
        output_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    return 1 if any(f.severity == "error" for f in findings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
