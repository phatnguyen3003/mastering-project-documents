# RAID Log (Risks, Assumptions, Issues & Dependencies)

> **Phase:** 8. Cross-Cutting (All States)  
> **Owner:** Project Manager / Delivery Lead  
> **Audience:** Core Team, Executive Sponsor, Governance Leads  
> **When to Use:** Maintained continuously from Initiation through Closure and reviewed weekly to surface blockers before they derail delivery.

---

## 1. Document Control & Review Cadence

| Field | Value |
| :--- | :--- |
| **Project Name** | `[Project Name]` |
| **Owner** | `[Project Manager]` |
| **Review Cadence** | `[Weekly team sync / Bi-weekly steering]` |
| **Last Updated** | `[YYYY-MM-DD]` |

---

## 2. Risks *(Potential future events that could impact the project)*

| ID | Risk Description | Likelihood (H/M/L) | Impact (H/M/L) | Score | Mitigation / Contingency Plan | Owner | Status |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :---: |
| `R-01` | `[Vendor API v2 delayed]` | `M` | `H` | `High` | `[Build adapter for v1 fallback]` | `[Tech Lead]` | `[Monitoring]` |

---

## 3. Assumptions *(Factors treated as true for planning)*

| ID | Assumption | Validation Method | Target Validation Date | Owner | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `A-01` | `[Existing SSO supports OIDC]` | `[Verify with IT Security]` | `[YYYY-MM-DD]` | `[Backend]` | `[Validated]` |

---

## 4. Issues *(Active problems occurring right now)*

| ID | Issue Description | Severity (H/M/L) | Impact | Resolution Plan | Owner | Due Date | Status |
| :--- | :--- | :---: | :--- | :--- | :--- | :--- | :---: |
| `I-01` | `[Staging DB intermittently timing out]` | `H` | `[Blocks QA]` | `[Increase pool + inspect slow query]` | `[Infra]` | `[YYYY-MM-DD]` | `[In Progress]` |

---

## 5. Dependencies *(External/internal prerequisites)*

| ID | Dependency | Direction (`Inbound` / `Outbound`) | Dependent Party | Needed By | Owner | Status |
| :--- | :--- | :---: | :--- | :--- | :--- | :---: |
| `D-01` | `[Legal approval of privacy policy]` | `Inbound` | `[Legal Team]` | `[YYYY-MM-DD]` | `[PM]` | `[On Track]` |

---

<!-- optional:start -->
## 6. Escalation & Aging Rules `[Optional]`
> **Use when:** Managing multi-team or enterprise programs with strict SLA escalation thresholds.

- **Escalation Trigger:** Any `High` risk or `High` issue unresolved for `> 5 business days` is escalated to the Executive Sponsor.
<!-- optional:end -->

---

## Quality Checklist
- [ ] Every open Risk, Assumption, Issue, and Dependency has a single named owner.
- [ ] Assumptions have target validation dates so unverified guesses don't become late surprises.
- [ ] High-severity items are reviewed weekly and escalated promptly when stalled.

## References
Synthesized from collected samples in [`samples/08-cross-cutting/raid-log/sources.json`](../../samples/08-cross-cutting/raid-log/sources.json).
