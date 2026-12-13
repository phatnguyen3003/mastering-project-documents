#!/usr/bin/env python3
"""Interactive & CLI tool to scaffold project docs from frames/ (local or remote GitHub)."""

from __future__ import annotations

import argparse
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

DEFAULT_REPO = "phatnguyen3003/mastering-project-documents"
DEFAULT_BRANCH = "main"
USER_AGENT = "mastering-project-documents-init/1.0"
TIMEOUT_SECONDS = 20

# Ordered (phase_folder, doc_slug, human_title) catalog of all 42 frames.
CATALOG: list[tuple[str, str, str]] = [
    ("01-initiation-and-discovery", "project-charter", "Project Charter"),
    ("01-initiation-and-discovery", "stakeholder-register-and-raci-matrix", "Stakeholder Register & RACI Matrix"),
    ("02-planning-and-requirements", "project-management-plan", "Project Management Plan (PMP)"),
    ("02-planning-and-requirements", "business-requirements-document", "Business Requirements Document (BRD)"),
    ("02-planning-and-requirements", "product-requirements-document", "Product Requirements Document (PRD)"),
    ("02-planning-and-requirements", "work-breakdown-structure-and-schedule", "Work Breakdown Structure (WBS) & Schedule"),
    ("02-planning-and-requirements", "procurement-and-vendor-management-plan", "Procurement & Vendor Management Plan"),
    ("03-design-and-architecture", "system-architecture-document", "System Architecture Document (SAD / HLD)"),
    ("03-design-and-architecture", "low-level-design", "Low-Level Design (LLD / TDD)"),
    ("03-design-and-architecture", "api-specification", "API Specification"),
    ("03-design-and-architecture", "database-schema-and-erd", "Database Schema & Data Model (ERD)"),
    ("03-design-and-architecture", "ui-ux-wireframes-and-design-system", "UI/UX Wireframes & Design System"),
    ("03-design-and-architecture", "security-and-compliance-design", "Security & Compliance Design (Threat Model / DPIA)"),
    ("03-design-and-architecture", "non-functional-requirements", "Non-Functional Requirements (NFR) Spec"),
    ("04-execution-and-development", "developer-onboarding-and-setup-guide", "Developer Onboarding & Setup Guide"),
    ("04-execution-and-development", "code-review-and-pr-templates", "Code Review & Pull Request Template"),
    ("04-execution-and-development", "technical-debt-and-refactoring-log", "Technical Debt & Refactoring Log"),
    ("05-testing-verification-and-release", "test-plan-and-strategy", "Test Plan & Test Strategy"),
    ("05-testing-verification-and-release", "test-cases-and-bug-reports", "Test Cases & Bug Report Frame"),
    ("05-testing-verification-and-release", "uat-plan-and-sign-off", "User Acceptance Testing (UAT) Plan & Sign-Off"),
    ("05-testing-verification-and-release", "rollback-and-contingency-plan", "Release, Rollback & Contingency Plan"),
    ("05-testing-verification-and-release", "release-notes-and-changelog", "Release Notes & Changelog"),
    ("06-operations-monitoring-and-maintenance", "runbooks-and-sops", "Runbook & Standard Operating Procedure (SOP)"),
    ("06-operations-monitoring-and-maintenance", "sla-and-slos", "Service Level Agreement (SLA) & SLOs"),
    ("06-operations-monitoring-and-maintenance", "monitoring-and-alerting-guide", "Monitoring & Alerting Guide"),
    ("06-operations-monitoring-and-maintenance", "incident-report-and-post-mortem", "Incident Report & Post-Mortem (RCA)"),
    ("06-operations-monitoring-and-maintenance", "user-manual-and-knowledge-base", "User Manual & Knowledge Base"),
    ("06-operations-monitoring-and-maintenance", "disaster-recovery-and-backup-plan", "Disaster Recovery (DR) & Backup Plan"),
    ("07-closure-and-handover", "project-closure-report", "Project Closure & Handover Report"),
    ("07-closure-and-handover", "lessons-learned-and-retrospective-report", "Lessons Learned & Retrospective Report"),
    ("08-cross-cutting", "raid-log", "RAID Log (Risks, Assumptions, Issues & Dependencies)"),
    ("08-cross-cutting", "change-request-and-change-log", "Change Request (CR) & Change Log"),
    ("09-diagrams", "use-case-diagram", "Diagram: Use Case Diagram"),
    ("09-diagrams", "activity-diagram", "Diagram: Activity Diagram"),
    ("09-diagrams", "user-flow-diagram", "Diagram: User Flow / Journey Diagram"),
    ("09-diagrams", "state-machine-diagram", "Diagram: State Machine Diagram"),
    ("09-diagrams", "sequence-diagram", "Diagram: Sequence Diagram"),
    ("09-diagrams", "erd-diagram", "Diagram: Entity-Relationship Diagram (ERD)"),
    ("09-diagrams", "class-diagram", "Diagram: Class / Module Diagram"),
    ("09-diagrams", "data-flow-diagram", "Diagram: Data Flow & Trust-Boundary Diagram"),
    ("09-diagrams", "deployment-and-dr-diagram", "Diagram: Deployment & DR Topology"),
    ("09-diagrams", "wbs-and-gantt-diagram", "Diagram: WBS / Gantt & Dependency Timeline"),
]

