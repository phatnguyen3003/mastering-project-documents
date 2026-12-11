# UI/UX Wireframes & Design System

> **Phase:** 3. Design & Architecture  
> **Owner:** Product Designer / UX Lead  
> **Audience:** Product, Frontend Engineering, QA  
> **When to Use:** Before frontend build to align on user flows, visual tokens, component patterns, responsiveness, and accessibility.

---

## 1. Design Overview

| Field | Value |
| :--- | :--- |
| **Product / Feature** | `[Feature Name]` |
| **Designer** | `[Name]` |
| **Prototype / Figma Link** | `[URL]` |
| **Status** | `[Draft \| Ready for Dev]` |

- **Design Principles:** `[e.g., Clarity over density, progressive disclosure, accessible by default.]`

---

## 2. User Flows & Wireframes

1. **Primary Flow:** `[Entry Point] → [Step 1] → [Step 2] → [Confirmation State]`
2. **UI States Covered:**
   - Default / Populated state
   - Empty state (with clear call-to-action)
   - Loading / Skeleton state
   - Error / Validation & Permission-denied states

---

## 3. Design Tokens & Visual Foundations

- **Color Palette:**
  - Brand / Accent: `[Primary hex, Hover hex]`
  - Surface & Text: `[Background, Surface, Primary Text, Muted Text]`
  - Semantic: `[Success, Warning, Error, Info]`
- **Typography:** `[Font family, heading scale, body size, line-height]`
- **Spacing & Layout Grid:** `[4px/8px spacing scale; container max-width; breakpoints]`

---

## 4. Core Components

| Component | Variants / States | Accessibility Notes |
| :--- | :--- | :--- |
| **Button** | Primary, Secondary, Destructive, Disabled, Loading | Focus ring + `aria-busy` |
| **Form Input** | Default, Focus, Error, Disabled | Associated `<label>` + error `aria-describedby` |
| **Modal / Dialog** | Standard, Confirmation | Focus trap + `Esc` to close |

---

<!-- optional:start -->
## 5. Accessibility & Responsive Checklist `[Optional]`
> **Use when:** Targeting WCAG 2.1 AA compliance or multi-device (desktop + mobile) support.

- [ ] Color contrast meets `>= 4.5:1` for normal text and `>= 3:1` for large text/UI.
- [ ] All interactive elements are keyboard-navigable with visible focus states.
- [ ] Layouts tested at mobile (`375px`), tablet (`768px`), and desktop (`1280px+`).
<!-- optional:end -->

---

<!-- optional:start -->
## 6. Recommended Diagrams `[Optional]`
> **Use when:** Mapping screen-to-screen navigation and error/empty-state transitions alongside wireframes.

- **User Flow / Journey Diagram:** [`frames/09-diagrams/user-flow-diagram.md`](../09-diagrams/user-flow-diagram.md)
<!-- optional:end -->

---

## Quality Checklist
- [ ] End-to-end user flows and all edge states (empty, loading, error) are designed.
- [ ] Design tokens (color, typography, spacing) and reusable components are specified.
- [ ] Engineering handoff links (Figma/assets) are accessible to the dev team.

## References
Synthesized from collected samples in [`samples/03-design-and-architecture/ui-ux-wireframes-and-design-system/sources.json`](../../samples/03-design-and-architecture/ui-ux-wireframes-and-design-system/sources.json).
