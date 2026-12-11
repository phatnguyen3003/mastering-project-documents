# Incident Report & Post-Mortem (RCA)

> **Phase:** 6. Operations, Monitoring & Maintenance  
> **Owner:** Incident Commander / Service Owner  
> **Audience:** Engineering, SRE, Product, Leadership, Affected Stakeholders  
> **When to Use:** Within 48 hours of resolving any `Sev-1` / `Sev-2` incident to capture blameless root cause analysis and preventative actions.

---

## 1. Incident Summary

| Field | Value |
| :--- | :--- |
| **Incident ID & Title** | `[INC-042: Production API 503 Outage]` |
| **Severity** | `[Sev-1 \| Sev-2 \| Sev-3]` |
| **Date & Duration** | `[YYYY-MM-DD HH:MM – HH:MM UTC (42 minutes)]` |
| **Incident Commander** | `[Name]` |
| **Status** | `[Draft \| Reviewed \| Closed]` |

- **Executive Summary:** `[2–3 sentences summarizing what happened, why, user impact, and how it was resolved.]`

---

## 2. Impact & Detection

- **User / Business Impact:** `[e.g., 100% of API writes failed for 42 minutes; ~1,200 affected users]`
- **Detection:** `[How was it detected? (Automated alert / Customer report) — Time to Detect: X min]`
- **Resolution:** `[What action restored service? — Time to Resolve: Y min]`

---

## 3. Timeline (All Times UTC)

| Time | Event |
| :--- | :--- |
| `14:02` | `[Deployment v2.4.0 rolled out to production]` |
| `14:05` | `[PagerDuty alert HighErrorRate5xx fired]` |
| `14:12` | `[Incident Commander declared Sev-1; rollback initiated]` |
| `14:44` | `[Service fully recovered and smoke tests passed]` |

---

## 4. Root Cause Analysis (Blameless)

- **Trigger:** `[Immediate event that started the incident]`
- **Root Cause(s) (5 Whys):**
  1. Why did the API fail? `[DB connection pool exhausted]`
  2. Why did the pool exhaust? `[New query lacked index and held connections]`
  3. Why wasn't it caught pre-release? `[Staging dataset was too small to expose slow query]`

---

## 5. Lessons Learned

- **What Went Well:** `[Fast alerting; clean rollback procedure]`
- **What Could Be Improved:** `[Load testing with prod-scale data]`
- **Where We Got Lucky:** `[Occurred outside peak traffic window]`

---

## 6. Action Items

| ID | Action Item | Type (`Prevent` / `Detect` / `Mitigate`) | Owner | Target Date | Ticket |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `AI-01` | `[Add missing index & query timeout]` | `Prevent` | `[Backend]` | `[YYYY-MM-DD]` | `[#201]` |
| `AI-02` | `[Add prod-scale query check to CI]` | `Detect` | `[QA / Infra]` | `[YYYY-MM-DD]` | `[#202]` |

---

<!-- optional:start -->
## 7. External Customer Communication Summary `[Optional]`
> **Use when:** Sending a formal Reason for Outage (RFO) to enterprise clients or publishing a status-page update.

- **Status Page / RFO Sent:** `[YYYY-MM-DD HH:MM UTC]`
- **Customer Summary:** `[Plain-language explanation and preventative commitments]`
<!-- optional:end -->

---

## Quality Checklist
- [ ] Tone is strictly **blameless** (focuses on systems and processes, not individuals).
- [ ] Timeline includes detection, mitigation, and full recovery timestamps.
- [ ] Every action item has a single owner, target date, and linked tracking ticket.

## References
Synthesized from collected samples in [`samples/06-operations-monitoring-and-maintenance/incident-report-and-post-mortem/sources.json`](../../samples/06-operations-monitoring-and-maintenance/incident-report-and-post-mortem/sources.json).
