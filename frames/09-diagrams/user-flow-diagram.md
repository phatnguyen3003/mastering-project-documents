# User Flow / Journey Diagram Frame

> **Phase:** 9. Project Diagrams  
> **Linked Documents:** [UI/UX Wireframes & Design System](../03-design-and-architecture/ui-ux-wireframes-and-design-system.md), [Product Requirements Document](../02-planning-and-requirements/product-requirements-document.md)  
> **Supported Tools:** Mermaid (`flowchart TD` / `journey`) · PlantUML · Visual Paradigm  
> **When to Use:** Before UI implementation to trace screen-to-screen navigation, user choices, and error/empty states.

---

## 1. Core Starter — Mermaid (`GitHub-Native`)

```mermaid
flowchart TD
    Entry(["Landing Page"]) --> Auth{"Authenticated?"}
    Auth -- No --> Login["Login / Sign Up Screen"]
    Login --> Auth
    Auth -- Yes --> Dashboard["Dashboard"]
    Dashboard --> Create["Create Item Modal"]
    Create --> Save{"Save Succeeded?"}
    Save -- Yes --> Toast["Success Toast & Refresh"]
    Save -- No --> Err["Inline Validation Error"] --> Create
```

---

<!-- optional:start -->
## 2. Mermaid User Journey & PlantUML Notes `[Optional]`
> **Use when:** Mapping user sentiment across touchpoints (`journey`) or pairing flows with wireframes in Visual Paradigm.

```mermaid
journey
    title New User Onboarding Flow
    section Sign Up
      Open Landing Page: 5: User
      Complete Registration Form: 3: User
      Verify Email: 4: User
    section First Value
      Create First Project: 5: User
```
<!-- optional:end -->

---

## Quality Checklist
- [ ] Entry points, happy path, and error/cancel paths are all connected.
- [ ] Screen/modal names match the Figma/wireframe artboards.
- [ ] Edge cases (unauthenticated, empty state, validation failure) are covered.

## References
Synthesized from collected samples in [`samples/09-diagrams/user-flow-diagram/sources.json`](../../samples/09-diagrams/user-flow-diagram/sources.json).
