# Rollback & Contingency Plan

**Service / Application:** [Service Name]  
**Target Release:** [vX.Y.Z / Commit SHA]  
**Previous Stable Release:** [vX.Y.Z-1 / Commit SHA]  
**Incident Commander:** [@owner]  

---

## 1. Rollback Triggers
Initiate rollback immediately if any of these conditions occur within the post-release observation window:
- HTTP 5xx error rate exceeds threshold (e.g., `> 1%` over 5 minutes).
- P95/P99 latency breaches SLA targets or database CPU saturates.
- Core user flows (authentication, checkout, primary workflow) fail smoke tests.
- A critical security or data-integrity defect is discovered.

## 2. Pre-Rollback Checks
1. Confirm the previous stable build artifact/tag is available.
2. Verify whether the release included **backward-incompatible database migrations** (see Section 4).
3. Announce rollback start in the team incident channel.

## 3. Rollback Steps
1. **Application Revert:** Redeploy previous stable tag or trigger CI/CD rollback (`git revert` / `kubectl rollout undo`).
2. **Feature Flags:** Disable any newly introduced feature flags if partial mitigation is preferred.
3. **Cache / CDN:** Purge stale static assets if client-side mismatches occur.

## 4. Database Contingency
- **Additive (non-breaking) migrations:** Safe to roll back application code; old code ignores new nullable columns/tables.
- **Breaking migrations:** Do not blindly revert code against an incompatible schema; apply a forward-fix patch or restore from pre-release snapshot.

## 5. Post-Rollback Verification
- [ ] Health endpoint returns `200 OK`.
- [ ] Error rate and latency return to baseline.
- [ ] Critical smoke tests pass.
- [ ] Post-mortem / RCA scheduled within 48 hours.

---

## Reference

- **Source / Standard:** Adapted from standard SRE Release Rollback & Deployment Contingency Runbook practices.
