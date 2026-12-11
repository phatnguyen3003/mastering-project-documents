#!/usr/bin/env python3
"""Interactively add a sample URL to a document folder's sources.json manifest."""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import mimetypes
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

from _url_utils import normalize_url

REPO_ROOT = Path(__file__).resolve().parent.parent
SAMPLES_DIR = REPO_ROOT / "samples"
USER_AGENT = "mastering-project-documents-adder/1.0"
TIMEOUT_SECONDS = 30

CONTENT_TYPE_TO_EXT = {
    "application/pdf": "pdf",
    "application/msword": "doc",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": "docx",
    "application/vnd.ms-excel": "xls",
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet": "xlsx",
    "application/vnd.ms-powerpoint": "ppt",
    "application/vnd.openxmlformats-officedocument.presentationml.presentation": "pptx",
    "text/markdown": "md",
    "text/plain": "txt",
    "text/html": "html",
    "application/json": "json",
    "application/yaml": "yaml",
    "text/csv": "csv",
    "image/svg+xml": "svg",
}


def list_doc_folders() -> list[Path]:
    """Return sorted list of all 2-level document folders under samples/."""
    if not SAMPLES_DIR.is_dir():
        return []
    return sorted(p.parent for p in SAMPLES_DIR.glob("*/*/sources.json"))


def slugify(text: str) -> str:
    """Convert text into a clean lowercase kebab-case slug."""
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", text.lower()).strip("-")
    return slug[:64] or "sample-document"


def title_from_filename(filename: str) -> str:
    """Derive a readable title from a filename stem."""
    stem = Path(filename).stem
    cleaned = re.sub(r"[_-]+", " ", stem).strip()
    return cleaned.title() if cleaned else "Untitled Sample"


def extract_html_title(raw_bytes: bytes) -> str | None:
    """Extract <title> text from HTML bytes if present."""
    text = raw_bytes[:65536].decode("utf-8", errors="ignore")
    match = re.search(r"<title[^>]*>(.*?)</title>", text, re.IGNORECASE | re.DOTALL)
    if match:
        return html.unescape(re.sub(r"\s+", " ", match.group(1)).strip())
    return None


def extract_markdown_title(raw_bytes: bytes) -> str | None:
    """Extract first '# Heading' from Markdown bytes if present."""
    text = raw_bytes[:16384].decode("utf-8", errors="ignore")
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("# "):
            return stripped[2:].strip()
    return None


def extract_diagram_title(raw_bytes: bytes) -> str | None:
    """Extract 'title ...' from PlantUML or Mermaid diagram bytes if present."""
    text = raw_bytes[:16384].decode("utf-8", errors="ignore")
    for line in text.splitlines():
        stripped = line.strip()
        m = re.match(r"^title\s*[:=]?\s*(.+)$", stripped, re.IGNORECASE)
        if m:
            candidate = m.group(1).strip().strip('"').strip("'")
            if candidate:
                return candidate
    return None


def detect_source_name(url: str) -> str:
    """Guess a human-readable source/owner name from the URL."""
    parsed = urllib.parse.urlparse(url)
    host = parsed.netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    if host in ("github.com", "raw.githubusercontent.com"):
        parts = [p for p in parsed.path.split("/") if p]
        if len(parts) >= 2:
            return f"GitHub: {parts[0]}/{parts[1]}"
    return host or "Unknown Source"


def inspect_url(url: str) -> dict[str, str]:
    """Fetch URL metadata, format, title, source, and SHA-256."""
    parsed = urllib.parse.urlparse(url)
    url_filename = Path(urllib.parse.unquote(parsed.path)).name
    ext = Path(url_filename).suffix.lstrip(".").lower()

    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    content = b""
    content_type = ""
    disposition = ""

    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
            content_type = (resp.headers.get("Content-Type") or "").split(";")[0].strip().lower()
            disposition = resp.headers.get("Content-Disposition") or ""
            content = resp.read()
    except urllib.error.URLError as exc:
        print(f"[WARN] Could not fetch URL ({exc}); falling back to URL-only metadata.")

    if not ext and disposition:
        disp_match = re.search(r'filename="?([^";]+)"?', disposition)
        if disp_match:
            url_filename = disp_match.group(1)
            ext = Path(url_filename).suffix.lstrip(".").lower()

    if not ext and content_type:
        ext = CONTENT_TYPE_TO_EXT.get(content_type, "")
        if not ext:
            guessed = mimetypes.guess_extension(content_type) or ""
            ext = guessed.lstrip(".")

    ext = ext or "pdf"

    title = ""
    if content:
        if ext in ("html", "htm") or content_type == "text/html":
            title = extract_html_title(content) or ""
        elif ext in ("md", "markdown"):
            title = extract_markdown_title(content) or ""
        elif ext in ("puml", "plantuml", "iuml", "mmd", "mermaid"):
            title = extract_diagram_title(content) or ""

    if not title:
        title = title_from_filename(url_filename) if url_filename else "Untitled Sample"

    sha256 = hashlib.sha256(content).hexdigest() if content else ""
    source = detect_source_name(url)
    entry_id = slugify(Path(url_filename).stem if url_filename else title)

    host = parsed.netloc.lower()
    default_license = (
        "Public Domain (US Government)"
        if host.endswith(".gov")
        else "All Rights Reserved (link only)"
    )

    return {
        "id": entry_id,
        "title": title,
        "url": url,
        "format": ext,
        "source": source,
        "license": default_license,
        "sha256": sha256,
    }


