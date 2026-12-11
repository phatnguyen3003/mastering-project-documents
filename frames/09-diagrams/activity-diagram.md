# Activity Diagram Frame

> **Phase:** 9. Project Diagrams  
> **Linked Documents:** [BRD](../02-planning-and-requirements/business-requirements-document.md), [PRD](../02-planning-and-requirements/product-requirements-document.md), [Low-Level Design](../03-design-and-architecture/low-level-design.md)  
> **Supported Tools:** Mermaid (`flowchart TD` with swimlanes) · PlantUML (Activity syntax) · Visual Paradigm (UML Activity Diagram)  
> **When to Use:** To model end-to-end business workflows, branching decisions, parallel steps, and cross-team/system handoffs.

---

## 1. Core Starter — Mermaid (`GitHub-Native`)

```mermaid
flowchart TD
    Start((Start)) --> Submit["Submit Request"]

    subgraph User["User"]
        Submit
        Fix["Update Input"]
    end

    subgraph System["System"]
        Validate{"Valid Input?"}
        Process["Process & Save Record"]
        Notify["Send Confirmation"]
    end

    Submit --> Validate
    Validate -- Yes --> Process
    Validate -- No --> Fix --> Submit
    Process --> Notify --> Done((End))
```

---

<!-- optional:start -->
## 2. PlantUML Starter `[Optional]`
> **Use when:** Formal UML activity notation with swimlanes and fork/join parallel bars is needed.

```plantuml
@startuml
|User|
start
:Submit Request;
|System|
while (Valid Input?) is (No)
  |User|
  :Update Input;
  :Submit Request;
endwhile (Yes)
:Process & Save Record;
fork
  :Send Confirmation Email;
fork again
  :Write Audit Log;
end fork
stop
@enduml
```
<!-- optional:end -->

<!-- optional:start -->
## 3. Visual Paradigm Notes `[Optional]`
> **Use when:** Modeling business processes or complex algorithms in Visual Paradigm (`.vpp`).

- **Elements:** `Initial Node`, `Activity Final`, `Action`, `Decision/Merge` diamonds, `Fork/Join` bars, and `Swimlanes` (Partitions) per actor/service.
<!-- optional:end -->

---

## Quality Checklist
- [ ] Start and end states are explicit with no dead-end branches.
- [ ] Every decision diamond has mutually exclusive labeled outgoing edges.
- [ ] Swimlanes clearly show responsibility boundaries between actors and systems.

## References
Synthesized from collected samples in [`samples/09-diagrams/activity-diagram/sources.json`](../../samples/09-diagrams/activity-diagram/sources.json).
