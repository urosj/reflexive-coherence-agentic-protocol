import importlib.util
import io
import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
LINTER_PATH = REPO_ROOT / "implementation" / "src" / "protocol_lint.py"


def _load_linter_module():
    spec = importlib.util.spec_from_file_location("protocol_lint", LINTER_PATH)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _base_fingerprint(iterations: int = 1, proposals: int = 0, validations: int = 0) -> dict:
    return {
        "artifact": {
            "name": "basin-fingerprint",
            "file": "basin-fingerprint.json",
            "agent": "Test Agent",
            "date": "2026-03-10",
            "status": "in-use",
            "scope": "synthetic test basin",
        },
        "depends_on": [],
        "purpose": "Synthetic fixture for protocol_lint tests.",
        "iterations_run": iterations,
        "counts": {
            "iterations": iterations,
            "proposals": proposals,
            "implementations": 0,
            "validations": validations,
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
    }


def _write_graph(path: Path, nodes: list[dict], edges: list[dict] | None = None) -> None:
    payload = {
        "version": "0.1",
        "basin_id": path.parent.parent.name,
        "nodes": nodes,
        "edges": edges or [],
        "metadata": {
            "title": path.parent.parent.name,
            "schema_version": "0.1",
            "capabilities": ["core-structure"],
            "cli_version": "0.1.0",
            "last_cli_write": "2026-04-11T00:00:00Z",
            "last_cli_write_epoch": 1775865600.0,
        },
    }
    _write(path, json.dumps(payload, indent=2) + "\n")


def _create_minimal_basin(
    root: Path,
    *,
    include_chain: bool = False,
    with_backlink: bool = True,
) -> Path:
    basin = root / "fixture-basin"
    artifact_space = basin / "artifact-space"
    artifact_space.mkdir(parents=True, exist_ok=True)

    _write(basin / "bootstrap-a1.md", "# Bootstrap\n")
    _write(basin / "agent-two-identity.md", "# Agent Two\n")
    _write(basin / "agent-three-identity.md", "# Agent Three\n")

    index_body = """# Local Index

## Neighboring surfaces

- `../basin-fingerprint.json`
- `../bootstrap-a1.md`
- `../iteration-1.md`
"""

    if include_chain:
        index_body += """
## Open proposal chains

- `proposal-test-subject-agent.md`
- `validation-test-subject-agent.md`
"""

    _write(artifact_space / "index.md", index_body)

    iteration = """# Iteration 1

## Outputs

- `artifact-space/index.md`
- `basin-fingerprint.json`
- `bootstrap-a1.md`
"""
    if include_chain:
        iteration += """- `artifact-space/proposal-test-subject-agent.md`
- `artifact-space/validation-test-subject-agent.md`
"""
    _write(basin / "iteration-1.md", iteration)

    if include_chain:
        proposal_validation_link = (
            "`validation-test-subject-agent.md`" if with_backlink else ""
        )
        proposal = f"""# Proposal

**Aspect:** Proposal

## Purpose

test

## PROPOSAL

test

## Validation state

- positive validation links: {proposal_validation_link}
- contradictory validation links:
- current acceptance state: open
"""
        _write(artifact_space / "proposal-test-subject-agent.md", proposal)

        validation = """# Validation

**Agent:** Test
**Date:** 2026-03-10
**Status:** Recorded
**Aspect:** Validation
**Scope:** lightweight
**Depends on:** `proposal-test-subject-agent.md`

## Verdict

Positive.
"""
        _write(artifact_space / "validation-test-subject-agent.md", validation)

    fp = _base_fingerprint(
        iterations=1,
        proposals=1 if include_chain else 0,
        validations=1 if include_chain else 0,
    )
    if include_chain:
        fp["validation_state"]["positive_validation_links"] = [
            "artifact-space/validation-test-subject-agent.md"
        ]
    _write(basin / "basin-fingerprint.json", json.dumps(fp, indent=2) + "\n")
    _write_graph(
        artifact_space / "graph.json",
        [
            {"id": f"basin:{basin.name}", "kind": "basin", "path": "."},
            *(
                [{"id": "proposal:proposal-test-subject-agent", "kind": "proposal", "path": "artifact-space/proposal-test-subject-agent.md"}]
                if include_chain
                else []
            ),
            *(
                [{"id": "validation:validation-test-subject-agent", "kind": "validation", "path": "artifact-space/validation-test-subject-agent.md"}]
                if include_chain
                else []
            ),
        ],
    )
    return basin


def _create_weak_chain_fixture(
    root: Path,
    *,
    weak_mode: bool = False,
    different_agents: bool = False,
) -> Path:
    basin = root / "weak-chain-basin"
    artifact_space = basin / "artifact-space"
    artifact_space.mkdir(parents=True, exist_ok=True)

    bootstrap = "# Bootstrap\n"
    if weak_mode:
        bootstrap += "\nsingle-identity-weak mode declared for this synthetic fixture.\n"
    _write(basin / "bootstrap-a1.md", bootstrap)
    _write(basin / "agent-two-identity.md", "# Agent Two\n")
    _write(basin / "agent-three-identity.md", "# Agent Three\n")
    _write(
        artifact_space / "index.md",
        "# Local Index\n\n## Neighboring surfaces\n\n- `../basin-fingerprint.json`\n- `../bootstrap-a1.md`\n- `../iteration-1.md`\n",
    )
    _write(
        basin / "iteration-1.md",
        "# Iteration 1\n\n## Outputs\n\n- `artifact-space/index.md`\n- `artifact-space/proposal-weak-chain-agent.md`\n- `artifact-space/implementation-weak-chain-agent.md`\n- `bootstrap-a1.md`\n- `basin-fingerprint.json`\n",
    )
    _write(
        artifact_space / "proposal-weak-chain-agent.md",
        "# Proposal\n\n**Agent:** Chain Actor\n**Aspect:** Proposal\n\n## Purpose\n\nx\n\n## PROPOSAL\n\nx\n\n## Validation state\n\n- positive validation links:\n- contradictory validation links:\n- current acceptance state: open\n",
    )
    impl_agent = "Another Actor" if different_agents else "Chain Actor"
    _write(
        artifact_space / "implementation-weak-chain-agent.md",
        f"# Implementation\n\n**Agent:** {impl_agent}\n**Aspect:** Implementation\n**Depends on:** `proposal-weak-chain-agent.md`\n\n## Purpose\n\nx\n\n## IMPLEMENTATION\n\nx\n\n## Validation state\n\n- positive validation links:\n- contradictory validation links:\n- current acceptance state: open\n",
    )

    fp = _base_fingerprint(iterations=1, proposals=1, validations=0)
    fp["counts"]["implementations"] = 1
    _write(basin / "basin-fingerprint.json", json.dumps(fp, indent=2) + "\n")
    return basin


def _create_impl_reconciliation_fixture(
    root: Path,
    *,
    missing_target: bool = False,
    with_backlink: bool = True,
    proposal_status: str = "Validated",
    proposal_acceptance_state: str = "validated",
) -> Path:
    basin = root / "implementation-reconciliation-basin"
    artifact_space = basin / "artifact-space"
    artifact_space.mkdir(parents=True, exist_ok=True)

    _write(basin / "bootstrap-a1.md", "# Bootstrap\n")
    _write(basin / "agent-two-identity.md", "# Agent Two\n")
    _write(basin / "agent-three-identity.md", "# Agent Three\n")
    _write(
        artifact_space / "index.md",
        "# Local Index\n\n## Neighboring surfaces\n\n- `../basin-fingerprint.json`\n- `../bootstrap-a1.md`\n- `../iteration-1.md`\n",
    )
    _write(
        basin / "iteration-1.md",
        "# Iteration 1\n\n## Outputs\n\n- `artifact-space/index.md`\n- `artifact-space/implementation-reconcile-agent.md`\n- `bootstrap-a1.md`\n- `basin-fingerprint.json`\n",
    )

    target_ref = "proposal-reconcile-agent.md"
    if missing_target:
        target_ref = "proposal-missing-agent.md"
    else:
        implementation_link_line = (
            "- implementation links: `implementation-reconcile-agent.md`\n"
            if with_backlink
            else ""
        )
        proposal = (
            "# Proposal\n\n"
            "**Agent:** Chain Actor\n"
            f"**Status:** {proposal_status}\n"
            "**Aspect:** Proposal\n\n"
            "## Purpose\n\nx\n\n"
            "## PROPOSAL\n\nx\n\n"
            "## Validation state\n\n"
            f"{implementation_link_line}"
            "- positive validation links:\n"
            "- contradictory validation links:\n"
            f"- current acceptance state: {proposal_acceptance_state}\n"
        )
        _write(artifact_space / "proposal-reconcile-agent.md", proposal)

    _write(
        artifact_space / "implementation-reconcile-agent.md",
        "# Implementation\n\n"
        "**Agent:** Chain Actor\n"
        "**Status:** Recorded\n"
        "**Aspect:** Implementation\n"
        f"**Depends on:** `{target_ref}`\n\n"
        "## Purpose\n\nx\n\n"
        "## IMPLEMENTATION\n\nx\n\n"
        "## Validation state\n\n"
        "- positive validation links:\n"
        "- contradictory validation links:\n"
        "- current acceptance state: open\n",
    )

    fp = _base_fingerprint(iterations=1, proposals=0 if missing_target else 1, validations=0)
    fp["counts"]["implementations"] = 1
    _write(basin / "basin-fingerprint.json", json.dumps(fp, indent=2) + "\n")
    return basin


class ProtocolLintTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lint = _load_linter_module()

    def test_cli_runs_on_coherent_minimal_fixture(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp))
            result = subprocess.run(
                [sys.executable, str(LINTER_PATH), str(basin)],
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertTrue(
                "Summary:" in result.stdout or "No findings." in result.stdout,
                result.stdout + result.stderr,
            )

    def test_r1_catches_invalid_chain_filename(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp))
            _write(basin / "artifact-space" / "proposal bad.md", "# bad\n")
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r1_filename_integrity(ctx)
            self.assertTrue(
                any(f.rule_id == "R1_FILENAME_INTEGRITY" and f.severity == "error" for f in findings)
            )

    def test_r1_catches_iteration_file_outside_basin_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp))
            _write(basin / "artifact-space" / "iteration-2.md", "# Iteration 2\n")
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r1_filename_integrity(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R1_FILENAME_INTEGRITY"
                    and f.severity == "error"
                    and "iteration file is outside the basin root" in f.message
                    for f in findings
                )
            )

    def test_r2_catches_missing_reference_in_index_neighbors(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp))
            _write(
                basin / "artifact-space" / "index.md",
                "# Local Index\n\n## Neighboring surfaces\n\n- `../basin-fingerprint.json`\n- `../missing.md`\n",
            )
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r2_referenced_file_existence(ctx)
            self.assertTrue(
                any("missing.md" in f.message and f.severity == "error" for f in findings)
            )

    def test_r3_catches_fingerprint_count_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp))
            fp_path = basin / "basin-fingerprint.json"
            fp = json.loads(fp_path.read_text(encoding="utf-8"))
            fp["counts"]["proposals"] = 3
            fp_path.write_text(json.dumps(fp, indent=2) + "\n", encoding="utf-8")
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r3_fingerprint_reconciliation(ctx)
            self.assertTrue(
                any("counts.proposals" in f.message and f.severity == "error" for f in findings)
            )

    def test_r5_treats_lightweight_validation_as_warning(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp), include_chain=True)
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r5_required_section_presence(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R5_REQUIRED_SECTION_PRESENCE"
                    and f.severity == "warning"
                    and "lightweight-valid" in f.message
                    for f in findings
                )
            )

    def test_r6_catches_missing_validation_backlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp), include_chain=True, with_backlink=False)
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r6_response_maintenance_basics(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R6_RESPONSE_MAINTENANCE_BASICS"
                    and f.severity == "error"
                    and "does not link validation" in f.message
                    for f in findings
                )
            )

    def test_r5_lightweight_warnings_are_grouped_in_text_output(self):
        findings = [
            self.lint.Finding(
                severity="warning",
                rule_id="R5_REQUIRED_SECTION_PRESENCE",
                file="a.md",
                message=self.lint.LIGHTWEIGHT_VALIDATION_MESSAGE,
                suggested_action="Consider upgrading to full validation template when feasible.",
            ),
            self.lint.Finding(
                severity="warning",
                rule_id="R5_REQUIRED_SECTION_PRESENCE",
                file="b.md",
                message=self.lint.LIGHTWEIGHT_VALIDATION_MESSAGE,
                suggested_action="Consider upgrading to full validation template when feasible.",
            ),
        ]
        stream = io.StringIO()
        with redirect_stdout(stream):
            self.lint.print_findings(findings)
        output = stream.getvalue()
        self.assertIn("R5_REQUIRED_SECTION_PRESENCE (1 findings)", output)
        self.assertIn("2 files: validation uses lightweight-valid form (accepted but abbreviated)", output)
        self.assertNotIn("grouped_files:", output)
        self.assertNotIn("a.md", output)
        self.assertNotIn("b.md", output)

    def test_r5_grouped_output_can_show_file_level_detail(self):
        findings = [
            self.lint.Finding(
                severity="warning",
                rule_id="R5_REQUIRED_SECTION_PRESENCE",
                file="a.md",
                message=self.lint.LIGHTWEIGHT_VALIDATION_MESSAGE,
                suggested_action="Consider upgrading to full validation template when feasible.",
            ),
            self.lint.Finding(
                severity="warning",
                rule_id="R5_REQUIRED_SECTION_PRESENCE",
                file="b.md",
                message=self.lint.LIGHTWEIGHT_VALIDATION_MESSAGE,
                suggested_action="Consider upgrading to full validation template when feasible.",
            ),
        ]
        stream = io.StringIO()
        with redirect_stdout(stream):
            self.lint.print_findings(findings, show_grouped_details=True)
        output = stream.getvalue()
        self.assertIn("R5_REQUIRED_SECTION_PRESENCE (1 findings)", output)
        self.assertIn("grouped_files:", output)
        self.assertIn("a.md", output)
        self.assertIn("b.md", output)

    def test_r7_flags_same_identity_consecutive_chain_steps(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_weak_chain_fixture(Path(tmp))
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r7_weak_chain_detection(ctx)
            r7_findings = [f for f in findings if f.rule_id == "R7_WEAK_CHAIN_DETECTION"]
            self.assertTrue(
                any(
                    f.severity == "warning"
                    and "proposal->implementation" in f.message
                    for f in r7_findings
                )
            )
            self.assertTrue(any("same identity 'Chain Actor'" in f.message for f in r7_findings))

    def test_r7_downgrades_when_single_identity_weak_mode_is_declared(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_weak_chain_fixture(Path(tmp), weak_mode=True)
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r7_weak_chain_detection(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R7_WEAK_CHAIN_DETECTION"
                    and f.severity == "note"
                    for f in findings
                )
            )

    def test_r7_no_finding_when_agents_are_different(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_weak_chain_fixture(Path(tmp), different_agents=True)
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r7_weak_chain_detection(ctx)
            self.assertFalse(any(f.rule_id == "R7_WEAK_CHAIN_DETECTION" for f in findings))

    def test_r8_errors_when_implementation_target_proposal_is_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_impl_reconciliation_fixture(Path(tmp), missing_target=True)
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r8_implementation_reconciliation(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R8_IMPLEMENTATION_RECONCILIATION"
                    and f.severity == "error"
                    and "does not exist" in f.message
                    for f in findings
                )
            )

    def test_r8_errors_when_proposal_missing_implementation_backlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_impl_reconciliation_fixture(Path(tmp), with_backlink=False)
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r8_implementation_reconciliation(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R8_IMPLEMENTATION_RECONCILIATION"
                    and f.severity == "error"
                    and "does not link implementation" in f.message
                    for f in findings
                )
            )

    def test_r8_warns_on_stale_pre_implementation_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_impl_reconciliation_fixture(
                Path(tmp),
                with_backlink=True,
                proposal_status="Validated",
                proposal_acceptance_state="validated",
            )
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r8_implementation_reconciliation(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R8_IMPLEMENTATION_RECONCILIATION"
                    and f.severity == "warning"
                    and "pre-implementation" in f.message
                    for f in findings
                )
            )

    def test_r8_no_state_warning_when_proposal_is_implemented(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_impl_reconciliation_fixture(
                Path(tmp),
                with_backlink=True,
                proposal_status="Implemented-awaiting-independent-validation",
                proposal_acceptance_state="implemented-awaiting-independent-validation",
            )
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r8_implementation_reconciliation(ctx)
            self.assertFalse(
                any(
                    f.rule_id == "R8_IMPLEMENTATION_RECONCILIATION"
                    and f.severity == "warning"
                    and "pre-implementation" in f.message
                    for f in findings
                )
            )

    def test_r10_warns_when_split_mode_supported_basin_leaves_validation_and_interpretation_weights_at_zero(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = Path(tmp) / "split-stale-basin"
            artifact_space = basin / "artifact-space"
            artifact_space.mkdir(parents=True, exist_ok=True)

            _write(basin / "README.md", "# Split Stale Basin\n")
            _write(basin / "bootstrap-a1.md", "# Bootstrap\n")
            _write(basin / "iteration-1.md", "# Iteration 1\n\n## Outputs\n\n- `artifact-space/index.md`\n- `basin-fingerprint.json`\n")
            _write(artifact_space / "index.md", "# Local Index\n")
            _write(artifact_space / "proposal-test-qingxu.md", "# Proposal\n\n## Purpose\n\nx\n\n## PROPOSAL\n\nx\n\n## Validation state\n\n- positive validation links:\n- contradictory validation links:\n- current acceptance state: supported-local\n")
            _write(artifact_space / "implementation-test-qingxu.md", "# Implementation\n\n## Purpose\n\nx\n\n## IMPLEMENTATION\n\nx\n\n## Validation state\n\n- positive validation links:\n- contradictory validation links:\n- current acceptance state: pilot\n")
            _write(artifact_space / "validation-test-smith.md", "# Validation\n\n**Agent:** Smith\n**Date:** 2026-04-15\n**Status:** Recorded\n**Aspect:** Validation\n**Scope:** x\n**Depends on:** `proposal-test-qingxu.md`\n\n## Verdict\n\nPositive.\n")
            _write(artifact_space / "interpretation-test-qingxu.md", "# Interpretation\n\n## Purpose\n\nx\n\n## Interpretation\n\nx\n")
            fingerprint = _base_fingerprint(iterations=1, proposals=1, validations=1)
            fingerprint["counts"]["implementations"] = 1
            fingerprint["counts"]["interpretations"] = 1
            fingerprint["validation_state"]["current_acceptance_state"] = "supported-local"
            _write(basin / "basin-fingerprint.json", json.dumps(fingerprint, indent=2) + "\n")
            graph = {
                "version": "0.3",
                "basin_id": basin.name,
                "nodes": [
                    {"id": f"basin:{basin.name}", "kind": "basin", "path": ".", "budget": 3.0},
                    {"id": "proposal:proposal-test-qingxu", "kind": "proposal", "path": "artifact-space/proposal-test-qingxu.md", "weight": 0.0},
                    {"id": "implementation:implementation-test-qingxu", "kind": "implementation", "path": "artifact-space/implementation-test-qingxu.md", "weight": 1.0},
                    {"id": "validation:validation-test-smith", "kind": "validation", "path": "artifact-space/validation-test-smith.md", "weight": 0.0},
                    {"id": "interpretation:interpretation-test-qingxu", "kind": "interpretation", "path": "artifact-space/interpretation-test-qingxu.md", "weight": 0.0},
                ],
                "edges": [],
                "metadata": {
                    "title": basin.name,
                    "schema_version": "0.3",
                    "capabilities": ["core-structure", "capability-negotiation", "dynamic-geometry"],
                    "cli_version": "0.1.0",
                    "last_cli_write": "2026-04-15T00:00:00Z",
                    "last_cli_write_epoch": 1776211200.0,
                    "dynamic_geometry": {
                        "ledger_version": "0.3-basin-budget-artifact-weight",
                        "reserves_enabled": False,
                        "artifact_allocation_mode": "artifact-weight-guidance",
                        "artifact_weight_mode": "basin-local-guidance",
                        "initial_budget": 3.0,
                    },
                },
            }
            _write(artifact_space / "graph.json", json.dumps(graph, indent=2) + "\n")

            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r10_surface_reconciliation(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R10_SURFACE_RECONCILIATION"
                    and "split-mode weight surface may be stale" in f.message
                    for f in findings
                )
            )

    def test_r10_no_stale_split_weight_warning_when_interpretation_is_weighted(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = Path(tmp) / "split-fresh-basin"
            artifact_space = basin / "artifact-space"
            artifact_space.mkdir(parents=True, exist_ok=True)

            _write(basin / "README.md", "# Split Fresh Basin\n")
            _write(basin / "bootstrap-a1.md", "# Bootstrap\n")
            _write(basin / "iteration-1.md", "# Iteration 1\n\n## Outputs\n\n- `artifact-space/index.md`\n- `basin-fingerprint.json`\n")
            _write(artifact_space / "index.md", "# Local Index\n")
            _write(artifact_space / "proposal-test-qingxu.md", "# Proposal\n\n## Purpose\n\nx\n\n## PROPOSAL\n\nx\n\n## Validation state\n\n- positive validation links:\n- contradictory validation links:\n- current acceptance state: supported-local\n")
            _write(artifact_space / "implementation-test-qingxu.md", "# Implementation\n\n## Purpose\n\nx\n\n## IMPLEMENTATION\n\nx\n\n## Validation state\n\n- positive validation links:\n- contradictory validation links:\n- current acceptance state: pilot\n")
            _write(artifact_space / "validation-test-smith.md", "# Validation\n\n**Agent:** Smith\n**Date:** 2026-04-15\n**Status:** Recorded\n**Aspect:** Validation\n**Scope:** x\n**Depends on:** `proposal-test-qingxu.md`\n\n## Verdict\n\nPositive.\n")
            _write(artifact_space / "interpretation-test-qingxu.md", "# Interpretation\n\n## Purpose\n\nx\n\n## Interpretation\n\nx\n")
            fingerprint = _base_fingerprint(iterations=1, proposals=1, validations=1)
            fingerprint["counts"]["implementations"] = 1
            fingerprint["counts"]["interpretations"] = 1
            fingerprint["validation_state"]["current_acceptance_state"] = "supported-local"
            _write(basin / "basin-fingerprint.json", json.dumps(fingerprint, indent=2) + "\n")
            graph = {
                "version": "0.3",
                "basin_id": basin.name,
                "nodes": [
                    {"id": f"basin:{basin.name}", "kind": "basin", "path": ".", "budget": 3.0},
                    {"id": "proposal:proposal-test-qingxu", "kind": "proposal", "path": "artifact-space/proposal-test-qingxu.md", "weight": 0.0},
                    {"id": "implementation:implementation-test-qingxu", "kind": "implementation", "path": "artifact-space/implementation-test-qingxu.md", "weight": 0.7},
                    {"id": "validation:validation-test-smith", "kind": "validation", "path": "artifact-space/validation-test-smith.md", "weight": 0.1},
                    {"id": "interpretation:interpretation-test-qingxu", "kind": "interpretation", "path": "artifact-space/interpretation-test-qingxu.md", "weight": 0.2},
                ],
                "edges": [],
                "metadata": {
                    "title": basin.name,
                    "schema_version": "0.3",
                    "capabilities": ["core-structure", "capability-negotiation", "dynamic-geometry"],
                    "cli_version": "0.1.0",
                    "last_cli_write": "2026-04-15T00:00:00Z",
                    "last_cli_write_epoch": 1776211200.0,
                    "dynamic_geometry": {
                        "ledger_version": "0.3-basin-budget-artifact-weight",
                        "reserves_enabled": False,
                        "artifact_allocation_mode": "artifact-weight-guidance",
                        "artifact_weight_mode": "basin-local-guidance",
                        "initial_budget": 3.0,
                    },
                },
            }
            _write(artifact_space / "graph.json", json.dumps(graph, indent=2) + "\n")

            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r10_surface_reconciliation(ctx)
            self.assertFalse(
                any(
                    f.rule_id == "R10_SURFACE_RECONCILIATION"
                    and "split-mode weight surface may be stale" in f.message
                    for f in findings
                )
            )

    def test_r9_warns_on_untracked_relevant_root_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp))
            _write(basin / "RETROSPECTIVE.md", "# Retrospective\n")
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r9_structural_coverage(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R9_STRUCTURAL_COVERAGE"
                    and f.severity == "warning"
                    and "not represented in control surfaces" in f.message
                    for f in findings
                )
            )

    def test_r9_respects_lintignore_for_root_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp))
            _write(basin / "RETROSPECTIVE.md", "# Retrospective\n")
            _write(basin / ".lintignore", "RETROSPECTIVE.md\n")
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r9_structural_coverage(ctx)
            self.assertFalse(any(f.rule_id == "R9_STRUCTURAL_COVERAGE" for f in findings))

    def test_r9_errors_on_graph_node_path_missing_from_disk(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp), include_chain=True)
            graph_path = basin / "artifact-space" / "graph.json"
            graph = json.loads(graph_path.read_text(encoding="utf-8"))
            graph["nodes"].append(
                {
                    "id": "iteration:iteration-2-test-agent",
                    "kind": "iteration",
                    "path": "iteration-2.md",
                }
            )
            graph_path.write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r9_structural_coverage(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R9_STRUCTURAL_COVERAGE"
                    and f.severity == "error"
                    and "graph node path points to missing file on disk" in f.message
                    and "iteration:iteration-2-test-agent -> iteration-2.md" in f.message
                    for f in findings
                )
            )

    def test_r9_errors_on_unsupported_graph_edge_type(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp), include_chain=True)
            graph_path = basin / "artifact-space" / "graph.json"
            graph = json.loads(graph_path.read_text(encoding="utf-8"))
            graph["edges"].append(
                {
                    "source": "proposal:test-subject-agent",
                    "target": "basin:fixture-basin",
                    "type": "documents",
                }
            )
            graph_path.write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r9_structural_coverage(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R9_STRUCTURAL_COVERAGE"
                    and f.severity == "error"
                    and "graph edge uses unsupported type: documents" in f.message
                    for f in findings
                )
            )

    def test_r9_accepts_cli_supported_implements_edge_type(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp), include_chain=True)
            graph_path = basin / "artifact-space" / "graph.json"
            graph = json.loads(graph_path.read_text(encoding="utf-8"))
            graph["edges"].append(
                {
                    "source": "validation:validation-example-test-agent",
                    "target": "proposal:proposal-example-test-agent",
                    "type": "implements",
                }
            )
            graph_path.write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r9_structural_coverage(ctx)
            self.assertFalse(
                any(
                    f.rule_id == "R9_STRUCTURAL_COVERAGE"
                    and "graph edge uses unsupported type: implements" in f.message
                    for f in findings
                )
            )

    def test_r10_warns_when_readme_and_fingerprint_state_conflict(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp))
            _write(
                basin / "README.md",
                "# Basin\n\nStatus: Active - Initial Exploration\n\nWaiting for human collaboration.\n",
            )
            fp_path = basin / "basin-fingerprint.json"
            fp = json.loads(fp_path.read_text(encoding="utf-8"))
            fp["directional_summary"]["most_recent_validated_direction"] = "ALL PHASES COMPLETE. Ready for deployment."
            fp["validation_state"]["phase_readiness"] = "ready_for_phase_6_real_world_deployment"
            fp_path.write_text(json.dumps(fp, indent=2) + "\n", encoding="utf-8")
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r10_surface_reconciliation(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R10_SURFACE_RECONCILIATION"
                    and f.severity == "warning"
                    and "README state reads as" in f.message
                    for f in findings
                )
            )

    def test_r10_errors_when_index_and_fingerprint_artifact_totals_conflict(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp), include_chain=True)
            _write(
                basin / "artifact-space" / "index.md",
                "# Local Index\n\n## Current state\n\n- graph nodes: 3\n- artifact nodes: 99\n- latest iteration: 1\n",
            )
            fp_path = basin / "basin-fingerprint.json"
            fp = json.loads(fp_path.read_text(encoding="utf-8"))
            fp["counts"]["total"] = 2
            fp_path.write_text(json.dumps(fp, indent=2) + "\n", encoding="utf-8")
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r10_surface_reconciliation(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R10_SURFACE_RECONCILIATION"
                    and f.severity == "error"
                    and "does not match fingerprint counts.total" in f.message
                    for f in findings
                )
            )

    def test_r10_errors_when_index_kind_count_conflicts_with_graph(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp), include_chain=True)
            _write(
                basin / "artifact-space" / "index.md",
                "# Local Index\n\n## Current state\n\n- graph nodes: 3\n- artifact nodes: 2\n- proposal nodes: 99\n- validation nodes: 1\n",
            )
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r10_surface_reconciliation(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R10_SURFACE_RECONCILIATION"
                    and f.severity == "error"
                    and "proposal nodes count 99 does not match graph.json count 1" in f.message
                    for f in findings
                )
            )

    def test_r10_uses_artifact_nodes_as_chain_artifact_total_not_all_non_basin_nodes(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp), include_chain=True)
            graph_path = basin / "artifact-space" / "graph.json"
            graph = json.loads(graph_path.read_text(encoding="utf-8"))
            graph["nodes"].append(
                {
                    "id": "iteration:iteration-1-test-agent",
                    "kind": "iteration",
                    "path": "iteration-1.md",
                }
            )
            graph_path.write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")
            _write(
                basin / "artifact-space" / "index.md",
                "# Local Index\n\n## Current state\n\n- graph nodes: 4\n- artifact nodes: 2\n- proposal nodes: 1\n- validation nodes: 1\n- iteration nodes: 1\n",
            )
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r10_surface_reconciliation(ctx)
            self.assertFalse(
                any(
                    f.rule_id == "R10_SURFACE_RECONCILIATION"
                    and "index artifact node count" in f.message
                    for f in findings
                )
            )

    def test_r10_errors_when_fingerprint_and_graph_schema_versions_conflict(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp), include_chain=True)
            fp_path = basin / "basin-fingerprint.json"
            fp = json.loads(fp_path.read_text(encoding="utf-8"))
            fp["structural_regime"] = {"schema_version": "0.2", "capabilities": ["core-structure", "capability-negotiation"]}
            fp_path.write_text(json.dumps(fp, indent=2) + "\n", encoding="utf-8")
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r10_surface_reconciliation(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R10_SURFACE_RECONCILIATION"
                    and f.severity == "error"
                    and "does not match graph metadata schema_version" in f.message
                    for f in findings
                )
            )

    def test_r10_warns_when_fingerprint_summary_and_internal_state_conflict(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp))
            fp_path = basin / "basin-fingerprint.json"
            fp = json.loads(fp_path.read_text(encoding="utf-8"))
            fp["directional_summary"]["most_recent_validated_direction"] = "ALL PHASES COMPLETE. Ready for deployment."
            fp["validation_state"]["structural_integrity"] = "pending"
            fp["active_tensions"] = [{"name": "x", "status": "initializing", "pressure": "low"}]
            fp_path.write_text(json.dumps(fp, indent=2) + "\n", encoding="utf-8")
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r10_surface_reconciliation(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R10_SURFACE_RECONCILIATION"
                    and f.severity == "warning"
                    and "summary reads as complete while internal status fields still read as initializing/pending" in f.message
                    and "directional_summary.most_recent_validated_direction" in f.message
                    and "validation_state.structural_integrity" in f.message
                    and "active_tensions[0].status" in f.message
                    for f in findings
                )
            )

    def test_parse_index_current_state_counts_accepts_bold_markdown_labels(self):
        parsed = self.lint._parse_index_current_state_counts(
            "# Local Index\n\n## Current state\n\n- **graph nodes:** 17\n- **iteration nodes:** 4\n"
        )
        self.assertEqual(parsed["graph_nodes"], 17)
        self.assertEqual(parsed["iteration_nodes"], 4)

    def test_r11_errors_on_missing_nested_basin(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp))
            fp_path = basin / "basin-fingerprint.json"
            fp = json.loads(fp_path.read_text(encoding="utf-8"))
            fp["nested_basins"] = [{"name": "MissingChild", "path": "refinements/2026-04-11-MissingChild/", "status": "complete"}]
            fp_path.write_text(json.dumps(fp, indent=2) + "\n", encoding="utf-8")
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r11_nested_basin_consistency(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R11_NESTED_BASIN_CONSISTENCY"
                    and f.severity == "error"
                    and "missing child surfaces" in f.message
                    for f in findings
                )
            )

    def test_r11_errors_on_v0_3_parent_with_silent_v0_1_child(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            parent = _create_minimal_basin(root)
            child = parent / "refinements" / "child-basin"
            (child / "artifact-space").mkdir(parents=True, exist_ok=True)
            _write(child / "bootstrap-a1.md", "# Bootstrap\n")
            _write(child / "iteration-1.md", "# Iteration 1\n")
            _write(child / "README.md", "# Child Basin\n")
            _write(child / "artifact-space" / "index.md", "# Local Index\n")

            parent_fp_path = parent / "basin-fingerprint.json"
            parent_fp = json.loads(parent_fp_path.read_text(encoding="utf-8"))
            parent_fp["nested_basins"] = [{"name": "Child Basin", "path": "refinements/child-basin/", "status": "active"}]
            _write(parent_fp_path, json.dumps(parent_fp, indent=2) + "\n")

            parent_graph = {
                "version": "0.3",
                "basin_id": parent.name,
                "nodes": [{"id": f"basin:{parent.name}", "kind": "basin", "path": ".", "budget": 0.0}],
                "edges": [],
                "metadata": {
                    "title": parent.name,
                    "schema_version": "0.3",
                    "capabilities": ["core-structure", "capability-negotiation", "dynamic-geometry"],
                    "cli_version": "0.1.0",
                    "last_cli_write": "2026-04-15T00:00:00Z",
                    "last_cli_write_epoch": 1776211200.0,
                    "dynamic_geometry": {
                        "ledger_version": "0.3-first-slice",
                        "reserves_enabled": False,
                        "artifact_allocation_mode": "subtract-from-basin-balance",
                    },
                },
            }
            _write(parent / "artifact-space" / "graph.json", json.dumps(parent_graph, indent=2) + "\n")

            child_fp = _base_fingerprint()
            _write(child / "basin-fingerprint.json", json.dumps(child_fp, indent=2) + "\n")
            child_graph = {
                "version": "0.1",
                "basin_id": child.name,
                "nodes": [{"id": "basin:child-basin", "kind": "basin", "path": "."}],
                "edges": [],
                "metadata": {
                    "title": "Child Basin",
                    "schema_version": "0.1",
                    "capabilities": ["core-structure"],
                    "cli_version": "0.1.0",
                    "last_cli_write": "2026-04-15T00:00:00Z",
                    "last_cli_write_epoch": 1776211200.0,
                },
            }
            _write(child / "artifact-space" / "graph.json", json.dumps(child_graph, indent=2) + "\n")

            ctx = self.lint.LintContext(REPO_ROOT, parent)
            findings = self.lint.check_r11_nested_basin_consistency(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R11_NESTED_BASIN_CONSISTENCY"
                    and f.severity == "error"
                    and "without a valid recorded refinement-regime exception" in f.message
                    for f in findings
                )
            )

    def test_r11_accepts_v0_1_child_under_v0_3_with_recorded_exception(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            parent = _create_minimal_basin(root)
            child = parent / "refinements" / "child-basin"
            (child / "artifact-space").mkdir(parents=True, exist_ok=True)
            _write(child / "bootstrap-a1.md", "# Bootstrap\n")
            _write(child / "iteration-1.md", "# Iteration 1\n")
            _write(child / "README.md", "# Child Basin\n")
            _write(child / "artifact-space" / "index.md", "# Local Index\n")

            parent_fp_path = parent / "basin-fingerprint.json"
            parent_fp = json.loads(parent_fp_path.read_text(encoding="utf-8"))
            parent_fp["nested_basins"] = [{"name": "Child Basin", "path": "refinements/child-basin/", "status": "active"}]
            _write(parent_fp_path, json.dumps(parent_fp, indent=2) + "\n")

            parent_graph = {
                "version": "0.3",
                "basin_id": parent.name,
                "nodes": [{"id": f"basin:{parent.name}", "kind": "basin", "path": ".", "budget": 0.0}],
                "edges": [],
                "metadata": {
                    "title": parent.name,
                    "schema_version": "0.3",
                    "capabilities": ["core-structure", "capability-negotiation", "dynamic-geometry"],
                    "cli_version": "0.1.0",
                    "last_cli_write": "2026-04-15T00:00:00Z",
                    "last_cli_write_epoch": 1776211200.0,
                    "dynamic_geometry": {
                        "ledger_version": "0.3-first-slice",
                        "reserves_enabled": False,
                        "artifact_allocation_mode": "subtract-from-basin-balance",
                    },
                },
            }
            _write(parent / "artifact-space" / "graph.json", json.dumps(parent_graph, indent=2) + "\n")

            child_fp = _base_fingerprint()
            child_fp["regime_trace"] = {
                "parent_regime": "0.3",
                "child_regime": "0.1",
                "selection_mode": "explicit",
                "exception_reason": "semantic-narrowing-only",
            }
            _write(child / "basin-fingerprint.json", json.dumps(child_fp, indent=2) + "\n")
            child_graph = {
                "version": "0.1",
                "basin_id": child.name,
                "nodes": [{"id": "basin:child-basin", "kind": "basin", "path": "."}],
                "edges": [],
                "metadata": {
                    "title": "Child Basin",
                    "schema_version": "0.1",
                    "capabilities": ["core-structure"],
                    "cli_version": "0.1.0",
                    "last_cli_write": "2026-04-15T00:00:00Z",
                    "last_cli_write_epoch": 1776211200.0,
                    "refinement_regime_trace": {
                        "parent_regime": "0.3",
                        "child_regime": "0.1",
                        "selection_mode": "explicit",
                        "exception_reason": "semantic-narrowing-only",
                    },
                },
            }
            _write(child / "artifact-space" / "graph.json", json.dumps(child_graph, indent=2) + "\n")

            ctx = self.lint.LintContext(REPO_ROOT, parent)
            findings = self.lint.check_r11_nested_basin_consistency(ctx)
            self.assertFalse(
                any(
                    f.rule_id == "R11_NESTED_BASIN_CONSISTENCY"
                    and "refinement-regime exception" in f.message
                    for f in findings
                )
            )

    def test_r11_detects_graph_registered_v0_3_parent_v0_1_child_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            parent = _create_minimal_basin(root)
            child = parent / "refinements" / "child-basin"
            (child / "artifact-space").mkdir(parents=True, exist_ok=True)
            _write(child / "bootstrap-a1.md", "# Bootstrap\n")
            _write(child / "iteration-1.md", "# Iteration 1\n")
            _write(child / "README.md", "# Child Basin\n")
            _write(child / "artifact-space" / "index.md", "# Local Index\n")
            _write(child / "basin-fingerprint.json", json.dumps(_base_fingerprint(), indent=2) + "\n")

            parent_graph = {
                "version": "0.3",
                "basin_id": parent.name,
                "nodes": [
                    {"id": f"basin:{parent.name}", "kind": "basin", "path": ".", "budget": 0.0},
                    {"id": "basin:child-basin", "kind": "basin", "path": "refinements/child-basin/", "status": "in-use", "budget": 0.0},
                ],
                "edges": [],
                "metadata": {
                    "title": parent.name,
                    "schema_version": "0.3",
                    "capabilities": ["core-structure", "capability-negotiation", "dynamic-geometry"],
                    "cli_version": "0.1.0",
                    "last_cli_write": "2026-04-15T00:00:00Z",
                    "last_cli_write_epoch": 1776211200.0,
                    "dynamic_geometry": {
                        "ledger_version": "0.3-first-slice",
                        "reserves_enabled": False,
                        "artifact_allocation_mode": "subtract-from-basin-balance",
                    },
                },
            }
            _write(parent / "artifact-space" / "graph.json", json.dumps(parent_graph, indent=2) + "\n")
            child_graph = {
                "version": "0.1",
                "basin_id": child.name,
                "nodes": [{"id": "basin:child-basin", "kind": "basin", "path": "."}],
                "edges": [],
                "metadata": {
                    "title": "Child Basin",
                    "schema_version": "0.1",
                    "capabilities": ["core-structure"],
                    "cli_version": "0.1.0",
                    "last_cli_write": "2026-04-15T00:00:00Z",
                    "last_cli_write_epoch": 1776211200.0,
                },
            }
            _write(child / "artifact-space" / "graph.json", json.dumps(child_graph, indent=2) + "\n")

            ctx = self.lint.LintContext(REPO_ROOT, parent)
            findings = self.lint.check_r11_nested_basin_consistency(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R11_NESTED_BASIN_CONSISTENCY"
                    and f.severity == "error"
                    and "without a valid recorded refinement-regime exception" in f.message
                    for f in findings
                )
            )

    def test_r12_errors_on_overlapping_tested_and_untested_axes(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp))
            _write(basin / "README.md", "# Basin\n\nPH-3 boundary flow phase\n")
            fp_path = basin / "basin-fingerprint.json"
            fp = json.loads(fp_path.read_text(encoding="utf-8"))
            fp["hardening"] = {
                "mode": "PH-3",
                "axes": ["boundary", "flow", "phase"],
                "tested_axes": ["boundary"],
                "untested_axes": ["boundary", "flow", "phase"],
            }
            fp_path.write_text(json.dumps(fp, indent=2) + "\n", encoding="utf-8")
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r12_ph3_evidence_state(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R12_PH3_EVIDENCE_STATE"
                    and f.severity == "error"
                    and "overlap" in f.message
                    for f in findings
                )
            )

    def test_r13_flags_noncanonical_iteration_names_and_duplicates(self):
        with tempfile.TemporaryDirectory() as tmp:
            basin = _create_minimal_basin(Path(tmp))
            _write(basin / "iteration-1-v2.md", "# Iteration 1 v2\n")
            ctx = self.lint.LintContext(REPO_ROOT, basin)
            findings = self.lint.check_r13_iteration_discipline(ctx)
            self.assertTrue(
                any(
                    f.rule_id == "R13_ITERATION_DISCIPLINE"
                    and f.severity == "error"
                    and "noncanonical naming" in f.message
                    for f in findings
                )
            )
            self.assertTrue(
                any(
                    f.rule_id == "R13_ITERATION_DISCIPLINE"
                    and f.severity == "error"
                    and "share numeric slot 1" in f.message
                    for f in findings
                )
            )


if __name__ == "__main__":
    unittest.main()
