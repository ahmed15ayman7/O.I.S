# O.I.S.

نظام تصميم منصة مدارس أوليمبيك الدولية (O.I.S.). الألوان جاية من شعار المدرسة: الكحلي من الدرع، والذهبي من النسر والشريط، وأحمر الشعلة. النظام مبني بحيث كل لون token ليه قيمة فاتحة وقيمة غامقة، وبيتبدل لكل مدرسة من إعدادات الهوية (المنصة بتتباع لأكتر من مدرسة).

## المبادئ

- **عربي أولًا:** كل الواجهات من اليمين للشمال، والإنجليزي نسخة كاملة من الشمال لليمين بنفس المكونات.
- **الوضعين من أول يوم:** كل شاشة بتتراجع في الفاتح والغامق. ممنوع أي لون مكتوب مباشرة؛ استخدم الـ tokens.
- **هادي ومنظم:** الصفحات مليانة بيانات (جداول ودرجات وحضور)، فالألوان القوية قليلة ومقصودة.
- **الأحمر بيقول حاجة:** أحمر الشعلة للحاجات اللي محتاجة تتعمل أو تتشاف دلوقتي، ومش للزينة.

## الألوان

| الدور | Token | الاستخدام |
|---|---|---|
| الهوية | `primary` | الروابط، العنصر المختار، الرسوم، الأيقونات النشطة |
| الإجراء الأساسي | `action` / `on-action` | الزرار الأساسي: كحلي في الفاتح وذهبي في الغامق |
| الإجراء الثانوي | `primary-tint` + `primary` | الزرار الثانوي (خلفية خفيفة) |
| التمييز | `gold`، `gold-tint`، `gold-ink` | شارات الصف والترم والمتفوقين، حلقة التركيز، خط العنصر المفتوح في القائمة |
| العاجل | `flame`، `flame-tint`، `flame-ink` | الإشعارات، التنبيهات، غائب، الأخطاء، المؤشر المقلق، آخر قيمة في الرسم |
| الأسطح | `surface-page`، `surface-card`، `surface-sidebar` | الصفحة، الكروت، القائمة الجانبية الكحلي |
| الكلام | `ink`، `ink-muted` | الأساسي والثانوي |
| الحالات | `success`، `warning` (+ `-tint`) | حاضر/مدفوع، متأخر/قيد المراجعة |
| كود QR | `qr-ink`، `qr-eye`، `qr-bg` | نقط الكود والعيون (كحلي)، نص العيون وحلقة اللوجو (ذهبي)، الكارت الأبيض. ثابتين في الوضعين (`QrCode`) |

قواعد:

- `gold` ميتكتبش بيه كلام على `surface-card` في الفاتح (التباين ضعيف). للكلام الذهبي استخدم `gold-ink`، ولما `gold` يكون خلفية الكلام عليه `on-gold`.
- `flame` بيظهر في: نقطة وعدد الإشعارات، شريط التنبيهات، شارة غائب، رسائل الخطأ، رقم المؤشر لو فيه زيادة مقلقة، وآخر عمود في الرسم الأسبوعي. مش في الخلفيات الكبيرة ولا العناوين.
- القائمة الجانبية `surface-sidebar` كحلي في الوضعين، والعنصر المفتوح عليه خط ذهبي `gold` على جنبه وخلفية `sidebar-active`.
- لون واحد أساسي في الشاشة: زرار `action` واحد بس في كل منطقة، والباقي ثانوي.

## الخط

Tajawal للعربي والإنجليزي (Google Fonts، أوزان 400 و500 و700). الأرقام في الجداول بتتحاذى بـ `font-variant-numeric: tabular-nums` لما تبقى متاحة.

| الاستخدام | Style |
|---|---|
| ترحيب الرئيسية | `display` 32/40 |
| عنوان الصفحة | `h1` 24/32 |
| عنوان قسم | `h2` 20/28 |
| عنوان كارت | `h3` 16/24 |
| النص والجداول | `body` 14/22 |
| الموبايل (ولي الأمر والطالب) | `body-lg` 16/26 |
| الأزرار والحقول | `label` 13/18 |
| الشارات والتواريخ | `caption` 12/18 |
| أرقام المؤشرات | `number` 28/34 |

## المسافات والزوايا

مسافات على شبكة 4px: `space-1` 4 لحد `space-8` 32. الكروت حشوها `space-4` والمسافة بينها `space-4`. الزوايا: `radius-md` 8 للأزرار والحقول، `radius-lg` 12 للكروت، `radius-pill` للشارات. الظل `shadow-card` خفيف في الفاتح بس؛ في الغامق الحدود `border` تكفي.

