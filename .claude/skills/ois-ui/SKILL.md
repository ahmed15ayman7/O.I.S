---
name: "ois-ui"
description: "Frontend and UI rules for the O.I.S. platform: design tokens from the school crest, Tajawal, RTL/LTR, light and dark, shadcn/Tailwind/next-intl, components, motion and 3D limits, accessibility. Use when building or reviewing any O.I.S. screen."
---

# O.I.S. UI

Reference: the design system artifact «نظام تصميم O.I.S.» (tokens.json, README, component previews). If anything here conflicts with it, the design system wins.

## Stack

Next.js (React) monorepo: public site (SSR) + portals. Tailwind + shadcn/ui, next-intl for AR/EN, TanStack Query with the NSwag-generated client, Recharts for charts, PWA in phase 1 (Flutter app in phase 2). Lint: TypeScript strict, ESLint, Prettier, Husky + lint-staged. Tests: Vitest + Testing Library for components, Playwright for key flows in both languages.

## Tokens (never hard-code a color)

All colors are CSS variables mapped from tokens.json, each with a light and dark value, and replaceable per school (white-label). Key tokens:

| Token | Light | Dark | Use |
|---|---|---|---|
| primary | #14317A | #8FA8E8 | links, selected, charts |
| action / on-action | #14317A / #FFF | #E3B341 / #0F1B3D | primary button |
| primary-tint | #E6EBF5 | #1C2A52 | secondary button bg |
| gold / gold-ink / gold-tint | #C9971C / #7A5A08 / #F8EFD6 | #E3B341 / #E3B341 / #3A2F12 | highlights, badges, focus |
| flame / on-flame / flame-tint / flame-ink | #D9381E / #FFF / #FBE7E2 / #9A2A12 | #FF6B3D / #0F1B3D / #3A1A16 / #FFB199 | urgent only |
| surface-page / surface-card | #F6F8FB / #FFF | #0A1228 / #131D3A | backgrounds |
| surface-sidebar / sidebar-active | #14317A / #26438C | #070E20 / #16224A | navy sidebar |
| ink / ink-muted | #0F1B3D / #4A5675 | #E8EDF7 / #9AA7C2 | text |
| success / warning (+ -tint) | #15803D / #B45309 | #4ADE80 / #FBBF24 | states |

Rules:
- Gold never as text on white in light mode: use gold-ink; text on gold uses on-gold.
- Flame red (أحمر الشعلة, "medium" usage): notification dot/count, alert bar, «غائب», errors, the one concerning KPI, the latest value in a chart. Never large backgrounds or headings.
- Sidebar is navy in both modes; the active item has a gold inline-start bar and sidebar-active background.
- One primary (action) button per area; others secondary (primary-tint) or ghost.
- Text contrast 4.5:1 in BOTH themes; check every new pair.

## Typography and spacing

Tajawal for Arabic and English (400/500/700). Styles: display 32/40, h1 24/32, h2 20/28, h3 16/24, body 14/22, body-lg 16/26 (parent/student mobile), label 13/18, caption 12/18, number 28/34. Tabular numbers in tables. Spacing on a 4px grid (4, 8, 12, 16, 24, 32). Radius: 8 controls, 12 cards, pill for badges. Shadow only in light mode on cards; borders carry dark mode.

## Direction and language

- Use logical CSS only (`ms-`, `me-`, `ps-`, `pe-`, `start`, `end`, `inset-inline-*`); never `left`/`right`/`ml`/`mr`. Directional icons flip with `dir`.
- All portals AR (RTL) + EN (LTR). Defaults: guardians Arabic, everyone else English; each user can switch.
- No hard-coded strings: every label through next-intl in both languages. Numbers, dates and money via `Intl` with the school locale and currency.
- UI copy: simple Modern Standard Arabic, verb-first buttons («تسجيل الحضور»), errors say what happened and what to do.

## Layout patterns

- Staff portals (admin, teacher, coach): navy sidebar + top bar (search, notifications bell with flame dot, avatar) + content; role dashboard of KPI cards on the home page, each opening its report.
- Guardian and student portals: mobile-first PWA, bottom navigation on mobile, a card per child with a switcher, body-lg text.
- Tables: sticky header, saved filters, pagination, empty state as an invitation, export (PDF/Excel) as a secondary button. Badges: success (حاضر), warning (متأخر), flame (غائب), gold (grade/term), primary (قيد المراجعة).
- Alerts: one urgent (flame) bar per page max; others go to notifications.
- Print: official documents and any table printable; see ois-reports for the PDF template.
- Disabled modules (feature flags) disappear from navigation entirely.

## Motion and 3D

- Motion (framer-motion) only for feedback and continuity: menus, dialogs, toasts, tab/page transitions, KPI number updates. Durations 150–250 ms; animate opacity/transform only.
- Respect `prefers-reduced-motion`: replace movement with instant or fade.
- 3D (react-three-fiber) only on the public site and the login page (e.g. crest hero), lazy-loaded, with a static image fallback and reduced-motion off switch. Never inside dashboards or data screens.

## Accessibility (WCAG AA)

Keyboard reachable everything; visible gold focus ring; labels on every field; aria-live for toasts and form errors; charts have a data table fallback; touch targets at least 44px on mobile; no information by color alone (badge text always present).

## Review checklist

1. Only tokens, no hex in components?
2. Checked in light, dark, RTL and LTR?
3. All strings in next-intl (AR + EN)?
4. Flame red used only for urgent meaning?
5. One primary button per area?
6. Keyboard, focus ring, labels, reduced motion?
7. Mobile layout for guardian/student screens?