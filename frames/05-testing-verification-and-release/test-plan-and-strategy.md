# Test Plan & Test Strategy

> **Phase:** 5. Testing, Verification & Release  
> **Owner:** QA Lead / Engineering Lead  
> **Audience:** QA, Developers, Product Owner, Release Manager  
> **When to Use:** Before test execution to align on test scope, test levels, environments, entry/exit criteria, and defect triage.

---

## 1. Overview & Scope

| Field | Value |
| :--- | :--- |
| **Project / Release** | `[Project Name — vX.Y]` |
| **QA Owner** | `[Name]` |
| **Related PRD / Spec** | `[Link]` |
| **Status** | `[Draft \| Approved]` |

- **In-Scope:** `[Features, APIs, integrations, and platforms under test]`
- **Out-of-Scope:** `[Third-party internals, deferred Phase 2 features]`

---

## 2. Test Levels & Strategy

| Level | Scope | Ownership | Automation Tooling | Target Gate |
| :--- | :--- | :--- | :--- | :--- |
| **Unit** | Pure functions, business rules | Developers | `[pytest / Jest]` | `100% pass on every PR` |
| **Integration** | DB, APIs, service boundaries | Developers / QA | `[Supertest / Testcontainers]` | `100% pass on CI` |
| **End-to-End (E2E)** | Critical user journeys | QA / Developers | `[Playwright / Cypress]` | `100% pass on staging` |
| **Non-Functional** | Load, security, accessibility | QA / Security | `[k6 / OWASP ZAP / Axe]` | `Meets NFR targets` |

---

## 3. Test Environments & Test Data

- **Environments:** `[Local, CI Ephemeral, Staging (prod-like)]`
- **Test Data Strategy:** `[Seeded synthetic fixtures; no unmasked production PII in non-prod]`

---

## 4. Entry & Exit Criteria

- **Entry Criteria:** `[Feature complete in staging; unit/integration tests green; release notes drafted]`
- **Exit Criteria (Release Gate):**
  - [ ] `0` Open Blocker / Critical (`P0`/`P1`) defects.
  - [ ] `100%` of critical E2E smoke tests passing.
  - [ ] UAT sign-off obtained.

---

## 5. Defect Triage & Severity Definitions

| Severity | Definition | SLA / Target Fix |
| :--- | :--- | :--- |
| **P0 — Blocker** | System down, data loss, or security breach; no workaround | `Immediate (blocks release)` |
| **P1 — Critical** | Core workflow broken; major customer impact | `Fix before release` |
| **P2 — Major** | Non-critical bug with acceptable workaround | `Next sprint / patch` |
| **P3 — Minor** | Cosmetic or low-impact edge case | `Backlog` |

---

<!-- optional:start -->
## 6. Suspension, Resumption & Regression Policy `[Optional]`
> **Use when:** Managing formal QA cycles for large releases or regulated products.

- **Suspension Criteria:** `[Halt testing if >20% of smoke tests fail or staging environment is unstable]`
- **Resumption Criteria:** `[Root cause resolved and clean build deployed to staging]`
<!-- optional:end -->

---

## Quality Checklist
- [ ] All test levels (unit, integration, E2E, NFR) have clear owners and automation targets.
- [ ] Entry/exit criteria and severity definitions are agreed before testing starts.
- [ ] Test data contains no sensitive production PII.

## References
Synthesized from collected samples in [`samples/05-testing-verification-and-release/test-plan-and-strategy/sources.json`](../../samples/05-testing-verification-and-release/test-plan-and-strategy/sources.json).
