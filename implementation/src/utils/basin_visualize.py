#!/usr/bin/env python3
"""Extract basin graph lineage data for visualization."""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
from pathlib import Path
from typing import Any


SUPPORTED_GRAPH_VERSIONS = {"0.1", "0.2", "0.3"}
GRAPH_RELATIVE_PATH = Path("artifact-space") / "graph.json"
DEFAULT_WIDTH = 1280
DEFAULT_HEIGHT = 820
VISUALIZATION_VERSION = "0.2"
SOURCE_STATUS_VISUAL_STATUSES = {
    "accepted",
    "blocked",
    "blocker",
    "draft",
    "in-use",
    "mixed",
    "mixed-positive",
    "not-ready",
    "promotion-ready",
    "recorded",
    "repair-needed",
    "repaired",
    "review",
}


class VisualizationError(RuntimeError):
    pass


def normalize_rel_path(value: str) -> str:
    normalized = value.replace("\\", "/").strip()
    while normalized.startswith("./"):
        normalized = normalized[2:]
    normalized = normalized.rstrip("/")
    return normalized or "."


def path_to_posix(path: Path) -> str:
    return path.as_posix()


def rel_to(path: Path, root: Path) -> str:
    return path_to_posix(path.resolve().relative_to(root.resolve()))


def join_rel(base: str, child: str) -> str:
    base = normalize_rel_path(base)
    child = normalize_rel_path(child)
    if child == ".":
        return base
    if base == ".":
        return child
    return normalize_rel_path(f"{base}/{child}")


def iteration_number(filename: str) -> int | None:
    match = re.match(r"iteration-(\d+)\.md$", filename)
    if not match:
        return None
    return int(match.group(1))


def normalize_status_value(value: Any) -> str:
    normalized = str(value or "").strip().lower().replace("_", "-")
    return normalized or "recorded"


def read_visual_status_text(graph_basin_root: Path, node_path: str) -> str:
    if node_path in {"", "."}:
        return ""
    path = graph_basin_root / node_path
    if not path.is_file():
        return ""
    try:
        return path.read_text(encoding="utf-8")
    except OSError:
        return ""


def content_state_match(text: str, state: str) -> bool:
    state_pattern = re.escape(state)
    return bool(
        re.search(
            rf"(?:current readiness state|current state|promotion state|authorization state|final verdict)\s*:"
            rf"[\s`a-z-]*{state_pattern}\b",
            text,
            flags=re.IGNORECASE,
        )
    )


def derive_visual_status(
    *,
    raw_status: Any,
    kind: str,
    original_id: str,
    node_path: str,
    artifact_text: str,
) -> tuple[str, str, bool]:
    source_status = normalize_status_value(raw_status)
    if source_status in SOURCE_STATUS_VISUAL_STATUSES and source_status not in {"recorded", "draft"}:
        return source_status, f"source status: {source_status}", False

    context = f"{original_id}\n{node_path}\n{artifact_text}".lower()

    if content_state_match(context, "ready-for-protocols-v5-implementation") or content_state_match(
        context, "ready_for_protocols_v5_implementation"
    ):
        return "promotion-ready", "derived from current ready_for_protocols_v5_implementation state", True

    if (
        content_state_match(context, "not-ready-for-protocols-v5-implementation")
        or content_state_match(context, "not_ready_for_protocols_v5_implementation")
        or re.search(r"\bnot[_ -]ready[_ -]for[_ -]protocols[_/-]v5[_ -]implementation\b", context)
        or re.search(r"\bnot ready for `?protocols/v5`?\b", context)
    ):
        return "not-ready", "derived from explicit not-ready promotion state", True

    if re.search(r"\b(?:validation polarity|returnability result)\s*:\s*(?:blocker|blocked)\b", context):
        return "blocker", "derived from blocker validation/result line", True

    if re.search(r"\baccepted[_-]after[_-][a-z0-9_-]*repair\b", context):
        return "repaired", "derived from accepted-after-repair verdict", True
    if re.search(r"\b(?:conditional-positive repaired|repair(?:ed)? and accepted|satisfied after small repair)\b", context):
        return "repaired", "derived from repaired positive outcome", True

    if re.search(r"\b(?:repair required|required repairs|repair-needed|needs repair)\b", context):
        return "repair-needed", "derived from explicit repair requirement", True

    if re.search(r"\b(?:validation polarity|returnability result)\s*:\s*mixed(?:-positive)?\b", context):
        return "mixed-positive", "derived from mixed validation/result line", True
    if re.search(r"\b(?:bounded mixed-positive|mixed-positive)\b", context):
        return "mixed-positive", "derived from mixed-positive outcome language", True

    if re.search(r"\b(?:validation polarity|returnability result)\s*:\s*(?:positive|conditional-positive)\b", context):
        return "accepted", "derived from positive validation/result line", True
    if re.search(r"\b(?:accepted[_-]for|accepted as|accepted for|fit:\s*accepted|accept as)\b", context):
        return "accepted", "derived from accepted outcome language", True

    if "review" in original_id.lower() or "review" in node_path.lower():
        return "review", "derived from review artifact identity", True

    if kind == "basin" and source_status == "recorded":
        return "in-use", "derived from basin node fallback", True

    return source_status, f"source status: {source_status}", False


def extract_iteration_outputs(basin_root: Path) -> dict[str, int]:
    outputs: dict[str, int] = {}
    for path in sorted(basin_root.glob("iteration-*.md"), key=lambda p: iteration_number(p.name) or 0):
        number = iteration_number(path.name)
        if number is None:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        in_outputs = False
        for line in text.splitlines():
            if line.startswith("## Outputs"):
                in_outputs = True
                continue
            if in_outputs and line.startswith("## "):
                break
            if not in_outputs:
                continue
            for match in re.finditer(r"`([^`]+)`", line):
                output = normalize_rel_path(match.group(1))
                outputs.setdefault(output, number)
    return outputs


def graph_paths_for_basin(basin_root: Path, *, recursive: bool) -> list[Path]:
    root_graph = basin_root / GRAPH_RELATIVE_PATH
    if not root_graph.exists():
        raise VisualizationError(f"missing graph registry: {GRAPH_RELATIVE_PATH.as_posix()}")
    if not recursive:
        return [root_graph]

    graph_paths = [root_graph]
    for graph_path in sorted(basin_root.rglob(GRAPH_RELATIVE_PATH.as_posix())):
        if graph_path == root_graph:
            continue
        rel_parts = graph_path.relative_to(basin_root).parts
        if rel_parts and rel_parts[0] == "refinements":
            graph_paths.append(graph_path)
    return graph_paths


def load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise VisualizationError(f"malformed JSON in {path.name}: {exc}") from exc
    except OSError as exc:
        raise VisualizationError(f"failed to read {path}: {exc}") from exc


def namespace_id(namespace: str, original_id: str) -> str:
    return f"{namespace}::{original_id}"


def graph_namespace(graph_rel: str) -> str:
    return "root" if graph_rel == "." else graph_rel


def load_graph_records(basin_root: Path, *, recursive: bool) -> list[dict[str, Any]]:
    basin_root = basin_root.resolve()
    records: list[dict[str, Any]] = []
    for graph_index, graph_path in enumerate(graph_paths_for_basin(basin_root, recursive=recursive)):
        graph = load_json(graph_path)
        version = str(graph.get("version", ""))
        if version not in SUPPORTED_GRAPH_VERSIONS:
            raise VisualizationError(
                f"unsupported graph version {version!r} in {rel_to(graph_path, basin_root)}"
            )
        nodes = graph.get("nodes")
        edges = graph.get("edges")
        if not isinstance(nodes, list) or not isinstance(edges, list):
            raise VisualizationError(f"graph must contain list nodes and edges: {rel_to(graph_path, basin_root)}")

        graph_basin_root = graph_path.parent.parent
        graph_rel = normalize_rel_path(rel_to(graph_basin_root, basin_root))
        records.append(
            {
                "graph": graph,
                "graph_index": graph_index,
                "graph_path": graph_path,
                "source_graph_path": normalize_rel_path(rel_to(graph_path, basin_root)),
                "source_basin_path": graph_rel,
                "graph_basin_root": graph_basin_root,
                "namespace": graph_namespace(graph_rel),
                "iteration_outputs": extract_iteration_outputs(graph_basin_root),
            }
        )
    return records


