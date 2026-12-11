# Service Level Agreement (SLA) & SLOs

> **Phase:** 6. Operations, Monitoring & Maintenance  
> **Owner:** Service Owner / SRE Lead  
> **Audience:** Engineering, Operations, Product, Customers / Stakeholders  
> **When to Use:** To define external commitments (SLA), internal reliability targets (SLO), measurable indicators (SLI), and error-budget policy.

---

## 1. Purpose & Scope

| Field | Value |
| :--- | :--- |
| **Service Name** | `[Service Name]` |
| **Owner** | `[Team / Lead]` |
| **Review Cadence** | `[Quarterly]` |
| **Last Updated** | `[YYYY-MM-DD]` |

- **Scope:** `[List covered APIs, user journeys, and exclusions such as scheduled maintenance or beta features.]`

---

## 2. Service Level Indicators (SLIs) & Objectives (SLOs)

| SLI (What We Measure) | SLO Target | Measurement Window | Data Source |
| :--- | :---: | :---: | :--- |
| **Availability:** `% of valid HTTP requests returning non-5xx` | `99.9%` | `Rolling 30 days` | `[Load balancer / Prometheus]` |
| **Latency:** `% of requests completing < 300ms` | `95.0%` | `Rolling 30 days` | `[APM / OTel traces]` |
| **Data Freshness:** `% of scheduled jobs completing within 30m` | `99.0%` | `Rolling 7 days` | `[Pipeline orchestrator]` |

---

## 3. Error Budget & Policy

- **Monthly Error Budget (at 99.9%):** `~43.2 minutes` of downtime (or `0.1%` failed requests).
- **When Budget Is Healthy:** Normal feature release velocity.
- **When Budget Is Exhausted:** Freeze non-critical feature releases; prioritize reliability fixes and post-mortem action items.

---

<!-- optional:start -->
## 4. External SLA & Support Response Tiers `[Optional]`
> **Use when:** Offering contractual uptime or response-time commitments to external clients or enterprise customers.

| Severity | Description | Initial Response SLA | Target Resolution |
| :--- | :--- | :---: | :---: |
| **Sev-1 (Critical)** | Complete service outage | `15 min` | `4 hours` |
| **Sev-2 (High)** | Major degradation, no workaround | `1 hour` | `8 hours` |
| **Sev-3 (Normal)** | Minor issue / general inquiry | `1 business day` | `3 business days` |
<!-- optional:end -->

---

## Quality Checklist
- [ ] Every SLO is backed by a concrete, automated SLI query/metric.
- [ ] Measurement window and exclusions are unambiguously defined.
- [ ] Error budget exhaustion triggers a clear engineering/product policy.

## References
Synthesized from collected samples in [`samples/06-operations-monitoring-and-maintenance/sla-and-slos/sources.json`](../../samples/06-operations-monitoring-and-maintenance/sla-and-slos/sources.json).
