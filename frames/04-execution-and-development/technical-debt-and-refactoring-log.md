# Technical Debt & Refactoring Log

> **Phase:** 4. Execution & Development  
> **Owner:** Tech Lead / Engineering Team  
> **Audience:** Engineering, Product Management  
> **When to Use:** Living log to track intentional shortcuts, brittle modules, and planned refactoring alongside product work.

---

## 1. Purpose & Triage Policy

- **Purpose:** `[Make technical compromises visible so they can be prioritized deliberately instead of accumulating silently.]`
- **Severity / Priority Scale:**
  - `High`: Actively slows delivery, causes incidents, or creates security/data risk.
  - `Medium`: Increases maintenance cost or blocks upcoming features.
  - `Low`: Minor cleanup or readability improvement.

---

## 2. Active Technical Debt Register

| ID | Area / Module | Description & Root Cause | Impact | Priority | Target / Plan | Owner | Status |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :---: |
| `TD-01` | `[Auth / Session]` | `[Legacy sync token check blocks scaling]` | `[High latency on login]` | `High` | `[Replace with stateless JWT in Q2]` | `[Backend]` | `[Open]` |
| `TD-02` | `[Billing UI]` | `[Duplicated form validation across 3 views]` | `[Bug-prone edits]` | `Medium` | `[Extract shared validator hook]` | `[Frontend]` | `[Planned]` |

---

## 3. Completed Refactoring Log

| ID | Summary of Fix | PR / Commit | Outcome / Measured Improvement | Date |
| :--- | :--- | :--- | :--- | :--- |
| `TD-00` | `[Consolidated duplicate API clients]` | `[#142]` | `[Removed 450 LOC; unified retry logic]` | `[YYYY-MM-DD]` |

---

<!-- optional:start -->
## 4. Debt Repayment Allocation Policy `[Optional]`
> **Use when:** Engineering and Product agree on a recurring capacity budget for maintenance.

- **Capacity Rule:** `[e.g., Reserve 15–20% of each sprint or 1 dedicated cooldown week per quarter for High/Medium debt]`
- **Review Cadence:** `[Reviewed during monthly architecture sync and quarterly planning]`
<!-- optional:end -->

---

## Quality Checklist
- [ ] Every item records *why* the debt exists, its business/engineering impact, and a concrete remediation plan.
- [ ] High-priority items are linked to backlog tickets with an owner.
- [ ] Completed items are moved to the Completed log with measurable outcomes.

## References
Synthesized from collected samples in [`samples/04-execution-and-development/technical-debt-and-refactoring-log/sources.json`](../../samples/04-execution-and-development/technical-debt-and-refactoring-log/sources.json).