def normalize_basin_family(basin_root: Path, *, recursive: bool = False) -> dict[str, Any]:
    basin_root = basin_root.resolve()
    records = load_graph_records(basin_root, recursive=recursive)
    nodes: list[dict[str, Any]] = []
    edges: list[dict[str, Any]] = []
    node_by_id: dict[str, dict[str, Any]] = {}
    root_node_by_basin_path: dict[str, str] = {}
    warnings: list[str] = []

    for record in records:
        graph = record["graph"]
        node_id_map: dict[str, str] = {}
        basin_id = str(graph.get("basin_id", record["source_basin_path"]))
        for node_index, raw_node in enumerate(graph["nodes"]):
            if not isinstance(raw_node, dict):
                warnings.append(f"ignored non-object node in {record['source_graph_path']} at index {node_index}")
                continue
            original_id = str(raw_node.get("id", f"node-{node_index}"))
            node_id = namespace_id(record["namespace"], original_id)
            node_id_map[original_id] = node_id
            node_path = normalize_rel_path(str(raw_node.get("path", "")))
            iteration = record["iteration_outputs"].get(node_path)
            kind = str(raw_node.get("kind", "unknown"))
            artifact_text = read_visual_status_text(record["graph_basin_root"], node_path)
            visual_status, visual_status_basis, visual_status_derived = derive_visual_status(
                raw_status=raw_node.get("status"),
                kind=kind,
                original_id=original_id,
                node_path=node_path,
                artifact_text=artifact_text,
            )
            node = {
                "id": node_id,
                "original_id": original_id,
                "kind": kind,
                "path": node_path,
                "status": raw_node.get("status"),
                "visual_status": visual_status,
                "visual_status_basis": visual_status_basis,
                "visual_status_derived": visual_status_derived,
                "agent": raw_node.get("agent"),
                "date": raw_node.get("date"),
                "tags": raw_node.get("tags", []),
                "weight": raw_node.get("weight"),
                "budget": raw_node.get("budget"),
                "basin_id": basin_id,
                "source_basin_path": record["source_basin_path"],
                "source_graph_path": record["source_graph_path"],
                "graph_version": str(graph.get("version", "")),
                "graph_index": record["graph_index"],
                "graph_node_index": node_index,
                "iteration": iteration,
                "in_degree": 0,
                "out_degree": 0,
                "degree": 0,
            }
            nodes.append(node)
            node_by_id[node_id] = node
            if node["kind"] == "basin" and node_path == ".":
                root_node_by_basin_path[record["source_basin_path"]] = node_id

        record["node_id_map"] = node_id_map

    for record in records:
        graph = record["graph"]
        basin_id = str(graph.get("basin_id", record["source_basin_path"]))
        node_id_map = record["node_id_map"]
        for edge_index, raw_edge in enumerate(graph["edges"]):
            if not isinstance(raw_edge, dict):
                warnings.append(f"ignored non-object edge in {record['source_graph_path']} at index {edge_index}")
                continue
            original_source = str(raw_edge.get("source", ""))
            original_target = str(raw_edge.get("target", ""))
            source_id = node_id_map.get(original_source, namespace_id(record["namespace"], original_source))
            target_id = node_id_map.get(original_target, namespace_id(record["namespace"], original_target))
            edge_type = str(raw_edge.get("type", "unknown"))
            edge = {
                "id": f"{record['namespace']}::edge:{edge_index}",
                "source": source_id,
                "target": target_id,
                "original_source": original_source,
                "original_target": original_target,
                "type": edge_type,
                "weight": raw_edge.get("weight"),
                "polarity": raw_edge.get("polarity"),
                "notes": raw_edge.get("notes"),
                "basin_id": basin_id,
                "source_basin_path": record["source_basin_path"],
                "source_graph_path": record["source_graph_path"],
                "graph_index": record["graph_index"],
                "graph_edge_index": edge_index,
                "derived": False,
            }
            edges.append(edge)

    derived_index = 0
    for node in list(nodes):
        if node["kind"] != "basin" or node["path"] == ".":
            continue
        target_basin_path = join_rel(node["source_basin_path"], node["path"])
        parent_root = root_node_by_basin_path.get(node["source_basin_path"])
        target_root = root_node_by_basin_path.get(target_basin_path)
        if not target_root:
            continue
        edges.append(
            {
                "id": f"derived::expands-to:{derived_index}",
                "source": node["id"],
                "target": target_root,
                "original_source": node["original_id"],
                "original_target": target_root,
                "type": "expands-to",
                "weight": None,
                "polarity": None,
                "notes": "derived link from parent basin node to child graph root",
                "basin_id": node["basin_id"],
                "source_basin_path": node["source_basin_path"],
                "source_graph_path": node["source_graph_path"],
                "graph_index": node["graph_index"],
                "graph_edge_index": derived_index,
                "derived": True,
            }
        )
        derived_index += 1
        if parent_root and parent_root != target_root:
            parent_node = node_by_id.get(parent_root)
            edges.append(
                {
                    "id": f"derived::contains-basin:{derived_index}",
                    "source": parent_root,
                    "target": target_root,
                    "original_source": parent_node["original_id"] if parent_node else parent_root,
                    "original_target": target_root,
                    "type": "contains-basin",
                    "weight": None,
                    "polarity": None,
                    "notes": "derived direct hierarchy link from parent basin root to child graph root",
                    "basin_id": node["basin_id"],
                    "source_basin_path": node["source_basin_path"],
                    "source_graph_path": node["source_graph_path"],
                    "graph_index": node["graph_index"],
                    "graph_edge_index": derived_index,
                    "derived": True,
                }
            )
            derived_index += 1

    for edge in edges:
        source = node_by_id.get(edge["source"])
        target = node_by_id.get(edge["target"])
        if source is None:
            warnings.append(f"edge source not found: {edge['source']}")
        else:
            source["out_degree"] += 1
        if target is None:
            warnings.append(f"edge target not found: {edge['target']}")
        else:
            target["in_degree"] += 1
    for node in nodes:
        node["degree"] = node["in_degree"] + node["out_degree"]

    visual_status_counts: dict[str, int] = {}
    for node in nodes:
        visual_status = str(node.get("visual_status") or "recorded")
        visual_status_counts[visual_status] = visual_status_counts.get(visual_status, 0) + 1

    events, ordering = derive_events(nodes, edges)
    return {
        "metadata": {
            "visualization_version": VISUALIZATION_VERSION,
            "visual_status_counts": dict(sorted(visual_status_counts.items())),
            "visual_status_derivation": (
                "source status is preserved; visual_status is derived from source status "
                "or artifact outcome language for aura coloring only"
            ),
            "root_basin_name": basin_root.name,
            "recursive": recursive,
            "graph_count": len(records),
            "node_count": len(nodes),
            "edge_count": len(edges),
            "derived_edge_count": derived_index,
            "source_graphs": [
                {
                    "basin_id": str(record["graph"].get("basin_id", record["source_basin_path"])),
                    "graph_version": str(record["graph"].get("version", "")),
                    "source_basin_path": record["source_basin_path"],
                    "source_graph_path": record["source_graph_path"],
                }
                for record in records
            ],
            "ordering": ordering,
            "warnings": warnings,
        },
        "nodes": nodes,
        "edges": edges,
        "events": events,
    }


def node_order_info(node: dict[str, Any]) -> dict[str, Any]:
    if node.get("date"):
        value = str(node["date"])
        return {
            "strategy": "timestamp",
            "timestamp": value,
            "iteration": node.get("iteration"),
            "sort_key": (0, value, node["graph_index"], node["graph_node_index"], node["id"]),
        }
    if node.get("iteration") is not None:
        value = int(node["iteration"])
        return {
            "strategy": "iteration",
            "timestamp": None,
            "iteration": value,
            "sort_key": (1, value, node["graph_index"], node["graph_node_index"], node["id"]),
        }
    if node.get("graph_index") is not None and node.get("graph_node_index") is not None:
        return {
            "strategy": "graph_insertion",
            "timestamp": None,
            "iteration": None,
            "sort_key": (2, node["graph_index"], node["graph_node_index"], node["id"]),
        }
    return {
        "strategy": "deterministic_path_id",
        "timestamp": None,
        "iteration": None,
        "sort_key": (3, node.get("path") or "", node["id"]),
    }


