# Mastering Project Documents

A structured reference frame and curated collection of sample project documents covering every stage of **General Software & Product Delivery**—from initial discovery through operations, closure, and cross-cutting governance.

> [!IMPORTANT]
> **Contributors — Read This Before Doing Anything:**
> 1. **Do NOT commit or upload sample files** (`.pdf`, `.docx`, `.md`, etc.) to GitHub. This repo only stores **link manifests** (`sources.json`) in each folder.
> 2. **Use `python scripts/add_sample.py`** to add a new sample—just paste the public URL and it auto-extracts metadata, converts GitHub `blob` links to `raw` URLs, and computes `sha256`.
> 3. **Always credit the owner** in `source`. For non-open-licensed public docs, use `"license": "All Rights Reserved (link only)"` and link only to the official public URL.
> 4. **Run `python scripts/fetch_samples.py --verify`** before committing to ensure all `sources.json` files are valid and URLs are reachable.

## Purpose

Starting a new project often means reinventing templates or forgetting critical documentation at key milestones. This repository serves as:

1. **A complete lifecycle blueprint** listing the documents needed across all project states.
2. **A growing library of sample documents** stored in [`samples/`](./samples/) for quick reference, reuse, and adaptation.

## Repository Structure

```text
mastering-project-documents/
├── PROJECT_DOCUMENTS.md   # Master checklist of 32 selected documents across 8 states
├── README.md              # Project overview and usage guide
├── LICENSE                # MIT License
├── pyproject.toml         # Optional package config exposing the 'projdocs' CLI
├── .gitignore             # Excludes locally downloaded samples and Python cache
├── scripts/
│   ├── _url_utils.py        # Shared URL normalization helpers
│   ├── add_sample.py        # Interactive script to auto-extract URL metadata into sources.json
│   ├── fetch_samples.py     # Zero-dependency Python script to download/verify samples
│   ├── init_project_docs.py # Scaffold project docs from frames/ in lean or full mode
│   └── verify_licenses.py   # Verify/fix repository licenses with configurable API delay
├── frames/                  # 42 standardized Core + [Optional] Markdown frames (32 docs + 10 diagrams)
└── samples/                 # 9 category folders -> 42 folders, each with sources.json
```

## Covered Project States

See [PROJECT_DOCUMENTS.md](./PROJECT_DOCUMENTS.md) for the full checklist and descriptions of all **32 documents** and **10 diagram types** across these 9 categories:

1. **Initiation & Discovery** — Project Charter, Stakeholder Register & RACI Matrix
2. **Planning & Requirements** — PMP, BRD, PRD / Functional Spec, WBS & Schedule, Procurement / Vendor Plan
3. **Design & Architecture** — SAD / HLD, LLD, API Spec, ERD / Data Model, UI/UX Wireframes & Design System, Security & Compliance Design, NFR Spec
4. **Execution & Development** — Developer Onboarding Guide, Code Review & PR Templates, Technical Debt Log
5. **Testing, Verification & Release** — Test Plan & Strategy, Test Cases & Bug Reports, UAT Plan & Sign-Off, Rollback Plan, Release Notes
6. **Operations, Monitoring & Maintenance** — Runbooks / SOPs, SLA & SLOs, Monitoring & Alerting Guide, Incident Report & Post-Mortem (RCA), User Manual / KB, Disaster Recovery Plan
7. **Closure & Handover** — Project Closure Report, Lessons Learned / Retrospective Report
8. **Cross-Cutting (All States)** — RAID Log, Change Request / Change Log
9. **Project Diagrams (Mermaid, PlantUML & Visual Paradigm)** — Use Case, Activity, User Flow, State Machine, Sequence, ERD, Class, Data Flow, Deployment & DR, WBS / Gantt

## Current Stage & Roadmap

