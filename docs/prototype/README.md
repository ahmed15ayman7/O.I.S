# بروتوتايب O.I.S. · O.I.S. prototype

اللوحات التفاعلية اللي اتعملت للمنصة، بالعربي (RTL) والإنجليزي، على الـ design system (`docs/design-system/`). البيانات كلها تجريبية.
The interactive boards built for the platform, in Arabic (RTL) and English, on the design system. All data is sample data.

- النسخة الحية · Live prototype: https://claude.ai/artifact/GSmpHboykdJw8gTPxc2bSo
- `boards/*.dc.html`: كل لوحة ملف لوحده (HTML + منطق التفاعل) · one file per board.
- `boards/canvas.json`: ترتيب اللوحات على الكانفاس · board layout on the canvas.
- `boards/ds/ois/tokens.json`: ألوان ومقاسات الـ design system اللي اللوحات بتستخدمها · design tokens used by the boards.

الملفات هنا نسخة مطابقة للنسخة الحية (نفس الـ sha256) · Files here are byte-identical to the live prototype.

## الصور · Images

اللوحات بتعرض صورها بروابط `/_blob/...` من الكانفاس الأصلي، والروابط دي مش هتشتغل في كانفاس تاني. الصور نفسها موجودة في `boards/img/`، والملف `boards/img/blob-map.json` بيوضح كل رابط بيقابل أنهي صورة. في الكانفاس الجديد ارفعي الصور تاني، وبدّلي كل رابط بالرابط الجديد بتاعه.
Boards load images from `/_blob/...` links of the original canvas, which won't work in another canvas. The images are in `boards/img/`, and `boards/img/blob-map.json` maps each link to its file: re-upload them in the new canvas and swap each link for the new one.

## فتحها في حساب تاني للتعديل · Opening it in another account to edit

1. افتحي Claude من الحساب التاني، في Claude Code أو claude.ai، والريبو ده متوصّل.
2. اطلبي: «اعمل artifact كانفاس ديزاين جديد من الملفات اللي في `docs/prototype/boards/`، وكل ملف يتنشر بنفس مساره تحت `project/` (مثلًا `project/Main.dc.html` و`project/canvas.json` و`project/ds/ois/tokens.json`)».
3. بعد كده أي تعديل بيتعمل على النسخة الجديدة، ولو عايزة الريبو يتحدّث اطلبي إن الملفات المعدّلة ترجع هنا.

1. Open Claude in the other account (Claude Code or claude.ai) with this repository connected.
2. Ask it to create a new design-canvas artifact from `docs/prototype/boards/`, publishing each file under `project/` with the same relative path.
3. Edit that copy; copy changed files back here to keep the repository current.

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
