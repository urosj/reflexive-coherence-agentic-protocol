#!/usr/bin/env python3
"""Verify the frozen source-to-staged-to-destination V5 integration mapping."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
MANIFEST_PATH = ROOT / "manifest.json"
EXPECTED_CONTRACT_DIGEST = "c0635f09d650200e73cbfcdf39c07606f8058a8a38f28f314ea66026b696f68b"
EXPECTED_INTERFACE_DIGEST = "d6418f100209aba6d04240fedf85bab4a6d75ee2dc6d91582f1feadebb22f7f1"
INTERFACE_KEYS = (
    "required_fields",
    "triggered_fields",
    "routes",
    "actions",
    "owners",
    "foreground_axes",
    "route_action_compatibility",
    "action_owner_compatibility",
    "events",
    "priority_events",
    "action_events",
    "source_state_event_matrix",
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical_digest(value: object) -> str:
    payload = json.dumps(
        value,
        allow_nan=False,
        ensure_ascii=False,
        separators=(",", ":"),
        sort_keys=True,
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def repository_root() -> Path:
    for parent in ROOT.parents:
        if (parent / ".git").exists():
            return parent
    raise AssertionError("repository root not found")


def main() -> int:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    repo_root = repository_root()
    checked: list[dict[str, object]] = []

    source_freeze = (ROOT / manifest["source_freeze"]).resolve()
    if not source_freeze.is_file():
        raise AssertionError(f"source freeze does not resolve: {source_freeze}")

    for entry in manifest["files"]:
        source = (ROOT / entry["source"]).resolve()
        staged = (ROOT / entry["staged"]).resolve()
        destination = repo_root / entry["destination"]
        source_digest = sha256(source)
        staged_digest = sha256(staged)
        if source_digest != entry["source_sha256"]:
            raise AssertionError(f"source hash drift: {entry['source']}")
        if staged_digest != entry["staged_sha256"]:
            raise AssertionError(f"staged hash drift: {entry['staged']}")
        destination_state = "absent"
        if destination.exists():
            if not destination.is_file() or sha256(destination) != staged_digest:
                raise AssertionError(f"destination differs from staged file: {destination}")
            destination_state = "exact"
        checked.append(
            {
                "destination": entry["destination"],
                "source_exact": True,
                "staged_exact": True,
                "destination_state": destination_state,
            }
        )

    contract_path = ROOT / "implementation/src/v5_contract.json"
    contract = json.loads(contract_path.read_text(encoding="utf-8"))
    contract_digest = canonical_digest(contract)
    interface_digest = canonical_digest({key: contract[key] for key in INTERFACE_KEYS})
    if contract_digest != EXPECTED_CONTRACT_DIGEST:
        raise AssertionError("reviewed contract digest drift")
    if interface_digest != EXPECTED_INTERFACE_DIGEST:
        raise AssertionError("closed interface digest drift")

    print(
        json.dumps(
            {
                "manifest_id": manifest["manifest_id"],
                "files": checked,
                "contract_digest": contract_digest,
                "interface_digest": interface_digest,
                "valid": True,
            },
            indent=2,
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
