# Database Schema & Data Model (ERD)

> **Phase:** 3. Design & Architecture  
> **Owner:** Data / Backend Lead  
> **Audience:** Backend Engineers, Data Engineers, DBAs, Security  
> **When to Use:** Before writing migrations or data pipelines to define entities, relationships, keys, indexes, and data governance.

---

## 1. Purpose & Boundary

| Field | Value |
| :--- | :--- |
| **Database / Store** | `[PostgreSQL 16 \| MySQL \| MongoDB \| Warehouse]` |
| **Owner** | `[Team / Lead]` |
| **Status** | `[Draft \| Approved]` |
| **Last Updated** | `[YYYY-MM-DD]` |

- **Scope:** `[Describe the domain bounded by this schema or dataset.]`

---

## 2. Entities & Relationships (ERD)

```text
[users] 1 ────< * [projects] 1 ────< * [tasks]
```

- **Key Relationships:**
  - `users (1) → projects (N)`: Foreign key `projects.owner_id → users.id` (`ON DELETE RESTRICT`)
  - `projects (1) → tasks (N)`: Foreign key `tasks.project_id → projects.id` (`ON DELETE CASCADE`)

---

## 3. Table / Field Definitions

### Table: `[table_name]`
| Column | Type | Nullable | Constraints / Default | Description |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `uuid` | `No` | `PK, default gen_random_uuid()` | Primary identifier |
| `name` | `varchar(255)` | `No` | `NOT NULL` | Display name |
| `created_at` | `timestamptz` | `No` | `DEFAULT now()` | Creation timestamp |

---

## 4. Indexing & Validation Rules

- **Indexes:** `[e.g., idx_tasks_project_status ON tasks(project_id, status)]`
- **Uniqueness / Check Constraints:** `[e.g., UNIQUE(org_id, email); CHECK (amount >= 0)]`

---

<!-- optional:start -->
## 5. Data Lineage, Retention & Privacy `[Optional]`
> **Use when:** Storing PII/regulated data or feeding downstream analytics/ML pipelines.

- **PII / Classification:** `[Identify sensitive columns requiring encryption or masking]`
- **Retention & Archival:** `[e.g., Soft-delete 30 days, hard-purge after 7 years]`
- **Upstream / Downstream Lineage:** `[Source systems and downstream consumers]`
<!-- optional:end -->

<!-- optional:start -->
## 6. Migration & Rollback Strategy `[Optional]`
> **Use when:** Modifying live production tables with zero-downtime requirements.

- **Migration Pattern:** `[Expand-and-contract; avoid locking large tables]`
- **Rollback Plan:** `[Down-migration script or snapshot restore procedure]`
<!-- optional:end -->

---

<!-- optional:start -->
## 7. Recommended Diagrams `[Optional]`
> **Use when:** Replacing or complementing ASCII ERDs with a full Mermaid/PlantUML/Visual Paradigm ERD.

- **Entity-Relationship Diagram (ERD):** [`frames/09-diagrams/erd-diagram.md`](../09-diagrams/erd-diagram.md)
<!-- optional:end -->

---

## Quality Checklist
- [ ] All entities, primary/foreign keys, and cardinalities are documented.
- [ ] Query patterns are backed by explicit indexes.
- [ ] PII fields, retention rules, and migration safety are addressed.

## References
Synthesized from collected samples in [`samples/03-design-and-architecture/database-schema-and-erd/sources.json`](../../samples/03-design-and-architecture/database-schema-and-erd/sources.json).
