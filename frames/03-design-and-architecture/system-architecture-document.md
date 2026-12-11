# System Architecture Document (SAD / HLD)

> **Phase:** 3. Design & Architecture  
> **Owner:** Software Architect / Tech Lead  
> **Audience:** Engineering, Security, DevOps/SRE, Product  
> **When to Use:** Before major implementation to establish system boundaries, components, data flow, deployment topology, and key architectural decisions.

---

## 1. Context & Architectural Goals

| Field | Value |
| :--- | :--- |
| **System / Project** | `[System Name]` |
| **Architect / Tech Lead** | `[Name]` |
| **Status** | `[Draft \| In Review \| Approved]` |
| **Last Updated** | `[YYYY-MM-DD]` |

- **Context & Problem Statement:** `[Summarize the business/product drivers and constraints shaping this architecture.]`
- **Key Quality Attributes:** `[e.g., High availability (99.9%), horizontal scalability, strict tenant isolation.]`

---

## 2. System Overview & Component Architecture

- **Architecture Style:** `[e.g., Modular Monolith \| Microservices \| Event-Driven \| Serverless]`
- **Context Diagram / Key Components:**
  - `[Client / Web App]` — `[Role & tech stack]`
  - `[API Gateway / Backend Service]` — `[Role & tech stack]`
  - `[Primary Database / Cache / Queue]` — `[Role & tech stack]`
  - `[External Integrations]` — `[Auth provider, payment, webhooks]`

---

## 3. Data Flow & Integration Points

1. `[User action / request enters via ...]`
2. `[Service authenticates, validates, and processes ...]`
3. `[Data persisted to ...; async events published to ...]`

---

## 4. Deployment & Infrastructure View

- **Environments:** `[Local, Dev/Staging, Production]`
- **Hosting & Networking:** `[Cloud provider, regions, VPC, load balancer, CDN]`
- **Observability:** `[Logs, metrics, distributed tracing]`

---

## 5. Architectural Decisions (ADR Summary)

| ADR ID | Decision | Alternatives Considered | Rationale & Consequences |
| :--- | :--- | :--- | :--- |
| `ADR-01` | `[e.g., Use PostgreSQL as primary store]` | `[MySQL, DynamoDB]` | `[ACID transactions + JSONB flexibility]` |

---

<!-- optional:start -->
## 6. Security & Compliance Architecture `[Optional]`
> **Use when:** Handling sensitive/PII data or requiring explicit network/trust-boundary documentation.

- **Authentication & Authorization:** `[OAuth 2.0 / OIDC, RBAC]`
- **Encryption:** `[TLS 1.3 in transit; AES-256 / KMS at rest]`
<!-- optional:end -->

<!-- optional:start -->
## 7. Scalability, Resilience & Disaster Recovery `[Optional]`
> **Use when:** Designing high-throughput or mission-critical systems with strict RPO/RTO targets.

- **Scaling Strategy:** `[Auto-scaling rules, read replicas, caching]`
- **Failure Modes & Fallbacks:** `[Circuit breakers, dead-letter queues, multi-AZ failover]`
<!-- optional:end -->

---

<!-- optional:start -->
## 8. Recommended Diagrams `[Optional]`
> **Use when:** Visualizing system boundaries, data flows, module structure, or cloud deployment topology.

- **Data Flow & Trust-Boundary Diagram:** [`frames/09-diagrams/data-flow-diagram.md`](../09-diagrams/data-flow-diagram.md)
- **Deployment & DR Topology:** [`frames/09-diagrams/deployment-and-dr-diagram.md`](../09-diagrams/deployment-and-dr-diagram.md)
- **Class / Module Diagram:** [`frames/09-diagrams/class-diagram.md`](../09-diagrams/class-diagram.md)
<!-- optional:end -->

---

## Quality Checklist
- [ ] System boundaries, components, and external integrations are clear.
- [ ] Primary data flows and deployment topology are documented.
- [ ] Key architectural trade-offs and rejected alternatives are recorded.
- [ ] Architecture aligns with PRD functional and non-functional requirements.

## References
Synthesized from collected samples in [`samples/03-design-and-architecture/system-architecture-document/sources.json`](../../samples/03-design-and-architecture/system-architecture-document/sources.json).
