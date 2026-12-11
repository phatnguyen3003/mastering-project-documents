# Project Documents Frame

**Target Scope:** General Software & Product Delivery (Business, Engineering, QA, and Operations)  
**Stage 1 Status:** Closed & Complete — **42 / 42** types covered (**595** total sample links: 395 documents + 200 diagrams in [`samples/`](./samples/))  
**Stage 2 Status:** Complete — **42 / 42** standardized Core + Optional frames synthesized in [`frames/`](./frames/)

Use this checklist to browse standardized frames in [`frames/`](./frames/) and reference collections in [`samples/`](./samples/).

---

## 1. Initiation & Discovery
*Define the problem, justify the investment, and authorize the project.*

- [x] **Project Charter** ([frame](./frames/01-initiation-and-discovery/project-charter.md) · [12 samples](./samples/01-initiation-and-discovery/project-charter/sources.json)) — Formal authorization, high-level objectives, scope boundaries, sponsors, and key stakeholders.
- [x] **Stakeholder Register & RACI Matrix** ([frame](./frames/01-initiation-and-discovery/stakeholder-register-and-raci-matrix.md) · [13 samples](./samples/01-initiation-and-discovery/stakeholder-register-and-raci-matrix/sources.json)) — Who is involved, their influence/interest, and who is Responsible, Accountable, Consulted, and Informed.

---

## 2. Planning & Requirements
*Lock down what will be built, how, when, and by whom.*

- [x] **Project Management Plan (PMP)** ([frame](./frames/02-planning-and-requirements/project-management-plan.md) · [12 samples](./samples/02-planning-and-requirements/project-management-plan/sources.json)) — Master plan covering timeline, milestones, governance, and delivery methodology.
- [x] **Business Requirements Document (BRD)** ([frame](./frames/02-planning-and-requirements/business-requirements-document.md) · [14 samples](./samples/02-planning-and-requirements/business-requirements-document/sources.json)) — High-level business needs and success criteria.
- [x] **Product Requirements Document (PRD) / Functional Specification** ([frame](./frames/02-planning-and-requirements/product-requirements-document.md) · [27 samples](./samples/02-planning-and-requirements/product-requirements-document/sources.json)) — Detailed features, user stories, acceptance criteria, and edge cases.
- [x] **Work Breakdown Structure (WBS) & Schedule / Gantt Chart** ([frame](./frames/02-planning-and-requirements/work-breakdown-structure-and-schedule.md) · [12 samples](./samples/02-planning-and-requirements/work-breakdown-structure-and-schedule/sources.json)) — Task decomposition, dependencies, critical path, and target dates.
- [x] **Procurement / Vendor Management Plan** ([frame](./frames/02-planning-and-requirements/procurement-and-vendor-management-plan.md) · [12 samples](./samples/02-planning-and-requirements/procurement-and-vendor-management-plan/sources.json)) — Third-party tools, licenses, or contractor agreements.

---

## 3. Design & Architecture
*Define the technical, visual, and operational blueprint before building.*

- [x] **System / Technical Architecture Document (SAD / HLD)** ([frame](./frames/03-design-and-architecture/system-architecture-document.md) · [12 samples](./samples/03-design-and-architecture/system-architecture-document/sources.json)) — High-level components, integrations, data flow, and infrastructure.
- [x] **Low-Level Design (LLD) / Technical Specification** ([frame](./frames/03-design-and-architecture/low-level-design.md) · [12 samples](./samples/03-design-and-architecture/low-level-design/sources.json)) — Detailed module design, algorithms, and class/service boundaries.
- [x] **API Specification** ([frame](./frames/03-design-and-architecture/api-specification.md) · [13 samples](./samples/03-design-and-architecture/api-specification/sources.json)) — OpenAPI/Swagger, GraphQL schemas, request/response contracts, and auth flows.
- [x] **Database Schema / Data Model (ERD)** ([frame](./frames/03-design-and-architecture/database-schema-and-erd.md) · [12 samples](./samples/03-design-and-architecture/database-schema-and-erd/sources.json)) — Tables, relationships, indexing, and migration strategy.
- [x] **UI/UX Wireframes, Mockups & Design System** ([frame](./frames/03-design-and-architecture/ui-ux-wireframes-and-design-system.md) · [13 samples](./samples/03-design-and-architecture/ui-ux-wireframes-and-design-system/sources.json)) — User flows, prototypes, and component guidelines.
- [x] **Security & Compliance Design (Threat Model / DPIA)** ([frame](./frames/03-design-and-architecture/security-and-compliance-design.md) · [13 samples](./samples/03-design-and-architecture/security-and-compliance-design/sources.json)) — AuthZ/AuthN, data privacy, encryption, and regulatory requirements.
- [x] **Non-Functional Requirements (NFR) Spec** ([frame](./frames/03-design-and-architecture/non-functional-requirements.md) · [13 samples](./samples/03-design-and-architecture/non-functional-requirements/sources.json)) — Performance, scalability, availability, and latency targets.