## الأيقونات

مجموعة واحدة (106 أيقونة) بأسمائها في Assets ← Icons وفي مكوّن `Icons`، بنفس روح Tabler Icons: outline، 24×24، خط 1.75، مقاس 16–22px، وبتاخد لون الكلام اللي جنبها (`currentColor`). ممنوع أي مكوّن يرسم أيقوناته لوحده. أسماء الاتجاهات start/end (`chev-start`، `arrow-end`...) وبتتقلب مع اتجاه الصفحة. أيقونة جديدة بتتضاف في `tools/kit.py` وتتولّد هنا.

## الشعار

الشعار في مجموعة Logos. بيظهر كامل في صفحة الدخول والشهادات والكارت، وفي القائمة الجانبية بحجم صغير. ميتغيرش لونه ولا يتحط على خلفية بتقلل وضوحه.

## الصوت والكلام

عربي فصيح بسيط في الواجهة (مش عامية): «تسجيل الحضور»، «اعتماد الدرجات»، «عرض التفاصيل». الأزرار فعل في الأول. رسائل الخطأ بتقول إيه اللي حصل وتعمل إيه: «الملف أكبر من 10 ميجا. اختار ملف أصغر.»

## الاتجاه واللغة

- كل البوابات عربي (من اليمين للشمال) وإنجليزي. الافتراضي: ولي الأمر عربي، والباقي إنجليزي، وكل مستخدم يغير.
- في الكود: start/end بس (`ms-`، `pe-`، `inset-inline-*`، `border-inline-start`)، ممنوع left/right. الأسهم بتتقلب مع الاتجاه.
- الحقول اللي محتواها إنجليزي أو أرقام (إيميل، تليفون، رقم قومي) `dir="ltr"` حتى في الصفحة العربي.
- مفيش نص مكتوب جوه الكود: كله من ملفات الترجمة (next-intl) بالعربي والإنجليزي. الأرقام والتواريخ والفلوس بـ `Intl` حسب لغة المدرسة وعملتها.

## شكل الصفحات

- **بوابات الموظفين** (الإدارة، المعلم، المدرب): SideNav كحلي + TopBar + المحتوى. الرئيسية لوحة KpiCard حسب الدور، وكل كارت بيفتح تقريره.
- **كل لوحة تحكم** (شاشات الوحدات ولوحة المطوّرين) جوه نفس `SideNav`: قايمة البوابة حسب الدور (شؤون الطلاب، المنسق، المعلم، المالية، HR، الرياضة، العيادة، المكتبة، IT، المطوّرين)، والصفحة المفتوحة عليها الخط الذهبي، وبطاقة الإجراء المهم تحت. مفتوحة 264px من 1180px وأوسع، ومصغّرة 76px أضيق من كده، وزرار التصغير بيبدّل. القوايم في `PORTALS` والربط بالشاشات في `NAVMAP` جوه `tools/kit2.py`.
- **بوابة ولي الأمر والطالب**: موبايل أولًا (PWA)، BottomNav تحت، ChildCard لكل ابن، وخط `body-lg`.
- **القوايم**: DataTable بفلاتر محفوظة وتصدير وترقيم، وEmptyState لو فاضية.
- **الملفات الكبيرة** (طالب، موظف): Tabs.
- **التأكيد**: Dialog، و**النتيجة**: Toast. تنبيه عاجل واحد (Alert) في الصفحة بالكتير.
- الوحدات المقفولة للمدرسة بتختفي من القوايم خالص.

## الزجاج والأسطح
كل الأسطح ماشية على فكرة القايمة الجانبية: زجاج مغبّش، حواف مدورة كبيرة، وتقسيمة من جوه زي عناصر القايمة.

