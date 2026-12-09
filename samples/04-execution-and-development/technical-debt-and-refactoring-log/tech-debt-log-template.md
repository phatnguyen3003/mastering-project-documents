# Technical Debt & Refactoring Log

A lightweight register to track intentional shortcuts, architectural compromises, and planned cleanup tasks so technical debt stays visible and prioritized.

## Summary Table

| ID | Title | Area / Module | Severity | Effort | Target Milestone | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TD-001 | Hardcoded config fallback in auth service | `backend/auth` | Medium | Small | Sprint 3 | Open |
| TD-002 | Missing pagination on admin list endpoint | `backend/api` | High | Medium | v1.1 | In Progress |

---

## Detailed Entries

### [TD-001] Hardcoded config fallback in auth service
- **Date Logged:** YYYY-MM-DD
- **Owner:** @developer
- **Related PR / Issue:** #123
- **Category:** Security / Configuration
- **Severity:** Medium
- **Context:** Temporary fallback added during initial setup to unblock local testing before environment config validation was ready.
- **Impact:** Risk of silently using default values if environment variables are missing in staging/production.
- **Remediation Plan:** Enforce strict startup validation for required environment variables and remove fallback defaults.
- **Status:** Open

---

## Reference

- **Source / Standard:** Adapted from standard Agile Technical Debt Register practices (Martin Fowler's Technical Debt Quadrant & GitHub Engineering Log conventions).
