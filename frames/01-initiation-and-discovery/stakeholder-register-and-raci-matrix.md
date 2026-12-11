# Stakeholder Register & RACI Matrix

> **Phase:** 1. Initiation & Discovery  
> **Owner:** Project Manager / Business Analyst  
> **Audience:** Project Sponsor, Core Delivery Team, Governance Leads  
> **When to Use:** During initiation to map all stakeholders, clarify decision ownership (RACI), and plan engagement.

---

## 1. Document Control

| Field | Value |
| :--- | :--- |
| **Project Name** | `[Project Name]` |
| **Owner** | `[Project Manager / BA]` |
| **Status** | `[Draft \| Active \| Archived]` |
| **Last Updated** | `[YYYY-MM-DD]` |

---

## 2. Stakeholder Register

| ID | Name / Group | Role & Organization | Influence (H/M/L) | Interest (H/M/L) | Key Expectations & Concerns | Preferred Channel |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| `STK-01` | `[Name]` | `[Executive Sponsor]` | `H` | `H` | `[On-budget delivery, ROI]` | `[Bi-weekly exec sync]` |
| `STK-02` | `[Name]` | `[Engineering Lead]` | `M` | `H` | `[Technical feasibility, clear specs]` | `[Slack / Weekly standup]` |
| `STK-03` | `[Group]` | `[End Users / Support]` | `L` | `M` | `[Usability, training, low disruption]` | `[Release notes / Demo]` |

---

## 3. RACI Matrix

> **Legend:** **R** = Responsible (does the work) · **A** = Accountable (final sign-off; one per row) · **C** = Consulted (provides input) · **I** = Informed (kept updated)

| Activity / Deliverable | Sponsor | PM | Product Owner | Tech Lead | QA Lead |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Project Charter & Scope** | `A` | `R` | `C` | `C` | `I` |
| **Requirements (BRD / PRD)** | `I` | `C` | `A / R` | `C` | `C` |
| **Architecture & Design** | `I` | `I` | `C` | `A / R` | `C` |
| **Build & Code Review** | `I` | `I` | `I` | `A` | `C` |
| **Testing & UAT Sign-Off** | `I` | `C` | `A` | `C` | `R` |
| **Production Release & Handover** | `I` | `A` | `C` | `R` | `C` |

---

<!-- optional:start -->
## 4. Power / Interest Engagement Strategy `[Optional]`
> **Use when:** Managing complex cross-departmental or external vendor/client stakeholders.

| Quadrant | Engagement Approach | Stakeholders |
| :--- | :--- | :--- |
| **Manage Closely (High Influence, High Interest)** | `[Direct involvement in steering & reviews]` | `[STK-01, ...]` |
| **Keep Satisfied (High Influence, Low Interest)** | `[Concise milestone summaries; escalate blockers only]` | `[...]` |
| **Keep Informed (Low Influence, High Interest)** | `[Regular demos, release notes, feedback channels]` | `[STK-03, ...]` |
| **Monitor (Low Influence, Low Interest)** | `[Minimal touchpoints; periodic newsletters]` | `[...]` |
<!-- optional:end -->

<!-- optional:start -->
## 5. Escalation & Crisis Communication Protocol `[Optional]`
> **Use when:** High-visibility or regulated projects requiring formal escalation SLAs.

| Severity | Trigger | Escalate To | Response SLA | Channel |
| :--- | :--- | :--- | :--- | :--- |
| **Level 1 (Team)** | `[Minor dependency delay]` | `[Project Manager / Tech Lead]` | `[24 hours]` | `[Team Slack / Standup]` |
| **Level 2 (Sponsor)** | `[Scope, budget, or milestone impact]` | `[Executive Sponsor]` | `[48 hours]` | `[Direct email + Steering]` |
<!-- optional:end -->

---

## Quality Checklist
- [ ] Every key internal and external stakeholder group is listed with Influence/Interest ratings.
- [ ] Every RACI row has **exactly one** `A` (Accountable) owner.
- [ ] Preferred communication channels and review cadences are agreed with stakeholders.
- [ ] Register is reviewed at each major phase gate for new or departing stakeholders.

## References
Synthesized from collected samples in [`samples/01-initiation-and-discovery/stakeholder-register-and-raci-matrix/sources.json`](../../samples/01-initiation-and-discovery/stakeholder-register-and-raci-matrix/sources.json).
