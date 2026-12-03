---
name: "ois-reports"
description: "How to build O.I.S. reports and dashboards: the ~60-report catalog, role scope, export, scheduling, live vs nightly data, PDF template, confidentiality. Use when adding or changing any report, KPI card or dashboard."
---

# O.I.S. reports

The full catalog lives in the scope doc tab «كتالوج التقارير» (R1–R10). This skill holds the rules every report follows.

## Rules for every report (R1)

- **Scope is automatic**: each report is tied to a permission, and data is filtered by the viewer's scope (teacher → own classes, head → own subject, Principal → whole school, guardian → own children). Same scope service as the screens (ois-backend).
- **Export**: PDF (school branding) and Excel. Export uses the screen's permission check and is logged in the audit log. Individual-level exports only for roles allowed by ois-security.
- **Scheduling**: weekly summary emailed to the Principal and department heads (attendance, behavior, collections); any permitted user can subscribe to a report daily/weekly/monthly. Run with Hangfire.
- **Builder**: fixed catalog with rich filters and saved filters in phase 1; custom report builder is phase 2.
- **Dashboards**: a different home dashboard per role; every KPI card opens its detailed report.
- **Years**: every report has year and term filters; main reports (attendance, grades, collections, admissions) show the change against the same period last year.
- **Freshness**: operational reports (today's attendance, payments) are live; heavy analytical reports read nightly snapshot tables refreshed by Hangfire and show «آخر تحديث».
- **Print template**: school logo and colors, report name, applied filters, printed by + time, page numbers, «سري» watermark for sensitive reports (psych, medical, payroll), Arabic or English.

## Catalog (phase 1)

- **Academic (R2)**: class gradebook; report card + transcript with QR; GPA + Honor Roll; grade distribution per subject/teacher; grade-entry completion before lock; homework submission and lateness; student progress over terms; grade appeals and post-approval changes; at-risk students (composite: grades, absence, violations; thresholds from settings; alert to Coordinator + specialist). Rank visible to staff only; Honor Roll public to students/parents.
- **Attendance (R3)**: today's summary (live); student record with % and excuses; repeated absence/lateness; teacher compliance in taking attendance. Official % by day; period absences as follow-up. Excused shown separately, excluded from warnings. Automatic warnings at configured % (final needs Student Affairs approval).
- **Behavior and support (R4)**: student violations record; violation stats; suspensions and pending actions; psych details for specialist + Principal only, anonymous counts for others; IEP follow-up for specialist, Coordinator and the student's teachers (own subject only).
- **Admissions (R5)**: funnel and conversion; applications by grade/status (with stuck ones); test and interview results; seats and waitlist; source + UTM; census (grade, class, gender, nationality, new/returning) and withdrawals with reasons; re-enrollment confirmation.
- **Finance (R6)**: daily collections + cash closing; student statement; aging 30/60/90; expected vs collected; discounts and scholarships; upcoming installments; refunds and cancellations. Automatic reminders before/after due date. Excel journal export for the accountant (direct accounting integration in phase 2).
- **HR (R7)**: staff attendance/lateness from ZKTeco; leaves and balances; monthly payroll sheet + bank file; contract/document expiry within 30 days; payslip PDF in the employee portal; teaching load and cover periods. Payroll reports: HR manager, finance, Principal only.
- **Bus, library, clinic (R8)**: boarding log; students not scanned (alert); bus occupancy vs capacity; loans and overdue; inventory and lost; reading per student; clinic visits; chronic conditions and allergies per class/trip; visit stats. Clinic details for nurse + Principal; teachers see only allergy/action alerts; guardians their child's visits; management anonymous counts.
- **Sports and activities (R9)**: PE grades and fitness; teams and match results; training attendance; sports injuries (linked to clinic); activity enrollment and attendance; trips (consents, payments, roster with allergies); events; extracurricular record with a QR certificate; automatic post-event summary.
- **Communication and usage (R10)**: delivery status per channel (with invalid numbers); WhatsApp/SMS usage and cost; announcement read rates with resend; active users by role and guardians who never activated; audit log search screen (Principal, system admin, developers; read-only).
- **Phase 2**: custom report builder, accounting integration, satisfaction surveys.

## Building a report

1. Find its R-number in the catalog; if it is not there, add it to the doc first.
2. Define: permission, scope, filters (always year + term), columns, live or snapshot, export formats, who may subscribe.
3. Backend: a read model or snapshot table, a paginated query with AsNoTracking + projection, row limit, index check. PDF with QuestPDF on the shared template; Excel with ClosedXML.
4. Frontend: Recharts for charts, data table with saved filters, empty state, «آخر تحديث» for snapshots, RTL and dark mode.
5. Charts: one color per meaning (ois-ui tokens). Flame red only for the concerning value (e.g. the latest bar, an alarming KPI). Every chart has a table fallback for screen readers.
6. Tests: scope test per role, numbers checked against a hand-computed fixture, export logged.

## Numbers

Percentages and GPA to 2 decimals, half up. Money in the school currency with thousands separators. Show the base next to every percentage ("412 من 429").