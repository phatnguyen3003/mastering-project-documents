# Code Review & Pull Request Template

> **Phase:** 4. Execution & Development  
> **Owner:** Engineering Lead  
> **Audience:** Pull Request Authors & Code Reviewers  
> **When to Use:** Place in `.github/pull_request_template.md` and use for every code change to enforce quality, security, and Definition of Done.

---

## 1. Pull Request Summary

- **Related Issue / Ticket:** `[Closes #123]`
- **Change Type:** `[Feature | Bug Fix | Refactor | Docs | Chore]`
- **Summary of Changes:** `[1–3 sentences explaining what changed and why.]`

---

## 2. How Was This Tested?

- [ ] Unit tests added/updated
- [ ] Integration / E2E tests verified
- [ ] Manual verification steps:
  1. `[Step 1]`
  2. `[Step 2]`

---

## 3. Author & Reviewer Checklist (Definition of Done)

- [ ] **Correctness:** Logic handles edge cases, nulls, and error states cleanly.
- [ ] **Scope:** PR is small, focused, and free of unrelated changes.
- [ ] **Code Quality:** No duplicated logic; functions are clear and maintainable.
- [ ] **Security:** No hardcoded secrets, SQLi/XSS vectors, or missing auth checks.
- [ ] **Docs:** README, API spec, or inline comments updated where behavior changed.

---

## 4. Code Review Guidelines (For Reviewers)

- **What to Prioritize:** Architecture/design fit, correctness, security, and test coverage over style nitpicks (let linters handle formatting).
- **Feedback Etiquette:** Label optional suggestions as `nit:`, explain *why*, and approve promptly once blocking items are resolved.

---

<!-- optional:start -->
## 5. Screenshots, Migrations & Rollback Notes `[Optional]`
> **Use when:** PR changes UI, database schemas, or production configuration.

- **UI Before / After:** `[Attach screenshots or screen recording]`
- **DB Migration / Backfill:** `[Link migration script; confirm backward compatibility]`
- **Rollback Plan:** `[Revert PR / disable feature flag <flag_name>]`
<!-- optional:end -->

---

## Quality Checklist
- [ ] PR template is concise enough that authors actually fill it out.
- [ ] Review criteria distinguish blocking issues from optional `nit:` comments.
- [ ] Automated CI checks (lint, tests, security scan) are paired with human review.

## References
Synthesized from collected samples in [`samples/04-execution-and-development/code-review-and-pr-templates/sources.json`](../../samples/04-execution-and-development/code-review-and-pr-templates/sources.json).
