import importlib.util
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from contextlib import redirect_stderr, redirect_stdout


REPO_ROOT = Path(__file__).resolve().parents[3]
CLI_PATH = REPO_ROOT / "implementation" / "src" / "rc_basins_cli.py"


def _load_cli_module():
    spec = importlib.util.spec_from_file_location("rc_basins_cli", CLI_PATH)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class RCBasinsCLITests(unittest.TestCase):
    def setUp(self) -> None:
        self.cli = _load_cli_module()
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_create_basin_creates_expected_files(self) -> None:
        basin = self.root / "graph-basin"
        code = self.cli.main(["create-basin", str(basin), "--title", "Graph Basin"])
        self.assertEqual(code, 0)
        self.assertTrue((basin / "README.md").exists())
        self.assertTrue((basin / "bootstrap-a1.md").exists())
        self.assertTrue((basin / "basin-fingerprint.json").exists())
        self.assertTrue((basin / "artifact-space" / "index.md").exists())
        self.assertTrue((basin / "artifact-space" / "graph.json").exists())

        graph = json.loads((basin / "artifact-space" / "graph.json").read_text(encoding="utf-8"))
        self.assertEqual(graph["version"], "0.1")
        self.assertEqual(graph["metadata"]["schema_version"], "0.1")
        self.assertEqual(graph["metadata"]["capabilities"], ["core-structure"])
        self.assertEqual(len(graph["nodes"]), 1)
        index_text = (basin / "artifact-space" / "index.md").read_text(encoding="utf-8")
        self.assertIn("## Open next steps", index_text)
        self.assertIn("add a proposal artifact to start semantic work", index_text)
        self.assertIn("- schema version: 0.1", index_text)
        readme_text = (basin / "README.md").read_text(encoding="utf-8")
        self.assertIn("## Initial completion checklist", readme_text)
        self.assertIn("add the first semantic artifact through `rc-basins-cli add-artifact ... --scaffold`", readme_text)
        bootstrap_text = (basin / "bootstrap-a1.md").read_text(encoding="utf-8")
        self.assertIn("### 3. Iterations should record structural progression", bootstrap_text)
        self.assertIn("## First likely steps", bootstrap_text)

    def test_add_artifact_and_relate_updates_graph_and_fingerprint(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(
            self.cli.main(
                [
                    "add-artifact",
                    str(basin),
                    "proposal",
                    "graph-extension",
                    "--agent",
                    "Qingxu",
                    "--scaffold",
                ]
            ),
            0,
        )
        self.assertEqual(
            self.cli.main(
                [
                    "add-artifact",
                    str(basin),
                    "validation",
                    "graph-check",
                    "--agent",
                    "If You Insist On First Principles",
                    "--scaffold",
                    "--depends-on",
                    "proposal:proposal-graph-extension-qingxu",
                ]
            ),
            0,
        )
        self.assertEqual(
            self.cli.main(
                [
                    "relate",
                    str(basin),
                    "validation:validation-graph-check-if-you-insist-on-first-principles",
                    "proposal:proposal-graph-extension-qingxu",
                    "--type",
                    "validates",
                    "--polarity",
                    "positive",
                ]
            ),
            0,
        )

        graph = json.loads((basin / "artifact-space" / "graph.json").read_text(encoding="utf-8"))
        node_ids = {node["id"] for node in graph["nodes"]}
        self.assertIn("proposal:proposal-graph-extension-qingxu", node_ids)
        self.assertIn(
            "validation:validation-graph-check-if-you-insist-on-first-principles", node_ids
        )
        validate_edges = [e for e in graph["edges"] if e["type"] == "validates"]
        self.assertEqual(len(validate_edges), 1)

        fp = json.loads((basin / "basin-fingerprint.json").read_text(encoding="utf-8"))
        self.assertEqual(fp["counts"]["proposals"], 1)
        self.assertEqual(fp["counts"]["validations"], 1)
        self.assertIn(
            "artifact-space/validation-graph-check-if-you-insist-on-first-principles.md",
            fp["validation_state"]["positive_validation_links"],
        )
        index_text = (basin / "artifact-space" / "index.md").read_text(encoding="utf-8")
        self.assertIn("after the validations, add an interpretation artifact", index_text)

    def test_add_refinement_registers_child_basin(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(
            self.cli.main(["add-refinement", str(basin), "child-basin", "--title", "Child Basin"]),
            0,
        )
        child = basin / "refinements" / "child-basin"
        self.assertTrue((child / "artifact-space" / "graph.json").exists())

        parent_graph = json.loads((basin / "artifact-space" / "graph.json").read_text(encoding="utf-8"))
        node_ids = {node["id"] for node in parent_graph["nodes"]}
        self.assertIn("basin:child-basin", node_ids)
        refine_edges = [e for e in parent_graph["edges"] if e["type"] == "refines"]
        self.assertEqual(len(refine_edges), 1)

    def test_add_refinement_inherits_v0_3_regime_by_default(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.3"]), 0)
        self.assertEqual(
            self.cli.main(["add-refinement", str(basin), "child-basin", "--title", "Child Basin"]),
            0,
        )
        child = basin / "refinements" / "child-basin"
        child_graph = json.loads((child / "artifact-space" / "graph.json").read_text(encoding="utf-8"))
        child_fp = json.loads((child / "basin-fingerprint.json").read_text(encoding="utf-8"))
        self.assertEqual(child_graph["version"], "0.3")
        self.assertEqual(child_graph["metadata"]["schema_version"], "0.3")
        self.assertEqual(
            child_graph["metadata"]["refinement_regime_trace"]["selection_mode"],
            "inherit",
        )
        self.assertEqual(child_graph["metadata"]["dynamic_geometry"]["ledger_version"], "0.3-first-slice")
        root_node = next(node for node in child_graph["nodes"] if node["kind"] == "basin" and node["path"] == ".")
        self.assertEqual(root_node["budget"], 0.0)
        self.assertEqual(child_fp["structural_regime"]["schema_version"], "0.3")
        self.assertEqual(child_fp["regime_trace"]["child_regime"], "0.3")

    def test_add_refinement_requires_exception_reason_for_v0_1_child_under_v0_3(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.3"]), 0)
        code = self.cli.main(
            [
                "add-refinement",
                str(basin),
                "child-basin",
                "--title",
                "Child Basin",
                "--regime",
                "0.1",
            ]
        )
        self.assertEqual(code, 2)

    def test_add_refinement_allows_v0_1_exception_under_v0_3_with_reason(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.3"]), 0)
        self.assertEqual(
            self.cli.main(
                [
                    "add-refinement",
                    str(basin),
                    "child-basin",
                    "--title",
                    "Child Basin",
                    "--regime",
                    "0.1",
                    "--regime-exception-reason",
                    "semantic-narrowing-only",
                ]
            ),
            0,
        )
        child = basin / "refinements" / "child-basin"
        child_graph = json.loads((child / "artifact-space" / "graph.json").read_text(encoding="utf-8"))
        child_fp = json.loads((child / "basin-fingerprint.json").read_text(encoding="utf-8"))
        self.assertEqual(child_graph["version"], "0.1")
        self.assertEqual(
            child_graph["metadata"]["refinement_regime_trace"]["exception_reason"],
            "semantic-narrowing-only",
        )
        self.assertEqual(child_fp["regime_trace"]["child_regime"], "0.1")

    def test_add_iteration_creates_next_root_level_iteration(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(
            self.cli.main(
                [
                    "add-iteration",
                    str(basin),
                    "Recorded the next structural move.",
                    "--output",
                    "artifact-space/index.md",
                    "--output",
                    "basin-fingerprint.json",
                ]
            ),
            0,
        )
        iteration_path = basin / "iteration-2.md"
        self.assertTrue(iteration_path.exists())
        text = iteration_path.read_text(encoding="utf-8")
        self.assertIn("# Iteration 2", text)
        self.assertIn("Recorded the next structural move.", text)
        self.assertIn("## Outputs", text)
        self.assertIn("`artifact-space/index.md`", text)
        fp = json.loads((basin / "basin-fingerprint.json").read_text(encoding="utf-8"))
        self.assertEqual(fp["iterations_run"], 2)
        self.assertEqual(fp["counts"]["iterations"], 2)
        index_text = (basin / "artifact-space" / "index.md").read_text(encoding="utf-8")
        self.assertIn("- `../iteration-2.md`", index_text)

    def test_add_iteration_normalizes_absolute_output_paths(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        abs_output = str((basin / "artifact-space" / "index.md").resolve())
        self.assertEqual(
            self.cli.main(["add-iteration", str(basin), "Recorded output normalization.", "--output", abs_output]),
            0,
        )
        text = (basin / "iteration-2.md").read_text(encoding="utf-8")
        self.assertIn("`artifact-space/index.md`", text)

    def test_add_iteration_rejects_missing_output(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        code = self.cli.main(["add-iteration", str(basin), "Bad output.", "--output", "missing-file.md"])
        self.assertEqual(code, 2)

    def test_add_refinement_on_missing_parent_fails_cleanly(self) -> None:
        basin = self.root / "missing-basin"
        code = self.cli.main(["add-refinement", str(basin), "child-basin", "--title", "Child Basin"])
        self.assertEqual(code, 2)

    def test_add_artifact_prints_next_step_hints(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        output = io.StringIO()
        with redirect_stdout(output):
            code = self.cli.main(
                [
                    "add-artifact",
                    str(basin),
                    "proposal",
                    "graph-extension",
                    "--agent",
                    "Qingxu",
                    "--scaffold",
                ]
            )
        self.assertEqual(code, 0)
        text = output.getvalue()
        self.assertIn("next-step hints:", text)
        self.assertIn("after the proposal, add an implementation artifact or open at least one validation path", text)
        self.assertIn("record the latest structural move in a new iteration note", text)

    def test_scaffolded_proposal_has_richer_template_sections(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(
            self.cli.main(["add-artifact", str(basin), "proposal", "graph-extension", "--agent", "Qingxu", "--scaffold"]),
            0,
        )
        text = (basin / "artifact-space" / "proposal-graph-extension-qingxu.md").read_text(encoding="utf-8")
        self.assertIn("## PROPOSAL", text)
        self.assertIn("- proposed continuation:", text)
        self.assertIn("- likely validation questions:", text)
        self.assertIn("- implementation links:", text)

    def test_scaffolded_validation_has_guided_fields(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(
            self.cli.main(
                [
                    "add-artifact",
                    str(basin),
                    "validation",
                    "graph-check",
                    "--agent",
                    "If You Insist On First Principles",
                    "--scaffold",
                ]
            ),
            0,
        )
        text = (
            basin / "artifact-space" / "validation-graph-check-if-you-insist-on-first-principles.md"
        ).read_text(encoding="utf-8")
        self.assertIn("- what was checked:", text)
        self.assertIn("- validation polarity: positive|mixed|negative", text)
        self.assertIn("- verdict:", text)

    def test_basin_entry_scaffolds_are_richer(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        readme_text = (basin / "README.md").read_text(encoding="utf-8")
        bootstrap_text = (basin / "bootstrap-a1.md").read_text(encoding="utf-8")
        self.assertIn("## Initial completion checklist", readme_text)
        self.assertIn("What is the actual claim, comparison, or implementation move under pressure here?", readme_text)
        self.assertIn("## First likely steps", bootstrap_text)
        self.assertIn("After meaningful structural changes, add an `iteration-N.md` note", bootstrap_text)

    def test_top_level_help_is_descriptive(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            with self.assertRaises(SystemExit) as ctx:
                self.cli.build_parser().parse_args(["--help"])
        self.assertEqual(ctx.exception.code, 0)
        text = output.getvalue()
        self.assertIn("Graph-authoritative structural CLI for large basin families", text)
        self.assertIn("Typical flow:", text)
        self.assertIn("V0.2 entry:", text)
        self.assertIn("upgrade-basin PATH --to 0.2", text)
        self.assertIn("Docs:", text)
        self.assertIn("implementation/specifications/rc-basins-cli-v0.1.md", text)
        self.assertIn("implementation/specifications/rc-basins-cli-v0.2.md", text)
        self.assertIn("create-basin", text)
        self.assertIn("validate-structure", text)

    def test_subcommand_help_is_descriptive(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            with self.assertRaises(SystemExit) as ctx:
                self.cli.build_parser().parse_args(["add-artifact", "--help"])
        self.assertEqual(ctx.exception.code, 0)
        text = output.getvalue()
        self.assertIn("Create a markdown artifact file, add it to the graph", text)
        self.assertIn("--depends-on", text)
        self.assertIn("--scaffold", text)
        self.assertIn("See also:", text)
        self.assertIn("implementation/basins/2026-03-18-RCBasinsCliV01/README.md", text)

    def test_upgrade_help_points_to_v0_2_docs(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            with self.assertRaises(SystemExit) as ctx:
                self.cli.build_parser().parse_args(["upgrade-basin", "--help"])
        self.assertEqual(ctx.exception.code, 0)
        text = output.getvalue()
        self.assertIn("implementation/specifications/rc-basins-cli-v0.2.md", text)
        self.assertIn("implementation/basins/2026-03-18-RCBasinsCliV01/README.md", text)

    def test_add_refinement_help_states_child_path_shape(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            with self.assertRaises(SystemExit) as ctx:
                self.cli.build_parser().parse_args(["add-refinement", "--help"])
        self.assertEqual(ctx.exception.code, 0)
        text = output.getvalue()
        self.assertIn("PARENT/refinements/CHILD/", text)
        self.assertIn("not a sibling beside it", text)

    def test_add_iteration_help_states_root_only(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            with self.assertRaises(SystemExit) as ctx:
                self.cli.build_parser().parse_args(["add-iteration", "--help"])
        self.assertEqual(ctx.exception.code, 0)
        text = output.getvalue()
        self.assertIn("Iterations do not belong in `artifact-space/`.", text)
        self.assertIn("Create the next `iteration-N.md` at the basin root", text)

    def test_completed_basin_without_child_suggests_refinement_or_closure(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(
            self.cli.main(["add-artifact", str(basin), "proposal", "graph-extension", "--agent", "Qingxu", "--scaffold"]),
            0,
        )
        self.assertEqual(
            self.cli.main(
                [
                    "add-artifact",
                    str(basin),
                    "implementation",
                    "graph-extension",
                    "--agent",
                    "We Can Probably Build That",
                    "--scaffold",
                ]
            ),
            0,
        )
        self.assertEqual(
            self.cli.main(
                [
                    "add-artifact",
                    str(basin),
                    "validation",
                    "graph-check",
                    "--agent",
                    "If You Insist On First Principles",
                    "--scaffold",
                    "--depends-on",
                    "implementation:implementation-graph-extension-we-can-probably-build-that",
                ]
            ),
            0,
        )
        self.assertEqual(
            self.cli.main(
                [
                    "add-artifact",
                    str(basin),
                    "interpretation",
                    "graph-extension",
                    "--agent",
                    "Qingxu",
                    "--scaffold",
                    "--depends-on",
                    "proposal:proposal-graph-extension-qingxu",
                    "validation:validation-graph-check-if-you-insist-on-first-principles",
                ]
            ),
            0,
        )
        index_text = (basin / "artifact-space" / "index.md").read_text(encoding="utf-8")
        self.assertIn(
            "after the interpretation, decide whether a refinement basin is needed; if not, close locally on the current validation and interpretation state",
            index_text,
        )

    def test_index_uses_latest_iteration_numerically(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        (basin / "iteration-9.md").write_text("# Iteration 9\n\nNinth move.\n", encoding="utf-8")
        (basin / "iteration-10.md").write_text("# Iteration 10\n\nTenth move.\n", encoding="utf-8")
        self.assertEqual(self.cli.main(["rebuild-index", str(basin)]), 0)
        index_text = (basin / "artifact-space" / "index.md").read_text(encoding="utf-8")
        self.assertIn("- `../iteration-10.md`", index_text)

    def test_validate_structure_reports_no_findings_for_clean_basin(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        code = self.cli.main(["validate-structure", str(basin)])
        self.assertEqual(code, 0)

    def test_upgrade_basin_to_v0_2_sets_capabilities(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.2"]), 0)
        graph = json.loads((basin / "artifact-space" / "graph.json").read_text(encoding="utf-8"))
        self.assertEqual(graph["version"], "0.2")
        self.assertEqual(graph["metadata"]["schema_version"], "0.2")
        self.assertIn("capability-negotiation", graph["metadata"]["capabilities"])
        fp = json.loads((basin / "basin-fingerprint.json").read_text(encoding="utf-8"))
        self.assertEqual(fp["structural_regime"]["schema_version"], "0.2")
        self.assertIn("capability-negotiation", fp["structural_regime"]["capabilities"])
        index_text = (basin / "artifact-space" / "index.md").read_text(encoding="utf-8")
        self.assertIn("- schema version: 0.2", index_text)
        self.assertIn("capability-negotiation", index_text)

    def test_upgrade_basin_to_v0_3_sets_dynamic_geometry(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.3"]), 0)
        graph = json.loads((basin / "artifact-space" / "graph.json").read_text(encoding="utf-8"))
        self.assertEqual(graph["version"], "0.3")
        self.assertEqual(graph["metadata"]["schema_version"], "0.3")
        self.assertIn("dynamic-geometry", graph["metadata"]["capabilities"])
        self.assertEqual(graph["metadata"]["dynamic_geometry"]["ledger_version"], "0.3-first-slice")
        self.assertFalse(graph["metadata"]["dynamic_geometry"]["reserves_enabled"])
        self.assertEqual(graph["metadata"]["dynamic_geometry"]["artifact_allocation_mode"], "subtract-from-basin-balance")
        root_node = next(node for node in graph["nodes"] if node["kind"] == "basin" and node["path"] == ".")
        self.assertEqual(root_node["budget"], 0.0)
        fp = json.loads((basin / "basin-fingerprint.json").read_text(encoding="utf-8"))
        self.assertEqual(fp["structural_regime"]["schema_version"], "0.3")
        self.assertIn("dynamic-geometry", fp["structural_regime"]["capabilities"])
        self.assertEqual(fp["dynamic_geometry"]["current_root_budget"], 0.0)
        index_text = (basin / "artifact-space" / "index.md").read_text(encoding="utf-8")
        self.assertIn("- schema version: 0.3", index_text)
        self.assertIn("dynamic-geometry", index_text)
        self.assertIn("- dynamic geometry ledger: 0.3-first-slice", index_text)

    def test_init_and_allocate_budget_preserve_local_conservation(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.3"]), 0)
        self.assertEqual(
            self.cli.main(["add-artifact", str(basin), "proposal", "budget-model", "--agent", "Qingxu", "--scaffold"]),
            0,
        )
        self.assertEqual(self.cli.main(["init-budget", str(basin), "10"]), 0)
        self.assertEqual(
            self.cli.main(
                [
                    "allocate-budget",
                    str(basin),
                    "proposal:proposal-budget-model-qingxu",
                    "3.5",
                ]
            ),
            0,
        )
        graph = json.loads((basin / "artifact-space" / "graph.json").read_text(encoding="utf-8"))
        root_node = next(node for node in graph["nodes"] if node["kind"] == "basin" and node["path"] == ".")
        proposal_node = next(node for node in graph["nodes"] if node["kind"] == "proposal")
        self.assertEqual(root_node["budget"], 6.5)
        self.assertEqual(proposal_node["budget"], 3.5)
        self.assertEqual(graph["metadata"]["dynamic_geometry"]["initial_budget"], 10.0)
        self.assertEqual(self.cli.main(["validate-structure", str(basin)]), 0)

    def test_transfer_budget_updates_child_node_and_edge_history(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.3"]), 0)
        self.assertEqual(self.cli.main(["add-refinement", str(basin), "child-basin", "--title", "Child Basin"]), 0)
        self.assertEqual(self.cli.main(["init-budget", str(basin), "10"]), 0)
        self.assertEqual(
            self.cli.main(
                [
                    "transfer-budget",
                    str(basin),
                    f"basin:{basin.name}",
                    "basin:child-basin",
                    "4",
                ]
            ),
            0,
        )
        graph = json.loads((basin / "artifact-space" / "graph.json").read_text(encoding="utf-8"))
        root_node = next(node for node in graph["nodes"] if node["kind"] == "basin" and node["path"] == ".")
        child_node = next(node for node in graph["nodes"] if node["id"] == "basin:child-basin")
        refines_edge = next(edge for edge in graph["edges"] if edge["type"] == "refines")
        self.assertEqual(root_node["budget"], 6.0)
        self.assertEqual(child_node["budget"], 4.0)
        self.assertEqual(refines_edge["current_budget_transfer"], 4.0)
        self.assertEqual(refines_edge["accumulated_budget_transfer"], 4.0)
        self.assertEqual(refines_edge["weight"], 4.0)
        self.assertEqual(refines_edge["transfer_count"], 1)
        self.assertEqual(self.cli.main(["validate-structure", str(basin)]), 0)

    def test_transfer_budget_preserves_explicit_weight_divergence(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.3"]), 0)
        self.assertEqual(self.cli.main(["add-refinement", str(basin), "child-basin", "--title", "Child Basin"]), 0)
        self.assertEqual(self.cli.main(["init-budget", str(basin), "10"]), 0)
        graph_path = basin / "artifact-space" / "graph.json"
        graph = json.loads(graph_path.read_text(encoding="utf-8"))
        refines_edge = next(edge for edge in graph["edges"] if edge["type"] == "refines")
        refines_edge["weight"] = 1.25
        graph_path.write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")
        self.assertEqual(
            self.cli.main(
                [
                    "transfer-budget",
                    str(basin),
                    f"basin:{basin.name}",
                    "basin:child-basin",
                    "4",
                ]
            ),
            0,
        )
        graph = json.loads(graph_path.read_text(encoding="utf-8"))
        refines_edge = next(edge for edge in graph["edges"] if edge["type"] == "refines")
        self.assertEqual(refines_edge["accumulated_budget_transfer"], 4.0)
        self.assertEqual(refines_edge["weight"], 1.25)
        self.assertEqual(self.cli.main(["validate-structure", str(basin)]), 0)

    def test_upgrade_to_v0_3_resets_legacy_refines_weight_before_first_transfer(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["add-refinement", str(basin), "child-basin", "--title", "Child Basin"]), 0)
        graph_before = json.loads((basin / "artifact-space" / "graph.json").read_text(encoding="utf-8"))
        refines_before = next(edge for edge in graph_before["edges"] if edge["type"] == "refines")
        self.assertEqual(refines_before["weight"], 1.0)

        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.3"]), 0)
        graph_upgraded = json.loads((basin / "artifact-space" / "graph.json").read_text(encoding="utf-8"))
        refines_upgraded = next(edge for edge in graph_upgraded["edges"] if edge["type"] == "refines")
        self.assertEqual(refines_upgraded["weight"], 0.0)

        self.assertEqual(self.cli.main(["init-budget", str(basin), "10"]), 0)
        self.assertEqual(
            self.cli.main(
                [
                    "transfer-budget",
                    str(basin),
                    f"basin:{basin.name}",
                    "basin:child-basin",
                    "4",
                ]
            ),
            0,
        )
        graph_after = json.loads((basin / "artifact-space" / "graph.json").read_text(encoding="utf-8"))
        refines_after = next(edge for edge in graph_after["edges"] if edge["type"] == "refines")
        self.assertEqual(refines_after["current_budget_transfer"], 4.0)
        self.assertEqual(refines_after["accumulated_budget_transfer"], 4.0)
        self.assertEqual(refines_after["weight"], 4.0)

    def test_show_budget_displays_local_ledger_summary(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.3"]), 0)
        self.assertEqual(self.cli.main(["add-refinement", str(basin), "child-basin", "--title", "Child Basin"]), 0)
        self.assertEqual(
            self.cli.main(["add-artifact", str(basin), "proposal", "budget-model", "--agent", "Qingxu", "--scaffold"]),
            0,
        )
        self.assertEqual(self.cli.main(["init-budget", str(basin), "10"]), 0)
        self.assertEqual(
            self.cli.main(["allocate-budget", str(basin), "proposal:proposal-budget-model-qingxu", "3.5"]),
            0,
        )
        self.assertEqual(
            self.cli.main(["transfer-budget", str(basin), f"basin:{basin.name}", "basin:child-basin", "4"]),
            0,
        )
        output = io.StringIO()
        with redirect_stdout(output):
            code = self.cli.main(["show-budget", str(basin)])
        self.assertEqual(code, 0)
        text = output.getvalue()
        self.assertIn("Budget Summary:", text)
        self.assertIn("Initial Budget: 10.0", text)
        self.assertIn("Root Basin: 2.5", text)
        self.assertIn("proposal:proposal-budget-model-qingxu: 3.5", text)
        self.assertIn("basin:child-basin: 4.0", text)
        self.assertIn("Total Tracked: 10.0 ✓ (conserved)", text)
        self.assertIn("Edge Transfers:", text)
        self.assertIn("current=4.0, accumulated=4.0, count=1, weight=4.0", text)

    def test_transfer_budget_updates_child_node_and_edge_history_in_split_mode(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.3"]), 0)
        self.assertEqual(self.cli.main(["add-refinement", str(basin), "child-basin", "--title", "Child Basin"]), 0)
        self.assertEqual(
            self.cli.main(["add-artifact", str(basin), "proposal", "weight-model", "--agent", "Qingxu", "--scaffold"]),
            0,
        )
        self.assertEqual(self.cli.main(["adopt-artifact-weight-split", str(basin)]), 0)
        self.assertEqual(self.cli.main(["init-budget", str(basin), "10"]), 0)
        self.assertEqual(
            self.cli.main(["transfer-budget", str(basin), f"basin:{basin.name}", "basin:child-basin", "4"]),
            0,
        )
        graph = json.loads((basin / "artifact-space" / "graph.json").read_text(encoding="utf-8"))
        root_node = next(node for node in graph["nodes"] if node["kind"] == "basin" and node["path"] == ".")
        child_node = next(node for node in graph["nodes"] if node["id"] == "basin:child-basin")
        proposal_node = next(node for node in graph["nodes"] if node["kind"] == "proposal")
        refines_edge = next(edge for edge in graph["edges"] if edge["type"] == "refines")
        self.assertEqual(root_node["budget"], 6.0)
        self.assertEqual(child_node["budget"], 4.0)
        self.assertNotIn("budget", proposal_node)
        self.assertEqual(proposal_node["weight"], 0.0)
        self.assertEqual(refines_edge["current_budget_transfer"], 4.0)
        self.assertEqual(refines_edge["accumulated_budget_transfer"], 4.0)
        self.assertEqual(refines_edge["weight"], 4.0)
        self.assertEqual(refines_edge["transfer_count"], 1)
        self.assertEqual(self.cli.main(["validate-structure", str(basin)]), 0)

        child = basin / "refinements" / "child-basin"
        child_graph = json.loads((child / "artifact-space" / "graph.json").read_text(encoding="utf-8"))
        child_dynamic = child_graph["metadata"]["dynamic_geometry"]
        child_root = next(node for node in child_graph["nodes"] if node["kind"] == "basin" and node["path"] == ".")
        self.assertEqual(child_dynamic["initial_budget"], 4.0)
        self.assertEqual(child_root["budget"], 4.0)
        self.assertEqual(self.cli.main(["validate-structure", str(child)]), 0)

    def test_transfer_budget_adds_to_existing_child_ledger_in_split_mode(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.3"]), 0)
        self.assertEqual(self.cli.main(["add-refinement", str(basin), "child-basin", "--title", "Child Basin"]), 0)
        self.assertEqual(self.cli.main(["adopt-artifact-weight-split", str(basin)]), 0)
        self.assertEqual(self.cli.main(["init-budget", str(basin), "10"]), 0)
        self.assertEqual(self.cli.main(["transfer-budget", str(basin), f"basin:{basin.name}", "basin:child-basin", "4"]), 0)
        self.assertEqual(self.cli.main(["transfer-budget", str(basin), f"basin:{basin.name}", "basin:child-basin", "2"]), 0)

        child = basin / "refinements" / "child-basin"
        child_graph = json.loads((child / "artifact-space" / "graph.json").read_text(encoding="utf-8"))
        child_dynamic = child_graph["metadata"]["dynamic_geometry"]
        child_root = next(node for node in child_graph["nodes"] if node["kind"] == "basin" and node["path"] == ".")
        self.assertEqual(child_dynamic["initial_budget"], 6.0)
        self.assertEqual(child_root["budget"], 6.0)
        self.assertEqual(self.cli.main(["validate-structure", str(child)]), 0)

    def test_transfer_budget_pull_checks_child_local_root_balance_before_parent_return(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.3"]), 0)
        self.assertEqual(self.cli.main(["add-refinement", str(basin), "child-basin", "--title", "Child Basin"]), 0)
        self.assertEqual(self.cli.main(["adopt-artifact-weight-split", str(basin)]), 0)
        self.assertEqual(self.cli.main(["init-budget", str(basin), "10"]), 0)
        self.assertEqual(self.cli.main(["transfer-budget", str(basin), f"basin:{basin.name}", "basin:child-basin", "4"]), 0)

        child = basin / "refinements" / "child-basin"
        self.assertEqual(self.cli.main(["add-refinement", str(child), "grandchild-basin", "--title", "Grandchild Basin"]), 0)
        self.assertEqual(self.cli.main(["transfer-budget", str(child), f"basin:{child.name}", "basin:grandchild-basin", "3"]), 0)

        stderr = io.StringIO()
        with redirect_stderr(stderr):
            code = self.cli.main(["transfer-budget", str(basin), "basin:child-basin", f"basin:{basin.name}", "2"])
        self.assertEqual(code, 2)
        self.assertIn("child basin's local root balance", stderr.getvalue())

    def test_validate_structure_reports_v0_3_local_budget_conservation_failure(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.3"]), 0)
        graph_path = basin / "artifact-space" / "graph.json"
        graph = json.loads(graph_path.read_text(encoding="utf-8"))
        graph["metadata"]["dynamic_geometry"]["initial_budget"] = 10.0
        root_node = next(node for node in graph["nodes"] if node["kind"] == "basin" and node["path"] == ".")
        root_node["budget"] = 9.0
        graph_path.write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")
        self.assertEqual(self.cli.main(["validate-structure", str(basin)]), 1)

    def test_adopt_artifact_weight_split_switches_v0_3_ledger_mode(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.3"]), 0)
        self.assertEqual(
            self.cli.main(["add-artifact", str(basin), "proposal", "weight-model", "--agent", "Qingxu", "--scaffold"]),
            0,
        )
        self.assertEqual(self.cli.main(["adopt-artifact-weight-split", str(basin)]), 0)
        graph = json.loads((basin / "artifact-space" / "graph.json").read_text(encoding="utf-8"))
        dynamic = graph["metadata"]["dynamic_geometry"]
        self.assertEqual(dynamic["ledger_version"], "0.3-basin-budget-artifact-weight")
        self.assertEqual(dynamic["artifact_allocation_mode"], "artifact-weight-guidance")
        self.assertEqual(dynamic["artifact_weight_mode"], "basin-local-guidance")
        proposal_node = next(node for node in graph["nodes"] if node["kind"] == "proposal")
        self.assertNotIn("budget", proposal_node)
        self.assertEqual(proposal_node["weight"], 0.0)

    def test_set_and_normalize_artifact_weights_in_split_mode(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.3"]), 0)
        self.assertEqual(
            self.cli.main(["add-artifact", str(basin), "proposal", "first", "--agent", "Qingxu", "--scaffold"]),
            0,
        )
        self.assertEqual(
            self.cli.main(["add-artifact", str(basin), "validation", "second", "--agent", "Smith", "--scaffold"]),
            0,
        )
        self.assertEqual(self.cli.main(["adopt-artifact-weight-split", str(basin)]), 0)
        self.assertEqual(self.cli.main(["init-budget", str(basin), "10"]), 0)
        self.assertEqual(
            self.cli.main(["set-artifact-weight", str(basin), "proposal:proposal-first-qingxu", "4"]),
            0,
        )
        self.assertEqual(
            self.cli.main(["set-artifact-weight", str(basin), "validation:validation-second-smith", "1"]),
            0,
        )
        self.assertEqual(self.cli.main(["normalize-artifact-weights", str(basin)]), 0)
        graph = json.loads((basin / "artifact-space" / "graph.json").read_text(encoding="utf-8"))
        proposal_node = next(node for node in graph["nodes"] if node["id"] == "proposal:proposal-first-qingxu")
        validation_node = next(node for node in graph["nodes"] if node["id"] == "validation:validation-second-smith")
        self.assertNotIn("budget", proposal_node)
        self.assertNotIn("budget", validation_node)
        self.assertEqual(proposal_node["weight"], 0.8)
        self.assertEqual(validation_node["weight"], 0.2)
        root_node = next(node for node in graph["nodes"] if node["kind"] == "basin" and node["path"] == ".")
        self.assertEqual(root_node["budget"], 10.0)
        self.assertEqual(self.cli.main(["validate-structure", str(basin)]), 0)

    def test_add_artifact_in_split_mode_initializes_explicit_zero_weight(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.3"]), 0)
        self.assertEqual(self.cli.main(["adopt-artifact-weight-split", str(basin)]), 0)
        self.assertEqual(
            self.cli.main(["add-artifact", str(basin), "proposal", "late-joiner", "--agent", "Qingxu", "--scaffold"]),
            0,
        )
        graph = json.loads((basin / "artifact-space" / "graph.json").read_text(encoding="utf-8"))
        proposal_node = next(node for node in graph["nodes"] if node["id"] == "proposal:proposal-late-joiner-qingxu")
        self.assertNotIn("budget", proposal_node)
        self.assertIn("weight", proposal_node)
        self.assertEqual(proposal_node["weight"], 0.0)
        self.assertEqual(self.cli.main(["validate-structure", str(basin)]), 0)

    def test_validate_structure_rejects_artifact_budget_field_in_split_mode(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.3"]), 0)
        self.assertEqual(
            self.cli.main(["add-artifact", str(basin), "proposal", "first", "--agent", "Qingxu", "--scaffold"]),
            0,
        )
        self.assertEqual(self.cli.main(["adopt-artifact-weight-split", str(basin)]), 0)
        graph_path = basin / "artifact-space" / "graph.json"
        graph = json.loads(graph_path.read_text(encoding="utf-8"))
        proposal_node = next(node for node in graph["nodes"] if node["id"] == "proposal:proposal-first-qingxu")
        proposal_node["budget"] = 0.0
        graph_path.write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")
        self.assertEqual(self.cli.main(["validate-structure", str(basin)]), 1)

    def test_validate_structure_rejects_missing_artifact_weight_in_split_mode(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.3"]), 0)
        self.assertEqual(
            self.cli.main(["add-artifact", str(basin), "proposal", "first", "--agent", "Qingxu", "--scaffold"]),
            0,
        )
        self.assertEqual(self.cli.main(["adopt-artifact-weight-split", str(basin)]), 0)
        graph_path = basin / "artifact-space" / "graph.json"
        graph = json.loads(graph_path.read_text(encoding="utf-8"))
        proposal_node = next(node for node in graph["nodes"] if node["id"] == "proposal:proposal-first-qingxu")
        proposal_node.pop("weight", None)
        graph_path.write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")
        self.assertEqual(self.cli.main(["validate-structure", str(basin)]), 1)

    def test_show_budget_displays_artifact_weight_surface_in_split_mode(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.3"]), 0)
        self.assertEqual(self.cli.main(["add-refinement", str(basin), "child-basin", "--title", "Child Basin"]), 0)
        self.assertEqual(
            self.cli.main(["add-artifact", str(basin), "proposal", "first", "--agent", "Qingxu", "--scaffold"]),
            0,
        )
        self.assertEqual(self.cli.main(["adopt-artifact-weight-split", str(basin)]), 0)
        self.assertEqual(self.cli.main(["init-budget", str(basin), "10"]), 0)
        self.assertEqual(
            self.cli.main(["set-artifact-weight", str(basin), "proposal:proposal-first-qingxu", "2"]),
            0,
        )
        self.assertEqual(
            self.cli.main(["transfer-budget", str(basin), f"basin:{basin.name}", "basin:child-basin", "3"]),
            0,
        )
        output = io.StringIO()
        with redirect_stdout(output):
            code = self.cli.main(["show-budget", str(basin)])
        self.assertEqual(code, 0)
        text = output.getvalue()
        self.assertIn("Artifact Weights: 2.0", text)
        self.assertIn("Artifact Weight Surface:", text)
        self.assertIn("proposal:proposal-first-qingxu: weight=2.0", text)
        self.assertIn("basin:child-basin: 3.0", text)
        self.assertIn("current=3.0, accumulated=3.0, count=1, weight=3.0", text)
        self.assertIn("Total Tracked: 10.0 ✓ (conserved)", text)

    def test_allocate_budget_is_rejected_in_split_mode(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(self.cli.main(["upgrade-basin", str(basin), "--to", "0.3"]), 0)
        self.assertEqual(
            self.cli.main(["add-artifact", str(basin), "proposal", "weight-model", "--agent", "Qingxu", "--scaffold"]),
            0,
        )
        self.assertEqual(self.cli.main(["adopt-artifact-weight-split", str(basin)]), 0)
        self.assertEqual(self.cli.main(["init-budget", str(basin), "10"]), 0)
        self.assertEqual(
            self.cli.main(["allocate-budget", str(basin), "proposal:proposal-weight-model-qingxu", "3.5"]),
            2,
        )

    def test_validate_structure_reports_misplaced_artifact_file(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        (basin / "proposal-misplaced-qingxu.md").write_text("# Proposal\n", encoding="utf-8")
        code = self.cli.main(["validate-structure", str(basin)])
        self.assertEqual(code, 1)

    def test_validate_structure_reports_misplaced_iteration_file(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        (basin / "artifact-space" / "iteration-2.md").write_text("# Iteration 2\n", encoding="utf-8")
        code = self.cli.main(["validate-structure", str(basin)])
        self.assertEqual(code, 1)

    def test_init_graph_bootstraps_existing_basin(self) -> None:
        basin = self.root / "existing-basin"
        (basin / "artifact-space").mkdir(parents=True, exist_ok=True)
        (basin / "refinements" / "child").mkdir(parents=True, exist_ok=True)
        (basin / "README.md").write_text("# Existing\n", encoding="utf-8")
        (basin / "bootstrap-a1.md").write_text("# Bootstrap\n", encoding="utf-8")
        (basin / "iteration-1.md").write_text("# Iteration 1\n", encoding="utf-8")
        (basin / "artifact-space" / "proposal-example-qingxu.md").write_text(
            "# Proposal\n\n**Depends on:** `proposal-example-qingxu.md`\n", encoding="utf-8"
        )
        (basin / "artifact-space" / "validation-example-if-you-insist.md").write_text(
            "# Validation\n\n**Depends on:** `proposal-example-qingxu.md`\n", encoding="utf-8"
        )
        (basin / "basin-fingerprint.json").write_text(
            json.dumps(
                {
                    "artifact": {
                        "name": "basin-fingerprint",
                        "file": "basin-fingerprint.json",
                        "agent": "Test Agent",
                        "date": "2026-03-18",
                        "status": "in-use",
                        "scope": "existing test basin",
                    },
                    "depends_on": ["bootstrap-a1.md", "artifact-space/index.md"],
                    "purpose": "test",
                    "iterations_run": 1,
                    "counts": {
                        "iterations": 1,
                        "proposals": 1,
                        "implementations": 0,
                        "validations": 1,
                        "interpretations": 0,
                    },
                    "active_identities": [],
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
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )

        self.assertEqual(
            self.cli.main(["init-graph", str(basin), "--rebuild-support"]),
            0,
        )
        graph = json.loads((basin / "artifact-space" / "graph.json").read_text(encoding="utf-8"))
        node_ids = {node["id"] for node in graph["nodes"]}
        self.assertIn("basin:existing-basin", node_ids)
        self.assertIn("proposal:proposal-example-qingxu", node_ids)
        self.assertIn("validation:validation-example-if-you-insist", node_ids)
        self.assertIn("basin:child", node_ids)
        self.assertTrue((basin / "artifact-space" / "index.md").exists())

    def test_init_graph_refuses_misplaced_artifact_file(self) -> None:
        basin = self.root / "existing-basin"
        (basin / "artifact-space").mkdir(parents=True, exist_ok=True)
        (basin / "README.md").write_text("# Existing\n", encoding="utf-8")
        (basin / "bootstrap-a1.md").write_text("# Bootstrap\n", encoding="utf-8")
        (basin / "iteration-1.md").write_text("# Iteration 1\n", encoding="utf-8")
        (basin / "proposal-misplaced-qingxu.md").write_text("# Proposal\n", encoding="utf-8")
        code = self.cli.main(["init-graph", str(basin), "--rebuild-support"])
        self.assertEqual(code, 2)

    def test_lock_conflict_is_reported(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        lock_path = basin / ".rc-basins.lock"
        lock_path.write_text('{"locker_identity":"Other"}\n', encoding="utf-8")
        code = self.cli.main(
            [
                "add-artifact",
                str(basin),
                "proposal",
                "blocked",
                "--scaffold",
            ]
        )
        self.assertEqual(code, 2)

    def test_unlock_removes_lock(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        lock_path = basin / ".rc-basins.lock"
        lock_path.write_text('{"locker_identity":"Other"}\n', encoding="utf-8")
        code = self.cli.main(["unlock", str(basin), "--force"])
        self.assertEqual(code, 0)
        self.assertFalse(lock_path.exists())

    def test_add_artifact_rejects_missing_depends_on_file(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        self.assertEqual(
            self.cli.main(["add-artifact", str(basin), "proposal", "graph-extension", "--agent", "Qingxu", "--scaffold"]),
            0,
        )
        (basin / "artifact-space" / "proposal-graph-extension-qingxu.md").unlink()
        code = self.cli.main(
            [
                "add-artifact",
                str(basin),
                "validation",
                "graph-check",
                "--agent",
                "If You Insist On First Principles",
                "--scaffold",
                "--depends-on",
                "proposal:proposal-graph-extension-qingxu",
            ]
        )
        self.assertEqual(code, 2)

    def test_add_artifact_rejects_slug_that_already_includes_agent_suffix(self) -> None:
        basin = self.root / "graph-basin"
        self.assertEqual(self.cli.main(["create-basin", str(basin)]), 0)
        code = self.cli.main(
            [
                "add-artifact",
                str(basin),
                "proposal",
                "budget-model-qingxu",
                "--agent",
                "Qingxu",
                "--scaffold",
            ]
        )
        self.assertEqual(code, 2)
        self.assertFalse((basin / "artifact-space" / "proposal-budget-model-qingxu-qingxu.md").exists())


if __name__ == "__main__":
    unittest.main()
