---
name: "ois-saas-silo"
description: "How the O.I.S. platform runs as white-label SaaS: one domain, database and server per school from the same code, per-school branding/settings/feature flags, developer panel, rollout and backups. Use for any multi-school or deployment work."
---

# O.I.S. SaaS model (silo per school)

The platform is sold to many schools, but each school is a fully separate deployment of the SAME codebase. O.I.S. is the first school and is set up exactly like any future school (24.30).

## Hard rules

- **One school = one domain + one database + one server** (24.1, 24.2). Never add a `SchoolId`/`TenantId` column to separate schools, never put two schools in one database, never route between schools at runtime. Code assumes "this deployment is one school".
- **No cross-school features**: no CEO/group account, no branches (cancelled). A guardian with children in two schools has two separate accounts (24.7).
- **Same code everywhere**: differences between schools come only from settings, branding and feature flags — never from forks or `if (school == X)`.

## What varies per school

- **Branding** (الهوية): logo, primary and secondary color, name AR + EN, favicon, login image. Applied everywhere: portals, emails, reports, certificates, student card (24.25). Colors are design tokens with light and dark values (see ois-ui), never hard-coded.
- **Settings** (الإعدادات): stored in a typed key/value settings table in the school's own database, cached in Redis, every change written to the audit log. Each school starts from the platform's default template, then edits freely; the template is managed from the developer panel (24.6, T17.2). Secrets never go in the settings table — environment variables only.
- **Modules**: enabled/disabled per school via feature flags (Microsoft.FeatureManagement) stored in school settings. A disabled module's endpoints return 404 and its menus disappear. Toggled from the developer panel with no redeploy (24.11, T17.1). Example: residence ships disabled.
- **Locale**: currency, national ID format, curriculum and language come from settings; phase 1 = Egypt, EGP, American (24.12).
- **Messaging**: each school uses its own email account, WhatsApp number and SMS sender, configured when its server is provisioned (24.13).
- **Public website**: each school's site lives on its own domain (24.19).

## Developer panel (لوحة المطورين) — phase 2

One control plane for all schools: school list with domain and server, server health, deployed version, provisioning a new school (first Principal account, branding, import), default settings template, module flags, support tickets, manual subscription record (plan, start, end, status; full billing deferred) (24.4, 24.9, 24.26). Expired subscriptions are decided per school by the platform team (24.10). In phase 1 build the per-school hooks (branding, settings, flags, version endpoint) so the panel can attach later.

## Platform team access to school data

- Developers belong to the platform, not to a school (24.8).
- Access to a school's data only through a support ticket, with the school Principal's permission, for a limited time, recorded in THAT school's audit log (24.29). Impersonation for support: user consent via ticket, view-only, logged; the developer manager sets who may use it and for which roles (2.7).
- Schools open tickets with a «دعم المنصة» button available to the Principal; tickets land in the developer panel with priority and SLA (24.28).

## Provisioning a new school

1. Server from the hosting company with Coolify; Docker image of the current release.
2. Domain + Cloudflare; MinIO, Postgres, Redis on that server.
3. Apply migrations as an explicit deploy step, seed the default settings template.
4. Set branding, messaging accounts, module flags.
5. Import existing data with the standard Excel templates (24.14).
6. Create the first Principal account (developers do this, 24.4).

## Releases

- GitHub Actions builds one image; Coolify deploys Staging → pilot school → the rest, from the panel (24.27, T-decisions).
- Each school shows its version number; rollback to the previous version is possible; Principals see «إيه الجديد».
- Because schools upgrade at different times, migrations must be backward-compatible for one version (expand → migrate → contract) and APIs versioned (Asp.Versioning).
- CORS and SignalR origins are configured per school domain, never `*`.

## Backups and isolation

Daily encrypted off-server backups kept 30 days, per school. Restoring one school never affects another (24.15). Monitoring with Grafana + Loki + Sentry, tagged by school.

## Checklist for any new feature

- Works with zero knowledge of other schools?
- Anything school-specific read from settings/branding/flags (with a template default)?
- Behind a feature flag if it is a module a school might not buy?
- Migration safe if this school runs one version behind?
- Any developer access path logged in the school's audit log?