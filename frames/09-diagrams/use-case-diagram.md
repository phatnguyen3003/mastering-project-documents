# Use Case Diagram Frame

> **Phase:** 9. Project Diagrams  
> **Linked Documents:** [Business Requirements Document](../02-planning-and-requirements/business-requirements-document.md), [Product Requirements Document](../02-planning-and-requirements/product-requirements-document.md)  
> **Supported Tools:** Mermaid (`flowchart LR`) · PlantUML (`usecase`) · Visual Paradigm (UML Use Case Diagram)  
> **When to Use:** During requirements discovery to map actors, system boundaries, and core user goals before detailed UI or API design.

---

## 1. Core Starter — Mermaid (`GitHub-Native`)

```mermaid
flowchart LR
    User(["End User"])
    Admin(["Admin"])
    Payment(["Payment Gateway"])

    subgraph System["[System Name]"]
        UC1(["Sign In / Authenticate"])
        UC2(["Browse Catalog"])
        UC3(["Place Order"])
        UC4(["Manage Users & Roles"])
    end

    User --> UC2
    User --> UC3
    Admin --> UC4
    UC3 -. "<<include>>" .-> UC1
    UC3 --> Payment
```

---

<!-- optional:start -->
## 2. PlantUML Starter `[Optional]`
> **Use when:** Strict UML oval/stick-figure notation is required for formal specs or PlantUML-integrated docs.

```plantuml
@startuml
left to right direction
actor "End User" as User
actor "Admin" as Admin
actor "Payment Gateway" as Payment

rectangle "[System Name]" {
  usecase "Sign In" as UC1
  usecase "Browse Catalog" as UC2
  usecase "Place Order" as UC3
  usecase "Manage Users" as UC4
}

User --> UC2
User --> UC3
Admin --> UC4
UC3 ..> UC1 : <<include>>
UC3 --> Payment
@enduml
```
<!-- optional:end -->

<!-- optional:start -->
## 3. Visual Paradigm Notes `[Optional]`
> **Use when:** Modeling in Visual Paradigm (`.vpp`) and exporting `.svg`/`.png` into formal deliverables.

- **Elements:** `Actor` (primary on left, secondary systems on right), `System Boundary` container, `Use Case` ovals.
- **Relationships:** Use `Association` for actor-to-use-case, `«include»` for mandatory shared steps, and `«extend»` for optional/conditional flows.
<!-- optional:end -->

---

## Quality Checklist
- [ ] System boundary clearly separates internal use cases from external actors.
- [ ] Use case names use verb-noun phrasing (e.g., *Place Order*, *Export Report*).
- [ ] `«include»` and `«extend»` relationships are used accurately without clutter.

## References
Synthesized from collected samples in [`samples/09-diagrams/use-case-diagram/sources.json`](../../samples/09-diagrams/use-case-diagram/sources.json).
