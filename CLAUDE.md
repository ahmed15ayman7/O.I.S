# O.I.S. platform

- Source of truth for requirements: `docs/scope/` (if the live doc link in README.md differs, the live doc wins).
- Before building or reviewing any feature, load the matching skill in `.claude/skills/`:
  domain rules → `ois-school-domain`; backend → `ois-backend`; UI → `ois-ui`; reports/dashboards → `ois-reports`;
  multi-school/deploy → `ois-saas-silo`; auth/data/files → `ois-security`; repo/PR/CI/release → `ois-workflow`; tour videos → `ois-video`.
- UI must follow `docs/design-system/` (tokens.json + component READMEs). Never hard-code colors; use tokens.
- All user-facing text in Arabic (RTL) and English.
