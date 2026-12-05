# بروتوتايب O.I.S. · O.I.S. prototype

اللوحات التفاعلية اللي اتعملت للمنصة، بالعربي (RTL) والإنجليزي، على الـ design system (`docs/design-system/`). البيانات كلها تجريبية.
The interactive boards built for the platform, in Arabic (RTL) and English, on the design system. All data is sample data.

- النسخة الحية · Live prototype: https://claude.ai/artifact/GSmpHboykdJw8gTPxc2bSo
- `boards/*.dc.html`: كل لوحة ملف لوحده (HTML + منطق التفاعل) · one file per board.
- `boards/canvas.json`: ترتيب اللوحات على الكانفاس · board layout on the canvas.

الملفات دي مرجع للتصميم والسلوك، مش كود الإنتاج. المتطلبات مصدرها `docs/scope/`.
These files are a design and behavior reference, not production code. Requirements live in `docs/scope/`.

| الملف · File | اللوحة · Board | المقاس · Size |
|---|---|---|
| `Main.dc.html` | لوحة الطالب | 1440×1640 |
| `Teacher.dc.html` | لوحة المعلم | 1440×1600 |
| `StudentApp.dc.html` | تطبيق الطالب | 390×844 |
| `ParentApp.dc.html` | تطبيق ولي الأمر | 390×844 |
| `TeacherApp.dc.html` | تطبيق المعلم | 390×844 |
| `ParentWeb.dc.html` | بوابة ولي الأمر (ديسكتوب) | 1440×1500 |
| `KidDash.dc.html` | لوحة الطالب الصغير (1–6) | 1180×1100 |
| `CoachDash.dc.html` | لوحة المدرب | 1440×1600 |
| `CoachApp.dc.html` | تطبيق المدرب | 390×844 |
| `PublicCV.dc.html` | الصفحة العامة للطالب (CV) | 1440×1500 |
| `Certificate.dc.html` | الشهادات والتحقق بالـ QR | 1440×1100 |
| `Coord.dc.html` | لوحة المنسق الأكاديمي العام | 1440×1100 |
| `DevReview.dc.html` | مراجعة المطور قبل النشر | 1440×1100 |
| `Login.dc.html` | تسجيل الدخول | 1440×1000 |
| `Admission.dc.html` | اختبارات القبول · حساب المتقدم | 1440×1100 |
