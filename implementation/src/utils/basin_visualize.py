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
            node = {
                "id": node_id,
                "original_id": original_id,
                "kind": str(raw_node.get("kind", "unknown")),
                "path": node_path,
                "status": raw_node.get("status"),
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

    events, ordering = derive_events(nodes, edges)
    return {
        "metadata": {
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
      display: grid;
      grid-template-rows: auto auto minmax(0, 1fr);
      background: var(--panel);
      min-width: 0;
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
    .event-text, .details, .legend {{
      color: var(--muted);
      font-size: 13px;
      line-height: 1.45;
      overflow-wrap: anywhere;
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
    .node {{ stroke: #ffffff; stroke-width: 1.5; cursor: pointer; }}
    .node.dimmed {{ }}
    .node.active {{ stroke: var(--focus); stroke-width: 4; }}
    .link {{ stroke-opacity: 0.34; fill: none; }}
    .link.dimmed {{ }}
    .link.active {{ stroke: var(--focus); stroke-opacity: 0.85; stroke-width: 3; }}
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
      aside {{ min-height: 380px; }}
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
      "expands-to": "#c67a1c",
      unknown: "#8b949e"
    }};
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

    const svg = d3.select("#graph");
    const width = {DEFAULT_WIDTH};
    const height = {DEFAULT_HEIGHT};
    const root = svg.append("g");
    const linkLayer = root.append("g");
    const nodeLayer = root.append("g");
    const labelLayer = root.append("g");
    svg.call(d3.zoom().scaleExtent([0.15, 5]).on("zoom", event => root.attr("transform", event.transform)));

    const simulationLinks = edges.map(edge => ({{...edge}}));
    const simulation = d3.forceSimulation(nodes)
      .force("link", d3.forceLink(simulationLinks).id(d => d.id).distance(d => d.type === "expands-to" ? 110 : 76).strength(0.34))
      .force("charge", d3.forceManyBody().strength(-145))
      .force("center", d3.forceCenter(width / 2, height / 2))
      .force("collision", d3.forceCollide().radius(d => radius(d) + 5));
    for (let i = 0; i < 180; i += 1) simulation.tick();
    simulation.alpha(0.12).restart();

    const link = linkLayer.selectAll("line")
      .data(simulationLinks, d => d.id)
      .join("line")
      .attr("class", "link")
      .attr("stroke", d => edgeColor[d.type] || edgeColor.unknown)
      .attr("stroke-width", d => d.derived ? 2.4 : Math.max(1, Math.sqrt(Number(d.weight) || 1)));

    const node = nodeLayer.selectAll("circle")
      .data(nodes, d => d.id)
      .join("circle")
      .attr("class", "node")
      .attr("r", d => radius(d))
      .attr("fill", d => colorByKind[d.kind] || colorByKind.unknown)
      .on("click", (_, d) => showNodeDetails(d))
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
    d3.select("#legend").selectAll(".legend-row")
      .data(kinds)
      .join("div")
      .attr("class", "legend-row")
      .html(kind => `<span class="swatch" style="background:${{colorByKind[kind] || colorByKind.unknown}}"></span><span>${{escapeHtml(kind)}}</span>`);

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

    setSequence(currentSequence);

    simulation.on("tick", () => {{
      link
        .attr("x1", d => d.source.x)
        .attr("y1", d => d.source.y)
        .attr("x2", d => d.target.x)
        .attr("y2", d => d.target.y);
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

    function setSequence(next) {{
      currentSequence = Math.max(-1, Math.min(data.events.length - 1, next));
      slider.value = currentSequence;
      const active = data.events[currentSequence];
      document.getElementById("event-title").textContent = active ? `${{active.sequence + 1}}. ${{active.label}}` : "Start";
      document.getElementById("event-text").textContent = active ? `${{active.explanation}} (${{active.ordering_strategy}}, ${{replayMode}} mode)` : `${{replayMode}} mode before the first event.`;

      node
        .classed("dimmed", d => isBeforeEvent(d))
        .classed("active", d => active && active.node_id === d.id)
        .transition().duration(180)
        .style("opacity", d => nodeOpacity(d))
        .attr("r", d => active && active.node_id === d.id ? timeRadius(d) + 5 : timeRadius(d));

      link
        .classed("dimmed", d => isBeforeEvent(d))
        .classed("active", d => active && active.edge_id === d.id)
        .transition().duration(180)
        .style("stroke-opacity", d => linkOpacity(d))
        .attr("stroke-width", d => active && active.edge_id === d.id ? 4 : (d.derived ? 2.4 : Math.max(1, Math.sqrt(Number(d.weight) || 1))));

      label
        .transition().duration(180)
        .style("opacity", d => labelOpacity(d));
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

    function isBeforeEvent(d) {{
      return d.visibleAt > currentSequence;
    }}

    function nodeOpacity(d) {{
      if (!isBeforeEvent(d)) return ageOpacity(d.visibleAt);
      return replayMode === "growth" ? 0 : 0.10;
    }}

    function linkOpacity(d) {{
      if (!isBeforeEvent(d)) return edgeOpacity(d.visibleAt);
      return replayMode === "growth" ? 0 : 0.05;
    }}

    function labelOpacity(d) {{
      if (!isBeforeEvent(d)) return 0.86;
      return replayMode === "growth" ? 0 : 0.04;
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
        <p>status: ${{escapeHtml(d.status || "none")}}</p>
        <p>agent: ${{escapeHtml(d.agent || "none")}}</p>
        <p>date: ${{escapeHtml(d.date || "none")}}</p>
        <p>basin: ${{escapeHtml(d.source_basin_path)}}</p>
        <p>path: ${{escapeHtml(d.path)}}</p>
        <p>degree: ${{d.degree}} (in ${{d.in_degree}}, out ${{d.out_degree}})</p>`;
    }}

    function showEdgeDetails(d) {{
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