- **كل الأسطح زجاج:** الكروت، الرسوم، الجداول، الفورمات، والطبقات العايمة. الخلفية `glass` + `backdrop-filter: blur(var(--blur-md)) saturate(1.5)` + إطار `glass-border` + لمعة `glass-highlight` من فوق + `shadow-card`. القايمة الجانبية بس `glass-nav` (كحلي).
- **الحواف:** `radius-xl` (24px) لكل كارت ورسم ولوحة، `radius-lg` (20px) لكروت KPI الصغيرة، 14px للعناصر جوه الكارت (مربعات الأرقام، أزرار الاختبارات)، `radius-md` (10px) للأزرار والحقول، والشارات pill.
- **التقسيمة من جوه:** كل كارت بيبدأ بهيدر (عنوان + تفاصيل صغيرة أو أيقونة) وتحته خط `divider`، وبعدين المحتوى. الأقسام جوه الكارت بعنوان صغير `ink-muted` وفاصل `divider` بينها، والصفوف (جداول، قوايم) بينها `divider` والـ hover تظليل خفيف بحواف مدورة.
- **خلفية الصفحة:** `surface-page` سادة؛ من غير تدرجات أو صور ورا البيانات.
- **الظلال:** `shadow-card` ناعم وبعيد، `shadow-popover` للقوايم والتلميحات، `shadow-float` للّوحات العايمة الكبيرة.
- **بديل:** لو المتصفح مش بيدعم الـ blur، السطح بيبقى `surface-card` سادة (والقايمة `surface-sidebar`).
- **الأيقونات:** SVG خط 1.75 جوه الصفحة، مش خط أيقونات من CDN (صفحة نظام التصميم بتمنعه).

## الحركة والـ 3D

- الحركة للتوضيح بس: فتح القوايم والنوافذ، الرسايل، التنقل بين التابات، تحديث الأرقام. 150–250ms، وبالشفافية والتحريك (opacity/transform) بس.
- لو المستخدم مفعّل «تقليل الحركة»: من غير حركة أو fade بس.
- الـ 3D في الموقع العام وصفحة الدخول بس (مثلًا مجسم الشعار)، بيتحمّل متأخر وليه صورة بديلة. ممنوع في لوحات التحكم وشاشات البيانات. مكان مجسم الشعار محدد في `PublicHome` (صورة ثابتة دلوقتي).

## الإتاحة (WCAG AA)

كل حاجة بالكيبورد، وحلقة تركيز ذهبية `focus` ظاهرة، واسم لكل حقل، ورسايل الخطأ والـ Toast مقروءة للقارئ الآلي، والرسوم ليها بديل نصي، ومساحة لمس 44px على الموبايل، ومفيش معلومة باللون بس (الشارة فيها كلام دايمًا). التباين 4.5:1 في الوضعين.

## المكونات

192 مكوّن، كل واحد ليه معاينة (`preview.html`) بتشتغل في الفاتح والغامق وإرشادات (`README.md`).

