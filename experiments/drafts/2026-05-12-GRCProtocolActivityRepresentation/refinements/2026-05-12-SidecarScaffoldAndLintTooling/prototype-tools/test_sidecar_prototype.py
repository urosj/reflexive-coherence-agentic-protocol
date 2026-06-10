#!/usr/bin/env python3
"""Smoke tests for the basin-local sidecar tooling prototype copies."""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path


TOOL_DIR = Path(__file__).resolve().parent
REPO_ROOT = next(
    candidate
    for candidate in TOOL_DIR.parents
    if (candidate / "implementation" / "src" / "rc_basins_cli.py").exists()
)
CLI = TOOL_DIR / "rc_basins_cli_sidecar_prototype.py"
LINT = TOOL_DIR / "protocol_lint_sidecar_prototype.py"
SOURCE_BASIN = REPO_ROOT / "experiments" / "2026-04-15-V03DomainFitBudgetProbe"


def run(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(args, cwd=REPO_ROOT, text=True, capture_output=True, check=False)


def assert_ok(result: subprocess.CompletedProcess[str]) -> None:
    if result.returncode != 0:
        raise AssertionError(
            "command failed\n"
            f"args: {result.args}\n"
            f"stdout:\n{result.stdout}\n"
            f"stderr:\n{result.stderr}\n"
        )


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        basin = Path(tmp) / "sidecar-prototype-basin"
        assert_ok(run([sys.executable, str(CLI), "create-basin", str(basin), "--title", "Sidecar Prototype Basin"]))
        assert_ok(
            run(
                [
                    sys.executable,
                    str(CLI),
                    "add-sidecar",
                    str(basin),
                    "domain-fit-reentry",
                    "--source-basin",
                    str(SOURCE_BASIN),
                    "--question",
                    "How did the v0.3 domain-fit budget probe reach its supported local state?",
                    "--agent",
                    "Qingxu",
                ]
            )
        )

        sidecar = basin / "artifact-space" / "artifact-sidecar-domain-fit-reentry.md"
        if not sidecar.exists():
            raise AssertionError(f"missing scaffolded sidecar: {sidecar}")
        text = sidecar.read_text(encoding="utf-8")
        required = [
            "## User Question",
            "## Sidecar Boundary",
            "## Source Packet",
            "## Event Replay Set",
            "## BDD Acceptance Check",
            "experiments/2026-04-15-V03DomainFitBudgetProbe",
        ]
        for marker in required:
            if marker not in text:
                raise AssertionError(f"missing marker in sidecar scaffold: {marker}")

        lint_result = run([sys.executable, str(LINT), str(basin)])
        assert_ok(lint_result)
        if "No findings." not in lint_result.stdout:
            raise AssertionError(f"expected no lint findings, got:\n{lint_result.stdout}")

    print("sidecar prototype smoke test passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
