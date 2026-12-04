---
name: "ois-school-domain"
description: "Business rules of the O.I.S. school platform: roles, permissions, admissions, attendance, grades/GPA, behavior, medical, finance, HR, transport, library, sports and talent identification. Use when building or reviewing any O.I.S. feature."
---

# O.I.S. school domain rules

Source of truth: the scope doc "نطاق عمل منصة O.I.S." (tabs: main scope, أسئلة التدقيق, أسئلة تفصيلية, القرارات التقنية, كتالوج التقارير). Question numbers (e.g. 9.6) point to «أسئلة تفصيلية». If a rule here conflicts with the doc, the doc wins; flag the conflict.

General principle: almost every threshold is a **setting with a default**, not a constant. Never hard-code a number listed below; read it from school settings (defaults come from the platform template).

Phase 1 context: one school (O.I.S.), Egypt, EGP, American curriculum. Code must still support other currency, ID type, curriculum and language via settings (24.12).

## Roles (الأدوار)

- Staff: Principal (المدير), Academic Coordinator (المنسق الأكاديمي), Academic Operations Coordinator (منسق العمليات الأكاديمي), department heads, teachers, coaches (المدرب — also teaches PE, which counts in GPA), Student Affairs staff/manager (شؤون الطلاب), Finance (accountant, finance manager), HR, Psychological support specialist (الأخصائي), Nurse (own medical role), Bus supervisor (limited: QR scan only), IT (devices/sync/tickets, no personal data), Developers + Developer manager (platform-level, see ois-saas-silo).
- Bus/residence supervisors and canteen have no full role; Student Affairs records for them (3.4). Canteen is OUT of scope for now (15.1).
- Extra roles (events, trips) granted by Principal/Coordinator, expire at year end unless renewed (3.1).
- Delegation (التفويض): auto-expires on its end date; delegate may approve money up to a cap set by the Principal; every action records the real actor, time, and "on behalf of" (3.2).
- Safeguarding is an extra role held by the psych specialist; every conversation opened is logged and tied to a report (3.3).
- A parent who is also staff: one account, two roles. As parent sees nothing staff-only; can never edit their own child's data or grades (1.12).
- 2FA mandatory for ALL staff (2.1).

## People data

- Student required: name AR + EN, national ID, birth date, gender, nationality. Optional: religion, blood type, address (1.1). No foreign students: no passport fields (1.2).
- English name: parent enters at application, Student Affairs verifies against birth certificate, then locked (1.3). Name/DOB change after certificates: request + document, Student Affairs manager approves; old certificate verification codes become «ملغي» and new copies are issued (1.11).
- Family: ONE responsible guardian per family account, no second-parent data; notifications go to the account number only (1.5, 1.6).
- Emergency contacts: up to 3, at least 1 (name, relation, phone) (1.7). Authorized pickup: up to 4 (name + national ID, no ID photo) (1.8).
- Duplicate national ID: duplicate student blocked; existing guardian is linked to the new child instead of a second account (1.10).
- Parent home: a card per child (attendance, alerts, dues) + switcher (1.13).
- Staff profile: full default set, HR can change required fields and add fields (1.9).

## Admissions (القبول)

- Apply without an account: mobile number verified by OTP, used to track the application (4.3). One application per child; guardian data entered once and reused (4.2).
- Open/close dates per grade; full grade → waitlist (4.4).
- Entrance test configurable per grade; default English + Math, out of 100, pass 60% (4.5). Interview: Student Affairs + Coordinator, fixed rubric (language, behavior, readiness) 1–5 + notes (4.6).
- Staff recommends, Student Affairs manager approves/rejects (4.7). Parent sees the detailed rejection reason (4.8; re-apply period still open).
- Paying the seat deposit (recorded by the accountant) auto-creates the student file and sends activation links (4.9).
- "How did you hear about us" source + UTM tracking (4.10, R5.2). Tours: request only, staff calls back (4.11).
- Re-enrollment confirmation from the parent portal in a school-defined window (R5.4, new).

## Attendance (الحضور)

