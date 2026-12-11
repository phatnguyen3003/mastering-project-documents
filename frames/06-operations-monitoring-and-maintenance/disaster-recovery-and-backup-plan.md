# Disaster Recovery (DR) & Backup Plan

> **Phase:** 6. Operations, Monitoring & Maintenance  
> **Owner:** Infrastructure / SRE Lead  
> **Audience:** Engineering, SRE, Security, Executive Sponsor  
> **When to Use:** Before production launch for any system with persistent data or availability commitments, and tested via periodic DR drills.

---

## 1. Purpose, Scope & Recovery Objectives

| Field | Value |
| :--- | :--- |
| **System / Service** | `[System Name]` |
| **Owner** | `[Infra / SRE Lead]` |
| **RPO (Max Data Loss)** | `[e.g., 15 minutes]` |
| **RTO (Max Downtime)** | `[e.g., 1 hour]` |
| **Last DR Drill Date** | `[YYYY-MM-DD]` |

- **Scope:** `[Databases, object storage, secrets/KMS, DNS, application compute]`

---

## 2. Backup Schedule & Retention

| Asset | Backup Method | Frequency | Retention | Storage Location |
| :--- | :--- | :--- | :--- | :--- |
| **Primary Database** | Automated snapshot + WAL | `Hourly / Continuous` | `30 days` | `[Cross-region encrypted bucket]` |
| **Object Storage / Files** | Cross-region replication | `Real-time` | `90 days` | `[Secondary region]` |
| **Infra & Secrets** | IaC in Git + encrypted backup | `On every change` | `Indefinite` | `[Git + Secondary KMS]` |

---

## 3. Activation & Recovery Procedure

1. **Declare Disaster & Assemble Team:** `[DR Lead + Database Owner + Comms Lead]`
2. **Provision / Failover Infrastructure:** `[Run IaC / promote read replica in secondary region]`
3. **Restore Data:** `[Restore latest verified snapshot + replay WAL logs to target timestamp]`
4. **Update DNS / Traffic Routing:** `[Switch DNS / load balancer to recovery region]`
5. **Validate Integrity:** `[Run smoke tests and verify data consistency]`

---

## 4. Roles & Communication

| Role | Responsibility |
| :--- | :--- |
| **DR Commander** | Authorize failover, coordinate recovery, declare all-clear |
| **Database / Infra Lead** | Execute restore and DNS cutover |
| **Stakeholder Comms** | Update status page, customers, and executive sponsor |

---

<!-- optional:start -->
## 5. DR Testing, Drills & Business Continuity `[Optional]`
> **Use when:** Operating regulated or mission-critical systems requiring scheduled failover exercises and manual workarounds.

- **Drill Cadence:** `[Quarterly restore test to staging; annual full region failover drill]`
- **Manual Workarounds:** `[Temporary offline/read-only procedures if primary system is unavailable > RTO]`
<!-- optional:end -->

---

<!-- optional:start -->
## 6. Recommended Diagrams `[Optional]`
> **Use when:** Visualizing primary vs. DR regions, replication lag, and DNS failover routing.

- **Deployment & DR Topology:** [`frames/09-diagrams/deployment-and-dr-diagram.md`](../09-diagrams/deployment-and-dr-diagram.md)
<!-- optional:end -->

---

## Quality Checklist
- [ ] RPO and RTO targets are realistic and backed by actual backup frequency.
- [ ] Backups are encrypted, stored in a separate region/account, and **tested via restore drills**.
- [ ] Step-by-step failover and DNS cutover instructions are documented.

## References
Synthesized from collected samples in [`samples/06-operations-monitoring-and-maintenance/disaster-recovery-and-backup-plan/sources.json`](../../samples/06-operations-monitoring-and-maintenance/disaster-recovery-and-backup-plan/sources.json).
