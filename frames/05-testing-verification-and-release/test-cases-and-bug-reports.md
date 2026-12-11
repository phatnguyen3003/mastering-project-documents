# Test Cases & Bug Report Frame

> **Phase:** 5. Testing, Verification & Release  
> **Owner:** QA Engineer / Developers  
> **Audience:** QA, Developers, Product Owner  
> **When to Use:** Use Section A to document repeatable verification cases and Section B as the standard bug report template.

---

## Part A: Test Case Specification

| Field | Value |
| :--- | :--- |
| **Test Case ID** | `[TC-001]` |
| **Title** | `[Verify user can reset password via email link]` |
| **Linked Requirement** | `[FR-04 / US-02]` |
| **Priority** | `[P0 \| P1 \| P2]` |

- **Preconditions & Test Data:** `[Registered user account exists; test inbox accessible.]`
- **Steps & Expected Results:**

| Step | Action | Expected Result | Status |
| :---: | :--- | :--- | :---: |
| `1` | Navigate to `/forgot-password` and submit valid email | Confirmation message shown; reset email sent | `[Pass/Fail]` |
| `2` | Open reset link and enter new valid password | Password updated; redirected to login | `[Pass/Fail]` |
| `3` | Log in with new password | Login succeeds; old password rejected | `[Pass/Fail]` |

- **Postconditions / Teardown:** `[Reset test user state if needed.]`

---

## Part B: Bug Report Template

### 1. Bug Summary & Severity
- **Bug ID / Title:** `[BUG-101: Checkout fails with HTTP 500 when promo code is expired]`
- **Severity:** `[P0 Blocker | P1 Critical | P2 Major | P3 Minor]`
- **Environment:** `[Staging | Production | Browser/OS | App Version]`

### 2. Steps to Reproduce
1. `[Step 1]`
2. `[Step 2]`
3. `[Step 3]`

- **Reproduction Rate:** `[Always (100%) | Intermittent (~30%)]`
- **Expected Behavior:** `[Clear validation message: "Promo code expired"]`
- **Actual Behavior:** `[Server returns 500; UI shows blank error]`

### 3. Evidence
- **Screenshots / Video:** `[Attach]`
- **Logs / Console / Network Trace:**
  ```text
  [Paste relevant error log or HTTP response]
  ```

---

<!-- optional:start -->
## Part C: Root Cause & Fix Verification `[Optional]`
> **Use when:** Tracking bug resolution through PR review and QA regression verification.

- **Root Cause:** `[Brief technical explanation]`
- **Fix PR / Commit:** `[#PR]`
- **Regression Test Added:** `[Yes — test_expired_promo_returns_400]`
- **Verified By / Date:** `[QA Name — YYYY-MM-DD]`
<!-- optional:end -->

---

## Quality Checklist
- [ ] Test cases trace directly to PRD/BRD requirements and state clear preconditions.
- [ ] Bug reports include exact reproduction steps, environment, expected vs. actual behavior, and logs.

## References
Synthesized from collected samples in [`samples/05-testing-verification-and-release/test-cases-and-bug-reports/sources.json`](../../samples/05-testing-verification-and-release/test-cases-and-bug-reports/sources.json).