- **الأساسيات:** Icons.
- **الصفحات:** StaffShell (صفحة الموظفين كاملة)، PortalShell (ولي الأمر والطالب على الموبايل)، LoginPage.
- **المستندات:** PdfTemplate (القالب الرسمي بالشعار وQR التحقق)، PdfCard (كارت بمعاينة الصفحة الأولى وعارض جوه النظام بشاشة كاملة).
- **الإجراءات:** Button.
- **الحالات:** Badge، Alert، Toast، Dialog، EmptyState، Skeleton، ErrorPage (403/404/500)، OfflineState، ApprovalRequest (طلب ← موافقة أو رفض)، StatusTimeline (المسار وسجل «مين عمل إيه ونيابة عن مين»)، LockedState، ConfidentialField، EmergencyBanner، Progress.
- **النماذج:** FormField، Checkbox، RadioGroup، Switch، Textarea، DatePicker، TimePicker، Combobox (بحث بالاقتراحات + اختيار متعدد)، FileUpload (10 ميجا)، OtpInput (التقديم و2FA)، Stepper، Rating، QuickEntry (فصل كامل على الموبايل، أوفلاين).
- **التنقل والطبقات:** SideNav، TopBar، Tabs، BottomNav، Breadcrumb، DropdownMenu، CommandPalette (Ctrl K)، Drawer، Tooltip، Popover، ContextSwitcher (الأبناء، الأدوار، اللغة)، NotificationPanel.
- **البيانات:** Charts (كل أنواع الرسوم وملاحظاتها في صفحة واحدة)، KpiCard، SparkKpi، DataTable، BarChart، TargetBars، WaveAreaChart، StreamChart، RingsChart، GaugeChart، DonutChart، FunnelBars، AttendanceHeatmap، ChildCard.
- **ألوان الرسوم:** `chart-1` (أزرق) ثم `chart-2` (ذهبي غامق) ثم `chart-3` (تيل) بالترتيب ده دايمًا، و`chart-other` لـ «أخرى» والمسارات. اتراجعوا بمدقق الألوان (عمى الألوان والتباين) في الفاتح والغامق. أكتر من 3 سلاسل تتجمع في «أخرى». أحمر الشعلة مش لون سلسلة: للقيمة اللي محتاجة تصرف بس.
- **الحضور:** QrScan (ورسالة الـ GPS المقفول)، AttendanceSheet (الحالات الخمسة)، WarningLetter، AbsenceRequest (إذن مسبق قبلها بـ 3 أيام أو عذر)، AttendanceLock (القفل آخر اليوم وطلبات التعديل)، ClassQrPrint (كود الفصل ونطاق 150 م)، StaffAttendance (البصمة وتصحيحها).
- **الأكاديمي:** TimetableBuilder (سحب + كشف التعارض)، AssignmentCard (وتمديد الموعد)، Gradebook، AcademicSetup (السنة والأرباع ونقل الطلاب)، TeacherAssignment (حد الحصص)، LessonPlan، CurriculumTracker، ClassroomVisit، DocumentReview (عارض سري بعلامة مائية)، GradeReview، ReportCardEditor، ImprovementPlan (المعرّض للخطر)، AdvisingSession، ExternalTests، ParentsDay، TeacherPD، MaterialsLibrary (Google Drive)، AssignmentEditor (Rubric)، SubmissionGrading، QualityStandards.
- **الامتحانات:** ExamPolicy (سلم الدرجات والنجاح)، ExamSchedule (كشف التعارض)، ExamSeating، InvigilatorPage (صفحة المراقب وواقعة الغش)، GradeEntryTracker، ResultsPublish (النشر وإعادة التصحيح).
- **القبول:** KanbanBoard (ونفسه للتوظيف)، ApplicantCard، ApplicationTracker، ApplicantFile (المستندات ومصدر التقديم)، AdmissionAssessment (الاختبار والمقابلة)، AdmissionDecision (القرار والانتظار والعربون)، ReenrollmentCampaign.
- **شؤون الطلاب:** StudentRecord (التابات حسب الدور)، EnrollmentWizard، GuardianLink (الطوارئ والاستلام)، BehaviorCase، WithdrawalClearance (إخلاء الطرف)، AdminDocuments (رمز التحقق)، CardPrintBatch، ActivitiesRecord، ResidenceList (متوقفة).
- **المالية:** Invoice (الأقساط وحالة الدفع)، Receipt، TransferReview («قيد المراجعة»)، CashClose، FeeStructure، InstallmentPlan (الخصومات والمنح)، RefundRequest، FamilyStatement (أعمار الديون)، ReminderSettings، CashierDesk.
- **التواصل:** ChatThread (علامة القراية)، AnnouncementComposer (الجمهور بالعدد)، ConsentForm (رحلة أو نشر)، AnnouncementsFeed (الرد للمعلم بس)، BroadcastLog (الوصول والقراءة)، EmergencyBroadcast (تعليق الدراسة).
- **الفعاليات:** EventEditor (اعتماد منسق العمليات)، TripManager (الموافقات والدفع ونسبة المرافقين)، EventRsvp.
- **الرياضة:** PlayerProfile، Bracket، LeagueTable، MatchCard (والتشكيلة)، TeamCard، JudgingForm، TrainingPlan، NutritionPlan (تحذير الحساسية)، SportsCatalog، TournamentSetup، SchoolTeams (A/B/C وسجل النقل)، TestBattery (الأدنى والمثالي)، FieldTestEntry (الملعب أوفلاين)، TalentPathway، SportsReports (Scorecard)، SportsGradeWeights، PeGradebook، InjuryReport (5 مراحل للرجوع).
- **العيادة:** ClinicVisit، SportsClearance، StudentFlags («موقوف عن الاختبارات» وغيرها)، HealthRecord، MedicalAccessLog، HealthUpdateReview.
- **الباص والمكتبة:** BusRoute («ركب / نزل»)، BookCard (الباركود)، RouteManager، BusScanMode (مشرف الباص)، LibraryCatalog، LoanDesk (المفقود على الحساب).
- **الموارد البشرية:** ContractAlerts (العقود وفترة التجربة)، EmployeeDirectory، OnboardingChecklist، LeaveRequest (الحصص المتأثرة والبدلاء)، ViolationCase، PayrollRun، Payslip، EmployeePortal، Compensation، PerformanceReview، GrievanceCase، PenaltyTable. التوظيف بـ KanbanBoard.
- **عام:** Calendar، QrCode (كود حقيقي بلوجو المدرسة وألوانها)، IdCard (CR80 والرقمي)، PhotoAlbum (موافقة النشر)، Avatar، DescriptionList، Accordion، IntegrationsSettings، BackupStatus.
- **الموقع العام:** PublicHome (الهيرو والأرقام والأخبار والتقديم)، NewsPage، PublicGallery (العامة والموافق على نشرها بس)، PublicResults (الإنجازات والأوائل واستعلام النتيجة بـ OTP).
- **لوحة المطوّرين:** DevSchools (المدارس والسيرفر والإصدار والاشتراك)، ModuleFlags (تشغيل وقفل الأقسام لكل مدرسة)، ProvisionWizard (مدرسة جديدة)، BrandingEditor (الهوية وفحص التباين)، SupportAccess (التذاكر والوصول المؤقت بإذن المدير)، ReleaseRollout (Staging ← تجريبية ← الباقي، والرجوع).
- **تطبيق الموبايل (PWA):** PwaHome (كارت لكل طفل ودعوة التثبيت على الشاشة الرئيسية)، PwaPatterns (إذن Web Push، الأوفلاين وطابور الإرسال، «فيه نسخة جديدة»، Bottom sheet). نفس الموقع بيتثبّت، ومفيش متاجر ولا Flutter.

