#!/usr/bin/env python3
"""Install pinned browser-side visualization assets without npm."""

from __future__ import annotations

import argparse
import hashlib
import os
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
D3_VERSION = "7.9.0"
D3_URL = f"https://cdn.jsdelivr.net/npm/d3@{D3_VERSION}/dist/d3.min.js"
D3_OUTPUT_PATH = REPO_ROOT / "implementation" / "vendor" / "d3" / "d3.v7.min.js"

# This must be filled with a verified checksum before the default installer is
# used. Keep the constant explicit so the helper cannot silently fetch an
# unverified browser asset.
D3_SHA256 = "f2094bbf6141b359722c4fe454eb6c4b0f0e42cc10cc7af921fc158fceb86539"


class InstallError(RuntimeError):
    pass


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def is_within(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except ValueError:
        return False


def fetch_bytes(url: str, *, timeout: int = 30) -> bytes:
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            return response.read()
    except (urllib.error.URLError, TimeoutError) as exc:
        raise InstallError(f"failed to fetch {url}: {exc}") from exc


def install_asset(
    *,
    url: str,
    output_path: Path,
    expected_sha256: str,
    vendor_root: Path,
    timeout: int = 30,
    dry_run: bool = False,
) -> dict[str, str | int | bool]:
    if not expected_sha256:
        raise InstallError("missing expected SHA-256 checksum; refusing unverified asset install")

    output_path = output_path.resolve()
    vendor_root = vendor_root.resolve()
    if not is_within(output_path, vendor_root):
        raise InstallError(f"output path must stay under ignored vendor root: {vendor_root}")

    if dry_run:
        return {
            "url": url,
            "output_path": str(output_path),
            "expected_sha256": expected_sha256,
            "dry_run": True,
        }

    data = fetch_bytes(url, timeout=timeout)
    actual_sha256 = sha256_bytes(data)
    if actual_sha256 != expected_sha256:
        raise InstallError(
            "checksum mismatch for fetched asset: "
            f"expected {expected_sha256}, got {actual_sha256}"
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("wb", dir=str(output_path.parent), delete=False) as handle:
        handle.write(data)
        handle.flush()
        try:
            os.fsync(handle.fileno())
        except OSError:
            pass
        temp_name = handle.name
    os.replace(temp_name, output_path)

    return {
        "url": url,
        "output_path": str(output_path),
        "sha256": actual_sha256,
        "bytes": len(data),
        "dry_run": False,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Fetch pinned visualization browser assets without npm.",
    )
    parser.add_argument("--url", default=D3_URL, help="asset URL to fetch")
    parser.add_argument(
        "--output",
        type=Path,
        default=D3_OUTPUT_PATH,
        help="output path under implementation/vendor/",
    )
    parser.add_argument(
        "--expected-sha256",
        default=D3_SHA256,
        help="expected SHA-256 checksum; defaults to the recorded D3 checksum",
    )
    parser.add_argument(
        "--vendor-root",
        type=Path,
        default=REPO_ROOT / "implementation" / "vendor",
        help="ignored local vendor root",
    )
    parser.add_argument("--timeout", type=int, default=30, help="fetch timeout in seconds")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="validate paths and checksum configuration without network access",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        result = install_asset(
            url=args.url,
            output_path=args.output,
            expected_sha256=args.expected_sha256,
            vendor_root=args.vendor_root,
            timeout=args.timeout,
            dry_run=args.dry_run,
        )
    except InstallError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if result["dry_run"]:
        print(f"dry run ok: {result['output_path']}")
    else:
        print(f"installed: {result['output_path']}")
        print(f"sha256: {result['sha256']}")
        print(f"bytes: {result['bytes']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
