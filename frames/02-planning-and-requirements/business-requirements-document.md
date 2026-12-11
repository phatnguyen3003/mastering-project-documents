# Business Requirements Document (BRD)

> **Phase:** 2. Planning & Requirements  
> **Owner:** Business Analyst / Product Owner  
> **Audience:** Executive Sponsors, Product, Engineering, Compliance  
> **When to Use:** Before writing detailed product/technical specs to capture *what* the business needs and *why* (without prescribing implementation).

---

## 1. Document Control & Executive Summary

| Field | Value |
| :--- | :--- |
| **Project / Initiative** | `[Project Name]` |
| **Author(s)** | `[Name, Role]` |
| **Version / Status** | `[1.0 — Draft \| In Review \| Approved]` |
| **Date** | `[YYYY-MM-DD]` |

- **Executive Summary:** `[Concise summary of the business problem, proposed solution, and expected business value.]`

---

## 2. Current State vs. Future State

- **Current State & Pain Points:** `[Describe existing workflows, bottlenecks, manual effort, or compliance gaps.]`
- **Desired Future State:** `[Describe how the business will operate once this initiative is delivered.]`

---

## 3. Business Objectives & Success Criteria

| Objective ID | Business Objective | Success Metric / KPI | Target |
| :--- | :--- | :--- | :--- |
| `BO-01` | `[e.g., Automate invoice reconciliation]` | `[Manual hours per month]` | `[Reduce by 60%]` |
| `BO-02` | `[e.g., Improve customer retention]` | `[90-day churn rate]` | `[< 4%]` |

---

## 4. Scope Boundaries

### 4.1 In-Scope
- `[Business capability or workflow 1]`
- `[Business capability or workflow 2]`

### 4.2 Out-of-Scope
- `[Explicitly excluded workflow or region]`

---

## 5. Business Requirements

| Req ID | Priority | Requirement Description | Stakeholder / Owner | Acceptance Criteria |
| :--- | :---: | :--- | :--- | :--- |
| `BR-01` | `Must` | `[The system shall allow finance managers to export monthly audit reports.]` | `[Finance]` | `[CSV/PDF export matches ledger totals]` |
| `BR-02` | `Should` | `[The system shall notify approvers within 5 minutes of submission.]` | `[Operations]` | `[Email/webhook delivered < 5m]` |

---

## 6. Assumptions, Constraints & Dependencies

- **Assumptions:** `[e.g., Existing SSO directory contains accurate department mappings.]`
- **Constraints:** `[e.g., Must comply with GDPR and launch before fiscal year-end.]`
- **Dependencies:** `[e.g., Payment gateway contract renewal.]`

---

<!-- optional:start -->
## 7. High-Level Non-Functional & Compliance Needs `[Optional]`
> **Use when:** Business stakeholders have explicit regulatory, uptime, or data residency mandates.

- **Regulatory / Compliance:** `[GDPR, SOC 2, HIPAA, PCI-DSS]`
- **Availability / Support Hours:** `[e.g., 99.9% uptime during business hours]`
<!-- optional:end -->

<!-- optional:start -->
## 8. Cost-Benefit & Risk Assessment `[Optional]`
> **Use when:** Evaluating commercial viability or prioritizing competing business initiatives.

- **Estimated Investment vs. Annual Benefit:** `[Cost vs. projected savings/revenue]`
- **Key Business Risks:** `[Adoption risk, regulatory penalty, vendor lock-in]`
<!-- optional:end -->

<!-- optional:start -->
## 9. Glossary `[Optional]`
> **Use when:** Business domain terms or acronyms could be misinterpreted by engineering or external teams.

| Term | Definition |
| :--- | :--- |
| `[Term / Acronym]` | `[Clear business definition]` |
<!-- optional:end -->

---

## 10. Stakeholder Sign-Off

| Role | Name | Approval | Date |
| :--- | :--- | :--- | :--- |
| **Business Sponsor** | `[Name]` | `[Approved]` | `[YYYY-MM-DD]` |
| **Product Owner / BA** | `[Name]` | `[Approved]` | `[YYYY-MM-DD]` |

---

<!-- optional:start -->
## 11. Recommended Diagrams `[Optional]`
> **Use when:** Visualizing business actors, scope boundaries, or current-vs-future processes.

- **Use Case Diagram:** [`frames/09-diagrams/use-case-diagram.md`](../09-diagrams/use-case-diagram.md)
- **Activity Diagram:** [`frames/09-diagrams/activity-diagram.md`](../09-diagrams/activity-diagram.md)
<!-- optional:end -->

---

## Quality Checklist
- [ ] Requirements describe *what* the business needs, not *how* to code it.
- [ ] Every requirement has an ID, priority (`Must`/`Should`/`Could`), and measurable acceptance criteria.
- [ ] Current state, future state, and out-of-scope boundaries are clear.
- [ ] Business Sponsor sign-off is obtained before technical design begins.

## References
Synthesized from collected samples in [`samples/02-planning-and-requirements/business-requirements-document/sources.json`](../../samples/02-planning-and-requirements/business-requirements-document/sources.json).
