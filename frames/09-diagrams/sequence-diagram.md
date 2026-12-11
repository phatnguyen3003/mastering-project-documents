# Sequence Diagram Frame

> **Phase:** 9. Project Diagrams  
> **Linked Documents:** [API Specification](../03-design-and-architecture/api-specification.md), [Low-Level Design](../03-design-and-architecture/low-level-design.md), [Security Design](../03-design-and-architecture/security-and-compliance-design.md)  
> **Supported Tools:** Mermaid (`sequenceDiagram`) · PlantUML (Sequence Diagram) · Visual Paradigm (UML Sequence Diagram)  
> **When to Use:** To trace time-ordered interactions across clients, services, databases, and external APIs (including auth and error/retry paths).

---

## 1. Core Starter — Mermaid (`GitHub-Native`)

```mermaid
sequenceDiagram
    autonumber
    actor Client
    participant API as API Gateway
    participant Auth as Auth Service
    participant DB as Database

    Client->>API: POST /orders (Bearer JWT)
    API->>Auth: Verify token & permissions
    alt Invalid / Expired Token
        Auth-->>API: 401 Unauthorized
        API-->>Client: 401 Unauthorized
    else Valid Token
        Auth-->>API: 200 OK (user_id)
        API->>DB: INSERT order
        DB-->>API: order_id
        API-->>Client: 201 Created
    end
```

---

<!-- optional:start -->
## 2. PlantUML Starter `[Optional]`
> **Use when:** Strict UML activation bars, `alt`/`opt`/`loop` fragments, or Visual Paradigm import/export is needed.

```plantuml
@startuml
autonumber
actor Client
participant "API Gateway" as API
participant "Auth Service" as Auth
database Database as DB

Client -> API : POST /orders (JWT)
activate API
API -> Auth : Verify token
alt Invalid Token
  Auth --> API : 401 Unauthorized
  API --> Client : 401 Unauthorized
else Valid Token
  Auth --> API : 200 OK
  API -> DB : INSERT order
  DB --> API : order_id
  API --> Client : 201 Created
end
deactivate API
@enduml
```
<!-- optional:end -->

---

## Quality Checklist
- [ ] Actors, services, and data stores are ordered left-to-right by call flow.
- [ ] Both success and failure/timeout paths (`alt` / `opt`) are shown.
- [ ] Synchronous calls vs. asynchronous events/webhooks are clearly distinguished.

## References
Synthesized from collected samples in [`samples/09-diagrams/sequence-diagram/sources.json`](../../samples/09-diagrams/sequence-diagram/sources.json).
