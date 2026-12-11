# Deployment & Disaster Recovery (DR) Topology Frame

> **Phase:** 9. Project Diagrams  
> **Linked Documents:** [System Architecture Document](../03-design-and-architecture/system-architecture-document.md), [Disaster Recovery & Backup Plan](../06-operations-monitoring-and-maintenance/disaster-recovery-and-backup-plan.md)  
> **Supported Tools:** Mermaid (`flowchart LR`) · PlantUML (Deployment Diagram) · Visual Paradigm (UML Deployment / Cloud Diagram)  
> **When to Use:** To visualize production hosting, network routing, replication, and multi-region failover paths.

---

## 1. Core Starter — Mermaid (`GitHub-Native`)

```mermaid
flowchart LR
    DNS["DNS / Global Load Balancer"]

    subgraph Primary["Primary Region (us-east-1)"]
        LB1["ALB"]
        App1["App Cluster (Auto-Scale)"]
        DB1[("Primary DB")]
        LB1 --> App1 --> DB1
    end

    subgraph DR["DR Region (us-west-2)"]
        LB2["Standby ALB"]
        App2["Standby App Cluster"]
        DB2[("Read Replica / Snapshot")]
        LB2 --> App2 --> DB2
    end

    DNS -- "Active Traffic" --> LB1
    DNS -. "Failover (RTO < 1h)" .-> LB2
    DB1 -. "Async Replication (RPO < 15m)" .-> DB2
```

---

<!-- optional:start -->
## 2. PlantUML Deployment Starter `[Optional]`
> **Use when:** Documenting physical nodes, containers, and cloud icons in PlantUML or Visual Paradigm.

```plantuml
@startuml
cloud "Internet / DNS" as DNS
node "Primary Region" {
  [Load Balancer] --> [App Cluster]
  [App Cluster] --> [Primary DB]
}
node "DR Region" {
  [Standby App] --> [Replica DB]
}
DNS --> [Load Balancer]
[Primary DB] ..> [Replica DB] : Async Replication
@enduml
```
<!-- optional:end -->

---

## Quality Checklist
- [ ] Active traffic path, replication lag (`RPO`), and failover path (`RTO`) are labeled.
- [ ] Single points of failure are identified and mitigated.

## References
Synthesized from collected samples in [`samples/09-diagrams/deployment-and-dr-diagram/sources.json`](../../samples/09-diagrams/deployment-and-dr-diagram/sources.json).
