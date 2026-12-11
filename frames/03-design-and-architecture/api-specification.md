# API Specification

> **Phase:** 3. Design & Architecture  
> **Owner:** Backend Lead / API Architect  
> **Audience:** Frontend, Mobile, Backend, QA, External Integrators  
> **When to Use:** Before parallel frontend/backend implementation to lock down endpoints, schemas, auth, errors, and versioning.

---

## 1. API Overview

| Field | Value |
| :--- | :--- |
| **API Name & Version** | `[Service API v1]` |
| **Protocol / Style** | `[REST (OpenAPI 3.1) \| GraphQL \| gRPC]` |
| **Base URL** | `[https://api.example.com/v1]` |
| **Owner** | `[Team / Lead]` |

---

## 2. Authentication & Authorization

- **Auth Mechanism:** `[Bearer JWT (OAuth 2.0 / OIDC) \| API Key]`
- **Scopes / Permissions:** `[e.g., read:projects, write:projects]`

---

## 3. Endpoints Summary

| Method | Path | Summary | Auth Required |
| :--- | :--- | :--- | :---: |
| `GET` | `/resources` | List resources (paginated) | `Yes` |
| `POST` | `/resources` | Create a new resource | `Yes` |
| `GET` | `/resources/{id}` | Retrieve resource by ID | `Yes` |

### Endpoint Contract Example
- **Request (`POST /resources`):**
  ```json
  {
    "name": "string",
    "status": "active"
  }
  ```
- **Response (`201 Created`):**
  ```json
  {
    "id": "uuid",
    "name": "string",
    "status": "active",
    "created_at": "2026-01-01T00:00:00Z"
  }
  ```

---

## 4. Standard Error Format & Status Codes

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Human-readable summary",
    "details": []
  }
}
```

| HTTP Status | Meaning | When Returned |
| :---: | :--- | :--- |
| `400` / `422` | Bad Request / Validation | Invalid syntax or field constraints |
| `401` / `403` | Unauthorized / Forbidden | Missing/expired token or insufficient scope |
| `404` | Not Found | Resource does not exist |
| `429` | Too Many Requests | Rate limit exceeded |

---

<!-- optional:start -->
## 5. Pagination, Filtering & Rate Limiting `[Optional]`
> **Use when:** Exposing list endpoints or public/partner APIs.

- **Pagination:** `[Cursor-based (?cursor=...&limit=50) or offset]`
- **Rate Limits:** `[e.g., 100 req/min per token; X-RateLimit-* headers]`
<!-- optional:end -->

<!-- optional:start -->
## 6. Versioning & Deprecation Policy `[Optional]`
> **Use when:** Maintaining public or long-lived internal APIs with multiple consumers.

- **Versioning:** `[URL path (/v1, /v2); additive changes are non-breaking]`
- **Deprecation:** `[Sunset header + minimum 90-day notice before removal]`
<!-- optional:end -->

---

<!-- optional:start -->
## 7. Recommended Diagrams `[Optional]`
> **Use when:** Illustrating multi-step request/response flows, OAuth handshakes, or webhook callbacks.

- **Sequence Diagram:** [`frames/09-diagrams/sequence-diagram.md`](../09-diagrams/sequence-diagram.md)
<!-- optional:end -->

---

## Quality Checklist
- [ ] Every endpoint has request/response schemas and status codes defined.
- [ ] Authentication, authorization scopes, and error payloads are standardized.
- [ ] Machine-readable spec (`openapi.yaml` / `.graphql`) is linked or attached if applicable.

## References
Synthesized from collected samples in [`samples/03-design-and-architecture/api-specification/sources.json`](../../samples/03-design-and-architecture/api-specification/sources.json).