---

## 4. Execution & Development
*Build the deliverable, maintain code quality, and manage technical debt.*

- [x] **Developer Onboarding & Environment Setup Guide** ([frame](./frames/04-execution-and-development/developer-onboarding-and-setup-guide.md) · [13 samples](./samples/04-execution-and-development/developer-onboarding-and-setup-guide/sources.json)) — Local setup, repo structure, coding standards, and contributing guidelines.
- [x] **Code Review & Pull Request Templates** ([frame](./frames/04-execution-and-development/code-review-and-pr-templates.md) · [12 samples](./samples/04-execution-and-development/code-review-and-pr-templates/sources.json)) — Checklists for quality, security, and test coverage.
- [x] **Technical Debt & Refactoring Log** ([frame](./frames/04-execution-and-development/technical-debt-and-refactoring-log.md) · [11 samples](./samples/04-execution-and-development/technical-debt-and-refactoring-log/sources.json)) — Tracked compromises and planned cleanup items.

---

## 5. Testing, Verification & Release
*Prove the product works, is safe to ship, and handle release/rollback.*

- [x] **Test Plan & Test Strategy** ([frame](./frames/05-testing-verification-and-release/test-plan-and-strategy.md) · [12 samples](./samples/05-testing-verification-and-release/test-plan-and-strategy/sources.json)) — Scope of unit, integration, E2E, performance, and security testing.
- [x] **Test Cases / QA Scripts & Bug Reports** ([frame](./frames/05-testing-verification-and-release/test-cases-and-bug-reports.md) · [12 samples](./samples/05-testing-verification-and-release/test-cases-and-bug-reports/sources.json)) — Step-by-step verification cases and defect tracking.
- [x] **User Acceptance Testing (UAT) Plan & Sign-Off** ([frame](./frames/05-testing-verification-and-release/uat-plan-and-sign-off.md) · [12 samples](./samples/05-testing-verification-and-release/uat-plan-and-sign-off/sources.json)) — Business/client validation checklist and formal approval to release.
- [x] **Rollback / Contingency Plan** ([frame](./frames/05-testing-verification-and-release/rollback-and-contingency-plan.md) · [11 samples](./samples/05-testing-verification-and-release/rollback-and-contingency-plan/sources.json)) — Exact steps to revert safely if a release fails.
- [x] **Release Notes / Changelog** ([frame](./frames/05-testing-verification-and-release/release-notes-and-changelog.md) · [12 samples](./samples/05-testing-verification-and-release/release-notes-and-changelog/sources.json)) — User-facing and internal summary of changes, fixes, and breaking updates.

---

## 6. Operations, Monitoring & Maintenance
*Keep the system healthy, support users, and handle incidents.*

- [x] **Runbooks / Standard Operating Procedures (SOPs)** ([frame](./frames/06-operations-monitoring-and-maintenance/runbooks-and-sops.md) · [11 samples](./samples/06-operations-monitoring-and-maintenance/runbooks-and-sops/sources.json)) — Step-by-step guides for routine ops, alerts, and troubleshooting.
- [x] **Service Level Agreement (SLA) & SLOs** ([frame](./frames/06-operations-monitoring-and-maintenance/sla-and-slos.md) · [11 samples](./samples/06-operations-monitoring-and-maintenance/sla-and-slos/sources.json)) — Uptime commitments, response times, and error budgets.
- [x] **Monitoring & Alerting Guide** ([frame](./frames/06-operations-monitoring-and-maintenance/monitoring-and-alerting-guide.md) · [11 samples](./samples/06-operations-monitoring-and-maintenance/monitoring-and-alerting-guide/sources.json)) — Dashboards, metrics, log queries, and escalation paths.
- [x] **Incident Report & Post-Mortem (RCA)** ([frame](./frames/06-operations-monitoring-and-maintenance/incident-report-and-post-mortem.md) · [11 samples](./samples/06-operations-monitoring-and-maintenance/incident-report-and-post-mortem/sources.json)) — Timeline, root cause analysis, impact, and preventative action items.
- [x] **User Manual / Knowledge Base / FAQ** ([frame](./frames/06-operations-monitoring-and-maintenance/user-manual-and-knowledge-base.md) · [11 samples](./samples/06-operations-monitoring-and-maintenance/user-manual-and-knowledge-base/sources.json)) — End-user documentation and training guides.
- [x] **Disaster Recovery (DR) & Backup Plan** ([frame](./frames/06-operations-monitoring-and-maintenance/disaster-recovery-and-backup-plan.md) · [11 samples](./samples/06-operations-monitoring-and-maintenance/disaster-recovery-and-backup-plan/sources.json)) — RPO/RTO targets and restoration procedures.

