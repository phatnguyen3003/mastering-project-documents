# Procurement & Vendor Management Plan

> **Phase:** 2. Planning & Requirements  
> **Owner:** Project Manager / Procurement Lead  
> **Audience:** Finance, Legal, Security, Technical Leads, Vendors  
> **When to Use:** Whenever the project acquires third-party SaaS, cloud infrastructure, licenses, or external contractors/agencies.

---

## 1. Document Control & Purpose

| Field | Value |
| :--- | :--- |
| **Project Name** | `[Project Name]` |
| **Procurement Owner** | `[Name, Role]` |
| **Status** | `[Draft \| Approved]` |
| **Last Updated** | `[YYYY-MM-DD]` |

- **Purpose:** `[Define how external tools, services, and vendors are evaluated, contracted, monitored, and closed out.]`

---

## 2. Items & Services to Procure

| Item / Service | Justification | Est. Budget | Contract Type | Target Date | Owner |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `[e.g., Cloud Hosting / DB]` | `[Production infrastructure]` | `[$X,XXX/yr]` | `[Subscription]` | `[YYYY-MM-DD]` | `[Infra Lead]` |
| `[e.g., Security Pen-Test]` | `[Pre-launch audit]` | `[$X,XXX]` | `[Fixed Price]` | `[YYYY-MM-DD]` | `[Security]` |

---

## 3. Vendor Evaluation & Selection Criteria

| Criterion | Weight (%) | Evaluation Focus |
| :--- | :---: | :--- |
| **Technical & Functional Fit** | `[35%]` | `[Meets PRD/NFR requirements and integration standards]` |
| **Security & Compliance** | `[25%]` | `[SOC 2 / ISO 27001, data residency, DPA]` |
| **Total Cost of Ownership (TCO)** | `[25%]` | `[Licensing, implementation, scaling, and exit costs]` |
| **Support & SLA** | `[15%]` | `[Uptime SLA, response times, account support]` |

---

## 4. Roles, Approvals & Governance

| Role | Responsibility |
| :--- | :--- |
| **Project Manager** | `[Timeline alignment, SOW tracking, deliverable acceptance]` |
| **Technical Reviewer** | `[Architecture fit, API/data contract review]` |
| **Security / Legal** | `[InfoSec review, DPA, MSA/SOW terms]` |
| **Finance Approver** | `[Budget sign-off, PO issuance, invoice approval]` |

---

## 5. Vendor Performance & SLA Monitoring

- **KPIs Tracked:** `[On-time milestone delivery, uptime vs. SLA, defect resolution time]`
- **Review Cadence:** `[Monthly operational check-in / Quarterly business review]`
- **Escalation Path:** `[PM & Vendor AM → Sponsor & Vendor Director → Legal / Contract Remedy]`

---

<!-- optional:start -->
## 6. Vendor Risk & Exit / Contingency Plan `[Optional]`
> **Use when:** Relying on a critical single-source vendor or regulated data processor.

| Risk | Impact | Mitigation / Exit Strategy |
| :--- | :---: | :--- |
| `[Vendor outage or SLA breach]` | `H` | `[Contractual SLA credits; data export format verified]` |
| `[Vendor lock-in or price hike]` | `M` | `[Use standard APIs/formats; maintain secondary vendor shortlist]` |
<!-- optional:end -->

<!-- optional:start -->
## 7. Contract Closeout Checklist `[Optional]`
> **Use when:** Completing a fixed-term contractor engagement or retiring a vendor tool.

- [ ] All SOW deliverables accepted and final invoice reconciled.
- [ ] Vendor access, API keys, and service accounts revoked.
- [ ] Data exported/archived or vendor data deletion confirmed.
<!-- optional:end -->

---

## Quality Checklist
- [ ] All planned third-party purchases and contractors are listed with budget and target dates.
- [ ] Security, legal, and financial approval gates are clear.
- [ ] Weighted selection criteria and ongoing SLA KPIs are defined.

## References
Synthesized from collected samples in [`samples/02-planning-and-requirements/procurement-and-vendor-management-plan/sources.json`](../../samples/02-planning-and-requirements/procurement-and-vendor-management-plan/sources.json).
