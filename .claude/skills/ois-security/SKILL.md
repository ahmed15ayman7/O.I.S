---
name: "ois-security"
description: "Security rules and review checklist for the O.I.S. platform (.NET + Next.js): auth, sessions, uploads, encryption, audit, sensitive data, OWASP checks before merge and release. Use when writing or reviewing code that touches auth, data access, files or exports."
---

# O.I.S. security

These are decided requirements (scope doc tabs «القرارات التقنية» and «أسئلة تفصيلية»). The team's .NET rules (agent-coding-rules/.net) still apply; this adds the school-specific layer. Data involves minors, medical records and salaries: treat every leak as severe.

## Authentication

- ASP.NET Identity + JWT. Lockout after 5 failed attempts for 15 minutes. Auth endpoints rate-limited to 5 requests / 60 s per IP+identifier.
- 2FA (TOTP) mandatory for ALL staff. Parents/students: Google OAuth may be LINKED from settings after a normal login; never create an account from Google (2.4).
- OTP codes stored hashed, short-lived, single-use. Admission applicants verify by mobile OTP without an account.
- Password policy from settings; default min 8, letters + digits, no forced rotation (2.5).
- Session idle timeout per role from settings (2.2). Multiple devices allowed; user sees the device list, can sign out any device, and is notified of a new device (2.3).
- On password change, account suspension or role/permission change: revoke all refresh tokens immediately AND bump a security stamp embedded in the access token that is checked against Redis on each request (T16.3).

## Authorization

- Every query is filtered server-side by role AND scope (teacher → their classes, head → their subject, guardian → their children). Never trust IDs from the client; check ownership on every read and write (IDOR is the #1 risk here).
- Reports apply the same scope automatically (R1.1). Exports go through the same permission check as the screen and are logged.
- Confidential domains with their own allow-lists: psych notes (specialist + Principal), medical diagnoses (nurse; Student Affairs never), salaries (HR manager, finance, Principal; regular HR staff see no amounts), investigations (HR + Principal).
- A staff member who is also a guardian can never modify data or grades of their own child.
- Delegation: enforce the money cap and expiry date; log real actor + "on behalf of".

## Sensitive data

- Field-level encryption for sensitive columns (national IDs, medical details, salaries, bank accounts); keys outside the database. Sensitive attachments encrypted at rest (21.4).
- Downloads of medical/contract/ID files carry a watermark with the downloader's name and time, and are logged (11.6, 21.4).
- Any developer/admin opening sensitive data must give a reason; logged; Principal gets a monthly summary (3.6).
- Individual-level exports allowed only to department heads (own department), Principal and developers; everyone else gets aggregates; each export logged (21.5).
- Soft delete everywhere; hard deletion only through the yearly 5-year retention list approved by the Principal (21.3).

## Audit log

Append-only table written by an EF Core SaveChanges interceptor: who, when, entity, action, before/after values, on-behalf-of, IP. Nobody can edit or delete it; retained 5 years; exportable; Principal and developer manager see all, department heads their department (3.7). Platform-team access to a school is logged in that school's log.

## File uploads

Allow-list of types checked by real content (magic bytes), not extension; per-type size limit (messages 10 MB); scanned by ClamAV before the file becomes available; stored in MinIO with private buckets and short-lived signed URLs; never served from the app origin as HTML (T16.1).

## Verifiable documents (certificates, transcripts, cards)

QR contains a random HMAC-signed identifier only, no personal data. It opens a verification page on the school's domain showing «سليم / ملغي» plus minimal data. Replacing a card or correcting a certificate revokes the old code immediately (T16.4, 1.11, 25.8).

## Platform and infrastructure

- Secrets only in environment variables / user-secrets; never in settings tables, code or the repo. Data Protection keys persisted to Redis.
- CORS and SignalR origins: explicit list per school domain, never wildcard.
- Cloudflare in front of every school; HTTPS only; HSTS; secure, HttpOnly, SameSite cookies; CSP on the Next.js apps.
- Developer impersonation: ticket + user consent (or Principal permission), time-limited, view-only, logged (2.7, 24.29).
- Daily encrypted off-server backups per school, 30 days.
- Privacy consent at first login and on policy change, timestamped (21.1). Analytics/ad pixels only after cookie consent (22.4).

## Pipeline

- Every PR: one reviewer (CODEOWNERS) + green CI; no direct pushes to main.
- CI runs dependency vulnerability scan (dotnet list package --vulnerable, pnpm audit) and OWASP ZAP baseline against Staging (T16.2). Consider Semgrep/CodeQL (C# + TypeScript) as extra gates.
- External penetration test before the first launch and before selling to another school (T16.2).

## Review checklist (use on every PR touching data)

1. Ownership/scope check on every endpoint? Any ID taken from the client verified?
2. Input validated with FluentValidation; output encoded; no raw SQL string building.
3. Sensitive fields encrypted, excluded from logs, DTOs and error messages?
4. Audit entry written for create/update/delete and for sensitive reads/exports?
5. Uploads: type by content, size limit, ClamAV, private storage?
6. Rate limits on anything that sends OTP, email, WhatsApp or SMS?
7. Session/permission changes revoke tokens and bump the security stamp?
8. Feature behind its module flag returns 404 when disabled?
9. No secrets, connection strings or keys added to code or config files?
10. Error responses use ServiceResult without stack traces or internal IDs leaking?