- Class QR: student scans from Grade 7; Grades 1–6 the teacher records them (9.1). Geofence default 150 m; GPS off → scan rejected with guidance (9.3).
- Teacher reminder 10 min after period start; period locks at end of school day; later edits need a department-head request (9.4).
- Arrived after period 1: period 1 = absent, day = «وصل متأخر», Student Affairs records arrival time (9.5).
- Full-day absence if absent ≥ half the day's periods (configurable), else period absences (9.6). Official % and warnings use the DAY; period absences are a separate follow-up report (R3.2).
- Suspension days recorded «موقوف» and excluded from absence %; portal stays open (5.3).
- Excused absence shown separately and NOT counted toward warnings; a separate max-total-absence setting applies (R3.4). Pre-approved leave: parent requests ≥ 3 days ahead, Student Affairs approves, recorded «بعذر», teachers notified (9.8).
- Absence warnings: automatic at configured % (1st, 2nd, final) via notification + WhatsApp + printable letter; the FINAL one needs Student Affairs approval before sending (R3.3).
- Trips/events: participants marked present (9.7). Students not on a trip attend school normally (16.6).
- Staff: fingerprint (ZKTeco) for in/out; a teacher taking class attendance proves they attended the period. HR corrects missed punches directly (logged) (9.9, 9.10).
- Official holidays entered yearly by the Coordinator (copy last year); attendance/timetable skip them (20.1). Emergency closure: one Principal button → emergency notice, day removed, affected homework/exams flagged «محتاجة موعد جديد» (20.2). Ramadan: same timetable, shorter periods between two dates (20.3).

## Academics, grades, GPA

- Sections per grade and max size are settings (6.1). Timetable built manually (drag and drop) with clash detection; constraint: max periods per teacher per day and week (6.2, 6.3). PE is in the normal timetable (6.4). Timetable changes notify teachers, students and parents of affected classes (6.5).
- Homework online; teacher can extend the deadline for a class or one student (6.6); parent notified if not submitted after the deadline (6.7). Materials uploaded to the platform, auto-saved to the school Google Drive (6.8).
- ManageBac: the platform is the source of truth and pushes students, classes and grades (6.9). Teams links auto-attached to periods; Outlook calendar sync for staff (6.10).
- Electives chosen in a window with priority order; minimum enrollment to open; Coordinator approves (6.11). Second language/electives cannot change after the year starts (5.2).
- PE: credit 0.5/year (configurable). Grade weights are PER SPORT (26.25): gymnastics uses its plan (attendance/discipline 20, physical tests 30, skill performance 35, psychological/behavioral 15); other sports default to practical 50, fitness 20, participation 20, theory 10 until the sports manager changes them (7.4 changed). Physical test results convert to a score automatically against min/ideal and fill the physical-tests share; the coach may adjust with a written reason (26.26, replaces 7.5). Medically exempt: per case, theory assessment or excluded from GPA (7.6). Team players may get a capped bonus (7.9). Approval path: Sports manager → Coordinator, same as teachers (7.7).
- Teacher plans (27.1–27.9): one plan file per teacher × subject × grade/section × quarter, built from the school forms: Teacher Information (auto-filled from assignment, 3 signatures), Subject Overview & Objectives, Yearly (units per quarter/month against the academic calendar), Monthly (weeks 1–5: dates, unit, objectives, activities, assessment/homework, resources), Weekly (standards, objectives, days 1–5 procedure + resources), Daily (title, objective, learning-context checkboxes, warm-up 5 / intro 5 / development 20 / practice 10 / conclusion 5 minutes as settings, homework on the LMS). Flow: teacher → HOD (approve or return with notes) → General Academic Coordinator final approval; approved plans lock, edits create a new version. Deadlines are settings. Students and parents never see plans.
- Grades entered as totals; per-question optional (8.3). Rounding: 2 decimals, half up, for grade, average and GPA (8.4).
- Results published once for all grades after all subjects are approved, on a date set by the Coordinator (8.8). No visible rank to students/parents; Honor Roll default GPA ≥ 3.5 and no subject below B (8.9, R2.3).
- Report cards PDF in the portal; paper copy only at year end (8.10). Certificates/transcripts carry an HMAC-signed QR verification code.
- SAT/ACT/EST results stored in the profile, never in GPA (6.13). University plan from Grade 9 (6.12).
- Exams: auto seating by hall capacity, seat numbers, printable committee lists; fair auto invigilation where a subject teacher never invigilates their own subject (8.1, 8.2). IEP accommodations appear on the committee list (8.5). Cheating: invigilator report → behavior case; grade on hold until Coordinator decides (8.6).
- Year rollover wizard for the Coordinator: promote, retain, graduate Grade 12, carry open balances, copy subjects/classes; preview first; Principal approves (20.4).

