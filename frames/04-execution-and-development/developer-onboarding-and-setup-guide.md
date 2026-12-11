# Developer Onboarding & Environment Setup Guide

> **Phase:** 4. Execution & Development  
> **Owner:** Engineering Lead / Platform Team  
> **Audience:** New Engineers, Contributors  
> **When to Use:** Maintained throughout development so any developer can set up locally, run tests, and submit a PR within 30 minutes.

---

## 1. Prerequisites & Tooling

- **Required Runtimes / Tools:** `[e.g., Git, Python 3.10+, Node 20 LTS, Docker Desktop]`
- **Required Access:** `[GitHub org, package registry, staging VPN, secret manager]`

---

## 2. Quick Start (Local Setup)

```bash
# 1. Clone repository
git clone <repo-url>
cd <project-dir>

# 2. Configure environment variables
cp .env.example .env

# 3. Install dependencies & start services
<install-command>
<dev-server-command>
```

---

## 3. Repository Structure & Key Commands

```text
├── src/          # Application source code
├── tests/        # Unit & integration tests
├── docs/         # Architecture & project docs
└── scripts/      # Automation & helper scripts
```

| Task | Command |
| :--- | :--- |
| **Run unit tests** | `[<test-command>]` |
| **Lint & format** | `[<lint-command>]` |
| **Build** | `[<build-command>]` |

---

## 4. Coding Standards & Contribution Workflow

- **Branching Strategy:** `[e.g., main + short-lived feature/<ticket> branches]`
- **Commit & PR Rules:** `[Small focused PRs, passing CI checks, 1+ peer approval]`
- **Coding Conventions:** `[Formatter/linter config, docstrings, error-handling rules]`

---

<!-- optional:start -->
## 5. Common Setup Issues & Troubleshooting `[Optional]`
> **Use when:** Local setup has OS-specific quirks (Windows/macOS/WSL2, Docker ports, native deps).

| Symptom | Cause | Fix |
| :--- | :--- | :--- |
| `[Port already in use]` | `[Conflicting local service]` | `[Stop conflicting process or override PORT in .env]` |
<!-- optional:end -->

<!-- optional:start -->
## 6. First-Week Onboarding Checklist `[Optional]`
> **Use when:** Onboarding full-time hires or new team members beyond open-source contributors.

- [ ] Local dev environment running and all tests passing.
- [ ] Read System Architecture Document and API Specification.
- [ ] Ship a small starter ticket ("good first issue") to production.
<!-- optional:end -->

---

## Quality Checklist
- [ ] Setup steps are verified end-to-end on a clean environment.
- [ ] `.env.example` documents all required environment variables (without real secrets).
- [ ] Test, lint, and build commands are accurate and up to date.

## References
Synthesized from collected samples in [`samples/04-execution-and-development/developer-onboarding-and-setup-guide/sources.json`](../../samples/04-execution-and-development/developer-onboarding-and-setup-guide/sources.json).
