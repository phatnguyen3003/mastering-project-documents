# Entity-Relationship Diagram (ERD) Frame

> **Phase:** 9. Project Diagrams  
> **Linked Documents:** [Database Schema & Data Model](../03-design-and-architecture/database-schema-and-erd.md)  
> **Supported Tools:** Mermaid (`erDiagram`) · PlantUML (IE/Crow's Foot ERD) · Visual Paradigm (ERD)  
> **When to Use:** Before writing database migrations to align on tables, primary/foreign keys, and cardinalities.

---

## 1. Core Starter — Mermaid (`GitHub-Native`)

```mermaid
erDiagram
    USERS ||--o{ PROJECTS : owns
    PROJECTS ||--o{ TASKS : contains
    USERS ||--o{ TASKS : assigned_to

    USERS {
        uuid id PK
        string email UK
        string name
        timestamp created_at
    }
    PROJECTS {
        uuid id PK
        uuid owner_id FK
        string name
        string status
    }
    TASKS {
        uuid id PK
        uuid project_id FK
        uuid assignee_id FK
        string title
        string status
    }
```

---

<!-- optional:start -->
## 2. PlantUML & Visual Paradigm Notes `[Optional]`
> **Use when:** Generating physical/logical ERDs in PlantUML or Visual Paradigm (`.vpp`) with DDL round-trip engineering.

```plantuml
@startuml
entity "users" as users {
  *id : uuid <<PK>>
  --
  *email : varchar <<UK>>
  *name : varchar
}
entity "projects" as projects {
  *id : uuid <<PK>>
  --
  *owner_id : uuid <<FK>>
  *name : varchar
}
users ||--o{ projects
@enduml
```
<!-- optional:end -->

---

## Quality Checklist
- [ ] Every table has a primary key (`PK`) and explicit foreign keys (`FK`).
- [ ] Cardinalities (`1:1`, `1:N`, `M:N`) match business rules.
- [ ] Naming conventions (snake_case, plural/singular) are consistent across all entities.

## References
Synthesized from collected samples in [`samples/09-diagrams/erd-diagram/sources.json`](../../samples/09-diagrams/erd-diagram/sources.json).
