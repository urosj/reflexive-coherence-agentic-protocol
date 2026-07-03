import importlib.util
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
VISUALIZE_PATH = REPO_ROOT / "implementation" / "src" / "utils" / "basin_visualize.py"
INSTALLER_PATH = REPO_ROOT / "implementation" / "src" / "utils" / "install_visualization_assets.py"


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _write_graph(path: Path, *, basin_id: str, nodes: list[dict], edges: list[dict]) -> None:
    payload = {
        "version": "0.1",
        "basin_id": basin_id,
        "nodes": nodes,
        "edges": edges,
        "metadata": {
            "schema_version": "0.1",
            "capabilities": ["core-structure"],
        },
    }
    _write(path, json.dumps(payload, indent=2) + "\n")


class BasinVisualizeTests(unittest.TestCase):
    def setUp(self) -> None:
        self.visualize = _load_module("basin_visualize_test", VISUALIZE_PATH)
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_loads_single_graph_and_computes_degree_metrics(self) -> None:
        basin = self.root / "basin"
        _write_graph(
            basin / "artifact-space" / "graph.json",
            basin_id="basin",
            nodes=[
                {"id": "basin:basin", "kind": "basin", "path": ".", "date": "2026-01-01"},
                {"id": "proposal:one", "kind": "proposal", "path": "artifact-space/proposal-one.md", "date": "2026-01-02"},
                {"id": "validation:one", "kind": "validation", "path": "artifact-space/validation-one.md", "date": "2026-01-03"},
            ],
            edges=[
                {"source": "validation:one", "target": "proposal:one", "type": "validates"},
            ],
        )

        data = self.visualize.normalize_basin_family(basin)

        self.assertEqual(data["metadata"]["visualization_version"], "0.2")
        self.assertEqual(data["metadata"]["graph_count"], 1)
        self.assertEqual(data["metadata"]["node_count"], 3)
        self.assertEqual(data["metadata"]["edge_count"], 1)
        proposal = next(node for node in data["nodes"] if node["original_id"] == "proposal:one")
        validation = next(node for node in data["nodes"] if node["original_id"] == "validation:one")
        self.assertEqual(proposal["in_degree"], 1)
        self.assertEqual(validation["out_degree"], 1)
        self.assertEqual(data["metadata"]["ordering"]["strategy"], "timestamp")

    def test_recursive_graph_loading_namespaces_duplicate_ids_and_links_child_root(self) -> None:
        basin = self.root / "basin"
        child = basin / "refinements" / "child"
        _write_graph(
            basin / "artifact-space" / "graph.json",
            basin_id="parent",
            nodes=[
                {"id": "basin:parent", "kind": "basin", "path": "."},
                {"id": "basin:child", "kind": "basin", "path": "refinements/child"},
                {"id": "proposal:shared", "kind": "proposal", "path": "artifact-space/proposal-parent.md"},
            ],
            edges=[],
        )
        _write_graph(
            child / "artifact-space" / "graph.json",
            basin_id="child",
            nodes=[
                {"id": "basin:child", "kind": "basin", "path": "."},
                {"id": "proposal:shared", "kind": "proposal", "path": "artifact-space/proposal-child.md"},
            ],
            edges=[],
        )

        data = self.visualize.normalize_basin_family(basin, recursive=True)

        self.assertEqual(data["metadata"]["graph_count"], 2)
        ids = {node["id"] for node in data["nodes"]}
        self.assertIn("root::proposal:shared", ids)
        self.assertIn("refinements/child::proposal:shared", ids)
        derived = [edge for edge in data["edges"] if edge["type"] == "expands-to"]
        self.assertEqual(len(derived), 1)
        hierarchy = [edge for edge in data["edges"] if edge["type"] == "contains-basin"]
        self.assertEqual(len(hierarchy), 1)
        self.assertEqual(hierarchy[0]["source"], "root::basin:parent")
        self.assertEqual(hierarchy[0]["target"], "refinements/child::basin:child")
        self.assertEqual(data["metadata"]["derived_edge_count"], 2)

    def test_derives_visual_status_from_artifact_text_without_mutating_source_status(self) -> None:
        basin = self.root / "basin"
        _write(
            basin / "artifact-space" / "validation-mixed.md",
            "# Validation\n\n**Status:** Recorded\n\n- validation polarity: mixed-positive\n",
        )
        _write(
            basin / "artifact-space" / "interpretation-ready.md",
            "# Interpretation\n\nCurrent readiness state:\n\n```text\nready_for_protocols_v5_implementation\n```\n",
        )
        _write(
            basin / "artifact-space" / "interpretation-repaired.md",
            "# Interpretation\n\nThe review verdict was:\n\n```text\naccepted_after_small_repair\n```\n",
        )
        _write_graph(
            basin / "artifact-space" / "graph.json",
            basin_id="basin",
            nodes=[
                {"id": "validation:mixed", "kind": "validation", "path": "artifact-space/validation-mixed.md", "status": "recorded"},
                {"id": "interpretation:ready", "kind": "interpretation", "path": "artifact-space/interpretation-ready.md", "status": "recorded"},
                {"id": "interpretation:repaired", "kind": "interpretation", "path": "artifact-space/interpretation-repaired.md", "status": "recorded"},
            ],
            edges=[],
        )

        data = self.visualize.normalize_basin_family(basin)

        by_id = {node["original_id"]: node for node in data["nodes"]}
        self.assertEqual(by_id["validation:mixed"]["status"], "recorded")
        self.assertEqual(by_id["validation:mixed"]["visual_status"], "mixed-positive")
        self.assertTrue(by_id["validation:mixed"]["visual_status_derived"])
        self.assertEqual(by_id["interpretation:ready"]["visual_status"], "promotion-ready")
        self.assertEqual(by_id["interpretation:repaired"]["visual_status"], "repaired")
        self.assertEqual(data["metadata"]["visual_status_counts"]["mixed-positive"], 1)
        self.assertEqual(data["metadata"]["visual_status_counts"]["promotion-ready"], 1)
        self.assertEqual(data["metadata"]["visual_status_counts"]["repaired"], 1)

    def test_content_state_match_accepts_case_variation(self) -> None:
        text = "# Review\n\nCurrent Readiness State:\n\n```text\nREADY_FOR_PROTOCOLS_V5_IMPLEMENTATION\n```\n"

        matched = self.visualize.content_state_match(text, "ready_for_protocols_v5_implementation")

        self.assertTrue(matched)

    def test_iteration_output_fallback_is_recorded_in_event_metadata(self) -> None:
        basin = self.root / "basin"
        _write(
            basin / "iteration-2.md",
            "# Iteration 2\n\n## Outputs\n\n- `artifact-space/proposal-one.md`\n",
        )
        _write_graph(
            basin / "artifact-space" / "graph.json",
            basin_id="basin",
            nodes=[
                {"id": "basin:basin", "kind": "basin", "path": "."},
                {"id": "proposal:one", "kind": "proposal", "path": "artifact-space/proposal-one.md"},
            ],
            edges=[],
        )

        data = self.visualize.normalize_basin_family(basin)

        proposal_event = next(
            event for event in data["events"] if event["node_id"] == "root::proposal:one"
        )
        self.assertEqual(proposal_event["ordering_strategy"], "iteration")
        self.assertEqual(proposal_event["iteration"], 2)
        self.assertIn("iteration", data["metadata"]["ordering"]["strategies_used"])

    def test_cli_dump_json_uses_portable_relative_paths(self) -> None:
        basin = self.root / "basin"
        output = self.root / "out" / "visualization.json"
        _write_graph(
            basin / "artifact-space" / "graph.json",
            basin_id="basin",
            nodes=[{"id": "basin:basin", "kind": "basin", "path": "."}],
            edges=[],
        )

        code = self.visualize.main([str(basin), "--dump-json", str(output), "--pretty"])

        self.assertEqual(code, 0)
        text = output.read_text(encoding="utf-8")
        self.assertNotIn(str(self.root), text)
        payload = json.loads(text)
        self.assertEqual(payload["metadata"]["source_graphs"][0]["source_graph_path"], "artifact-space/graph.json")

    def test_cli_generates_html_with_local_d3_reference_and_replay_controls(self) -> None:
        basin = self.root / "basin"
        output_dir = self.root / "out"
        output = output_dir / "visualization.html"
        d3_path = output_dir / "assets" / "d3.v7.min.js"
        _write(d3_path, "window.d3 = window.d3 || {};\n")
        _write_graph(
            basin / "artifact-space" / "graph.json",
            basin_id="basin",
            nodes=[
                {"id": "basin:basin", "kind": "basin", "path": ".", "date": "2026-01-01"},
                {"id": "proposal:one", "kind": "proposal", "path": "artifact-space/proposal-one.md", "date": "2026-01-02"},
            ],
            edges=[{"source": "proposal:one", "target": "basin:basin", "type": "responds-to"}],
        )

        code = self.visualize.main(
            [str(basin), "--output", str(output), "--d3-path", str(d3_path)]
        )

        self.assertEqual(code, 0)
        text = output.read_text(encoding="utf-8")
        self.assertIn('<script src="assets/d3.v7.min.js"></script>', text)
        self.assertIn('id="basin-lineage-data"', text)
        self.assertIn('id="history-slider"', text)
        self.assertIn('id="play-button"', text)
        self.assertIn('id="context-mode-button"', text)
        self.assertIn('id="growth-mode-button"', text)
        self.assertIn('id="artifact-search"', text)
        self.assertIn('id="kind-filters"', text)
        self.assertIn('id="status-filters"', text)
        self.assertIn('id="reset-filters-button"', text)
        self.assertIn('"visualization_version":"0.2"', text)
        self.assertIn('min="-1"', text)
        self.assertIn('let replayMode = "context"', text)
        self.assertIn('setReplayMode("growth")', text)
        self.assertIn('setSequence(-1)', text)
        self.assertIn('function renderFilterControls', text)
        self.assertIn('function selectNode', text)
        self.assertIn('function updateSearch', text)
        self.assertIn('function searchActive', text)
        self.assertIn('function statusAuraColor', text)
        self.assertIn('function visualStatus', text)
        self.assertIn('visual status:', text)
        self.assertIn('visual_status', text)
        self.assertIn('contains-basin', text)
        self.assertIn('const displayLinks = edges.map', text)
        self.assertIn('function buildLayoutMembershipLinks', text)
        self.assertIn('layout-membership', text)
        self.assertIn('function buildBasinAnchors', text)
        self.assertIn('.attr("class", "basin-region")', text)
        self.assertIn('function buildBasinGroups', text)
        self.assertIn('function basinHullPath', text)
        self.assertIn('function nodeInSelectedBasin', text)
        self.assertIn('source basin membership', text)
        self.assertIn('function linkDistance', text)
        self.assertIn('function linkStrength', text)
        self.assertIn('if (d.type === "contains-basin") return 1.3;', text)
        self.assertIn('.attr("class", "status-aura")', text)
        self.assertIn('neighborsById', text)
        self.assertIn('.style("opacity", d => nodeOpacity(d))', text)
        self.assertIn('.style("stroke-opacity", d => linkOpacity(d))', text)
        self.assertIn("function visibleDegree(d)", text)
        self.assertIn("function timeRadius(d)", text)
        self.assertIn("edgeRevealTimes", text)
        self.assertIn("d3.forceSimulation", text)
        self.assertIn("node_birth", text)
        self.assertNotIn(str(self.root), text)

    def test_cli_html_requires_explicit_d3_reference(self) -> None:
        basin = self.root / "basin"
        output = self.root / "out" / "visualization.html"
        _write_graph(
            basin / "artifact-space" / "graph.json",
            basin_id="basin",
            nodes=[{"id": "basin:basin", "kind": "basin", "path": "."}],
            edges=[],
        )

        stderr = io.StringIO()
        with redirect_stderr(stderr):
            code = self.visualize.main([str(basin), "--output", str(output)])

        self.assertEqual(code, 2)
        self.assertIn("HTML output requires", stderr.getvalue())
        self.assertFalse(output.exists())

    def test_cli_generates_html_with_explicit_d3_url(self) -> None:
        basin = self.root / "basin"
        output = self.root / "out" / "visualization.html"
        _write_graph(
            basin / "artifact-space" / "graph.json",
            basin_id="basin",
            nodes=[{"id": "basin:basin", "kind": "basin", "path": "."}],
            edges=[],
        )

        code = self.visualize.main(
            [str(basin), "--output", str(output), "--d3-url", "https://example.invalid/d3.js"]
        )

        self.assertEqual(code, 0)
        text = output.read_text(encoding="utf-8")
        self.assertIn('<script src="https://example.invalid/d3.js"></script>', text)
        self.assertIn("Basin Lineage", text)

    def test_missing_graph_fails_cleanly(self) -> None:
        missing = self.root / "missing"

        stderr = io.StringIO()
        with redirect_stderr(stderr):
            code = self.visualize.main([str(missing)])

        self.assertEqual(code, 2)
        self.assertIn("missing graph registry", stderr.getvalue())


class VisualizationAssetInstallerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.installer = _load_module("visualization_asset_installer_test", INSTALLER_PATH)
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_default_d3_checksum_is_recorded_for_replayable_installs(self) -> None:
        self.assertRegex(self.installer.D3_SHA256, r"^[0-9a-f]{64}$")

    def test_install_asset_verifies_checksum_and_stays_under_vendor_root(self) -> None:
        source = self.root / "source.js"
        data = b"console.log('fixture');\n"
        source.write_bytes(data)
        vendor = self.root / "vendor"
        output = vendor / "d3" / "d3.v7.min.js"

        result = self.installer.install_asset(
            url=source.as_uri(),
            output_path=output,
            expected_sha256=self.installer.sha256_bytes(data),
            vendor_root=vendor,
        )

        self.assertEqual(result["sha256"], self.installer.sha256_bytes(data))
        self.assertEqual(output.read_bytes(), data)

    def test_install_asset_rejects_output_outside_vendor_root(self) -> None:
        with self.assertRaises(self.installer.InstallError):
            self.installer.install_asset(
                url="file:///tmp/asset.js",
                output_path=self.root / "outside.js",
                expected_sha256="0" * 64,
                vendor_root=self.root / "vendor",
                dry_run=True,
            )

    def test_dry_run_requires_checksum_but_avoids_network(self) -> None:
        vendor = self.root / "vendor"
        output = vendor / "d3" / "d3.v7.min.js"

        result = self.installer.install_asset(
            url="https://example.invalid/d3.min.js",
            output_path=output,
            expected_sha256="1" * 64,
            vendor_root=vendor,
            dry_run=True,
        )

        self.assertTrue(result["dry_run"])
        self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
