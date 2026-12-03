---
name: "ois-backend"
description: "Backend conventions for the O.I.S. platform (.NET, EF Core, PostgreSQL): layers, ServiceResult, validation, caching, background jobs, real-time, audit, soft delete, feature flags, performance and tests. Use when writing or reviewing O.I.S. backend code."
---

# O.I.S. backend

Base rules: the team's .NET rules in `youssefemadeldn/agent-coding-rules` (`.net/CLAUDE.md`, `.net/.claude/rules/*`). They win on anything they cover. This skill adds the O.I.S. decisions on top. Related skills: ois-school-domain (business rules), ois-saas-silo (one school per deployment), ois-security (auth, data protection).

## Architecture (locked by the team rules)

- Projects: `<Solution>.Data` → `.Repository` → `.Services` → `.WebAPI` (+ `.Tests`). Dependencies point one way; enforced with NetArchTest.
- EF Core + PostgreSQL (Npgsql). Generic Repository + UnitOfWork + Specification.
- Every service returns `ServiceResult<T>` (Success, Message, ErrorCode, Data, StatusCode, Errors). One ExceptionMiddleware; never leak stack traces.
- FluentValidation for every request DTO. AutoMapper for mapping.
- Serilog + OpenTelemetry; Polly for outbound calls (WhatsApp, SMS, email, ManageBac, Google Drive, Teams/Outlook).
- Redis cache owned by the Service layer: 15-minute TTL, invalidate on write. Data Protection keys persisted to Redis.
- Localization: `Name` + `NameAr` columns, `IStringLocalizer` for messages; every user-facing message in Arabic and English.
- Asp.Versioning on all APIs; NSwag generates OpenAPI, from which the frontend TypeScript client is generated (T18.5): a breaking API change must break the frontend build, so never hand-edit the generated client.
- Secrets only in user-secrets / environment variables. MockDataSeeder in Development only. Production migrations run as an explicit deploy step, never on app start.

## O.I.S. additions (decided in the scope doc)

- **Soft delete everywhere** (`IsDeleted`, `DeletedAt`, `DeletedBy`) with a global query filter. Hard delete only via the yearly 5-year retention job after Principal approval.
- **Audit**: an EF Core `SaveChanges` interceptor writes an append-only `AuditLog` row for every create/update/delete (actor, on-behalf-of, time, entity, key, before/after JSON, IP). No update/delete path exists for `AuditLog`. Sensitive reads and exports are logged explicitly from services.
- **Field-level encryption** for national IDs, medical details, salaries and bank data (EF value converters; keys from configuration, never in the database).
- **School settings**: typed key/value `SchoolSetting` table seeded from the platform template, read through one `ISchoolSettings` service with Redis caching and invalidation on change. Never hard-code a threshold that the domain says is configurable.
- **Feature flags**: Microsoft.FeatureManagement backed by school settings; gate whole modules with `[FeatureGate]` so disabled modules return 404.
- **Background jobs**: Hangfire on PostgreSQL (add it to the team rules). Use for warnings, reminders, scheduled reports, nightly report snapshots, Drive/ManageBac sync, retention lists. Jobs must be idempotent and safe to retry.
- **Real time**: SignalR for live dashboards and notifications; explicit CORS origins per school domain.
- **Search**: PostgreSQL `pg_trgm` for Arabic/English name search; no external search engine.
- **Files**: MinIO on the school server; type check by content, size limit, ClamAV scan before the file is available; signed URLs.
- **Messaging**: Meta WhatsApp Cloud API (approved templates), Egyptian SMS provider, SMTP or SES/Brevo, all behind one `INotificationSender` with channel fallback and quiet hours (emergency type bypasses them).
- **ZKTeco**: a local .NET Worker agent pushes punches to the API; idempotent by device + timestamp.
- **PDF and Excel**: QuestPDF (check the commercial license tier) and ClosedXML.
- **Optimistic concurrency** (`xmin` row version in PostgreSQL) on grades, invoices, receipts and timetable entries.
- **Money**: `decimal(18,2)`, currency from settings, never `double`. Rounding for grades/GPA: 2 decimals, `MidpointRounding.AwayFromZero`.
- **Dates**: store UTC (`timestamptz`), convert with the school's time zone from settings; school days and holidays come from the academic calendar, never `DayOfWeek` assumptions.

## Data access performance

- Read queries use `AsNoTracking()` by default; track only what you will update.
- Project to DTOs with `Select` instead of loading full graphs; use `AsSplitQuery()` when including collections.
- No N+1: never query inside a loop; batch with `Contains` or joins.
- Every list endpoint is paginated with a hard maximum page size; reports have row limits and run against nightly snapshot tables when heavy (see ois-reports).
- Index every foreign key and every column used in a frequent filter (student, class, date, status). Check slow queries with the EF logging + `EXPLAIN ANALYZE` before merging.
- Separate read models for dashboards and reports from write models.

## Scope enforcement

Every service method that returns people data takes the current user context and applies a scope Specification (teacher → own classes, head → own subject, guardian → own children, Student Affairs → school). Ownership is checked on every write. Write a test for each scope.

## Tests

xUnit, Moq, FluentAssertions, Bogus; Testcontainers (real PostgreSQL + Redis) for integration tests; NBomber for load (200–500 concurrent users on attendance and results day). Required per feature: validation tests, scope/permission tests, the domain rule tests (e.g. absence %, GPA, warnings), and one integration test through the API.

## Before opening a PR

1. Layers respected (NetArchTest passes)?
2. Configurable values read from `ISchoolSettings`?
3. Module gated by its feature flag?
4. Scope + ownership enforced and tested?
5. Audit rows written; sensitive fields encrypted?
6. Migration backward-compatible for one version (expand → migrate → contract)?
7. Queries AsNoTracking, projected, paginated, indexed?
8. Messages localized AR + EN?
9. OpenAPI regenerated and the frontend client builds?