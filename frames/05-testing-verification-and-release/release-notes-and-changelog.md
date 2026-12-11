# Release Notes & Changelog

> **Phase:** 5. Testing, Verification & Release  
> **Owner:** Product Manager / Release Lead  
> **Audience:** End Users, Customer Support, Internal Teams  
> **When to Use:** Published with every release (`CHANGELOG.md` for version history + Release Notes for user-facing highlights).

---

## `[vX.Y.Z]` — `[YYYY-MM-DD]`

### Summary / Highlights
`[1–2 sentence overview of what this release delivers and why it matters to users.]`

---

### Added (New)
- `[New feature or capability (#PR)]`

### Changed (Improved)
- `[Enhancement to existing behavior or performance (#PR)]`

### Fixed
- `[Bug fix with user-facing symptom (#PR)]`

### Security
- `[Security patch or dependency upgrade (if applicable)]`

---

<!-- optional:start -->
### Deprecated & Removed `[Optional]`
> **Use when:** Sunsetting legacy endpoints, flags, or configuration options.

- **Deprecated:** `[Feature/endpoint X will be removed in v(X+1).0]`
- **Removed:** `[Legacy option Y removed]`
<!-- optional:end -->

<!-- optional:start -->
### Breaking Changes & Upgrade Notes `[Optional]`
> **Use when:** Users or operators must run migrations, update config, or adjust integrations.

1. `[Action required before/after upgrading to vX.Y.Z]`
<!-- optional:end -->

<!-- optional:start -->
### Known Issues `[Optional]`
> **Use when:** Non-blocking caveats exist with a documented workaround.

- `[Known limitation and workaround]`
<!-- optional:end -->

---

## Quality Checklist
- [ ] Entries are written in clear, user-focused language (not raw git commit dumps).
- [ ] Follow semantic versioning (`MAJOR.MINOR.PATCH`) and ISO dates (`YYYY-MM-DD`).
- [ ] Any breaking changes or upgrade steps are highlighted at the top.

## References
Synthesized from collected samples in [`samples/05-testing-verification-and-release/release-notes-and-changelog/sources.json`](../../samples/05-testing-verification-and-release/release-notes-and-changelog/sources.json).
