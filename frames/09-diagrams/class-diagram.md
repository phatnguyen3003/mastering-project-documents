# Class / Module Diagram Frame

> **Phase:** 9. Project Diagrams  
> **Linked Documents:** [Low-Level Design](../03-design-and-architecture/low-level-design.md), [System Architecture Document](../03-design-and-architecture/system-architecture-document.md)  
> **Supported Tools:** Mermaid (`classDiagram`) · PlantUML (Class Diagram) · Visual Paradigm (UML Class Diagram)  
> **When to Use:** To document object-oriented domain models, interfaces, dependency inversion, and module boundaries.

---

## 1. Core Starter — Mermaid (`GitHub-Native`)

```mermaid
classDiagram
    class OrderService {
        -OrderRepository repo
        +createOrder(dto) Order
        +cancelOrder(id) void
    }
    class OrderRepository {
        <<interface>>
        +save(order) Order
        +findById(id) Order
    }
    class PostgresOrderRepository {
        +save(order) Order
        +findById(id) Order
    }
    class Order {
        +UUID id
        +String status
        +Decimal total
    }

    OrderService --> OrderRepository : depends on
    PostgresOrderRepository ..|> OrderRepository : implements
    OrderService ..> Order : creates
```

---

<!-- optional:start -->
## 2. PlantUML Starter `[Optional]`
> **Use when:** Modeling package namespaces, visibility modifiers, or Visual Paradigm code generation.

```plantuml
@startuml
interface OrderRepository {
  +save(order: Order): Order
  +findById(id: UUID): Order
}
class OrderService {
  -repo: OrderRepository
  +createOrder(dto): Order
}
class PostgresOrderRepository
PostgresOrderRepository ..|> OrderRepository
OrderService --> OrderRepository
@enduml
```
<!-- optional:end -->

---

## Quality Checklist
- [ ] Public interfaces and key dependencies are clear without listing every private helper.
- [ ] Relationships (`inheritance`, `implementation`, `composition`, `dependency`) use accurate notation.

## References
Synthesized from collected samples in [`samples/09-diagrams/class-diagram/sources.json`](../../samples/09-diagrams/class-diagram/sources.json).
