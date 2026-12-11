# Low-Level Design (LLD) / Technical Design Document (TDD)

> **Phase:** 3. Design & Architecture  
> **Owner:** Senior Engineer / Feature Lead  
> **Audience:** Implementation Engineers, Reviewers, QA  
> **When to Use:** Before coding complex features, services, or data pipelines to align on module structure, interfaces, error handling, and test strategy.

---

## 1. Document Overview

| Field | Value |
| :--- | :--- |
| **Feature / Module** | `[Module or Feature Name]` |
| **Author** | `[Engineer Name]` |
| **Related PRD / HLD** | `[Link to PRD / SAD]` |
| **Status** | `[Draft \| In Review \| Approved]` |

- **Purpose:** `[Summarize the specific technical problem this design solves.]`

---

## 2. Module & Component Design

- **Affected Services / Packages:** `[List files, packages, or services created/modified.]`
- **Core Classes / Functions / Pipeline Stages:**
  - `[ComponentA]`: `[Responsibility, inputs, outputs]`
  - `[ComponentB]`: `[Responsibility, inputs, outputs]`

---

## 3. Interfaces, Data Structures & Contracts

- **Internal / External APIs:** `[Method signatures, endpoint contracts, or event payloads]`
- **State Transitions / Sequence:**
  1. `[Step 1]`
  2. `[Step 2]`
  3. `[Step 3]`

---

## 4. Error Handling & Edge Cases

| Failure Scenario | Detection | Handling / Recovery |
| :--- | :--- | :--- |
| `[Upstream timeout]` | `[HTTP 504 / timeout]` | `[Retry with exponential backoff; return graceful error]` |
| `[Invalid input payload]` | `[Schema validation]` | `[Return 400 with field-level details]` |

---

## 5. Testing Strategy

- **Unit Tests:** `[Key edge cases and pure logic covered]`
- **Integration / Contract Tests:** `[DB migrations, API endpoints, mocked externals]`

---

<!-- optional:start -->
## 6. Performance, Concurrency & Migration Plan `[Optional]`
> **Use when:** Changes touch hot paths, concurrent workers, or live production schemas.

- **Concurrency / Idempotency:** `[Locks, idempotency keys, optimistic concurrency]`
- **Backward Compatibility & Rollout:** `[Expand-and-contract DB migration; feature flag]`
<!-- optional:end -->

<!-- optional:start -->
## 7. Alternatives Considered `[Optional]`
> **Use when:** Multiple implementation approaches were evaluated and trade-offs should be preserved.

- **Option A (Chosen):** `[Why selected]`
- **Option B (Rejected):** `[Why rejected]`
<!-- optional:end -->

---

<!-- optional:start -->
## 8. Recommended Diagrams `[Optional]`
> **Use when:** Clarifying control flow, entity lifecycles, service interactions, or class hierarchies before coding.

- **Sequence Diagram:** [`frames/09-diagrams/sequence-diagram.md`](../09-diagrams/sequence-diagram.md)
- **Activity Diagram:** [`frames/09-diagrams/activity-diagram.md`](../09-diagrams/activity-diagram.md)
- **State Machine Diagram:** [`frames/09-diagrams/state-machine-diagram.md`](../09-diagrams/state-machine-diagram.md)
- **Class / Module Diagram:** [`frames/09-diagrams/class-diagram.md`](../09-diagrams/class-diagram.md)
<!-- optional:end -->

---

## Quality Checklist
- [ ] Module boundaries, interfaces, and data structures are unambiguous.
- [ ] Error handling, retries, and edge cases are explicitly addressed.
- [ ] Unit and integration test expectations are defined.
- [ ] Design has been peer-reviewed before implementation begins.

## References
Synthesized from collected samples in [`samples/03-design-and-architecture/low-level-design/sources.json`](../../samples/03-design-and-architecture/low-level-design/sources.json).