def edge_order_info(edge: dict[str, Any], node_infos: dict[str, dict[str, Any]]) -> dict[str, Any]:
    candidates = [
        node_infos[node_id]
        for node_id in (edge.get("source"), edge.get("target"))
        if node_id in node_infos
    ]
    if candidates:
        selected = max(candidates, key=lambda item: item["sort_key"])
        return {
            "strategy": selected["strategy"],
            "timestamp": selected.get("timestamp"),
            "iteration": selected.get("iteration"),
            "sort_key": (*selected["sort_key"], 1, edge["id"]),
        }
    return {
        "strategy": "graph_insertion",
        "timestamp": None,
        "iteration": None,
        "sort_key": (2, edge["graph_index"], edge["graph_edge_index"], 1, edge["id"]),
    }


def derive_events(nodes: list[dict[str, Any]], edges: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    events: list[dict[str, Any]] = []
    node_infos = {node["id"]: node_order_info(node) for node in nodes}

    for node in nodes:
        info = node_infos[node["id"]]
        events.append(
            {
                "event_id": f"event:node:{node['id']}",
                "event_type": "node_birth",
                "source_basin": node["source_basin_path"],
                "node_id": node["id"],
                "edge_id": None,
                "timestamp": info.get("timestamp"),
                "iteration": info.get("iteration"),
                "label": f"{node['kind']} {node['original_id']}",
                "explanation": f"Node appears from {node['source_graph_path']}",
                "ordering_strategy": info["strategy"],
                "_sort_key": info["sort_key"],
            }
        )

    for edge in edges:
        info = edge_order_info(edge, node_infos)
        events.append(
            {
                "event_id": f"event:edge:{edge['id']}",
                "event_type": "edge_birth",
                "source_basin": edge["source_basin_path"],
                "node_id": None,
                "edge_id": edge["id"],
                "timestamp": info.get("timestamp"),
                "iteration": info.get("iteration"),
                "label": f"{edge['type']} edge",
                "explanation": f"Edge links {edge['source']} to {edge['target']}",
                "ordering_strategy": info["strategy"],
                "_sort_key": info["sort_key"],
            }
        )

    events.sort(key=lambda event: event["_sort_key"])
    strategies_used = sorted({str(event["ordering_strategy"]) for event in events})
    for sequence, event in enumerate(events):
        event["sequence"] = sequence
        del event["_sort_key"]

    ordering = {
        "strategy": strategies_used[0] if len(strategies_used) == 1 else "mixed",
        "strategies_used": strategies_used,
        "mixed": len(strategies_used) > 1,
        "event_count": len(events),
    }
    return events, ordering


def write_json_output(data: dict[str, Any], output_path: Path | None, *, pretty: bool) -> None:
    text = json.dumps(data, indent=2 if pretty else None, sort_keys=pretty)
    if pretty:
        text += "\n"
    if output_path is None:
        print(text)
        return
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")


def json_for_html(data: dict[str, Any]) -> str:
    return json.dumps(data, separators=(",", ":")).replace("</", "<\\/")


def d3_reference_for_html(
    *,
    output_path: Path,
    d3_path: Path | None,
    d3_url: str | None,
    self_contained: bool,
) -> str:
    if d3_url and (d3_path or self_contained):
        raise VisualizationError("--d3-url cannot be combined with --d3-path or --self-contained")
    if self_contained and d3_path is None:
        raise VisualizationError("--self-contained requires --d3-path")
    if d3_url:
        return f'<script src="{html.escape(d3_url, quote=True)}"></script>'
    if d3_path is None:
        raise VisualizationError("HTML output requires --d3-path, --d3-url, or --self-contained")
    if not d3_path.exists():
        raise VisualizationError(f"D3 file does not exist: {d3_path}")
    if self_contained:
        return f"<script>\n{d3_path.read_text(encoding='utf-8')}\n</script>"

    relative = os.path.relpath(d3_path.resolve(), output_path.resolve().parent)
    relative = Path(relative).as_posix()
    return f'<script src="{html.escape(relative, quote=True)}"></script>'


def render_html(
    data: dict[str, Any],
    *,
    output_path: Path,
    d3_path: Path | None = None,
    d3_url: str | None = None,
    self_contained: bool = False,
) -> None:
    d3_script = d3_reference_for_html(
        output_path=output_path,
        d3_path=d3_path,
        d3_url=d3_url,
        self_contained=self_contained,
    )
    title = f"Basin Lineage - {data['metadata']['root_basin_name']}"
    payload = json_for_html(data)
    html_text = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <style>
    :root {{
      --bg: #f6f7f9;
      --panel: #ffffff;
      --ink: #1d252c;
      --muted: #5a6672;
      --line: #d8dde4;
      --accent: #2f6f7e;
      --focus: #c67a1c;
      --warn: #b8681d;
      --danger: #b7443d;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      color: var(--ink);
      background: var(--bg);
    }}
    .layout {{
      display: grid;
      grid-template-columns: minmax(0, 1fr) 340px;
      min-height: 100vh;
    }}
    main {{
      position: relative;
      min-width: 0;
      border-right: 1px solid var(--line);
      background: #fbfcfd;
    }}
    header {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      padding: 14px 18px;
      border-bottom: 1px solid var(--line);
      background: var(--panel);
    }}
    h1 {{
      margin: 0;
      font-size: 18px;
      font-weight: 650;
      letter-spacing: 0;
    }}
    .stats {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      color: var(--muted);
      font-size: 12px;
    }}
    .stat strong {{ color: var(--ink); font-weight: 650; }}
    .version {{
      color: var(--muted);
      font-size: 12px;
      font-weight: 600;
    }}
    #graph {{
      width: 100%;
      height: calc(100vh - 154px);
      min-height: 520px;
      display: block;
    }}
    .controls {{
      position: absolute;
      left: 18px;
      right: 18px;
      bottom: 18px;
      display: grid;
      grid-template-columns: auto auto auto auto minmax(160px, 1fr) auto auto;
      align-items: center;
      gap: 10px;
      padding: 12px;
      background: rgba(255,255,255,0.94);
      border: 1px solid var(--line);
      border-radius: 8px;
      box-shadow: 0 8px 26px rgba(29,37,44,0.08);
    }}
    button {{
      min-height: 34px;
      border: 1px solid #bdc6cf;
      border-radius: 6px;
      background: #ffffff;
      color: var(--ink);
      font: inherit;
      font-size: 13px;
      padding: 0 12px;
      cursor: pointer;
    }}
    button:hover {{ border-color: var(--accent); }}
    .mode-toggle {{
      display: inline-grid;
      grid-template-columns: 1fr 1fr;
      border: 1px solid #bdc6cf;
      border-radius: 6px;
      overflow: hidden;
      background: #eef2f4;
    }}
    .mode-toggle button {{
      border: 0;
      border-radius: 0;
      min-width: 76px;
      background: transparent;
    }}
    .mode-toggle button.active {{
      background: var(--accent);
      color: #fff;
    }}
    input[type="range"] {{ width: 100%; }}
    aside {{
      background: var(--panel);
      min-width: 0;
      height: 100vh;
      overflow: auto;
    }}
    .side-section {{
      padding: 16px;
      border-bottom: 1px solid var(--line);
    }}
    .side-section:last-child {{ border-bottom: 0; overflow: auto; }}
    h2 {{
      margin: 0 0 10px;
      font-size: 13px;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--muted);
    }}
    .event-title {{
      margin: 0 0 6px;
      font-size: 15px;
      font-weight: 650;
      overflow-wrap: anywhere;
    }}
    .event-text, .details, .legend, .filter-group, .search-meta {{
      color: var(--muted);
      font-size: 13px;
      line-height: 1.45;
      overflow-wrap: anywhere;
    }}
    .search-row {{
      display: grid;
      grid-template-columns: minmax(0, 1fr) auto;
      gap: 8px;
      margin-bottom: 8px;
    }}
    #artifact-search {{
      min-width: 0;
      min-height: 34px;
      border: 1px solid #bdc6cf;
      border-radius: 6px;
      color: var(--ink);
      font: inherit;
      font-size: 13px;
      padding: 0 10px;
    }}
    .filter-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      margin: 12px 0 6px;
    }}
    .filter-title {{
      color: var(--ink);
      font-size: 12px;
      font-weight: 650;
      text-transform: uppercase;
      letter-spacing: 0.06em;
    }}
    .filter-list {{
      display: grid;
      gap: 4px;
    }}
    .filter-list label {{
      display: flex;
      align-items: center;
      gap: 7px;
      min-height: 24px;
      color: var(--muted);
      font-size: 13px;
    }}
    .filter-list input {{
      flex: 0 0 auto;
      accent-color: var(--accent);
    }}
    .legend-row {{
      display: flex;
      align-items: center;
      gap: 8px;
      margin: 6px 0;
    }}
    .swatch {{
      width: 10px;
      height: 10px;
      border-radius: 50%;
      border: 1px solid rgba(0,0,0,0.18);
      flex: 0 0 auto;
    }}
    .basin-region {{
      pointer-events: none;
      stroke-width: 1.2;
      stroke-dasharray: 7 5;
      stroke-linejoin: round;
    }}
    .basin-region-label {{
      pointer-events: none;
      font-size: 11px;
      font-weight: 650;
      fill: #4b5b68;
      paint-order: stroke;
      stroke: #fff;
      stroke-width: 4px;
      stroke-linejoin: round;
    }}
    .node {{ stroke: #ffffff; stroke-width: 1.5; cursor: pointer; }}
    .node.dimmed {{ }}
    .node.active {{ stroke: var(--focus); stroke-width: 4; }}
    .node.selected {{ stroke: #1d252c; stroke-width: 3; }}
    .node.neighbor {{ stroke: var(--accent); stroke-width: 2.4; }}
    .node.search-match {{ stroke: #101820; stroke-width: 3; }}
    .status-aura {{
      pointer-events: none;
      fill: none;
      stroke-width: 5;
      stroke-linejoin: round;
    }}
    .link {{ stroke-opacity: 0.34; fill: none; }}
    .link.dimmed {{ }}
    .link.active {{ stroke: var(--focus); stroke-opacity: 0.85; stroke-width: 3; }}
    .link.neighborhood {{ stroke-opacity: 0.82; }}
    .label {{
      pointer-events: none;
      font-size: 10px;
      fill: #34404a;
      paint-order: stroke;
      stroke: #fff;
      stroke-width: 3px;
      stroke-linejoin: round;
    }}
    @media (max-width: 900px) {{
      .layout {{ grid-template-columns: 1fr; }}
      aside {{ height: auto; min-height: 380px; }}
      .controls {{ grid-template-columns: repeat(4, auto) 1fr; }}
      #event-count {{ display: none; }}
    }}
  </style>
</head>
<body>
  <div class="layout">
    <main>
      <header>
        <h1>{html.escape(title)}</h1>
        <div class="stats">
          <span class="version">v{html.escape(str(data['metadata']['visualization_version']))}</span>
          <span class="stat"><strong>{data['metadata']['graph_count']}</strong> graphs</span>
          <span class="stat"><strong>{data['metadata']['node_count']}</strong> nodes</span>
          <span class="stat"><strong>{data['metadata']['edge_count']}</strong> edges</span>
          <span class="stat"><strong>{data['metadata']['ordering']['strategy']}</strong> ordering</span>
        </div>
      </header>
      <svg id="graph" viewBox="0 0 {DEFAULT_WIDTH} {DEFAULT_HEIGHT}" role="img" aria-label="Basin lineage graph"></svg>
      <div class="controls">
        <div class="mode-toggle" role="group" aria-label="Replay mode">
          <button id="context-mode-button" class="active" type="button" aria-pressed="true">Context</button>
          <button id="growth-mode-button" type="button" aria-pressed="false">Growth</button>
        </div>
        <button id="play-button" type="button">Play</button>
        <button id="pause-button" type="button">Pause</button>
        <button id="back-button" type="button">Back</button>
        <input id="history-slider" type="range" min="-1" max="0" value="0" aria-label="History position">
        <button id="forward-button" type="button">Step</button>
        <span id="event-count" class="event-text"></span>
      </div>
    </main>
    <aside>
      <section class="side-section">
        <h2>Current Event</h2>
        <p id="event-title" class="event-title"></p>
        <p id="event-text" class="event-text"></p>
      </section>
      <section class="side-section">
        <h2>Search</h2>
        <div class="search-row">
          <input id="artifact-search" type="search" placeholder="Find artifact, basin, agent, or status" aria-label="Search artifacts">
          <button id="search-next-button" type="button">Find</button>
        </div>
        <div id="search-result-count" class="search-meta">No search active.</div>
      </section>
      <section class="side-section">
        <h2>Filters</h2>
        <div class="filter-header">
          <span class="filter-title">Kind</span>
          <button id="reset-filters-button" type="button">Reset</button>
        </div>
        <div id="kind-filters" class="filter-list"></div>
        <div class="filter-header">
          <span class="filter-title">Visual Status</span>
        </div>
        <div id="status-filters" class="filter-list"></div>
      </section>
      <section class="side-section">
        <h2>Legend</h2>
        <div id="legend" class="legend"></div>
      </section>
      <section class="side-section">
        <h2>Selection</h2>
        <div id="details" class="details">Select a node or edge.</div>
      </section>
    </aside>
  </div>
  <script id="basin-lineage-data" type="application/json">{payload}</script>
  {d3_script}
  <script>
  (() => {{
    const data = JSON.parse(document.getElementById("basin-lineage-data").textContent);
    const colorByKind = {{
      basin: "#4c6f91",
      proposal: "#2f8b57",
      implementation: "#7c62a3",
      validation: "#bd6f2f",
      interpretation: "#a04f62",
      artifact: "#6f7b2f",
      unknown: "#68737d"
    }};
    const edgeColor = {{
      "depends-on": "#75839b",
      "responds-to": "#6290a8",
      implements: "#7c62a3",
      validates: "#2f8b57",
      interprets: "#a04f62",
      refines: "#bd6f2f",
      supports: "#4f9a77",
      contradicts: "#b44a3f",
      "contains-basin": "#6d8295",
      "expands-to": "#c67a1c",
      unknown: "#8b949e"
    }};
    const NONE_STATUS = "__none__";
    const statusAura = {{
      accepted: "#d79a22",
      "promotion-ready": "#2f8b57",
      positive: "#2f8b57",
      implemented: "#2f8b57",
      "in-use": "#2f6f7e",
      "mixed-positive": "#c67a1c",
      mixed: "#c67a1c",
      "repair-needed": "#9b5f2a",
      repaired: "#7c62a3",
      "not-ready": "#b8681d",
      blocker: "#b7443d",
      blocked: "#b7443d",
      draft: "#75839b",
      review: "#4c6f91",
      recorded: "#8b949e"
    }};
    const basinRegionPalette = [
      "#6d8295",
      "#9b7a46",
      "#6f8f72",
      "#8a6f9b",
      "#b37a6b",
      "#5f8d91",
      "#9a7f5e"
    ];
    const nodes = data.nodes.map(d => ({{...d, visibleAt: Infinity}}));
    const edges = data.edges.map(d => ({{...d, visibleAt: Infinity}}));
    const nodeById = new Map(nodes.map(d => [d.id, d]));
    const edgeById = new Map(edges.map(d => [d.id, d]));
    data.events.forEach(event => {{
      if (event.node_id && nodeById.has(event.node_id)) {{
        nodeById.get(event.node_id).visibleAt = Math.min(nodeById.get(event.node_id).visibleAt, event.sequence);
      }}
      if (event.edge_id && edgeById.has(event.edge_id)) {{
        edgeById.get(event.edge_id).visibleAt = Math.min(edgeById.get(event.edge_id).visibleAt, event.sequence);
      }}
    }});
    nodes.forEach(node => {{
      node.edgeRevealTimes = [];
    }});
    edges.forEach(edge => {{
      const source = nodeById.get(edge.source);
      const target = nodeById.get(edge.target);
      if (source) source.edgeRevealTimes.push(edge.visibleAt);
      if (target) target.edgeRevealTimes.push(edge.visibleAt);
    }});
    const neighborsById = new Map(nodes.map(node => [node.id, new Set()]));
    const connectedEdgesByNodeId = new Map(nodes.map(node => [node.id, new Set()]));
    edges.forEach(edge => {{
      if (neighborsById.has(edge.source)) neighborsById.get(edge.source).add(edge.target);
      if (neighborsById.has(edge.target)) neighborsById.get(edge.target).add(edge.source);
      if (connectedEdgesByNodeId.has(edge.source)) connectedEdgesByNodeId.get(edge.source).add(edge.id);
      if (connectedEdgesByNodeId.has(edge.target)) connectedEdgesByNodeId.get(edge.target).add(edge.id);
    }});
    let selectedNodeId = null;
    let searchQuery = "";
    let searchMatchIds = new Set();
    let lastSearchResults = [];

    const svg = d3.select("#graph");
    const width = {DEFAULT_WIDTH};
    const height = {DEFAULT_HEIGHT};
    const root = svg.append("g");
    const basinLayer = root.append("g");
    const linkLayer = root.append("g");
    const auraLayer = root.append("g");
    const nodeLayer = root.append("g");
    const labelLayer = root.append("g");
    const zoomBehavior = d3.zoom()
      .scaleExtent([0.15, 5])
      .on("zoom", event => root.attr("transform", event.transform));
    svg.call(zoomBehavior);

    const basinGroups = buildBasinGroups(nodes);
    const displayLinks = edges.map(edge => ({{...edge}}));
    const simulationLinks = displayLinks.concat(buildLayoutMembershipLinks(nodes));
    const basinAnchors = buildBasinAnchors(nodes);
    const simulation = d3.forceSimulation(nodes)
      .force("link", d3.forceLink(simulationLinks).id(d => d.id).distance(d => linkDistance(d)).strength(d => linkStrength(d)))
      .force("charge", d3.forceManyBody().strength(-145))
      .force("basinX", d3.forceX(d => basinAnchorX(d)).strength(d => basinAnchorStrength(d)))
      .force("basinY", d3.forceY(d => basinAnchorY(d)).strength(d => basinAnchorStrength(d)))
      .force("center", d3.forceCenter(width / 2, height / 2))
      .force("collision", d3.forceCollide().radius(d => radius(d) + 5));
    for (let i = 0; i < 180; i += 1) simulation.tick();
    simulation.alpha(0.12).restart();

    const basinRegion = basinLayer.selectAll("path")
      .data(basinGroups, d => d.path)
      .join("path")
      .attr("class", "basin-region")
      .attr("fill", d => basinRegionColor(d))
      .attr("stroke", d => basinRegionColor(d));

    const basinRegionLabel = basinLayer.selectAll("text")
      .data(basinGroups, d => d.path)
      .join("text")
      .attr("class", "basin-region-label")
      .text(d => d.label);

    const link = linkLayer.selectAll("line")
      .data(displayLinks, d => d.id)
      .join("line")
      .attr("class", "link")
      .attr("stroke", d => edgeColor[d.type] || edgeColor.unknown)
      .attr("stroke-width", d => edgeWidth(d));

    const aura = auraLayer.selectAll("circle")
      .data(nodes, d => d.id)
      .join("circle")
      .attr("class", "status-aura")
      .attr("stroke", d => statusAuraColor(d));

    const node = nodeLayer.selectAll("circle")
      .data(nodes, d => d.id)
      .join("circle")
      .attr("class", "node")
      .attr("r", d => radius(d))
      .attr("fill", d => colorByKind[d.kind] || colorByKind.unknown)
      .on("click", (_, d) => selectNode(d))
      .call(d3.drag()
        .on("start", dragstarted)
        .on("drag", dragged)
        .on("end", dragended));

    const label = labelLayer.selectAll("text")
      .data(nodes.filter(d => d.kind === "basin" || d.degree >= 4), d => d.id)
      .join("text")
      .attr("class", "label")
      .text(d => labelForNode(d));

    link.on("click", (_, d) => showEdgeDetails(d));

    const kinds = Array.from(new Set(nodes.map(d => d.kind))).sort();
    const statuses = Array.from(new Set(nodes.map(d => normalizeStatus(visualStatus(d))))).sort((a, b) => {{
      if (a === NONE_STATUS) return -1;
      if (b === NONE_STATUS) return 1;
      return a.localeCompare(b);
    }});
    const activeKinds = new Set(kinds);
    const activeStatuses = new Set(statuses);
    renderLegend(kinds);
    renderFilterControls("kind-filters", kinds, activeKinds, value => value);
    renderFilterControls("status-filters", statuses, activeStatuses, statusLabel);

    const slider = document.getElementById("history-slider");
    slider.min = -1;
    slider.max = Math.max(0, data.events.length - 1);
    slider.value = Math.max(0, data.events.length - 1);
    document.getElementById("event-count").textContent = `${{data.events.length}} events`;
    let currentSequence = Number(slider.value);
    let replayMode = "context";
    let timer = null;
    slider.addEventListener("input", () => setSequence(Number(slider.value)));
    document.getElementById("play-button").addEventListener("click", play);
    document.getElementById("pause-button").addEventListener("click", pause);
    document.getElementById("back-button").addEventListener("click", () => setSequence(currentSequence - 1));
    document.getElementById("forward-button").addEventListener("click", () => setSequence(currentSequence + 1));
    document.getElementById("context-mode-button").addEventListener("click", () => setReplayMode("context"));
    document.getElementById("growth-mode-button").addEventListener("click", () => setReplayMode("growth"));
    document.getElementById("reset-filters-button").addEventListener("click", resetFilters);
    document.getElementById("search-next-button").addEventListener("click", selectFirstSearchResult);
    document.getElementById("artifact-search").addEventListener("input", event => updateSearch(event.target.value));
    document.getElementById("artifact-search").addEventListener("keydown", event => {{
      if (event.key === "Enter") {{
        event.preventDefault();
        selectFirstSearchResult();
      }}
      if (event.key === "Escape") {{
        event.preventDefault();
        event.target.value = "";
        updateSearch("");
      }}
    }});

    setSequence(currentSequence);

    simulation.on("tick", () => {{
      basinRegion
        .attr("d", d => basinHullPath(d.nodes));
      basinRegionLabel
        .attr("x", d => basinLabelPosition(d.nodes).x)
        .attr("y", d => basinLabelPosition(d.nodes).y);
      link
        .attr("x1", d => d.source.x)
        .attr("y1", d => d.source.y)
        .attr("x2", d => d.target.x)
        .attr("y2", d => d.target.y);
      aura
        .attr("cx", d => d.x)
        .attr("cy", d => d.y);
      node
        .attr("cx", d => d.x)
        .attr("cy", d => d.y);
      label
        .attr("x", d => d.x + timeRadius(d) + 4)
        .attr("y", d => d.y + 3);
    }});

    function radius(d) {{
      return Math.max(5, Math.min(22, 5 + Math.sqrt(Math.max(0, d.degree || 0)) * 3));
    }}

    function visibleDegree(d) {{
      if (d.visibleAt > currentSequence) return 0;
      return (d.edgeRevealTimes || []).filter(sequence => sequence <= currentSequence).length;
    }}

    function timeRadius(d) {{
      if (d.visibleAt > currentSequence) {{
        return replayMode === "growth" ? 0 : Math.max(4, radius(d) * 0.42);
      }}
      const floor = d.kind === "basin" ? 7 : 5;
      const currentDegree = visibleDegree(d);
      return Math.max(floor, Math.min(radius(d), floor + Math.sqrt(Math.max(0, currentDegree)) * 3));
    }}

    function labelForNode(d) {{
      const parts = String(d.original_id || d.id).split(":");
      return parts[parts.length - 1].slice(0, 34);
    }}

    function buildBasinGroups(nodeRows) {{
      const grouped = d3.group(nodeRows, d => d.source_basin_path || ".");
      const paths = Array.from(grouped.keys()).sort((a, b) => {{
        if (a === ".") return -1;
        if (b === ".") return 1;
        return a.localeCompare(b);
      }});
      return paths.map((path, index) => ({{
        path,
        index,
        depth: path === "." ? 0 : path.split("/refinements/").length,
        label: basinRegionLabelForPath(path),
        nodes: grouped.get(path) || []
      }}));
    }}

    function basinRegionLabelForPath(path) {{
      if (path === ".") return data.metadata.root_basin_name || "root basin";
      const parts = path.split("/");
      return parts[parts.length - 1].slice(0, 42);
    }}

    function basinRegionColor(group) {{
      return basinRegionPalette[group.index % basinRegionPalette.length];
    }}

    function basinHullPath(groupNodes) {{
      const visibleNodes = visibleNodesForBasin(groupNodes);
      if (visibleNodes.length === 0) return null;
      const points = [];
      visibleNodes.forEach(node => {{
        const baseRadius = timeRadius(node) + 24;
        const steps = 10;
        for (let i = 0; i < steps; i += 1) {{
          const angle = (Math.PI * 2 * i) / steps;
          points.push([
            node.x + Math.cos(angle) * baseRadius,
            node.y + Math.sin(angle) * baseRadius
          ]);
        }}
      }});
      const hull = d3.polygonHull(points);
      if (!hull) return null;
      return `M${{hull.map(point => point.join(",")).join("L")}}Z`;
    }}

    function basinLabelPosition(groupNodes) {{
      const visibleNodes = visibleNodesForBasin(groupNodes);
      if (visibleNodes.length === 0) return {{x: -1000, y: -1000}};
      let left = Infinity;
      let top = Infinity;
      visibleNodes.forEach(node => {{
        left = Math.min(left, node.x);
        top = Math.min(top, node.y);
      }});
      return {{x: left - 18, y: top - 24}};
    }}

    function visibleNodesForBasin(groupNodes) {{
      return groupNodes.filter(node =>
        Number.isFinite(node.x) &&
        Number.isFinite(node.y) &&
        nodePassesFilters(node) &&
        nodeOpacity(node) > 0
      );
    }}

    function setSequence(next) {{
      currentSequence = Math.max(-1, Math.min(data.events.length - 1, next));
      slider.value = currentSequence;
      const active = data.events[currentSequence];
      document.getElementById("event-title").textContent = active ? `${{active.sequence + 1}}. ${{active.label}}` : "Start";
      document.getElementById("event-text").textContent = active ? `${{active.explanation}} (${{active.ordering_strategy}}, ${{replayMode}} mode)` : `${{replayMode}} mode before the first event.`;

      updateVisualState(active);
    }}

    function setReplayMode(mode) {{
      replayMode = mode;
      const context = document.getElementById("context-mode-button");
      const growth = document.getElementById("growth-mode-button");
      context.classList.toggle("active", mode === "context");
      growth.classList.toggle("active", mode === "growth");
      context.setAttribute("aria-pressed", mode === "context" ? "true" : "false");
      growth.setAttribute("aria-pressed", mode === "growth" ? "true" : "false");
      if (mode === "growth") {{
        setSequence(-1);
      }} else {{
        setSequence(currentSequence);
      }}
    }}

    function updateVisualState(active) {{
      basinRegion
        .transition().duration(180)
        .style("fill-opacity", d => basinRegionOpacity(d))
        .style("stroke-opacity", d => basinRegionStrokeOpacity(d));

      basinRegionLabel
        .transition().duration(180)
        .style("opacity", d => basinRegionLabelOpacity(d));

      aura
        .classed("active", d => active && active.node_id === d.id)
        .classed("selected", d => selectedNodeId === d.id)
        .transition().duration(180)
        .style("opacity", d => auraOpacity(d))
        .attr("r", d => auraRadius(d, active))
        .attr("stroke", d => statusAuraColor(d));

      node
        .classed("dimmed", d => isBeforeEvent(d) || isInteractionDimmed(d))
        .classed("active", d => active && active.node_id === d.id)
        .classed("selected", d => selectedNodeId === d.id)
        .classed("neighbor", d => selectedNodeId && isNeighborNode(d) && selectedNodeId !== d.id)
        .classed("search-match", d => searchMatchIds.has(d.id))
        .transition().duration(180)
        .style("opacity", d => nodeOpacity(d))
        .style("pointer-events", d => nodeInteractive(d) ? "auto" : "none")
        .attr("r", d => active && active.node_id === d.id ? timeRadius(d) + 5 : timeRadius(d));

      link
        .classed("dimmed", d => isBeforeEvent(d) || isInteractionDimmedEdge(d))
        .classed("active", d => active && active.edge_id === d.id)
        .classed("neighborhood", d => selectedNodeId && edgeTouchesNode(d, selectedNodeId))
        .transition().duration(180)
        .style("stroke-opacity", d => linkOpacity(d))
        .style("pointer-events", d => linkInteractive(d) ? "auto" : "none")
        .attr("stroke-width", d => active && active.edge_id === d.id ? 4 : edgeWidth(d));

      label
        .transition().duration(180)
        .style("opacity", d => labelOpacity(d));
    }}

    function renderLegend(kindValues) {{
      const legend = d3.select("#legend");
      legend.html("");
      legend.append("div")
        .attr("class", "filter-title")
        .text("Kinds");
      legend.selectAll(".legend-kind")
        .data(kindValues)
        .join("div")
        .attr("class", "legend-row legend-kind")
        .html(kind => `<span class="swatch" style="background:${{colorByKind[kind] || colorByKind.unknown}}"></span><span>${{escapeHtml(kind)}}</span>`);
      legend.append("div")
        .attr("class", "filter-title")
        .style("margin-top", "12px")
        .text("Status Auras");
      legend.selectAll(".legend-status")
        .data(["promotion-ready", "accepted", "mixed-positive", "repaired", "repair-needed", "not-ready", "blocker", "in-use", "recorded"])
        .join("div")
        .attr("class", "legend-row legend-status")
        .html(status => `<span class="swatch" style="background:${{statusAura[status]}}"></span><span>${{escapeHtml(status)}}</span>`);
      legend.append("div")
        .attr("class", "filter-title")
        .style("margin-top", "12px")
        .text("Basin Regions");
      legend.append("div")
        .attr("class", "legend-row")
        .html('<span class="swatch" style="background:#6d8295; opacity:0.35"></span><span>source basin membership</span>');
    }}

    function renderFilterControls(containerId, values, activeSet, labelFn) {{
      const rows = d3.select(`#${{containerId}}`).selectAll("label")
        .data(values)
        .join("label");
      rows.html(value => `<input type="checkbox" checked data-filter-value="${{escapeHtml(value)}}"><span>${{escapeHtml(labelFn(value))}}</span>`);
      rows.select("input").on("change", function(_, value) {{
        if (this.checked) {{
          activeSet.add(value);
        }} else {{
          activeSet.delete(value);
        }}
        updateSearch(document.getElementById("artifact-search").value);
        updateVisualState(data.events[currentSequence]);
      }});
    }}

    function resetFilters() {{
      activeKinds.clear();
      kinds.forEach(kind => activeKinds.add(kind));
      activeStatuses.clear();
      statuses.forEach(status => activeStatuses.add(status));
      d3.selectAll("#kind-filters input, #status-filters input").property("checked", true);
      updateSearch(document.getElementById("artifact-search").value);
      updateVisualState(data.events[currentSequence]);
    }}

    function updateSearch(value) {{
      searchQuery = String(value || "").trim().toLowerCase();
      searchMatchIds = new Set();
      if (!searchQuery) {{
        lastSearchResults = [];
        document.getElementById("search-result-count").textContent = "No search active.";
        updateVisualState(data.events[currentSequence]);
        return;
      }}
      const allMatches = nodes.filter(d => nodeMatchesQuery(d, searchQuery));
      lastSearchResults = allMatches.filter(d => nodePassesFilters(d));
      searchMatchIds = new Set(lastSearchResults.map(d => d.id));
      if (lastSearchResults.length > 0) {{
        document.getElementById("search-result-count").textContent = `${{lastSearchResults.length}} visible match${{lastSearchResults.length === 1 ? "" : "es"}}.`;
      }} else if (allMatches.length > 0) {{
        document.getElementById("search-result-count").textContent = `${{allMatches.length}} match${{allMatches.length === 1 ? "" : "es"}} hidden by filters.`;
      }} else {{
        document.getElementById("search-result-count").textContent = "No matches.";
      }}
      updateVisualState(data.events[currentSequence]);
    }}

    function selectFirstSearchResult() {{
      if (searchQuery && lastSearchResults.length === 0) {{
        updateSearch(document.getElementById("artifact-search").value);
      }}
      if (lastSearchResults.length === 0) return;
      selectNode(lastSearchResults[0], {{center: true}});
    }}

    function selectNode(d, options = {{}}) {{
      selectedNodeId = d.id;
      showNodeDetails(d);
      updateVisualState(data.events[currentSequence]);
      if (options.center) centerOnNode(d);
    }}

    function centerOnNode(d) {{
      if (!Number.isFinite(d.x) || !Number.isFinite(d.y)) return;
      const scale = 1.35;
      const transform = d3.zoomIdentity
        .translate(width / 2 - d.x * scale, height / 2 - d.y * scale)
        .scale(scale);
      svg.transition().duration(360).call(zoomBehavior.transform, transform);
    }}

    function nodeMatchesQuery(d, query) {{
      const tags = Array.isArray(d.tags) ? d.tags.join(" ") : "";
      const haystack = [
        d.id,
        d.original_id,
        d.path,
        d.kind,
        d.status,
        d.visual_status,
        d.visual_status_basis,
        d.agent,
        d.basin_id,
        d.source_basin_path,
        tags
      ].join(" ").toLowerCase();
      return haystack.includes(query);
    }}

    function normalizeStatus(value) {{
      const text = String(value ?? "").trim().toLowerCase();
      return text || NONE_STATUS;
    }}

    function statusLabel(status) {{
      return status === NONE_STATUS ? "none" : status;
    }}

    function statusAuraColor(d) {{
      return statusAura[normalizeStatus(visualStatus(d))] || "#8b949e";
    }}

    function nodePassesFilters(d) {{
      return activeKinds.has(d.kind) && activeStatuses.has(normalizeStatus(visualStatus(d)));
    }}

    function visualStatus(d) {{
      return d.visual_status || d.status || "recorded";
    }}

    function linkPassesFilters(d) {{
      const source = nodeById.get(edgeSourceId(d));
      const target = nodeById.get(edgeTargetId(d));
      return Boolean(source && target && nodePassesFilters(source) && nodePassesFilters(target));
    }}

    function edgeSourceId(d) {{
      return d.source && d.source.id ? d.source.id : d.source;
    }}

    function edgeTargetId(d) {{
      return d.target && d.target.id ? d.target.id : d.target;
    }}

    function edgeTouchesNode(d, nodeId) {{
      return edgeSourceId(d) === nodeId || edgeTargetId(d) === nodeId;
    }}

    function edgeWidth(d) {{
      if (d.type === "contains-basin") return 1.3;
      if (d.derived && d.type === "expands-to") return 1.5;
      if (d.derived && d.type === "refines") return 1.4;
      if (d.type === "expands-to" || d.type === "refines") return 1.8;
      return d.derived ? 2.4 : Math.max(1, Math.sqrt(Number(d.weight) || 1));
    }}

    function linkDistance(d) {{
      if (d.type === "contains-basin") return 260;
      if (d.type === "layout-membership") return 120;
      if (d.type === "expands-to") return 145;
      if (d.type === "refines") return 120;
      return 76;
    }}

    function linkStrength(d) {{
      if (d.type === "contains-basin") return 0.035;
      if (d.type === "layout-membership") return 0.065;
      if (d.type === "expands-to") return 0.08;
      if (d.type === "refines") return 0.18;
      return 0.30;
    }}

    function buildBasinAnchors(nodeRows) {{
      const paths = Array.from(new Set(nodeRows.map(d => d.source_basin_path || "."))).sort((a, b) => {{
        if (a === ".") return -1;
        if (b === ".") return 1;
        return a.localeCompare(b);
      }});
      const byPath = new Map(paths.map(path => [path, {{path, children: []}}]));
      paths.forEach(path => {{
        if (path === ".") return;
        const node = byPath.get(path);
        const parent = byPath.get(parentBasinPath(path)) || byPath.get(".");
        if (node && parent) parent.children.push(node);
      }});
      const rootNode = byPath.get(".") || {{path: ".", children: []}};
      const hierarchy = d3.hierarchy(rootNode, d => d.children);
      hierarchy.sort((a, b) => a.data.path.localeCompare(b.data.path));
      d3.tree().size([height * 0.78, width * 0.76])(hierarchy);
      const anchors = new Map();
      hierarchy.each(d => anchors.set(d.data.path, {{
        x: 70 + d.y,
        y: 70 + d.x
      }}));
      return anchors;
    }}

    function parentBasinPath(path) {{
      const text = String(path || ".");
      if (text === ".") return ".";
      const marker = "/refinements/";
      const index = text.lastIndexOf(marker);
      if (index >= 0) return text.slice(0, index);
      if (text.startsWith("refinements/")) return ".";
      return ".";
    }}

    function basinAnchorX(d) {{
      const anchor = basinAnchors.get(d.source_basin_path || ".");
      return anchor ? anchor.x : width / 2;
    }}

    function basinAnchorY(d) {{
      const anchor = basinAnchors.get(d.source_basin_path || ".");
      return anchor ? anchor.y : height / 2;
    }}

    function basinAnchorStrength(d) {{
      return d.kind === "basin" && d.path === "." ? 0.12 : 0.04;
    }}

    function buildLayoutMembershipLinks(nodeRows) {{
      const rootByBasinPath = new Map();
      nodeRows.forEach(node => {{
        if (node.kind === "basin" && node.path === ".") {{
          rootByBasinPath.set(node.source_basin_path || ".", node.id);
        }}
      }});
      return nodeRows
        .filter(node => {{
          const rootId = rootByBasinPath.get(node.source_basin_path || ".");
          return rootId && node.id !== rootId;
        }})
        .map(node => ({{
          id: `layout::member:${{node.id}}`,
          source: rootByBasinPath.get(node.source_basin_path || "."),
          target: node.id,
          type: "layout-membership",
          layoutOnly: true
        }}));
    }}

    function isNeighborNode(d) {{
      if (!selectedNodeId) return false;
      if (d.id === selectedNodeId) return true;
      if (nodeInSelectedBasin(d)) return true;
      const neighbors = neighborsById.get(selectedNodeId);
      return Boolean(neighbors && neighbors.has(d.id));
    }}

    function selectedBasinPath() {{
      if (!selectedNodeId) return null;
      const selected = nodeById.get(selectedNodeId);
      if (!selected || selected.kind !== "basin" || selected.path !== ".") return null;
      return selected.source_basin_path || ".";
    }}

    function nodeInSelectedBasin(d) {{
      const basinPath = selectedBasinPath();
      return basinPath !== null && (d.source_basin_path || ".") === basinPath;
    }}

    function isInteractionDimmed(d) {{
      const selectionDims = selectedNodeId && !isNeighborNode(d);
      const searchDims = searchActive() && !searchMatchIds.has(d.id);
      return Boolean(selectionDims || searchDims);
    }}

    function isInteractionDimmedEdge(d) {{
      const sourceId = edgeSourceId(d);
      const targetId = edgeTargetId(d);
      const selectionDims = selectedNodeId && !edgeTouchesNode(d, selectedNodeId);
      const searchDims = searchActive() && !searchMatchIds.has(sourceId) && !searchMatchIds.has(targetId);
      return Boolean(selectionDims || searchDims);
    }}

    function searchActive() {{
      return Boolean(searchQuery && searchMatchIds.size > 0);
    }}

    function nodeInteractive(d) {{
      return nodeOpacity(d) > 0.08;
    }}

    function linkInteractive(d) {{
      return linkOpacity(d) > 0.05;
    }}

    function isBeforeEvent(d) {{
      return d.visibleAt > currentSequence;
    }}

    function nodeOpacity(d) {{
      if (!nodePassesFilters(d)) return 0;
      const base = isBeforeEvent(d) ? (replayMode === "growth" ? 0 : 0.10) : ageOpacity(d.visibleAt);
      if (base === 0) return 0;
      const selectionRelevant = selectedNodeId && isNeighborNode(d);
      const searchRelevant = searchActive() && searchMatchIds.has(d.id);
      if (selectedNodeId && !selectionRelevant && !searchRelevant) return Math.min(base, 0.07);
      if (searchActive() && !searchRelevant && !selectionRelevant) return Math.min(base, 0.06);
      if (searchRelevant || selectedNodeId === d.id) return Math.max(base, 0.88);
      if (selectionRelevant) return Math.max(base, 0.62);
      return base;
    }}

    function linkOpacity(d) {{
      if (!linkPassesFilters(d)) return 0;
      const base = isBeforeEvent(d) ? (replayMode === "growth" ? 0 : 0.05) : edgeOpacity(d.visibleAt);
      if (base === 0) return 0;
      const sourceId = edgeSourceId(d);
      const targetId = edgeTargetId(d);
      const selectionRelevant = selectedNodeId && edgeTouchesNode(d, selectedNodeId);
      const searchRelevant = searchActive() && (searchMatchIds.has(sourceId) || searchMatchIds.has(targetId));
      if (selectedNodeId && !selectionRelevant && !searchRelevant) return Math.min(base, 0.035);
      if (searchActive() && !searchRelevant && !selectionRelevant) return Math.min(base, 0.035);
      if (selectionRelevant) return Math.max(base, 0.72);
      if (searchRelevant) return Math.max(base, 0.58);
      if (!isBeforeEvent(d) && d.type === "contains-basin") return Math.max(base, 0.24);
      if (!isBeforeEvent(d) && d.type === "expands-to") return Math.max(base, 0.30);
      if (!isBeforeEvent(d) && d.type === "refines") return Math.max(base, 0.36);
      return base;
    }}

    function basinRegionOpacity(group) {{
      const visibleNodes = visibleNodesForBasin(group.nodes);
      if (visibleNodes.length === 0) return 0;
      const containsSelected = selectedNodeId && group.nodes.some(node => node.id === selectedNodeId || nodeInSelectedBasin(node));
      const containsSearch = searchActive() && group.nodes.some(node => searchMatchIds.has(node.id));
      if (selectedNodeId && !containsSelected && !containsSearch) return 0.025;
      if (searchActive() && !containsSearch && !containsSelected) return 0.025;
      const countOpacity = Math.min(0.12, 0.045 + visibleNodes.length * 0.0025);
      return containsSelected || containsSearch ? Math.max(countOpacity, 0.13) : countOpacity;
    }}

    function basinRegionStrokeOpacity(group) {{
      const base = basinRegionOpacity(group);
      if (base === 0) return 0;
      return Math.min(0.28, base + 0.09);
    }}

    function labelOpacity(d) {{
      if (!nodePassesFilters(d)) return 0;
      const base = isBeforeEvent(d) ? (replayMode === "growth" ? 0 : 0.04) : 0.86;
      if (base === 0) return 0;
      if (selectedNodeId && !isNeighborNode(d) && !searchMatchIds.has(d.id)) return Math.min(base, 0.05);
      if (searchActive() && !searchMatchIds.has(d.id) && !isNeighborNode(d)) return Math.min(base, 0.04);
      return base;
    }}

    function basinRegionLabelOpacity(group) {{
      if (visibleNodesForBasin(group.nodes).length === 0) return 0;
      const containsSelected = selectedNodeId && group.nodes.some(node => node.id === selectedNodeId || nodeInSelectedBasin(node));
      const containsSearch = searchActive() && group.nodes.some(node => searchMatchIds.has(node.id));
      if (containsSelected || containsSearch) return 0.82;
      if (selectedNodeId || searchActive()) return 0.12;
      return 0.38;
    }}

    function auraOpacity(d) {{
      if (!nodePassesFilters(d)) return 0;
      if (normalizeStatus(visualStatus(d)) === NONE_STATUS) return 0;
      const base = nodeOpacity(d);
      if (base <= 0) return 0;
      const normalized = normalizeStatus(visualStatus(d));
      if (normalized === "accepted" || normalized === "blocker" || normalized === "blocked") return Math.max(0.12, Math.min(0.48, base * 0.48));
      if (normalized === "mixed-positive" || normalized === "mixed") return Math.max(0.10, Math.min(0.38, base * 0.42));
      return Math.max(0.06, Math.min(0.24, base * 0.28));
    }}

    function auraRadius(d, active) {{
      const r = timeRadius(d);
      if (r <= 0) return 0;
      return r + (active && active.node_id === d.id ? 9 : 6);
    }}

    function ageOpacity(visibleAt) {{
      if (!Number.isFinite(visibleAt)) return 0.1;
      const age = currentSequence - visibleAt;
      if (age < 0) return 0.1;
      return Math.max(0.34, 1 - age / Math.max(18, data.events.length / 9));
    }}

    function edgeOpacity(visibleAt) {{
      if (!Number.isFinite(visibleAt)) return 0.05;
      return currentSequence >= visibleAt ? 0.34 : 0.05;
    }}

    function play() {{
      pause();
      timer = window.setInterval(() => {{
        if (currentSequence >= data.events.length - 1) {{
          pause();
          return;
        }}
        setSequence(currentSequence + 1);
      }}, 420);
    }}

    function pause() {{
      if (timer) window.clearInterval(timer);
      timer = null;
    }}

    function showNodeDetails(d) {{
      document.getElementById("details").innerHTML = `
        <p><strong>${{escapeHtml(d.kind)}}:</strong> ${{escapeHtml(d.original_id)}}</p>
        <p>source status: ${{escapeHtml(d.status || "none")}}</p>
        <p>visual status: ${{escapeHtml(visualStatus(d))}}</p>
        <p>visual basis: ${{escapeHtml(d.visual_status_basis || "none")}}</p>
        <p>agent: ${{escapeHtml(d.agent || "none")}}</p>
        <p>date: ${{escapeHtml(d.date || "none")}}</p>
        <p>basin: ${{escapeHtml(d.source_basin_path)}}</p>
        <p>path: ${{escapeHtml(d.path)}}</p>
        <p>degree: ${{d.degree}} (in ${{d.in_degree}}, out ${{d.out_degree}})</p>`;
    }}

    function showEdgeDetails(d) {{
      selectedNodeId = null;
      updateVisualState(data.events[currentSequence]);
      document.getElementById("details").innerHTML = `
        <p><strong>${{escapeHtml(d.type)}} edge</strong></p>
        <p>source: ${{escapeHtml(d.source.id || d.source)}}</p>
        <p>target: ${{escapeHtml(d.target.id || d.target)}}</p>
        <p>basin: ${{escapeHtml(d.source_basin_path)}}</p>
        <p>${{escapeHtml(d.notes || "")}}</p>`;
    }}

    function dragstarted(event, d) {{
      if (!event.active) simulation.alphaTarget(0.22).restart();
      d.fx = d.x;
      d.fy = d.y;
    }}
    function dragged(event, d) {{
      d.fx = event.x;
      d.fy = event.y;
    }}
    function dragended(event, d) {{
      if (!event.active) simulation.alphaTarget(0);
      d.fx = null;
      d.fy = null;
    }}

    function escapeHtml(value) {{
      return String(value ?? "").replace(/[&<>"']/g, ch => ({{
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
      }}[ch]));
    }}
  }})();
  </script>
</body>
</html>
"""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html_text, encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Extract basin lineage graph data for visualization.",
    )
    parser.add_argument("basin", type=Path, help="basin root path")
    parser.add_argument("--recursive", action="store_true", help="include refinement basin graph registries")
    parser.add_argument(
        "--dump-json",
        type=Path,
        help="write normalized graph and event data as JSON",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="write animated lineage HTML output",
    )
    parser.add_argument("--d3-path", type=Path, help="local D3 v7 file to reference from HTML")
    parser.add_argument("--d3-url", help="explicit D3 URL to reference from HTML")
    parser.add_argument(
        "--self-contained",
        action="store_true",
        help="inline the local D3 file from --d3-path into HTML",
    )
    parser.add_argument("--pretty", action="store_true", help="pretty-print JSON output")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        data = normalize_basin_family(args.basin, recursive=args.recursive)
        if args.output:
            render_html(
                data,
                output_path=args.output,
                d3_path=args.d3_path,
                d3_url=args.d3_url,
                self_contained=args.self_contained,
            )
        if args.dump_json or not args.output:
            write_json_output(data, args.dump_json, pretty=args.pretty)
    except VisualizationError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
