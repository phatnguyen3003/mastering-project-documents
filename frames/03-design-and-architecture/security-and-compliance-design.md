# Security & Compliance Design (Threat Model / DPIA)

> **Phase:** 3. Design & Architecture  
> **Owner:** Security Lead / System Architect  
> **Audience:** Engineering, Compliance/Legal, DevOps, Executive Sponsor  
> **When to Use:** During design for any system handling user auth, sensitive/PII data, payments, or regulated workloads.

---

## 1. System & Data Classification

| Field | Value |
| :--- | :--- |
| **System / Feature** | `[System Name]` |
| **Security Owner** | `[Name]` |
| **Data Classification** | `[Public \| Internal \| Confidential \| Restricted/PII]` |
| **Applicable Standards** | `[e.g., OWASP ASVS, GDPR, SOC 2, PCI-DSS]` |

- **System Description & Trust Boundaries:** `[Summarize entry points, internal services, data stores, and trust boundaries.]`

---

## 2. Authentication, Authorization & Data Protection

- **Authentication:** `[OAuth 2.0 / OIDC, MFA policy, session/token TTL]`
- **Authorization:** `[RBAC / ABAC model, least-privilege enforcement, tenant isolation]`
- **Data Protection:** `[TLS 1.2+/1.3 in transit; AES-256 at rest; secrets managed in KMS/Vault]`

---

## 3. Threat Model (STRIDE Summary)

| Category | Potential Threat | Mitigation / Control | Status |
| :--- | :--- | :--- | :---: |
| **Spoofing** | Forged session/JWT | Short-lived signed tokens + signature/issuer validation | `[Planned]` |
| **Tampering** | SQLi / payload manipulation | Parameterized queries + strict input validation | `[Planned]` |
| **Repudiation** | Unattributed admin actions | Immutable audit log with actor, timestamp, action | `[Planned]` |
| **Info Disclosure** | Cross-tenant data leak | Server-side tenant scoping on every query | `[Planned]` |
| **Denial of Service** | API flooding | Rate limiting, WAF, request size caps | `[Planned]` |
| **Elevation of Privilege** | Broken object-level auth | Enforce role + ownership checks per endpoint | `[Planned]` |

---

## 4. Security Verification & Incident Readiness

- **Pre-Release Controls:** `[SAST/DAST in CI, dependency vulnerability scanning, secrets scanning]`
- **Logging & Alerting:** `[Auth failures, privilege changes, and anomalous spikes alerted]`

---

<!-- optional:start -->
## 5. Data Protection Impact Assessment (DPIA) `[Optional]`
> **Use when:** Processing personal data under GDPR, CCPA, or similar privacy regulations.

- **Lawful Basis & Purpose:** `[Consent / Contract / Legitimate interest]`
- **Data Minimization & Retention:** `[Only necessary fields collected; retention schedule]`
- **Data Subject Rights:** `[Export, correction, and deletion workflows]`
<!-- optional:end -->

---

<!-- optional:start -->
## 6. Recommended Diagrams `[Optional]`
> **Use when:** Tracing trust boundaries for STRIDE analysis or authentication/authorization handshakes.

- **Data Flow & Trust-Boundary Diagram:** [`frames/09-diagrams/data-flow-diagram.md`](../09-diagrams/data-flow-diagram.md)
- **Sequence Diagram (AuthN/AuthZ Flow):** [`frames/09-diagrams/sequence-diagram.md`](../09-diagrams/sequence-diagram.md)
<!-- optional:end -->

---

## Quality Checklist
- [ ] Data classification and trust boundaries are explicitly documented.
- [ ] AuthN, AuthZ, encryption, and secrets management controls are defined.
- [ ] STRIDE threats have concrete mitigations and owners.
- [ ] Security scanning and audit logging requirements are included.

## References
Synthesized from collected samples in [`samples/03-design-and-architecture/security-and-compliance-design/sources.json`](../../samples/03-design-and-architecture/security-and-compliance-design/sources.json).