## Behavior and support

- Violations only, no positive points (5.5). Behavior record resets every year (5.4).
- Parent sees approved violations and actions, never the reporter's name or other students' names (R4.3).
- Psych notes: confidential to specialist + Principal; others see anonymous counts only (5.6, R4.2).
- IEP written by specialist + Coordinator; teachers see accommodations for their subject only (5.9, R4.4).
- At-risk flag: grades below, absence above, or violations above configured thresholds → alert to Coordinator + specialist; players flagged at-risk alert the coach and Coordinator (R2.4, 10.5).

## Medical (العيادة)

- Nurse has her own medical role; Student Affairs never sees diagnoses (3.4).
- Medical questionnaire at enrollment, confirmed yearly; nurse reviews changes (11.1). Emergency/hospital transfer: immediate notice to guardian, Principal, Student Affairs manager, even in quiet hours (11.2).
- Parent sees visits, medicines, vaccines, checkups, sports clearance; not the nurse's internal notes (11.5). Medical PDFs downloadable by nurse, guardian, Principal only, logged and watermarked (11.6).
- Sports clearance mandatory, valid one school year; system blocks adding an uncleared player to a match (10.3).
- Medicine stock and infection isolation are out of scope (11.3, 11.4).

## Finance (المالية)

- One annual invoice per student with items + installments; ad-hoc items (trip, lost book) added to it (17.1). Mid-year joiners pro-rated by remaining quarters by default; finance manager can override (17.2).
- Overpayment refunded immediately (17.3). One receipt per child (17.4).
- Bank transfer: parent uploads proof → «قيد المراجعة» → accountant confirms against the bank statement → receipt (17.5).
- Daily cash closing by method; accountant hands over, finance manager confirms; differences recorded (17.6).
- Receipts are never deleted: cancel needs a reason, finance manager approves, keeps its number as «ملغي» (17.7).
- Revenues and payroll only; expenses/purchasing are out of scope (17.8). Trips, re-marking and library fees show on the same student account but have separate receipts and reports (17.9).
- Full scholarship = a 100% discount type with duration and covered items (17.10). Aging 30/60/90 report (17.11). Automatic installment reminders before/after due date with a pay link; finance can pause per student (R6.3).
- Trip cost added after parent consent; payment confirmed before the student is confirmed (16.3). Cancelled by school → full refund or credit; student withdrawal → management decides (16.4).

## HR

- Jobs published on the school site; CV upload; pipeline new/interview/accepted/rejected (18.1). Probation default 3 months, alert 2 weeks before end (18.2). Contract expiry alert 30 days before; renewal is a decision, never automatic (18.3).
- Per-period contractors paid only for timetabled periods where they recorded student attendance; HR reviews monthly (18.4).
- Sick leave: 1–2 days without a report, more needs a report (configurable) (18.5). Approved teacher leave notifies the Coordinator with affected periods and suggests free teachers (18.6).
- Investigations confidential to HR + Principal; employee sees the final decision and may appeal (18.9). Ex-employee files kept 5 years; contract and service summary kept permanently (18.10). End-of-service pay and asset clearance are out of scope (18.7, 18.8).
- Payslip PDF in the employee portal after month approval (R7.2). Payroll rules are still owed by HR.

## Sports and talent identification (section 26)

Sources: gymnastics integrated plan 2026–2027, talent identification guide + Scorecard, illustrated talent guide (secondary, 15–18).

