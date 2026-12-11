# Change Request (CR) & Change Log

> **Phase:** 8. Cross-Cutting (All States)  
> **Owner:** Project Manager / Change Control Board  
> **Audience:** Project Sponsor, Product Owner, Tech Lead, Stakeholders  
> **When to Use:** Whenever a proposed change alters baselined scope, timeline, budget, or architecture after planning sign-off.

---

## Part A: Change Request Template

### 1. Request Summary
| Field | Value |
| :--- | :--- |
| **CR ID & Title** | `[CR-001: Add Multi-Currency Billing Support]` |
| **Requested By** | `[Name, Role]` |
| **Date Submitted** | `[YYYY-MM-DD]` |
| **Priority** | `[High \| Medium \| Low]` |
| **Decision** | `[Pending \| Approved \| Rejected \| Deferred]` |

- **What Is Requested:** `[Clear description of the proposed change.]`
- **Why / Business Justification:** `[Problem solved or value gained by making this change now.]`

### 2. Impact Analysis
| Dimension | Impact Assessment |
| :--- | :--- |
| **Scope** | `[New modules/workflows added; any items traded off]` |
| **Schedule** | `[e.g., +2 weeks to Beta milestone]` |
| **Budget / Effort** | `[e.g., +10 engineering days]` |
| **Quality / Risk** | `[New test cases required; regression risk]` |

### 3. Decision & Approval
- **Decision:** `[Approved / Rejected / Deferred]`
- **Approver(s) & Date:** `[Sponsor / PO — YYYY-MM-DD]`
- **Traceability:** `[Updated PRD v1.2, WBS item 3.4, PR #188]`

---

<!-- optional:start -->
## Part B: Options Considered `[Optional]`
> **Use when:** Evaluating alternative ways to satisfy the request (e.g., full build vs. phased workaround).

- **Option 1 (Full Scope):** `[Cost & timeline]`
- **Option 2 (Lean Workaround):** `[Cost & timeline]`
<!-- optional:end -->

---

## Part C: Master Change Log

| CR ID | Summary | Requested By | Schedule/Cost Impact | Decision | Date |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `CR-001` | `[Add multi-currency billing]` | `[Product]` | `[+2 weeks / +10d]` | `[Approved]` | `[YYYY-MM-DD]` |

---

## Quality Checklist
- [ ] Impact on scope, schedule, budget, and risk is assessed *before* approval.
- [ ] Approved changes update the baseline PRD, WBS/Schedule, and Test Plan.
- [ ] Rejected or deferred requests are logged with rationale to prevent duplicate debates.

## References
Synthesized from collected samples in [`samples/08-cross-cutting/change-request-and-change-log/sources.json`](../../samples/08-cross-cutting/change-request-and-change-log/sources.json).