**لسه:** نسخة SVG (vector) من الشعار للطباعة الكبيرة. الشعار الحالي PNG بخلفية شفافة وبيشتغل في الفاتح والغامق.

**المولّدات:** مكونات الـ MVP بتتولّد من `tools/gen_m1.py` لـ `gen_m5.py`، والمرحلة السادسة من `gen_m6.py`، وشاشات الوحدات من `gen_m7.py` لـ `gen_m9.py` (الأدوات المشتركة والأيقونات في `tools/kit.py`، وقطع الشاشات في `tools/kit2.py`)، والمراجعة بـ `node tools/check.mjs <مجلد> <أسماء المكونات>` اللي بيصوّر كل مكوّن فاتح وغامق ويطلّع أخطاء الصفحة، وبعدها `node tools/fit_heights.mjs <أسماء المكونات>` بيظبط ارتفاع الكارت على المحتوى.

## قايمة المراجعة لأي شاشة

1. tokens بس، مفيش ألوان مكتوبة؟
2. اتراجعت فاتح وغامق، عربي وإنجليزي؟
3. كل النصوص في ملفات الترجمة؟
4. أحمر الشعلة للعاجل بس؟
5. زرار أساسي واحد في كل منطقة؟
6. كيبورد، تركيز، أسماء الحقول، تقليل الحركة؟
7. شكل الموبايل لشاشات ولي الأمر والطالب؟


---

## Consuming this system (generated — do not edit)

Every path named below is under `project/` in this design system: read `project/api/tokens.md`, not `api/tokens.md`.

26 components are documented without a runnable `components/bundle.js`: read each component’s card, and its README where it has one (`components/<Comp>/README.md`), and build to those guidelines. Tokens: the values are on `api/tokens.md`; a Slides deck or Design canvas also takes `tokens.json` by file path. On a Design canvas, also copy `tokens.css` to `project/ds/<folder>/tokens.css` in the call that installs this system, and link it in each artboard that uses this system, right after the `support.js` line and before the system’s other stylesheets: `<link rel="stylesheet" href="ds/<folder>/tokens.css">` (with one `../` in front for each folder the artboard is in).

**Read, per thing:** a component’s props, parts and examples: `api/components/<Comp>.md`; token values: `api/tokens.md`; stored assets and their paths: `api/assets/<Group>.md`. After this README, fetch the cards and fonts you need in ONE message as parallel calls — none depends on another.

**Two rules.** Before you use a thing — a component, a token group, an icon, an asset — read its card from the index below; a value you did not read from a card is a guess. `tokens.json`, `manifest.json` and `design-system.json` are sources for tools: hand them over. `components/<Comp>/README.md` and `assets/<Group>/README.md` are the long-form second read a card links to; `SKILL.md` and `artifact-type/` beside them are authoring guidance, not needed to consume the system.

## Index (generated — do not edit)

**Tokens**

- `api/tokens.md` — Every token: surface, text, fill, border, chart, palette, type, spacing, radius, shadow. (11.7k)

**Icons and assets**

- `api/assets/Logos.md` — 1 file, by asset id. (0.8k)

**Components** (`api/components/<Comp>.md`, 26)