---

## 7. Closure & Handover
*Formally finish the project and capture lessons learned.*

- [x] **Project Closure Report** ([frame](./frames/07-closure-and-handover/project-closure-report.md) · [11 samples](./samples/07-closure-and-handover/project-closure-report/sources.json)) — Final delivery summary vs. baseline scope, budget, and schedule.
- [x] **Lessons Learned / Retrospective Report** ([frame](./frames/07-closure-and-handover/lessons-learned-and-retrospective-report.md) · [11 samples](./samples/07-closure-and-handover/lessons-learned-and-retrospective-report/sources.json)) — What went well, what didn't, and process improvements for future projects.

---

## 8. Cross-Cutting Documents (All States)
*Maintain living governance and traceability from start to finish.*

- [x] **RAID Log** ([frame](./frames/08-cross-cutting/raid-log.md) · [11 samples](./samples/08-cross-cutting/raid-log/sources.json)) — Risks, Assumptions, Issues, and Dependencies.
- [x] **Change Request (CR) / Change Log** ([frame](./frames/08-cross-cutting/change-request-and-change-log.md) · [11 samples](./samples/08-cross-cutting/change-request-and-change-log/sources.json)) — Formal requests to alter scope, timeline, or budget, plus impact assessment.

---

## 9. Project Diagrams (`09-diagrams/`)
*Visual models across Mermaid, PlantUML, and Visual Paradigm linked into the project documents.*

- [x] **Use Case Diagram** ([frame](./frames/09-diagrams/use-case-diagram.md) · [20 samples](./samples/09-diagrams/use-case-diagram/sources.json)) — Actors, system boundaries, and core use cases (BRD / PRD).
- [x] **Activity Diagram** ([frame](./frames/09-diagrams/activity-diagram.md) · [20 samples](./samples/09-diagrams/activity-diagram/sources.json)) — End-to-end workflows, decisions, and swimlanes (BRD / PRD / LLD).
- [x] **User Flow / Journey Diagram** ([frame](./frames/09-diagrams/user-flow-diagram.md) · [20 samples](./samples/09-diagrams/user-flow-diagram/sources.json)) — Screen-to-screen navigation and UI states (UX / PRD).
- [x] **State Machine Diagram** ([frame](./frames/09-diagrams/state-machine-diagram.md) · [20 samples](./samples/09-diagrams/state-machine-diagram/sources.json)) — Entity status transitions and guards (LLD / PRD).
- [x] **Sequence Diagram** ([frame](./frames/09-diagrams/sequence-diagram.md) · [20 samples](./samples/09-diagrams/sequence-diagram/sources.json)) — Time-ordered API, auth, and async interactions (API / LLD / Security).
- [x] **Entity-Relationship Diagram (ERD)** ([frame](./frames/09-diagrams/erd-diagram.md) · [20 samples](./samples/09-diagrams/erd-diagram/sources.json)) — Database tables, keys, and cardinalities (DB Schema).
- [x] **Class / Module Diagram** ([frame](./frames/09-diagrams/class-diagram.md) · [20 samples](./samples/09-diagrams/class-diagram/sources.json)) — Object/module hierarchy and interfaces (LLD / SAD).
- [x] **Data Flow & Trust-Boundary Diagram** ([frame](./frames/09-diagrams/data-flow-diagram.md) · [20 samples](./samples/09-diagrams/data-flow-diagram/sources.json)) — DFD across trust boundaries for STRIDE threat modeling (Security / SAD).
- [x] **Deployment & DR Topology Diagram** ([frame](./frames/09-diagrams/deployment-and-dr-diagram.md) · [20 samples](./samples/09-diagrams/deployment-and-dr-diagram/sources.json)) — Cloud regions, routing, replication, and failover (SAD / DR).
- [x] **WBS / Gantt & Dependency Timeline** ([frame](./frames/09-diagrams/wbs-and-gantt-diagram.md) · [20 samples](./samples/09-diagrams/wbs-and-gantt-diagram/sources.json)) — Phases, critical path, and milestone dates (WBS / PMP).
