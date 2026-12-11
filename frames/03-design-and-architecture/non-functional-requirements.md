# Non-Functional Requirements (NFR) Specification

> **Phase:** 3. Design & Architecture  
> **Owner:** System Architect / Tech Lead  
> **Audience:** Engineering, QA, SRE/Operations, Product  
> **When to Use:** During planning/design to quantify measurable quality attributes (performance, availability, scalability, security) before building.

---

## 1. Overview

| Field | Value |
| :--- | :--- |
| **System / Project** | `[Project Name]` |
| **Owner** | `[Architect / Tech Lead]` |
| **Status** | `[Draft \| Approved]` |

---

## 2. Performance & Scalability Targets

| Requirement ID | Metric | Target | Load / Conditions | Verification Method |
| :--- | :--- | :--- | :--- | :--- |
| `NFR-PERF-01` | API response latency (p95) | `< 300 ms` | `500 RPS sustained` | Load test (k6 / Locust) |
| `NFR-PERF-02` | Page load (LCP) | `< 2.5 s` | `4G / desktop` | Lighthouse / RUM |
| `NFR-SCAL-01` | Peak concurrent users | `10,000` | `2x normal traffic` | Stress test |

---

## 3. Availability, Reliability & Recovery

| Requirement ID | Metric | Target | Notes |
| :--- | :--- | :--- | :--- |
| `NFR-REL-01` | Service availability | `99.9%` | Monthly uptime (~43m downtime budget) |
| `NFR-REL-02` | Recovery Point Objective (RPO) | `< 15 min` | Automated continuous backups |
| `NFR-REL-03` | Recovery Time Objective (RTO) | `< 1 hour` | Documented DR runbook |

---

## 4. Security, Maintainability & Accessibility

- **Security:** `[All external traffic TLS 1.3; zero critical/high CVEs in production]`
- **Observability:** `[100% of services emit structured JSON logs and Prometheus/OTel metrics]`
- **Accessibility:** `[WCAG 2.1 Level AA for all public user flows]`
- **Browser / Platform Support:** `[Latest 2 major versions of Chrome, Firefox, Safari, Edge]`

---

<!-- optional:start -->
## 5. Data Quality & Capacity Planning `[Optional]`
> **Use when:** Building data-intensive platforms, analytics pipelines, or high-storage workloads.

- **Data Freshness / Completeness:** `[e.g., Batch pipelines complete within 30 min; < 0.1% null rate on required keys]`
- **Storage Growth Forecast:** `[Estimated GB/TB per month and retention tiering]`
<!-- optional:end -->

---

## Quality Checklist
- [ ] Every NFR is **quantified** with a concrete number (avoid vague terms like "fast" or "scalable").
- [ ] Each target specifies its load condition and how it will be tested.
- [ ] Availability, RPO/RTO, performance, and security baselines are aligned with SLA/SLOs.

## References
Synthesized from collected samples in [`samples/03-design-and-architecture/non-functional-requirements/sources.json`](../../samples/03-design-and-architecture/non-functional-requirements/sources.json).
