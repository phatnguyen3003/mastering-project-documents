# Project Management Plan (PMP)

> **Phase:** 2. Planning & Requirements  
> **Owner:** Project Manager  
> **Audience:** Project Sponsor, Delivery Leads, Cross-Functional Teams  
> **When to Use:** After Charter approval to define how scope, schedule, budget, quality, risks, and communications will be managed.

---

## 1. Document Control & Purpose

| Field | Value |
| :--- | :--- |
| **Project Name** | `[Project Name]` |
| **Project Manager** | `[Name]` |
| **Delivery Methodology** | `[Agile / Scrum \| Hybrid \| Traditional]` |
| **Version / Status** | `[1.0 — Draft \| Approved]` |
| **Date** | `[YYYY-MM-DD]` |

- **Purpose:** `[Summarize what this master plan governs and link to the approved Project Charter.]`

---

## 2. Scope & Baseline Deliverables

- **Scope Summary:** `[High-level summary of in-scope and out-of-scope boundaries.]`
- **Baseline References:**
  - Business / Product Requirements: `[Link to BRD / PRD]`
  - Work Breakdown & Schedule: `[Link to WBS / Schedule]`

---

## 3. Schedule & Milestone Baseline

| Phase / Milestone | Exit Criteria | Target Date | Owner |
| :--- | :--- | :--- | :--- |
| **Initiation** | Project Charter approved | `[YYYY-MM-DD]` | `[Sponsor / PM]` |
| **Planning & Design** | PRD, Architecture, and Test Plan signed off | `[YYYY-MM-DD]` | `[PO / Tech Lead]` |
| **Execution / Build** | Core features complete; tests passing | `[YYYY-MM-DD]` | `[Tech Lead]` |
| **Testing & Release** | UAT signed off; production release verified | `[YYYY-MM-DD]` | `[QA Lead / PM]` |
| **Closure** | Handover and retrospective complete | `[YYYY-MM-DD]` | `[PM]` |

---

## 4. Resource & Communication Management

### 4.1 Core Team Allocation
| Role | Assigned / Needed | Allocation (%) | Responsibilities |
| :--- | :--- | :---: | :--- |
| **Project Manager** | `[Name]` | `[50%]` | `[Planning, tracking, risk & stakeholder mgmt]` |
| **Tech Lead** | `[Name]` | `[100%]` | `[Architecture, code quality, technical delivery]` |
| **Developers / QA** | `[N FTEs]` | `[100%]` | `[Implementation, automated & manual testing]` |

### 4.2 Communication Cadence
| Forum | Frequency | Audience | Owner | Output |
| :--- | :--- | :--- | :--- | :--- |
| **Team Standup / Sync** | `[Daily / 3x week]` | `[Core team]` | `[PM / Tech Lead]` | `[Blockers & daily plan]` |
| **Status Report** | `[Weekly]` | `[Sponsors & stakeholders]` | `[PM]` | `[RAG status, milestones, risks]` |
| **Steering Review** | `[Bi-weekly / Monthly]` | `[Executive Sponsor]` | `[PM]` | `[Decisions & escalations]` |

---

## 5. Quality, Risk & Change Control

- **Quality Management:** `[Code review policy, automated CI gates, test coverage target, UAT sign-off.]`
- **Risk Management:** `[Tracked in the RAID Log; reviewed weekly.]`
- **Change Management:** `[Any change to baseline scope, budget, or milestone dates requires a Change Request and Change Control Board / Sponsor approval.]`

---

<!-- optional:start -->
## 6. Budget & Cost Baseline `[Optional]`
> **Use when:** Managing a formal project budget, CapEx/OpEx split, or vendor spend.

| Cost Category | Planned Budget | Tracking Cadence | Variance Threshold |
| :--- | :--- | :--- | :--- |
| **Labor / Contractors** | `[$XX,XXX]` | `[Monthly]` | `[±10%]` |
| **Infrastructure / Licenses** | `[$X,XXX]` | `[Monthly]` | `[±10%]` |
<!-- optional:end -->

<!-- optional:start -->
## 7. Procurement & Configuration Management `[Optional]`
> **Use when:** The project involves third-party vendors, regulated environments, or strict version/release baselines.

- **Procurement Strategy:** `[Link to Procurement / Vendor Management Plan]`
- **Configuration & Branching:** `[Git branching strategy, semantic versioning, environment promotion rules]`
<!-- optional:end -->

---

## 8. Approval & Sign-Off

| Role | Name | Date |
| :--- | :--- | :--- |
| **Project Sponsor** | `[Name]` | `[YYYY-MM-DD]` |
| **Project Manager** | `[Name]` | `[YYYY-MM-DD]` |

---

<!-- optional:start -->
## 9. Recommended Diagrams `[Optional]`
> **Use when:** Embedding a visual milestone timeline or WBS overview inside the master plan.

- **WBS & Gantt Timeline:** [`frames/09-diagrams/wbs-and-gantt-diagram.md`](../09-diagrams/wbs-and-gantt-diagram.md)
<!-- optional:end -->

---

## Quality Checklist
- [ ] Delivery methodology, phase gates, and exit criteria are defined.
- [ ] Communication cadence and status reporting owners are agreed.
- [ ] Change control process for scope/schedule/budget is explicit.
- [ ] Links to WBS, BRD/PRD, and RAID Log are included.

## References
Synthesized from collected samples in [`samples/02-planning-and-requirements/project-management-plan/sources.json`](../../samples/02-planning-and-requirements/project-management-plan/sources.json).
