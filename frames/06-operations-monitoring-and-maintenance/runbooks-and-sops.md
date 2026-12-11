# Runbook & Standard Operating Procedure (SOP)

> **Phase:** 6. Operations, Monitoring & Maintenance  
> **Owner:** SRE / Operations / Service Owner  
> **Audience:** On-Call Engineers, Support, Operators  
> **When to Use:** For every recurring operational task, alert response, or manual remediation procedure.

---

## 1. Purpose & Trigger

| Field | Value |
| :--- | :--- |
| **Service / System** | `[Service Name]` |
| **Owner / Team** | `[Team Name & Slack Channel]` |
| **Last Verified** | `[YYYY-MM-DD]` |

- **Trigger / When to Run:** `[Exact alert name, symptom, or scheduled cadence (e.g., HighDBConnections > 85%)]`
- **When NOT to Apply:** `[Situations where this runbook is unsafe or inapplicable]`

---

## 2. Prerequisites & Access

- **Required Access / Roles:** `[Production read/write role, VPN, kubectl context]`
- **Tools / Dashboards:** `[Link to Grafana dashboard, log explorer, admin CLI]`

---

## 3. Step-by-Step Procedure

1. **Diagnose:**
   ```bash
   # Check service health / logs
   <diagnostic-command>
   ```
2. **Mitigate:**
   ```bash
   # Execute remediation step
   <remediation-command>
   ```
3. **Verify:**
   - Confirm metric/alert returns to normal threshold (`[e.g., CPU < 60% for 5 min]`).

---

## 4. Remediation, Cleanup & Escalation

- **Cleanup:** `[Remove temporary flags, close maintenance window, document actions in ticket]`
- **Escalation Path:** `[If unresolved in 15 min, page Secondary On-Call / Service Owner]`

---

<!-- optional:start -->
## 5. Automation & Review Trigger `[Optional]`
> **Use when:** Tracking opportunities to automate manual toil or scheduling periodic drills.

- **Automation Candidate:** `[Yes/No — link issue to automate this procedure]`
- **Review Trigger:** `[Review after every incident using this runbook or every 6 months]`
<!-- optional:end -->

---

## Quality Checklist
- [ ] Every command is copy-pasteable with clear expected output.
- [ ] Prerequisites, required permissions, and verification steps are explicit.
- [ ] Escalation contact is current and tested.

## References
Synthesized from collected samples in [`samples/06-operations-monitoring-and-maintenance/runbooks-and-sops/sources.json`](../../samples/06-operations-monitoring-and-maintenance/runbooks-and-sops/sources.json).