OPTIONAL_BLOCK_RE = re.compile(
    r"<!--\s*optional:start\s*-->.*?<!--\s*optional:end\s*-->\s*",
    re.DOTALL,
)
OPTIONAL_TAG_RE = re.compile(r"<!--\s*optional:(?:start|end)\s*-->\r?\n?")


def resolve_local_frames_dir() -> Path | None:
    """Locate frames/ locally (repo root or bundled package data), if present."""
    candidates: list[Path] = []
    if "__file__" in globals() and __file__ != "<stdin>":
        here = Path(__file__).resolve()
        candidates.append(here.parent.parent / "frames")
        candidates.append(here.parent / "frames")
    candidates.append(Path.cwd() / "frames")
    for candidate in candidates:
        if candidate.is_dir():
            return candidate
    return None


def load_frame_content(
    phase: str,
    slug: str,
    local_frames_dir: Path | None,
    repo: str,
    branch: str,
) -> str:
    """Read frame Markdown from local disk or fetch from raw.githubusercontent.com."""
    if local_frames_dir is not None:
        local_file = local_frames_dir / phase / f"{slug}.md"
        if local_file.is_file():
            return local_file.read_text(encoding="utf-8")

    url = f"https://raw.githubusercontent.com/{repo}/{branch}/frames/{phase}/{slug}.md"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
            return resp.read().decode("utf-8")
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Failed to fetch {url}: {exc}") from exc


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

    return re.sub(r"\n{3,}", "\n\n", rendered).strip() + "\n"


def _read_key() -> str:
    """Read a single keypress cross-platform, returning normalized key name."""
    if os.name == "nt":
        import msvcrt

        ch = msvcrt.getwch()
        if ch in ("\x00", "\xe0"):
            ext = msvcrt.getwch()
            return {"H": "UP", "P": "DOWN"}.get(ext, "")
        if ch in ("\r", "\n"):
            return "ENTER"
        if ch == "\x03":
            raise KeyboardInterrupt
        return ch

    import termios
    import tty

    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        ch = sys.stdin.read(1)
        if ch == "\x1b":
            seq = sys.stdin.read(2)
            return {"[A": "UP", "[B": "DOWN"}.get(seq, "")
        if ch in ("\r", "\n"):
            return "ENTER"
        if ch == "\x03":
            raise KeyboardInterrupt
        return ch
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


