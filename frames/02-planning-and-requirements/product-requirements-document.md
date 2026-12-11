# Product Requirements Document (PRD)

> **Phase:** 2. Planning & Requirements  
> **Owner:** Product Manager / Product Owner  
> **Audience:** Engineering, Design (UI/UX), QA, Business Stakeholders  
> **When to Use:** Before design and development to define user problems, target personas, functional requirements, non-goals, and acceptance criteria.

---

## 1. Summary & Context

| Field | Value |
| :--- | :--- |
| **Feature / Product** | `[Feature / Product Name]` |
| **Author (PM)** | `[Name]` |
| **Status** | `[Draft \| In Review \| Approved]` |
| **Target Release** | `[vX.Y / YYYY-MM-DD]` |

- **Problem Statement:** `[What user pain point or opportunity are we solving, for whom, and why does it matter now?]`
- **Proposed Solution:** `[High-level overview of the solution and key user workflow.]`

---

## 2. Goals, Non-Goals & Success Metrics

### 2.1 Goals
- `[Goal 1 (user or business outcome)]`
- `[Goal 2]`

### 2.2 Non-Goals (Out of Scope)
- `[Explicitly excluded capability 1 — prevents scope creep]`
- `[Explicitly excluded capability 2]`

### 2.3 Success Metrics (KPIs)
| Metric | Current Baseline | Target | Measurement Source |
| :--- | :--- | :--- | :--- |
| `[e.g., Feature adoption rate]` | `[0%]` | `[35% of active users in 30 days]` | `[Product analytics]` |
| `[e.g., Task completion time]` | `[4 min]` | `[< 90 sec]` | `[Event telemetry]` |

---

## 3. Target Users & User Stories

- **Primary Persona:** `[Role, context, and primary need]`
- **Secondary Persona:** `[Admin / Support / Reviewer]`

### Key User Stories
| Story ID | User Story (`As a ... I want ... So that ...`) | Priority |
| :--- | :--- | :---: |
| `US-01` | `As a [user], I want [capability] so that [outcome].` | `P0` |
| `US-02` | `As an [admin], I want [control] so that [outcome].` | `P1` |

---

## 4. Functional Requirements & Acceptance Criteria

| Req ID | Requirement | Acceptance Criteria | Priority |
| :--- | :--- | :--- | :---: |
| `FR-01` | `[System supports X]` | `- [ ] Given ..., when ..., then ...` | `P0` |
| `FR-02` | `[System validates Y]` | `- [ ] Error state displays clear message` | `P0` |

---

## 5. Non-Functional Requirements

- **Performance & Latency:** `[e.g., API p95 < 300ms; page load < 2s]`
- **Security & Privacy:** `[e.g., Role-based access control; PII encrypted at rest/in transit]`
- **Reliability & Accessibility:** `[e.g., 99.9% uptime; WCAG 2.1 AA]`

---

## 6. Dependencies & Open Questions

### 6.1 Dependencies
- `[Team, API, third-party service, or design dependency]`

### 6.2 Open Questions
| # | Question | Owner | Target Resolution Date | Status |
| :---: | :--- | :--- | :--- | :---: |
| 1 | `[Unresolved product or technical question]` | `[Name]` | `[YYYY-MM-DD]` | `[Open \| Resolved]` |

---

<!-- optional:start -->
## 7. UX Flows, Wireframes & Edge Cases `[Optional]`
> **Use when:** Building user-facing UI changes where states (empty, loading, error, permissions) need explicit alignment.

- **Design Links:** `[Figma / Wireframe link]`
- **Edge Cases:** `[Offline behavior, rate limits, empty states, concurrent edits]`
<!-- optional:end -->

<!-- optional:start -->
## 8. Rollout, Feature Flags & Release Plan `[Optional]`
> **Use when:** Shipping incrementally via beta cohorts, A/B tests, or feature flags.

- **Rollout Strategy:** `[Internal dogfood -> 10% beta -> 100% GA]`
- **Feature Flag:** `[flag_name]`
<!-- optional:end -->

---

<!-- optional:start -->
## 9. Recommended Diagrams `[Optional]`
> **Use when:** Aligning Product, Design, and Engineering on actors, workflows, UI journeys, or entity lifecycles.

- **Use Case Diagram:** [`frames/09-diagrams/use-case-diagram.md`](../09-diagrams/use-case-diagram.md)
- **Activity Diagram:** [`frames/09-diagrams/activity-diagram.md`](../09-diagrams/activity-diagram.md)
- **User Flow Diagram:** [`frames/09-diagrams/user-flow-diagram.md`](../09-diagrams/user-flow-diagram.md)
- **State Machine Diagram:** [`frames/09-diagrams/state-machine-diagram.md`](../09-diagrams/state-machine-diagram.md)
<!-- optional:end -->

---

## Quality Checklist
- [ ] Problem statement is validated by user research, data, or stakeholder need.
- [ ] Both **Goals** and **Non-Goals** are crystal clear.
- [ ] Every `P0` requirement has testable acceptance criteria.
- [ ] Dependencies and open questions have assigned owners.

## References
Synthesized from collected samples in [`samples/02-planning-and-requirements/product-requirements-document/sources.json`](../../samples/02-planning-and-requirements/product-requirements-document/sources.json).