def prompt_with_default(label: str, default: str) -> str:
    """Prompt user for input, returning default when input is empty."""
    suffix = f" [{default}]" if default else ""
    value = input(f"{label}{suffix}: ").strip()
    return value if value else default


def choose_doc_folder(doc_arg: str | None) -> Path:
    """Resolve target document folder from --doc or an interactive menu."""
    folders = list_doc_folders()
    if not folders:
        raise RuntimeError("No document folders found under samples/.")

    if doc_arg:
        matches = [f for f in folders if f.name == doc_arg]
        if len(matches) == 1:
            return matches[0]
        raise ValueError(f"Document folder '{doc_arg}' not found under samples/.")

    print("\nSelect target document folder:")
    for idx, folder in enumerate(folders, start=1):
        rel = folder.relative_to(SAMPLES_DIR)
        print(f"  {idx:2d}. {rel}")

    while True:
        raw = input("\nEnter number (or folder name): ").strip()
        if raw.isdigit():
            pos = int(raw)
            if 1 <= pos <= len(folders):
                return folders[pos - 1]
        else:
            matches = [f for f in folders if f.name == raw]
            if len(matches) == 1:
                return matches[0]
        print("Invalid selection. Try again.")


def load_manifest(manifest_path: Path) -> list[dict[str, Any]]:
    """Load and validate a sources.json manifest file."""
    with manifest_path.open("r", encoding="utf-8-sig") as fh:
        data = json.load(fh)
    if not isinstance(data, list):
        raise ValueError(f"{manifest_path}: root JSON value must be a list")
    return data


def find_duplicate(
    manifest_path: Path,
    url: str,
    sha256: str = "",
) -> tuple[str, dict[str, Any]] | None:
    """Return (reason, existing_entry) if url or sha256 already exists in manifest."""
    target_url = normalize_url(url).rstrip("/")
    target_sha = sha256.strip().lower()
    for item in load_manifest(manifest_path):
        existing_url = normalize_url(str(item.get("url", "")).strip()).rstrip("/")
        if target_url and existing_url == target_url:
            return "url", item
        existing_sha = str(item.get("sha256", "")).strip().lower()
        if target_sha and existing_sha and existing_sha == target_sha:
            return "sha256", item
    return None


def append_entry(manifest_path: Path, entry: dict[str, Any]) -> None:
    """Append entry to sources.json, rejecting duplicate sources and deduplicating id."""
    dup = find_duplicate(manifest_path, entry.get("url", ""), entry.get("sha256", ""))
    if dup:
        reason, existing = dup
        raise ValueError(
            f"Duplicate {reason}: already exists as '{existing.get('id')}' "
            f"({existing.get('title')})"
        )

    data = load_manifest(manifest_path)

    existing_ids = {str(item.get("id", "")) for item in data}
    base_id = entry["id"]
    candidate = base_id
    counter = 2
    while candidate in existing_ids:
        candidate = f"{base_id}-{counter}"
        counter += 1
    entry["id"] = candidate

    data.append(entry)
    with manifest_path.open("w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)
        fh.write("\n")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(
        description="Auto-extract metadata from a URL and add it to sources.json."
    )
    parser.add_argument("--url", help="Public URL of the sample document")
    parser.add_argument("--doc", help="Target document folder name (e.g. project-charter)")
    parser.add_argument("--license", help="Override detected license string")
    parser.add_argument(
        "--yes",
        action="store_true",
        help="Accept all auto-extracted defaults without interactive confirmation",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Entry point for the interactive sample adder."""
    args = parse_args(argv)
    try:
        target_dir = choose_doc_folder(args.doc)
        manifest_path = target_dir / "sources.json"
        url = args.url or input("\nPaste sample document URL: ").strip()
        if not url:
            print("URL is required.", file=sys.stderr)
            return 1
        url = normalize_url(url)

        dup = find_duplicate(manifest_path, url)
        if dup:
            reason, existing = dup
            print(
                f"[DUPLICATE] Matching {reason} already exists in "
                f"{manifest_path.relative_to(REPO_ROOT)}: "
                f"id='{existing.get('id')}' ({existing.get('title')})",
                file=sys.stderr,
            )
            return 1

        print("\nInspecting URL...")
        meta = inspect_url(url)
        if args.license:
            meta["license"] = args.license

        dup = find_duplicate(manifest_path, meta["url"], meta["sha256"])
        if dup:
            reason, existing = dup
            print(
                f"[DUPLICATE] Matching {reason} already exists in "
                f"{manifest_path.relative_to(REPO_ROOT)}: "
                f"id='{existing.get('id')}' ({existing.get('title')})",
                file=sys.stderr,
            )
            return 1

        if args.yes:
            entry = {
                "id": meta["id"],
                "title": meta["title"],
                "url": meta["url"],
                "format": meta["format"],
                "source": meta["source"],
                "license": meta["license"],
                "notes": "",
            }
            if meta["sha256"]:
                entry["sha256"] = meta["sha256"]
        else:
            print("\nPress Enter to accept auto-extracted defaults, or type to override:")
            entry = {
                "id": prompt_with_default("id", meta["id"]),
                "title": prompt_with_default("title", meta["title"]),
                "url": meta["url"],
                "format": prompt_with_default("format", meta["format"]),
                "source": prompt_with_default("source", meta["source"]),
                "license": prompt_with_default("license", meta["license"]),
                "notes": prompt_with_default("notes", ""),
            }
            if meta["sha256"]:
                entry["sha256"] = meta["sha256"]

        append_entry(manifest_path, entry)
        print(f"\nAdded '{entry['id']}' to {manifest_path.relative_to(REPO_ROOT)}")
        return 0
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
