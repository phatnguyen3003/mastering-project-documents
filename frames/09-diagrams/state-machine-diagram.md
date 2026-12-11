# State Machine Diagram Frame

> **Phase:** 9. Project Diagrams  
> **Linked Documents:** [Low-Level Design](../03-design-and-architecture/low-level-design.md), [Product Requirements Document](../02-planning-and-requirements/product-requirements-document.md), [Change Request](../08-cross-cutting/change-request-and-change-log.md)  
> **Supported Tools:** Mermaid (`stateDiagram-v2`) · PlantUML (State Diagram) · Visual Paradigm (UML State Machine Diagram)  
> **When to Use:** Whenever an entity (Order, Ticket, Payment, Approval) has strict lifecycle statuses and guarded transitions.

---

## 1. Core Starter — Mermaid (`GitHub-Native`)

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Submitted : submit()
    Submitted --> Approved : approve() [valid]
    Submitted --> Rejected : reject()
    Approved --> Completed : fulfill()
    Rejected --> Draft : revise()
    Completed --> [*]
```

---

<!-- optional:start -->
## 2. PlantUML Starter `[Optional]`
> **Use when:** Modeling composite/nested states, entry/exit actions, or guard conditions in PlantUML or Visual Paradigm.

```plantuml
@startuml
[*] --> Draft
Draft --> Submitted : submit()
Submitted --> Approved : approve() [isAuthorized]
Submitted --> Rejected : reject()
Approved --> Completed : fulfill()
Rejected --> Draft : revise()
Completed --> [*]
@enduml
```
<!-- optional:end -->

---

## Quality Checklist
- [ ] Initial (`[*]`) and terminal states are clearly defined.
- [ ] Every transition names its trigger event and guard condition (if any).
- [ ] Illegal transitions are explicitly prevented in code and tests.

## References
Synthesized from collected samples in [`samples/09-diagrams/state-machine-diagram/sources.json`](../../samples/09-diagrams/state-machine-diagram/sources.json).