- **Stage 1 — Sample Collection (Complete):** All **42 / 42** types in [PROJECT_DOCUMENTS.md](./PROJECT_DOCUMENTS.md) have verified sample links (**595 total**: 395 document links + 200 diagram links in [`samples/`](./samples/)).
- **Stage 2 — Standardized Frames (Complete):** Synthesized **42 Core + `[Optional]` frames** (32 documents + 10 diagrams) under [`frames/`](./frames/) with [`scripts/init_project_docs.py`](./scripts/init_project_docs.py) to scaffold `lean` or `full` docs for any project.

## How to Scaffold Docs for a New Project

### Run From Any Machine (No Clone Required)
Run the interactive terminal selector inside **any** project folder using only **Python 3** (no third-party tools required):

- **Windows (PowerShell):**
  ```powershell
  python -c "import urllib.request; exec(urllib.request.urlopen('https://raw.githubusercontent.com/phatnguyen3003/mastering-project-documents/main/scripts/init_project_docs.py').read())"
  ```
- **macOS / Linux:**
  ```bash
  python3 -c "import urllib.request; exec(urllib.request.urlopen('https://raw.githubusercontent.com/phatnguyen3003/mastering-project-documents/main/scripts/init_project_docs.py').read())"
  ```
- **Optional (`uvx` / `pipx`):**
  ```bash
  uvx --from git+https://github.com/phatnguyen3003/mastering-project-documents.git projdocs
  ```

### Run Locally (Cloned Repo)
```bash
# Interactive terminal selector
python scripts/init_project_docs.py

# Full mode (Core + all [Optional] modules)
python scripts/init_project_docs.py --out ./my-project/docs --mode full --project-name "My App"

# Lean mode (Core sections only, strips [Optional] blocks)
python scripts/init_project_docs.py --out ./my-project/docs --mode lean --project-name "My App"

# Single phase or document
python scripts/init_project_docs.py --out ./my-project/docs --doc project-charter --mode lean
```

## How to Download Samples Locally

To keep the repository lightweight and avoid redistributing third-party binaries, sample files are listed as links in each folder's `sources.json` and downloaded locally into gitignored `downloaded/` folders using Python 3 (no external packages required):

```bash
# Download all listed samples
python scripts/fetch_samples.py

# Download a single phase or document type
python scripts/fetch_samples.py --phase 01-initiation-and-discovery
python scripts/fetch_samples.py --doc project-charter

# Verify all manifest JSON files and check URL reachability without downloading
python scripts/fetch_samples.py --verify
```

## How to Contribute Samples

1. Check [PROJECT_DOCUMENTS.md](./PROJECT_DOCUMENTS.md) to see which document types still need samples.
2. Run the interactive helper and paste the sample URL (it auto-extracts `id`, `title`, `format`, `source`, `license`, and `sha256`):
   ```bash
   python scripts/add_sample.py
   # Or specify the document folder and URL directly:
   python scripts/add_sample.py --doc project-charter --url https://example.org/sample.pdf
   ```
   Or manually add an entry to `sources.json` in `samples/<phase>/<document>/`:
   ```json
   [
     {
       "id": "unique-slug",
       "title": "Human-readable document title",
       "url": "https://example.org/path/to/sample.pdf",
       "format": "pdf",
       "source": "Owner / Organization / Project Name",
       "license": "MIT | CC-BY-4.0 | All Rights Reserved (link only)",
       "notes": "Brief description of why this sample is useful",
       "sha256": "optional-checksum-for-verification"
     }
   ]
   ```
3. Run `python scripts/fetch_samples.py --verify` to confirm valid JSON and a reachable URL.
4. Update the checklist in [PROJECT_DOCUMENTS.md](./PROJECT_DOCUMENTS.md) as coverage grows for each document type.

> **Copyright & Attribution:** Always credit the owner in `source`. If a public document does not have a permissive license, mark `"license": "All Rights Reserved (link only)"` and only link to its official public URL—never commit the file itself. Externally linked documents remain the property and copyright of their respective owners.

## License

This project is licensed under the [MIT License](./LICENSE).
