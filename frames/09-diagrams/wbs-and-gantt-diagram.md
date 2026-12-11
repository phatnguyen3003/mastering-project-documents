# WBS / Gantt & Dependency Timeline Frame

> **Phase:** 9. Project Diagrams  
> **Linked Documents:** [Work Breakdown Structure & Schedule](../02-planning-and-requirements/work-breakdown-structure-and-schedule.md), [Project Management Plan](../02-planning-and-requirements/project-management-plan.md)  
> **Supported Tools:** Mermaid (`gantt`) · PlantUML (Gantt / WBS) · Visual Paradigm (WBS / Gantt)  
> **When to Use:** During project planning to visualize phases, task durations, dependencies, and milestone dates.

---

## 1. Core Starter — Mermaid (`GitHub-Native`)

```mermaid
gantt
    title Project Delivery Schedule
    dateFormat  YYYY-MM-DD
    section Initiation & Planning
        Project Charter & Kickoff   :done,    init1, 2026-01-05, 5d
        Requirements & Architecture :active,  plan1, after init1, 10d
    section Build & Integration
        Core Backend & APIs         :         dev1,  after plan1, 15d
        Frontend & UI Integration   :         dev2,  after plan1, 15d
    section Verification & Release
        QA & UAT Sign-Off           :         qa1,   after dev1, 7d
        Production Go-Live          :milestone, rel1, after qa1, 0d
```

---

<!-- optional:start -->
## 2. PlantUML WBS Starter `[Optional]`
> **Use when:** Visualizing hierarchical WBS decomposition trees or PlantUML Gantt charts.

```plantuml
@startwbs
* Project Name
** 1.0 Initiation & Planning
*** 1.1 Project Charter
*** 1.2 BRD / PRD
** 2.0 Design & Architecture
*** 2.1 System Architecture
*** 2.2 Database & API Spec
** 3.0 Build & Release
*** 3.1 Core Implementation
*** 3.2 QA, UAT & Go-Live
@endwbs
```
<!-- optional:end -->

---

## Quality Checklist
- [ ] Task dependencies (`after ...`) accurately reflect the critical path.
- [ ] Major phase-gate milestones are marked explicitly.
- [ ] Dates stay synced with the WBS & Schedule table.

## References
Synthesized from collected samples in [`samples/09-diagrams/wbs-and-gantt-diagram/sources.json`](../../samples/09-diagrams/wbs-and-gantt-diagram/sources.json).
