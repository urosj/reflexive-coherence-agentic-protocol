#!/usr/bin/env python3
"""Verify the frozen V5 repository-surface activation candidate."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path


CANDIDATE_ROOT = Path(__file__).resolve().parent
MANIFEST_PATH = CANDIDATE_ROOT / "manifest.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def repo_root() -> Path:
    for parent in CANDIDATE_ROOT.parents:
        if (parent / ".git").exists():
            return parent
    raise AssertionError("repository root not found")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def local_markdown_targets(markdown: str) -> list[str]:
    targets: list[str] = []
    for raw_target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", markdown):
        target = raw_target.strip().strip("<>")
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        targets.append(target.split("#", 1)[0])
    return [target for target in targets if target]


def main() -> int:
    root = repo_root()
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    checks = 0

    require(len(manifest["files"]) == 11, "candidate must contain 11 status surfaces")
    checks += 1

    for entry in manifest["files"]:
        relative = Path(entry["path"])
        candidate = CANDIDATE_ROOT / relative
        destination = root / relative
        require(candidate.is_file(), f"missing candidate: {relative}")
        require(destination.is_file(), f"missing destination: {relative}")
        require(
            sha256(candidate) == entry["candidate_sha256"],
            f"candidate hash drift: {relative}",
        )
        destination_hash = sha256(destination)
        require(
            destination_hash in {entry["preimage_sha256"], entry["candidate_sha256"]},
            f"destination is neither frozen preimage nor promoted candidate: {relative}",
        )
        checks += 4

    accepted_base = (
        root
        / "experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/"
        "2026-07-03-V5PromotionReadiness/refinements/"
        "2026-07-03-V5ImplementationAuthorizationPacket/refinements/"
        "2026-08-15-V5ProtocolSpecificationCandidate/"
        "specification-candidate-v3/protocols/v5"
    )
    for entry in manifest["protected_normative_files"]:
        relative = Path(entry["path"])
        installed = root / relative
        accepted = accepted_base / relative.name
        expected = entry["accepted_v3_sha256"]
        require(sha256(installed) == expected, f"installed normative drift: {relative}")
        require(sha256(accepted) == expected, f"accepted V3 normative drift: {relative}")
        checks += 2

    installed_inventory = sorted(
        path.name for path in (root / "protocols/v5").iterdir() if path.is_file()
    )
    require(
        installed_inventory == manifest["authorized_v5_inventory"],
        "installed V5 inventory exceeds or misses the authorized seven-file packet",
    )
    checks += 1

    stable_fingerprint = json.loads(
        (root / "protocols/v5/protocol-fingerprint.json").read_text(encoding="utf-8")
    )
    candidate_fingerprint = json.loads(
        (CANDIDATE_ROOT / "protocols/v5/protocol-fingerprint.json").read_text(
            encoding="utf-8"
        )
    )
    protected_contract_keys = [
        "source_candidate",
        "executable_implementation",
        "closed_route_enum",
        "closed_next_allowed_action_enum",
        "global_record_floor",
        "global_field_contract",
        "triggered_field_contract",
        "closed_action_owner_enum",
        "route_action_compatibility",
        "action_owner_compatibility",
        "incorporated_requirements",
        "not_promoted_claims",
    ]
    for key in protected_contract_keys:
        require(
            candidate_fingerprint[key] == stable_fingerprint[key],
            f"unreviewed contract expansion in fingerprint key: {key}",
        )
        checks += 1

    require(
        candidate_fingerprint["repository_activation"]["status"]
        == "active-experimental-selectable",
        "candidate activation status is not selectable experimental",
    )
    require(candidate_fingerprint["repository_activation"]["default"] is False,
            "candidate incorrectly makes V5 default")
    require(candidate_fingerprint["repository_activation"]["mature"] is False,
            "candidate incorrectly makes V5 mature")
    checks += 3

    required_fragments = {
        "protocols/README.md": [
            "not a flat third peer",
            "If the execution route is already clear, skip V5",
            "Temporary de-selection and re-entry",
        ],
        "QUICK_START.md": [
            "V5 is not a mandatory front door",
            "closure rather than sending work into V3 or V4-elegant",
        ],
        "CONTRIBUTING.md": [
            "does not authorize repository writes",
            "not a third execution peer",
        ],
        "protocols/v5/README.md": [
            "continuation guard",
            "Ordinary pressure can remain compatible with light continuation",
            "real supported capacity",
            "## Action authority",
            "## Temporary de-selection",
        ],
        "protocols/v5/promotion-evidence.md": [
            "post-install use evidence",
            "independent-use evidence",
            "adds repository-integration evidence only",
        ],
    }
    for relative, fragments in required_fragments.items():
        text = (CANDIDATE_ROOT / relative).read_text(encoding="utf-8")
        normalized_text = " ".join(text.split())
        for fragment in fragments:
            normalized_fragment = " ".join(fragment.split())
            require(
                normalized_fragment in normalized_text,
                f"missing boundary phrase in {relative}: {fragment}",
            )
            checks += 1

    stale_patterns = [
        r"V5[^\n]{0,100}not installed",
        r"protocols/v5[^\n]{0,100}not installed",
        r"selector activation remain(?:s)? pending",
        r"current `v5` extension draft",
        r"installed protocol pockets are `v3` and `v4-elegant`",
    ]
    for entry in manifest["files"]:
        if not entry["path"].endswith(".md"):
            continue
        text = (CANDIDATE_ROOT / entry["path"]).read_text(encoding="utf-8")
        for pattern in stale_patterns:
            require(
                re.search(pattern, text, flags=re.IGNORECASE) is None,
                f"stale current-status wording in {entry['path']}: {pattern}",
            )
            checks += 1

        destination_parent = (root / entry["path"]).parent
        for target in local_markdown_targets(text):
            require(
                (destination_parent / target).resolve().exists(),
                f"missing local link from {entry['path']}: {target}",
            )
            checks += 1

    print(f"PASS: {checks} candidate checks")
    print("PASS: seven-file envelope and four accepted normative hashes are exact")
    print("PASS: V5 is selectable experimental, not default or mature")
    print("PASS: layered role, authority, evidence, and de-selection phrases are present")
    print("PASS: candidate local links resolve at their intended destinations")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AssertionError as error:
        print(f"FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
