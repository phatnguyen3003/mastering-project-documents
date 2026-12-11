# Release, Rollback & Contingency Plan

> **Phase:** 5. Testing, Verification & Release  
> **Owner:** Release Manager / Tech Lead  
> **Audience:** Engineering, SRE/DevOps, QA, Support  
> **When to Use:** Before every production deployment involving schema changes, infra updates, or major feature releases.

---

## 1. Release Overview

| Field | Value |
| :--- | :--- |
| **Release / Version** | `[vX.Y.Z]` |
| **Deployment Window** | `[YYYY-MM-DD HH:MM UTC]` |
| **Release Commander** | `[Name]` |
| **On-Call / Support** | `[Name]` |

---

## 2. Pre-Release Readiness (Go / No-Go)

- [ ] CI/CD build green; all unit, integration, and E2E checks passing.
- [ ] UAT sign-off recorded (if applicable).
- [ ] Database backup / snapshot verified immediately prior to migration.
- [ ] Monitoring dashboards and alert channels open and staffed.

---

## 3. Deployment Sequence

1. `[Enable maintenance banner / pre-flight check (if needed)]`
2. `[Run backward-compatible database migrations]`
3. `[Deploy application version vX.Y.Z (canary / rolling)]`
4. `[Run production smoke tests]`

---

## 4. Rollback Triggers & Exact Procedure

### 4.1 Rollback Triggers (When to Abort)
- Error rate exceeds `[1%]` or p95 latency exceeds `[2x baseline]` for `5 minutes`.
- Core login, checkout, or data-integrity smoke test fails.

### 4.2 Rollback Steps
1. **Disable feature flag** (if gated): `[Toggle <flag_name> OFF]`
2. **Revert application deployment:** `[<deploy-rollback-command> to vX.Y.(Z-1)]`
3. **Revert database / config** (if required): `[Run down-migration or restore pre-release snapshot]`
4. **Verify & Communicate:** `[Re-run smoke tests; notify stakeholders in #releases]`

---

<!-- optional:start -->
## 5. Post-Release Verification & Communication `[Optional]`
> **Use when:** Coordinating customer-facing launches across Support, Product, and Marketing.

- **Smoke Tests:** `[Healthcheck 200 OK, login, primary write flow]`
- **Hypercare Window:** `[Monitor closely for 2 hours post-deploy]`
- **Launch Comms:** `[Internal #announcements + customer status update]`
<!-- optional:end -->

---

## Quality Checklist
- [ ] Deployment steps and rollback steps are concrete commands, not vague prose.
- [ ] Rollback triggers have clear quantitative thresholds.
- [ ] Database migrations are backward-compatible or have a tested restore plan.

## References
Synthesized from collected samples in [`samples/05-testing-verification-and-release/rollback-and-contingency-plan/sources.json`](../../samples/05-testing-verification-and-release/rollback-and-contingency-plan/sources.json).
