# Data Flow & Trust-Boundary Diagram Frame

> **Phase:** 9. Project Diagrams  
> **Linked Documents:** [Security & Compliance Design](../03-design-and-architecture/security-and-compliance-design.md), [System Architecture Document](../03-design-and-architecture/system-architecture-document.md)  
> **Supported Tools:** Mermaid (`flowchart LR`) · PlantUML (C4 / Component) · Visual Paradigm (DFD)  
> **When to Use:** During security design and architecture reviews to trace how data moves across trust boundaries for STRIDE threat modeling.

---

## 1. Core Starter — Mermaid (`GitHub-Native`)

```mermaid
flowchart LR
    User(["External User"])

    subgraph PublicZone["Untrusted / Public Internet"]
        User
    end

    subgraph AppZone["Trusted VPC / Application Tier"]
        GW["API Gateway (TLS + Rate Limit)"]
        Svc["Core Service (AuthZ)"]
    end

    subgraph DataZone["Restricted Data Tier"]
        DB[("Encrypted Primary DB")]
    end

    User -- "HTTPS / JWT" --> GW
    GW -- "Validated Request" --> Svc
    Svc -- "TLS + Parameterized SQL" --> DB
```

---

<!-- optional:start -->
## 2. PlantUML C4 / Visual Paradigm DFD Notes `[Optional]`
> **Use when:** Modeling Gane-Sarson / Yourdon DFD symbols in Visual Paradigm or C4 Context/Container diagrams in PlantUML.

- **DFD Elements:** External Entity (square), Process (rounded box), Data Store (open-ended box), Data Flow (labeled arrow), Trust Boundary (dashed box).
- **Threat Mapping:** Every arrow crossing a Trust Boundary should map to an entry in the STRIDE table.
<!-- optional:end -->

---

## Quality Checklist
- [ ] Every trust boundary (Internet → DMZ/App → Data) is explicitly drawn.
- [ ] Data flows are labeled with protocol and sensitivity (e.g., `HTTPS + PII`).
- [ ] Boundary crossings match the threats mitigated in the Security Design doc.

## References
Synthesized from collected samples in [`samples/09-diagrams/data-flow-diagram/sources.json`](../../samples/09-diagrams/data-flow-diagram/sources.json).