- **Sports catalog**: sports manager AND coaches add the sports the school supports: name AR/EN, icon, individual/team, players on field + max squad, stages, boys/girls/both (26.1).
- **Internal tournaments**: teams per class, each with name, logo, color, class, captain, coach, players, managed by the coach (26.3). Format chosen per tournament/season: league, knockout, or groups then knockout; fixtures generated (26.2). Each tournament can set its own player count (e.g. 5-a-side) overriding the sport default; the system blocks exceeding it (26.5). Team logo: an image uploaded by the captain or coach for shirt printing (PNG/JPG/SVG, max 5 MB, min 500×500, 1000×1000 advised), or a ready system shape as fallback; a captain's upload waits for coach approval, a coach upload is print-ready. The coach renames/edits teams and moves players by drag-and-drop (with a tap-then-«move here» fallback); a full team blocks the drop, the captain cannot be moved before a new captain is set, every move is logged and the last can be undone (30.5–30.8).
- **School teams**: per sport and per stage, number of teams from settings; A = main team, B and C reserves; coach moves players between teams, every move logged with date (26.4).
- **Multi-sport coaches, lineups, class teams (26.31–26.36)**: a coach may hold several sports (set by the sports manager) and switches sport from the dashboard; every screen filters by it. School-team lineup is set by the coach only: players on field is customizable per sport/tournament/match, default 5-a-side, formation presets per size, shirt numbers, captain, bench; injured or uncleared players are blocked. The class's PE coach owns its internal teams: several teams per class (max a setting, default 3 for ~25 students; team max = class size / teams). Any student may become captain while a team slot is free; the captain names the team, picks an emblem from built-in shapes only (no uploads) and a school color, and approves or rejects join requests (class teams are per sport: a student may be on a different team in each sport, but only one team and one pending request per sport (26.37)). Captain or coach sets the class-team lineup; coach edits are marked.
- **Matches**: score, scorers, cards, MVP, lineup, and full per-player stats per sport from phase 1 (26.7). Results and standings in the coach portal, the public site, and the student/guardian portal for the child's team (26.6).
- **Physical tests**: start from the guides' battery (30 m sprint, vertical jump, T-test, Beep test, sit-and-reach; gymnastics: push-ups, bar hang, plank, one-leg balance, rope skipping); sports manager adds tests (name, unit, lower-or-higher is better, category) and sport-specific tests (e.g. Arrowhead, Spike Jump, 4x4 shuttle, 3 kg medicine-ball throw, Illinois) (26.8). The coach schedules tests freely (26.9). Entry by the coach on mobile in the field (whole roster, offline, two attempts, best kept) and on desktop after the session (26.10). Manual entry + Excel/CSV import from devices in phase 1; direct device integration phase 2 (26.11).
- **Anthropometrics**: the coach measures height, weight, wingspan and body fat (26.12). Visible to the student's coaches, sports manager, nurse, guardian and the student; never to other teachers or in any list other students see (26.13).
- **Thresholds**: min and ideal per test by age group and gender; secondary defaults from the talent guide; younger grades set by the sports manager; without thresholds a result is stored unrated (26.14). Rating: below min (flame), acceptable, ideal (gold) (26.15).
- **Level** (beginner / intermediate / advanced): system suggests from results, coach confirms or sets it manually; reviewed after each full assessment (26.16). Talent track: coach nominates, sports manager approves, student stays in the general track, guardian notified (26.17). Sport recommendation from the acceptance-criteria matrix (each test linked to the sports it serves); final decision by the coach, recorded with their name (26.18).
- **Player profile**: one sports profile per student; shared anthropometrics and general tests, plus a section per sport with its tests, teams and level (26.27). Icon per test category (speed, strength, endurance, agility, flexibility, balance, coordination, anthropometrics) showing the latest result and its rating color; tapping opens a wave chart of all results with min/ideal lines and a table of attempts with date and who measured (26.19). Personal best with date marked gold, "new personal best" notification to coach and student, and the change from the previous result (26.20). All coaches can view; the student's coach in that sport and their team's coach edit; sports manager edits all (26.28).
- **Special training**: alert when a student is below min; the coach builds a plan from templates (exercises, times per week, duration, numeric target); student and guardian see it, the student marks sessions done; closes at target or end date (26.21).
- **Nutrition**: written by the coach (no nutritionist role), from goal templates (gain, loss, performance, Ramadan) adjusted per student or written from scratch; automatic warning for foods matching the student's clinic allergies; visible to student and guardian (26.22, 26.23).
- **Safety**: medical clearance (10.3) also required before physical tests; results blocked for expired clearance; injuries logged by the coach go to the clinic; injured students flagged «موقوف عن الاختبارات» until the nurse clears them (26.29).
- **Committee evaluation**: judging form for 2–5 judges, each entering a score from their device, automatic average, PDF minutes; counts toward team nomination (26.30).
- **Reports (PDF, school branding)**: full player report, Scorecard in the guide's layout, class/team comparison, tournament report (26.24).

