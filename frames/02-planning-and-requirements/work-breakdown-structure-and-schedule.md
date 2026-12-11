# Work Breakdown Structure (WBS) & Schedule

> **Phase:** 2. Planning & Requirements  
> **Owner:** Project Manager / Delivery Lead  
> **Audience:** Core Delivery Team, Project Sponsor  
> **When to Use:** During planning to decompose deliverables into work packages, sequence dependencies, and establish target dates.

---

## 1. Document Control & Overview

| Field | Value |
| :--- | :--- |
| **Project Name** | `[Project Name]` |
| **Owner** | `[Project Manager]` |
| **Baseline Version** | `[1.0]` |
| **Last Updated** | `[YYYY-MM-DD]` |

---

## 2. Work Breakdown Structure (WBS)

> **Numbering Convention:** `1.0` Phase/Deliverable → `1.1` Sub-deliverable → `1.1.1` Work Package

### `1.0` Initiation & Planning
- `1.1` Project Charter & Stakeholder Alignment
- `1.2` Requirements & Scope Baseline (BRD / PRD)

### `2.0` Design & Architecture
- `2.1` System Architecture & Data Model
- `2.2` UI/UX Design & API Contracts

### `3.0` Build & Integration
- `3.1` Core Backend / Services
- `3.2` Frontend / Client Integration

### `4.0` Verification & Release
- `4.1` QA & Automated Test Suite
- `4.2` UAT, Production Deployment & Handover

---

## 3. Schedule & Work Package Matrix

| WBS ID | Work Package | Owner | Dependencies | Est. Effort | Start Date | Target Date | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `1.1` | `[Charter & Kickoff]` | `[PM]` | `—` | `[3d]` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `[Done]` |
| `2.1` | `[Architecture & ERD]` | `[Tech Lead]` | `1.2` | `[5d]` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `[In Progress]` |
| `3.1` | `[Core API Build]` | `[Backend]` | `2.1` | `[10d]` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `[Planned]` |
| `4.2` | `[UAT & Go-Live]` | `[QA / PM]` | `3.1, 3.2` | `[5d]` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `[Planned]` |

---

## 4. Critical Path & Key Dependencies

- **Critical Path:** `[1.2 → 2.1 → 3.1 → 4.2]`
- **External Dependencies:** `[Third-party API credentials due by YYYY-MM-DD]`

---

<!-- optional:start -->
## 5. Schedule Risk & Buffer Analysis `[Optional]`
> **Use when:** Fixed-deadline commitments require explicit contingency buffers and Monte Carlo / three-point estimates.

| Milestone | Optimistic | Most Likely | Pessimistic | Buffer Included |
| :--- | :---: | :---: | :---: | :---: |
| `[Beta Release]` | `[4w]` | `[6w]` | `[9w]` | `[1w]` |
<!-- optional:end -->

<!-- optional:start -->
## 6. Agile Backlog & Prioritization Mapping `[Optional]`
> **Use when:** Executing in sprints where WBS work packages map to Epics and Definition of Ready (DoR) criteria.

- **Prioritization Framework:** `[MoSCoW \| RICE \| WSJF]`
- **Definition of Ready (DoR):** `[User story sized, acceptance criteria clear, dependencies unblocked]`
<!-- optional:end -->

---

<!-- optional:start -->
## 7. Recommended Diagrams `[Optional]`
> **Use when:** Visualizing phase timelines, dependencies, and milestone gates.

- **WBS & Gantt Timeline:** [`frames/09-diagrams/wbs-and-gantt-diagram.md`](../09-diagrams/wbs-and-gantt-diagram.md)
<!-- optional:end -->

---

## Quality Checklist
- [ ] 100% of in-scope deliverables are represented in the WBS.
- [ ] Every work package has a clear owner, effort estimate, and target date.
- [ ] Dependencies and the critical path are explicitly identified.
- [ ] Schedule is baselined and synced with the Project Management Plan.

## References
Synthesized from collected samples in [`samples/02-planning-and-requirements/work-breakdown-structure-and-schedule/sources.json`](../../samples/02-planning-and-requirements/work-breakdown-structure-and-schedule/sources.json).
