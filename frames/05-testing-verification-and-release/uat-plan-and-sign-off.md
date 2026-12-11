# User Acceptance Testing (UAT) Plan & Sign-Off

> **Phase:** 5. Testing, Verification & Release  
> **Owner:** Product Owner / Business Sponsor  
> **Audience:** Business Users, Client Stakeholders, QA, Project Manager  
> **When to Use:** After internal QA passes, to validate real-world business workflows and obtain formal approval to release.

---

## 1. Document Overview

| Field | Value |
| :--- | :--- |
| **Project / Release** | `[Project Name — vX.Y]` |
| **UAT Coordinator** | `[PO / QA Lead]` |
| **UAT Environment** | `[https://uat.example.com]` |
| **UAT Window** | `[YYYY-MM-DD to YYYY-MM-DD]` |

- **Purpose:** `[Confirm that delivered functionality meets business requirements and is ready for production launch.]`

---

## 2. Roles & Responsibilities

| Role | Name | Responsibility |
| :--- | :--- | :--- |
| **UAT Lead** | `[Name]` | Coordinate schedule, triage feedback, track sign-off |
| **Business Testers** | `[Names]` | Execute real-world scenarios and report defects |
| **Engineering / QA Support** | `[Names]` | Maintain UAT environment, triage and fix blockers |

---

## 3. UAT Scenarios & Acceptance Checklist

| Scenario ID | Business Workflow | Tester | Expected Outcome | Status |
| :--- | :--- | :--- | :--- | :---: |
| `UAT-01` | `[End-to-end customer onboarding]` | `[Name]` | `[Account created, email received, dashboard loads]` | `[Pass/Fail]` |
| `UAT-02` | `[Monthly report export]` | `[Name]` | `[Totals match sample dataset]` | `[Pass/Fail]` |

---

## 4. Issue Tracking & Go/No-Go Criteria

- **Go Criteria:**
  - [ ] `100%` of `P0` UAT scenarios passed.
  - [ ] `0` Open Blocker or Critical defects.
  - [ ] Any minor issues logged as follow-up backlog items.

---

<!-- optional:start -->
## 5. UAT Communication & Training Plan `[Optional]`
> **Use when:** Involving external clients or non-technical business users who need guided onboarding.

- **Kickoff Briefing:** `[Date/Time + walkthrough link]`
- **Daily Triage Sync:** `[15-min check-in during UAT window]`
- **Tester Guide:** `[Link to test credentials and quick-start instructions]`
<!-- optional:end -->

---

## 6. Formal UAT Sign-Off

| Role | Name | Decision (`Approved` / `Approved w/ Conditions` / `Rejected`) | Date |
| :--- | :--- | :--- | :--- |
| **Business Sponsor / Client** | `[Name]` | `[Approved]` | `[YYYY-MM-DD]` |
| **Product Owner** | `[Name]` | `[Approved]` | `[YYYY-MM-DD]` |
| **QA Lead** | `[Name]` | `[Approved]` | `[YYYY-MM-DD]` |

---

## Quality Checklist
- [ ] UAT scenarios cover end-to-end business workflows, not just isolated unit clicks.
- [ ] Go/No-Go criteria and defect triage SLA are agreed before UAT begins.
- [ ] Formal sign-off is recorded prior to production release.

## References
Synthesized from collected samples in [`samples/05-testing-verification-and-release/uat-plan-and-sign-off/sources.json`](../../samples/05-testing-verification-and-release/uat-plan-and-sign-off/sources.json).
