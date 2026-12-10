#!/usr/bin/env python3
"""Verify (and optionally update) repository licenses in sources.json manifests."""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
SAMPLES_DIR = REPO_ROOT / "samples"
USER_AGENT = "mastering-project-documents-license-verifier/1.0"
TIMEOUT_SECONDS = 20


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


def extract_github_repo(url: str) -> str | None:
    """Extract 'owner/repo' from a GitHub or raw.githubusercontent.com URL."""
    parsed = urllib.parse.urlparse(url)
    host = parsed.netloc.lower()
    if host not in ("github.com", "raw.githubusercontent.com"):
        return None
    parts = [p for p in parsed.path.split("/") if p]
    if len(parts) < 2:
        return None
    return f"{parts[0]}/{parts[1]}"


def fetch_github_license(repo: str, token: str | None = None) -> tuple[str, str]:
    """Query GitHub API for repo license. Returns (normalized_license, detail)."""
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/vnd.github+json",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(f"https://api.github.com/repos/{repo}", headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
            info = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        return "", f"HTTP {exc.code}: {exc.reason}"
    except urllib.error.URLError as exc:
        return "", str(exc.reason)

    lic = info.get("license") or {}
    spdx = lic.get("spdx_id") or ""
    if spdx == "NOASSERTION":
        return "See repository LICENSE (link only)", f"Other ({lic.get('name', 'NOASSERTION')})"
    if spdx:
        return spdx, spdx
    return "All Rights Reserved (link only)", "No license file on GitHub"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(
        description="Verify repository licenses in sources.json against the GitHub API."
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
        "--delay",
        type=float,
        default=5.0,
        help="Delay in seconds between each GitHub API check (default: 1.0)",
    )
    parser.add_argument(
        "--token",
        default=os.environ.get("GITHUB_TOKEN", ""),
        help="Optional GitHub token (or set GITHUB_TOKEN env var) for higher rate limits",
    )
    parser.add_argument(
        "--fix",
        action="store_true",
        help="Update mismatched 'license' fields in sources.json automatically",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Entry point for the license verification CLI."""
    args = parse_args(argv)
    if args.delay < 0:
        print("--delay must be >= 0", file=sys.stderr)
        return 1

    manifests = discover_manifests(phase_filter=args.phase, doc_filter=args.doc)
    if not manifests:
        print("No matching sources.json manifests found.")
        return 1

    # Load all manifests and collect unique GitHub repos first
    manifest_data: dict[Path, list[dict[str, Any]]] = {}
    unique_repos: list[str] = []
    seen_repos: set[str] = set()

    for mf in manifests:
        data = json.loads(mf.read_text(encoding="utf-8-sig"))
        if not isinstance(data, list):
            print(f"[ERROR] {mf}: root JSON value must be a list", file=sys.stderr)
            return 1
        manifest_data[mf] = data
        for item in data:
            repo = extract_github_repo(str(item.get("url", "")))
            if repo and repo not in seen_repos:
                seen_repos.add(repo)
                unique_repos.append(repo)

    print(
        f"Checking {len(unique_repos)} unique GitHub repos across "
        f"{len(manifests)} manifests (delay={args.delay}s)...\n"
    )

    repo_licenses: dict[str, tuple[str, str]] = {}
    api_errors = 0
    for idx, repo in enumerate(unique_repos):
        if idx > 0 and args.delay > 0:
            time.sleep(args.delay)
        norm_lic, detail = fetch_github_license(repo, token=args.token or None)
        repo_licenses[repo] = (norm_lic, detail)
        if not norm_lic:
            api_errors += 1
            print(f"[ERROR] {repo}: {detail}", file=sys.stderr)
        else:
            print(f"[INFO ] {repo}: {detail}")

    matches = 0
    mismatches = 0
    updated_entries = 0
    skipped_non_github = 0

    print("\n--- Manifest Comparison ---")
    for mf, entries in manifest_data.items():
        rel_doc = mf.parent.relative_to(REPO_ROOT)
        modified = False
        for item in entries:
            entry_id = item.get("id", "<missing-id>")
            recorded = str(item.get("license", "")).strip()
            repo = extract_github_repo(str(item.get("url", "")))
            if not repo:
                skipped_non_github += 1
                continue
            actual, detail = repo_licenses.get(repo, ("", "Not checked"))
            if not actual:
                continue
            if recorded == actual:
                matches += 1
            else:
                mismatches += 1
                print(
                    f"[DIFF ] {rel_doc} :: {entry_id} "
                    f"(recorded='{recorded}' -> actual='{actual}')"
                )
                if args.fix:
                    item["license"] = actual
                    modified = True
                    updated_entries += 1

        if modified and args.fix:
            mf.write_text(
                json.dumps(entries, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )

    print(
        f"\nSummary: repos={len(unique_repos)}, matches={matches}, "
        f"mismatches={mismatches}, updated={updated_entries}, "
        f"non_github={skipped_non_github}, api_errors={api_errors}"
    )
    return 1 if api_errors > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
