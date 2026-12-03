---
name: "ois-workflow"
description: "How the O.I.S. team works: single repo layout, trunk-based branches, PR rules, CI gates, local dev environment, Epics/Stories with 2-week sprints, and the release path Staging to pilot school to all schools. Use for repo, PR, CI, planning or release work."
---

# O.I.S. team workflow

Decisions come from the scope doc tab «القرارات التقنية» (T1–T18) and section 17 «خطة التنفيذ». Related: ois-backend, ois-ui, ois-security, ois-saas-silo.

## Repository

One GitHub repo for everything (T18.2):

```
/backend    .NET solution (Data, Repository, Services, WebAPI, Tests)
/frontend   pnpm + Turborepo monorepo: apps/site, apps/portal, packages/ui, packages/api-client (generated), packages/i18n
/mobile     Flutter app (phase 2)
/infra      docker-compose, Dockerfiles, Coolify config, ZKTeco agent, scripts
/docs       ADRs, runbooks
```

- CODEOWNERS per folder.
- CI uses path filters: a change under /frontend never rebuilds the backend, and the reverse. A change to the OpenAPI contract triggers both (the frontend client is regenerated and must build).
- Never commit secrets, `.env` files or real student data; seed data is fake (Bogus).

## Local development

`docker compose up` in /infra starts PostgreSQL, Redis, MinIO, Mailpit and ClamAV with fake seed data (T18.1). Run the API and Next.js from the IDE. Default school settings and branding come from the template seed, so every developer runs "a school".

## Branches and commits

- Trunk-based: short-lived branches from `main`, merged within a few days. Names: `feat/<story-id>-short`, `fix/...`, `chore/...`, `docs/...`.
- Unfinished features merge behind a feature flag instead of living on long branches.
- Conventional commits (`feat:`, `fix:`, `chore:`, `refactor:`, `test:`, `docs:`) referencing the story (`feat(attendance): QR scan geofence #123`).

## Pull requests

- No direct pushes to `main`. Every PR needs one approval from CODEOWNERS and a green CI; merge with squash (T18.6).
- PR description: story link, what changed, screenshots in light + dark and AR + EN for UI, migration notes, feature flag name if any.
- Reviewers run the checklists in ois-backend, ois-ui and ois-security for the parts touched.
- Keep PRs small (one story or less). Large changes are split behind a flag.

## CI (GitHub Actions)

On every PR, per changed area:
- Backend: build, `dotnet format --verify-no-changes`, analyzers, unit + integration tests (Testcontainers), NetArchTest, `dotnet list package --vulnerable`.
- Frontend: typecheck, ESLint, Prettier check, Vitest, build; Playwright smoke in AR and EN.
- Contract: regenerate the NSwag client and fail on a frontend build break.
- Security: dependency scan; OWASP ZAP baseline against Staging on `main` (T16.2).

## Planning

- GitHub Projects, 2-week sprints.
- Each module is an Epic; each screen or feature is a Story with acceptance criteria copied from the scope doc (quote the rule and its question number, e.g. 9.6) and an estimate.
- Definition of done: acceptance criteria met, tests written, checked in light/dark and AR/EN, scope/permission tested, audit and flags in place, docs updated if behavior changed.
- First release (MVP) = foundation + school day: login, roles, branding, settings, student and staff files, classes and timetable, attendance, grades and homework, basic guardian/student portals, notifications. Target: start of the school year, September 2027. Design phases follow the account types (shared system → admin/Student Affairs/Coordinator → teacher/coach → guardian/student → the rest).
- Open questions owed by the school are tracked as issues labelled `needs-school` and never guessed in code.

## Releases

- `main` builds one Docker image per commit (tagged with version + commit SHA).
- Coolify deploys: Staging (fake data, UAT and training) → pilot school → all other schools, triggered from the developer panel when it exists (T6, 24.27).
- Each school runs a known version; rollback to the previous version is always possible. Migrations are backward-compatible for one version (expand → migrate → contract) and run as an explicit deploy step.
- Principals see release notes («إيه الجديد») in Arabic and English.
- Before the first launch and before onboarding another school: external penetration test (T16.2), backup restore drill, load test (NBomber, 200–500 concurrent users).

## Monitoring and incidents

Grafana + Loki + Sentry per school, tagged by school and version. A production incident gets an issue labelled `incident`, a fix through the normal PR path (hotfix branch from `main`, never a direct push), and a short postmortem in /docs.