def _interactive_tty_select() -> list[tuple[str, str, str]]:
    """Arrow-key terminal checklist selector for all 42 frames."""
    selected = [False] * len(CATALOG)
    cursor = 0
    page_size = 18

    while True:
        # Clear screen & move cursor home
        sys.stdout.write("\033[2J\033[H")
        count = sum(selected)
        print(
            "=== Mastering Project Documents — Interactive Selector ===\n"
            "Controls: [Up/Down] Move | [Space] Toggle | [1-9] Toggle Phase | "
            "[a] All | [n] None | [Enter] Confirm | [q] Quit\n"
            f"Selected: {count}/{len(CATALOG)}\n"
        )

        start = max(0, min(cursor - page_size // 2, len(CATALOG) - page_size))
        end = min(len(CATALOG), start + page_size)
        for idx in range(start, end):
            phase, _, title = CATALOG[idx]
            mark = "x" if selected[idx] else " "
            pointer = ">" if idx == cursor else " "
            phase_num = phase.split("-", 1)[0]
            print(f"{pointer} [{mark}] {idx + 1:2d}. [{phase_num}] {title}")

        sys.stdout.flush()
        key = _read_key()

        if key in ("UP", "k"):
            cursor = (cursor - 1) % len(CATALOG)
        elif key in ("DOWN", "j"):
            cursor = (cursor + 1) % len(CATALOG)
        elif key == " ":
            selected[cursor] = not selected[cursor]
        elif key.lower() == "a":
            selected = [True] * len(CATALOG)
        elif key.lower() == "n":
            selected = [False] * len(CATALOG)
        elif key in "123456789":
            prefix = f"0{key}-"
            phase_idxs = [i for i, (p, _, _) in enumerate(CATALOG) if p.startswith(prefix)]
            if phase_idxs:
                turn_on = not all(selected[i] for i in phase_idxs)
                for i in phase_idxs:
                    selected[i] = turn_on
        elif key == "ENTER":
            print()
            return [CATALOG[i] for i, ok in enumerate(selected) if ok]
        elif key.lower() == "q":
            raise KeyboardInterrupt


def _interactive_fallback_select() -> list[tuple[str, str, str]]:
    """Numbered-prompt fallback when stdin/stdout is not a raw TTY."""
    print("\n=== Mastering Project Documents — Document Selector ===")
    current_phase = ""
    for idx, (phase, _, title) in enumerate(CATALOG, start=1):
        if phase != current_phase:
            current_phase = phase
            print(f"\n[{phase}]")
        print(f"  {idx:2d}. {title}")

    raw = input(
        "\nEnter numbers (e.g. 1,2,5), phase prefixes (e.g. p1,p2), or 'all': "
    ).strip().lower()
    if raw == "all":
        return list(CATALOG)

    chosen_idxs: set[int] = set()
    for token in re.split(r"[\s,]+", raw):
        if not token:
            continue
        if token.startswith("p") and token[1:].isdigit():
            prefix = f"0{int(token[1:])}-"
            for i, (phase, _, _) in enumerate(CATALOG):
                if phase.startswith(prefix):
                    chosen_idxs.add(i)
        elif "-" in token:
            parts = token.split("-", 1)
            if parts[0].isdigit() and parts[1].isdigit():
                for n in range(int(parts[0]), int(parts[1]) + 1):
                    if 1 <= n <= len(CATALOG):
                        chosen_idxs.add(n - 1)
        elif token.isdigit():
            n = int(token)
            if 1 <= n <= len(CATALOG):
                chosen_idxs.add(n - 1)

    return [CATALOG[i] for i in sorted(chosen_idxs)]


def run_interactive(args: argparse.Namespace) -> tuple[list[tuple[str, str, str]], str, str | None, Path]:
    """Run interactive terminal selection and return (items, mode, project_name, out_dir)."""
    if sys.stdin.isatty() and sys.stdout.isatty():
        if os.name == "nt":
            os.system("")  # Enable ANSI escape sequences on Windows 10/11 consoles
        items = _interactive_tty_select()
    else:
        items = _interactive_fallback_select()

    if not items:
        raise ValueError("No documents selected.")

    mode_in = input("Mode ([f]ull with optional sections / [l]ean core-only) [full]: ").strip().lower()
    mode = "lean" if mode_in in ("l", "lean") else "full"

    proj_in = input("Project Name (optional, Enter to keep [Project Name]): ").strip()
    project_name = proj_in or None

    default_out = args.out or "./docs"
    out_in = input(f"Output folder [{default_out}]: ").strip()
    out_dir = Path(out_in or default_out).resolve()

    return items, mode, project_name, out_dir


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(
        description="Scaffold project docs from frames/ (interactive or CLI)."
    )
    parser.add_argument(
        "--out",
        help="Target directory where docs will be generated (default: ./docs)",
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
        help="Filter by document slug (e.g. project-charter)",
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
    parser.add_argument(
        "--interactive",
        "-i",
        action="store_true",
        help="Launch interactive terminal selector",
    )
    parser.add_argument(
        "--repo",
        default=DEFAULT_REPO,
        help=f"GitHub owner/repo for remote fallback (default: {DEFAULT_REPO})",
    )
    parser.add_argument(
        "--branch",
        default=DEFAULT_BRANCH,
        help=f"GitHub branch for remote fallback (default: {DEFAULT_BRANCH})",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Entry point for the project docs scaffolding CLI."""
    args = parse_args(argv)
    local_frames_dir = resolve_local_frames_dir()

    use_interactive = args.interactive or (not args.out and not args.phase and not args.doc)

    try:
        if use_interactive:
            items, mode, project_name, out_root = run_interactive(args)
        else:
            items = [
                (p, s, t)
                for p, s, t in CATALOG
                if (not args.phase or p == args.phase)
                and (not args.doc or s == args.doc)
            ]
            if not items:
                print("No matching frames found.", file=sys.stderr)
                return 1
            mode = args.mode
            project_name = args.project_name
            out_root = Path(args.out or "./docs").resolve()
    except KeyboardInterrupt:
        print("\nCancelled.")
        return 1
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1

    created = 0
    skipped = 0
    failed = 0

    for phase, slug, _ in items:
        rel_path = Path(phase) / f"{slug}.md"
        dest_file = out_root / rel_path
        if dest_file.exists() and not args.force:
            print(f"[SKIPPED] {rel_path} (already exists)")
            skipped += 1
            continue

        try:
            raw = load_frame_content(
                phase,
                slug,
                local_frames_dir=local_frames_dir,
                repo=args.repo,
                branch=args.branch,
            )
            rendered = render_frame(raw, mode=mode, project_name=project_name)
            dest_file.parent.mkdir(parents=True, exist_ok=True)
            dest_file.write_text(rendered, encoding="utf-8")
            print(f"[CREATED] {rel_path}")
            created += 1
        except Exception as exc:
            print(f"[FAIL] {rel_path}: {exc}", file=sys.stderr)
            failed += 1

    source_label = str(local_frames_dir) if local_frames_dir else f"github:{args.repo}@{args.branch}"
    print(
        f"\nSummary: source={source_label}, mode={mode}, selected={len(items)}, "
        f"created={created}, skipped={skipped}, failed={failed}, out='{out_root}'"
    )
    return 1 if failed > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