- **الحالات**: `Alert` — شريط تنبيه فوق محتوى الصفحة لحاجة محتاجة تتشاف أو تتعمل · `Badge` — شارة صغيرة لحالة أو تصنيف، خلفية -tint وكلام من نفس العائلة · `Dialog` — نافذة للتأكيد أو لإدخال قصير من غير ما المستخدم يسيب الصفحة · `EmptyState` — بدل الجدول أو القايمة الفاضية: دعوة لأول خطوة مش اعتذار · `Toast` — رسالة قصيرة بعد إجراء، بتختفي لوحدها بعد 5 ثواني (الخطأ يفضل لحد ما يتقفل)
- **البيانات**: `AttendanceHeatmap` — خريطة أيام (أعمدة = أسابيع، صفوف = أيام الدراسة من الأحد للخميس)، ولون كل خانة على قد نسبة الحضور. بتبيّن الأنماط اللي الخط مش بيبيّنها: الخميس أضعف، يوم بعينه… · `BarChart` — رسم أعمدة بسيط (Recharts) للمؤشرات زي الحضور والتحصيل · `ChildCard` — كارت لكل ابن في الصفحة الرئيسية لولي الأمر، والضغط عليه بيفتح تفاصيله · `DataTable` — الجدول الأساسي لكل قوايم النظام (طلاب، حضور، مدفوعات) · `DonutChart` — دونات بفواصل صغيرة بين الأجزاء، والإجمالي في النص. للتوزيع لما الأجزاء 2–4 بس: مصادر الإيرادات، الطلاب حسب المرحلة، طرق الدفع · `FunnelBars` — قمع مراحل أفقي: كل مرحلة عمود أقصر من اللي قبلها، والنسبة اللي خرجت بين كل مرحلتين مكتوبة. لمسار القبول، ومسار اكتشاف المواهب (اختبار → لجنة → منتخب)، وأي work… · `GaugeChart` — نص دايرة لنسبة واحدة ليها مستهدف: تحصيل الرسوم، تقدّم المنهج، نسبة النجاح. لو مفيش مستهدف استخدم KpiCard بدلها · `KpiCard` — كارت مؤشر في لوحة الدور: اسم، رقم، وسطر سياق · `RingsChart` — حلقات متداخلة، كل حلقة نسبة من 100%، والإجمالي في النص. مناسبة لـ 2–3 نسب بتتقارن ببعض: الحضور حسب المرحلة، تسليم الواجبات حسب الصف، تقدّم المنهج · `SparkKpi` — كارت KPI فيه رقم كبير وتحته أعمدة كبسولة صغيرة لآخر 12 أسبوع. نسخة أغنى من KpiCard لما الاتجاه مهم زي الرقم: زيارات العيادة، الحصص في معادها، المخالفات · `StreamChart` — رسم مرآة: سلسلة فوق الخط وسلسلة تحته على نفس محور الوقت، وكل واحدة بطبقتين. لحاجتين عكس بعض على مدار اليوم: دخول وخروج البوابة، طلبات اتفتحت واتقفلت، ركوب ونزو… · `TargetBars` — أعمدة شهرية بمسار رمادي خلف كل عمود، والشهر الحالي هو اللي باللون الكامل، وخط المستهدف متقطع. للأرقام اللي بتتراكم على السنة: التحصيل، الطلبات الجديدة، ساعات ا… · `WaveAreaChart` — منحنى ناعم (متموج) بمساحة تحته، للاتجاهات عبر الوقت: الحضور الشهري، التحصيل، متوسط الدرجات. ده الشكل الأساسي للرسوم في البوابات بدل الـ 3D
- **التنقل**: `BottomNav` — التنقل السفلي في بوابة ولي الأمر والطالب على الموبايل (PWA) · `SideNav` — القائمة الجانبية لبوابات الإدارة والمعلم، كحلي في الوضعين · `Tabs` — تابات لتقسيم صفحة كبيرة زي ملف الطالب أو الموظف · `TopBar` — الشريط العلوي في بوابات الموظفين فوق المحتوى وجنب القائمة الجانبية
- **الإجراءات**: `Button` — الأزرار: أساسي واحد في كل منطقة، والباقي ثانوي أو بدون خلفية
- **النماذج**: `FormField` — حقل إدخال باسمه ومساعدته ورسالة الخطأ
- **الرياضة**: `PlayerProfile` — بروفايل الطالب الرياضي في بوابة المدرب (وبنسخة للقراءة في بوابة الطالب وولي الأمر). كل المدربين يشوفوه، ومدرب الطالب في اللعبة ومدرب فريقه يعدّلوا (26.28)
- **الموقع العام**: `Showcase3D` — Showcase3D