## Transport, library, residence, events

- Bus: routes with stops and times; each student on a route + stop; optional subscription priced by zone/route, half subscription allowed (13.1, 13.2). Boarding/alighting by QR (student scans the bus code, or supervisor scans the student card); parent gets «ركب / نزل» (13.3). «مش هيركب النهاردة» button (13.6). Route change by request, Student Affairs approves, price updates automatically (13.5). No GPS tracking in phase 1 (13.4).
- Library: internal barcode per copy, optional ISBN, Excel import (14.1). No loan limits, no late fines; a lost book's price goes to the student account; open loans block clearance (14.2, 14.3). Staff can borrow (14.4).
- Residence: module built but DISABLED until the building opens; when enabled it is a student list only (no rooms), separate fee item with installments (12.1–12.5).
- Events/trips: approved by the Academic Operations Coordinator before publishing (16.1). Parent consent in the portal with timestamp; deadline set by the organizer; reminder 2 days before; no answer = not consented (16.2). Escorts registered, see the student list and emergency numbers; supervisor ratio from settings with a warning (16.5). Photos: album approved by the Operations Coordinator; warn if a student has no photo-publishing consent (16.7). Finished events go to the site Gallery automatically after a week (22.2).

## Student card (كارت الطالب)

Template takes the school logo and colors; Student Affairs picks the fields. Front: photo, name AR+EN, student number, grade/section, school year, QR, school emergency number. Back: QR, school address/phone, "if found return". CR80 PDF or A4 with 8 cards. Single or bulk (class, grade, new students) with a warning for missing photos. QR = signed opaque ID only, works in-system (bus, library, pickup). New card every year. Lost card: free, old QR revoked immediately. Digital card in the portal. Staff cards use the same template; HR prints (25.1–25.10).

## Student public CV and certificates (sections 28, 29)

- Public CV (28): photo/video posts per student (student or staff adds). Flow: school reviews → guardian approves → published; rejection needs a reason. Private link per student; the talent gallery on the school site is opt-in by the guardian (off by default). Public page shows first name + father's initial unless the guardian allows the full name; never phone, address, national ID, grades or medical data. Classmates without photo consent (16.7) block publishing. Contact requests go to the school, never to the student. Guardian can pull any post or close the link at any time.
- Certificates (29): A4 landscape with school branding, bilingual, signed by Coordinator + Principal, certificate number, HMAC-signed QR + short code. Viewed in an in-app PDF viewer. Public verification page (no login) shows valid / void / not found with certificate details only; corrections void the old code (1.11). Every verification is logged.
- Class QR scan (9.11): full-screen camera with permission explainer, zoom, torch; found → geofence check (9.3) → recorded. Fallback: 6-digit rotating code under the QR.

## Communication and data rules

- WhatsApp Business API with approved templates per school number (19.1). Emergency type bypasses quiet hours; only Principal and Student Affairs manager can send it (19.2). Attachments up to 10 MB (19.3). Templates per department with variables, AR + EN (19.4). Read receipts for direct messages, read % for announcements (19.5). Class announcements are one-way; replies go to the teacher only (19.6). Users may mute news/events/general reminders; emergencies, absence, finance and results are mandatory (19.7).
- Privacy consent required at first login and again when the policy changes (21.1). Guardians may request a copy of their data, not deletion (21.2). Data older than 5 years listed yearly; Principal approves deletion (21.3).
- Individual-level exports: department heads for their department, Principal and developers for all; other staff aggregates only; every individual export logged (21.5).
- Language: guardians default Arabic, everyone else English; each user can switch. All portals RTL Arabic + English. WCAG AA basics (23.1–23.3).

## Out of scope (do not build)

Canteen, medicine stock, infection isolation, residence rooms/night roll-call/exit permits, bus GPS, library reservations and stock-taking, expenses/purchasing, end-of-service pay, asset clearance, platform billing (manual subscription record only).

## Still owed by the school

Payroll rules (HR), re-apply period after rejection, IEP visibility confirmation, subjects per grade (7.1), bus and library counts, warning % and at-risk thresholds, accounting export format, test thresholds for grades below secondary, guardian consent for the coach measuring weight/body fat and writing nutrition programs.