# Monitoring & Alerting Guide

> **Phase:** 6. Operations, Monitoring & Maintenance  
> **Owner:** SRE / Platform / Tech Lead  
> **Audience:** On-Call Engineers, Developers, Operations  
> **When to Use:** Before launch to document key dashboards, golden-signal metrics, alert thresholds, and routing so alerts are actionable.

---

## 1. Overview & Ownership

| Field | Value |
| :--- | :--- |
| **System / Service** | `[Service Name]` |
| **Primary Dashboard** | `[Grafana / Datadog URL]` |
| **Log Explorer** | `[Loki / CloudWatch / Kibana URL]` |
| **Alert Routing** | `[PagerDuty / Opsgenie / #alerts-prod]` |

---

## 2. Core Metrics & Golden Signals

| Signal | Metric / Query | Healthy Baseline | Warning Threshold | Critical Threshold |
| :--- | :--- | :--- | :--- | :--- |
| **Latency** | `http_request_duration_p95` | `< 200ms` | `> 400ms (5m)` | `> 800ms (5m)` |
| **Traffic** | `http_requests_per_second` | `[100–500 RPS]` | `[Sudden ±50% drop]` | `[0 RPS (2m)]` |
| **Errors** | `http_5xx_rate` | `< 0.1%` | `> 1% (5m)` | `> 5% (2m)` |
| **Saturation** | `db_connections_used_pct` | `< 50%` | `> 75%` | `> 90%` |

---

## 3. Alerting Rules & Runbook Mapping

| Alert Name | Severity | Channel | Linked Runbook |
| :--- | :---: | :--- | :--- |
| `HighErrorRate5xx` | `Critical` | `PagerDuty (Page)` | `[Link to Runbook]` |
| `DatabasePoolHigh` | `Warning` | `#alerts-prod (Slack)` | `[Link to Runbook]` |

---

## 4. Logging & Tracing Conventions

- **Structured Log Fields:** `timestamp`, `level`, `service`, `trace_id`, `request_id`, `user_id` (no PII/secrets).
- **Retention:** `[Hot logs 30 days; cold archive 1 year]`

---

<!-- optional:start -->
## 5. Business & KPI Dashboard Metrics `[Optional]`
> **Use when:** Product and Operations share a single executive/operational health dashboard.

- **Key Product KPIs:** `[Daily active users, checkout conversion rate, webhook delivery success]`
- **Refresh Cadence & Data Source:** `[Real-time stream / 15-min warehouse sync]`
<!-- optional:end -->

---

## Quality Checklist
- [ ] Every paging (`Critical`) alert requires immediate human action and links to a runbook.
- [ ] Logs and metrics exclude secrets, tokens, and raw PII.
- [ ] Dashboards and alert channels are tested prior to go-live.

## References
Synthesized from collected samples in [`samples/06-operations-monitoring-and-maintenance/monitoring-and-alerting-guide/sources.json`](../../samples/06-operations-monitoring-and-maintenance/monitoring-and-alerting-guide/sources.json).
