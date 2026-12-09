#!/usr/bin/env python3
"""Download or verify sample project documents listed in sources.json manifests."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from _url_utils import normalize_url

REPO_ROOT = Path(__file__).resolve().parent.parent
SAMPLES_DIR = REPO_ROOT / "samples"
USER_AGENT = "mastering-project-documents-fetcher/1.0"
TIMEOUT_SECONDS = 30


def discover_manifests(
    phase_filter: str | None = None,
    doc_filter: str | None = None,
) -> list[Path]:
    """Return sorted sources.json paths matching optional phase and doc filters."""
    if not SAMPLES_DIR.is_dir():
        return []

    manifests: list[Path] = []
    for manifest in sorted(SAMPLES_DIR.glob("*/*/sources.json")):
        doc_dir = manifest.parent
        phase_dir = doc_dir.parent
        if phase_filter and phase_dir.name != phase_filter:
            continue
        if doc_filter and doc_dir.name != doc_filter:
            continue
        manifests.append(manifest)
    return manifests


def load_manifest(manifest_path: Path) -> list[dict[str, Any]]:
    """Load and validate a sources.json manifest file."""
    with manifest_path.open("r", encoding="utf-8-sig") as fh:
        data = json.load(fh)
    if not isinstance(data, list):
        raise ValueError(f"{manifest_path}: root JSON value must be a list")
    return data


def compute_sha256(file_path: Path) -> str:
    """Compute the hexadecimal SHA-256 digest of a file."""
    digest = hashlib.sha256()
    with file_path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_url(url: str) -> tuple[bool, str]:
    """Check whether a URL is reachable with an HTTP HEAD (fallback GET) request."""
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(
            url,
            method=method,
            headers={"User-Agent": USER_AGENT},
        )
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
                return True, f"HTTP {resp.status}"
        except urllib.error.HTTPError as exc:
            if method == "HEAD" and exc.code in (403, 405):
                continue
            return False, f"HTTP {exc.code}"
        except urllib.error.URLError as exc:
            return False, str(exc.reason)
    return False, "Unreachable"


def download_entry(
    entry: dict[str, Any],
    dest_dir: Path,
    force: bool = False,
) -> str:
    """Download a single manifest entry into dest_dir. Returns status string."""
    entry_id = str(entry.get("id", "")).strip()
    url = normalize_url(str(entry.get("url", "")).strip())
    fmt = str(entry.get("format", "")).strip().lstrip(".")
    expected_sha = str(entry.get("sha256", "")).strip().lower()

    if not entry_id or not url or not fmt:
        raise ValueError("Entry must include non-empty 'id', 'url', and 'format'")

    dest_file = dest_dir / f"{entry_id}.{fmt}"
    if dest_file.exists() and not force:
        return "skipped"

    dest_dir.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
        content = resp.read()

    tmp_file = dest_file.with_suffix(f".{fmt}.part")
    tmp_file.write_bytes(content)

    if expected_sha:
        actual_sha = compute_sha256(tmp_file)
        if actual_sha != expected_sha:
            tmp_file.unlink(missing_ok=True)
            raise ValueError(
                f"SHA-256 mismatch for {entry_id}: expected {expected_sha}, got {actual_sha}"
            )

    tmp_file.replace(dest_file)
    return "downloaded"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(
        description="Download or verify sample documents from sources.json manifests."
    )
    parser.add_argument(
        "--phase",
        help="Filter by phase folder name (e.g. 01-initiation-and-discovery)",
    )
    parser.add_argument(
        "--doc",
        help="Filter by document folder name (e.g. project-charter)",
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="Verify manifest JSON and check URL reachability without downloading",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Re-download files even if they already exist locally",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Entry point for the sample fetcher CLI."""
    args = parse_args(argv)
    manifests = discover_manifests(phase_filter=args.phase, doc_filter=args.doc)
    if not manifests:
        print("No matching sources.json manifests found.")
        return 1

    downloaded = 0
    skipped = 0
    verified = 0
    failed = 0

    for manifest in manifests:
        rel_doc = manifest.parent.relative_to(REPO_ROOT)
        try:
            entries = load_manifest(manifest)
        except Exception as exc:
            print(f"[ERROR] {rel_doc}: {exc}", file=sys.stderr)
            failed += 1
            continue

        for entry in entries:
            entry_id = entry.get("id", "<missing-id>")
            raw_url = str(entry.get("url", "")).strip()
            url = normalize_url(raw_url) if raw_url else ""
            if args.verify:
                ok, detail = verify_url(url) if url else (False, "Missing URL")
                tag = "OK" if ok else "FAIL"
                print(f"[{tag}] {rel_doc} :: {entry_id} ({detail})")
                if ok:
                    verified += 1
                else:
                    failed += 1
                continue

            try:
                status = download_entry(
                    entry,
                    manifest.parent / "downloaded",
                    force=args.force,
                )
                print(f"[{status.upper()}] {rel_doc} :: {entry_id}")
                if status == "downloaded":
                    downloaded += 1
                else:
                    skipped += 1
            except Exception as exc:
                print(f"[FAIL] {rel_doc} :: {entry_id} ({exc})", file=sys.stderr)
                failed += 1

    print(
        f"\nSummary: manifests={len(manifests)}, "
        f"downloaded={downloaded}, skipped={skipped}, "
        f"verified={verified}, failed={failed}"
    )
    return 1 if failed > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
