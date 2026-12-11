#!/usr/bin/env python3
"""Scaffold project documentation from frames/ in lean or full mode."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
FRAMES_DIR = REPO_ROOT / "frames"

OPTIONAL_BLOCK_RE = re.compile(
    r"<!--\s*optional:start\s*-->.*?<!--\s*optional:end\s*-->\s*",
    re.DOTALL,
)
OPTIONAL_TAG_RE = re.compile(r"<!--\s*optional:(?:start|end)\s*-->\r?\n?")


def discover_frames(
    phase_filter: str | None = None,
    doc_filter: str | None = None,
) -> list[Path]:
    """Return sorted frame markdown paths matching optional phase and doc filters."""
    if not FRAMES_DIR.is_dir():
        return []

    frames: list[Path] = []
    for frame in sorted(FRAMES_DIR.glob("*/*.md")):
        if phase_filter and frame.parent.name != phase_filter:
            continue
        if doc_filter and frame.stem != doc_filter:
            continue
        frames.append(frame)
    return frames


def render_frame(
    content: str,
    mode: str = "full",
    project_name: str | None = None,
) -> str:
    """Render a frame in 'lean' (strip optional blocks) or 'full' mode."""
    if mode == "lean":
        rendered = OPTIONAL_BLOCK_RE.sub("", content)
    else:
        rendered = OPTIONAL_TAG_RE.sub("", content)

    if project_name:
        rendered = rendered.replace("[Project Name]", project_name)

    rendered = re.sub(r"\n{3,}", "\n\n", rendered).strip() + "\n"
    return rendered


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(
        description="Generate a project documentation tree from frames/."
    )
    parser.add_argument(
        "--out",
        required=True,
        help="Target directory where docs will be generated",
    )
    parser.add_argument(
        "--mode",
        choices=("lean", "full"),
        default="full",
        help="Include optional sections ('full', default) or core-only ('lean')",
    )
    parser.add_argument(
        "--phase",
        help="Filter by phase folder name (e.g. 01-initiation-and-discovery)",
    )
    parser.add_argument(
        "--doc",
        help="Filter by document name (e.g. project-charter)",
    )
    parser.add_argument(
        "--project-name",
        help="Replace '[Project Name]' placeholders with the given name",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing files in the target directory",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Entry point for the project docs scaffolding CLI."""
    args = parse_args(argv)
    frames = discover_frames(phase_filter=args.phase, doc_filter=args.doc)
    if not frames:
        print("No matching frames found under frames/.", file=sys.stderr)
        return 1

    out_root = Path(args.out).resolve()
    created = 0
    skipped = 0

    for frame in frames:
        rel_path = frame.relative_to(FRAMES_DIR)
        dest_file = out_root / rel_path
        if dest_file.exists() and not args.force:
            print(f"[SKIPPED] {rel_path} (already exists)")
            skipped += 1
            continue

        dest_file.parent.mkdir(parents=True, exist_ok=True)
        rendered = render_frame(
            frame.read_text(encoding="utf-8"),
            mode=args.mode,
            project_name=args.project_name,
        )
        dest_file.write_text(rendered, encoding="utf-8")
        print(f"[CREATED] {rel_path}")
        created += 1

    print(
        f"\nSummary: mode={args.mode}, frames={len(frames)}, "
        f"created={created}, skipped={skipped}, out='{out_root}'"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
