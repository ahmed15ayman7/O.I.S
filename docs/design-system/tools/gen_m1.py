"""MVP 1: page shells, icons, PDF template, page states."""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import page, w, ic, ICONS, ICON_GROUPS, ROOT, qr, CREST

# ---------------------------------------------------------------- StaffShell
nav_items = [('home', 'الرئيسية', True), ('users', 'الطلاب', False), ('calendar-check', 'الحضور', False),
             ('book', 'الأكاديمي', False), ('wallet', 'المالية', False), ('message', 'التواصل', False), ('settings', 'الإعدادات', False)]
w('StaffShell', page('الصفحات', 560, 'صفحة الموظفين كاملة: قايمة جانبية + شريط علوي + المحتوى', '''
.frame{display:grid;grid-template-columns:200px 1fr;gap:16px;min-height:520px;padding:16px;border-radius:var(--radius-xl);border:1px solid var(--glass-border);background:var(--surface-page)}
.nav{border-radius:24px;padding:14px 10px;display:flex;flex-direction:column;gap:2px;color:var(--ink-sidebar-muted);background:color-mix(in oklab,var(--surface-sidebar) 80%,transparent);backdrop-filter:blur(28px) saturate(1.5);-webkit-backdrop-filter:blur(28px) saturate(1.5);box-shadow:0 24px 60px -20px rgba(7,14,32,.55)}
.brand{display:flex;align-items:center;gap:10px;padding:2px 6px 14px;margin-bottom:8px;border-bottom:1px solid color-mix(in oklab,var(--ink-sidebar) 10%,transparent);color:var(--ink-sidebar);font:700 14px var(--font-sans)}
.brand img{width:34px;height:34px;object-fit:contain;border-radius:10px;background:var(--surface-card);padding:2px}
.ni{display:flex;align-items:center;gap:10px;height:40px;padding:0 10px;border-radius:12px;font-size:13px;position:relative}
.ni.on{background:var(--sidebar-active);color:var(--ink-sidebar)}.ni.on::before{content:"";position:absolute;inset-inline-start:0;top:10px;bottom:10px;width:3px;border-radius:3px;background:var(--gold)}
.main{display:flex;flex-direction:column;gap:14px;min-width:0}
.top{display:flex;align-items:center;gap:10px;border-radius:var(--radius-xl);padding:8px 10px 8px 14px}
.srch{flex:1;max-width:300px;display:flex;align-items:center;gap:8px;height:38px;border-radius:999px;padding:0 14px;font-size:12px;color:var(--ink-muted);background:color-mix(in oklab,var(--surface-card) 70%,transparent);border:1px solid var(--glass-border)}
.srch kbd{margin-inline-start:auto;font:500 11px var(--font-sans);border:1px solid var(--border);border-radius:6px;padding:0 6px;direction:ltr}
.circ{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;position:relative;background:color-mix(in oklab,var(--surface-card) 70%,transparent);border:1px solid var(--glass-border)}
.circ .dot{position:absolute;top:8px;inset-inline-end:9px;width:8px;height:8px;border-radius:50%;background:var(--flame);box-shadow:0 0 0 2px var(--surface-card)}
.sp{flex:1}
.crumb{font-size:12px;color:var(--ink-muted);display:flex;gap:6px;align-items:center}.crumb svg{width:14px;height:14px}
.ph{display:flex;align-items:end;gap:12px}.ph h1{margin:0;font:700 24px/32px var(--font-sans)}
.k{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.kc{border-radius:var(--radius-lg);padding:14px}.kc span{font-size:12px;color:var(--ink-muted)}.kc b{display:block;font:700 24px/30px var(--font-sans);font-variant-numeric:tabular-nums;margin-top:4px}
.kc b.bad{color:var(--flame-ink)}
.tb{border-radius:var(--radius-xl);padding:14px 16px}
.tr{display:grid;grid-template-columns:2fr 1fr 1fr;padding:9px 4px;border-bottom:1px solid var(--divider);font-size:13px;align-items:center}.tr:last-child{border:0}.tr.h{color:var(--ink-muted);font-size:12px}
.zone{position:absolute;font:500 11px var(--font-sans);color:var(--primary);background:var(--primary-tint);padding:1px 8px;border-radius:999px}
''', '<div class="stage"><div class="frame"><nav class="nav" aria-label="القايمة الرئيسية">'
 f'<div class="brand"><img src="{CREST}" alt="">أوليمبيك الدولية</div>'
 + ''.join(f'<a class="ni{" on" if on else ""}"{" aria-current=page" if on else ""}>{ic(i)}{t}</a>' for i, t, on in nav_items)
 + '</nav><div class="main"><header class="top glass">'
 f'<div class="srch">{ic("search")}ابحث عن طالب أو موظف<kbd>Ctrl K</kbd></div><span class="sp"></span>'
 f'<span class="circ" aria-label="الإشعارات، فيه جديد">{ic("bell")}<i class="dot"></i></span><span class="av g">م ع</span></header>'
 f'<div><div class="crumb">الرئيسية{ic("chev-end")}الحضور</div><div class="ph"><h1>حضور اليوم</h1><span class="sp"></span><button class="b s sm">{ic("download")}تصدير</button><button class="b p sm">{ic("calendar-check")}تسجيل الحضور</button></div></div>'
 '<div class="k"><div class="kc glass"><span>حاضر</span><b>1,184</b></div><div class="kc glass"><span>متأخر</span><b>37</b></div><div class="kc glass"><span>غائب من غير عذر</span><b class="bad">22</b></div></div>'
 '<div class="tb glass"><div class="tr h"><span>الفصل</span><span>النسبة</span><span>الحالة</span></div>'
 '<div class="tr"><span>10/أ</span><span class="num">96%</span><span><span class="bd ok">مكتمل</span></span></div>'
 '<div class="tr"><span>8/ب</span><span class="num">89%</span><span><span class="bd wr">ناقص 3</span></span></div>'
 '<div class="tr"><span>KG2/ج</span><span class="num">—</span><span><span class="bd fl">مش متسجل</span></span></div></div>'
 '</div></div></div>', ''),
'''
# StaffShell
الهيكل الكامل لأي صفحة في بوابات الموظفين (الإدارة، المعلم، المدرب، المالية، العيادة...).

- **العمودين:** `SideNav` (عرض 264px، أو 76px مصغرة) + منطقة المحتوى. بينهم 16px، والصفحة `surface-page` سادة.
- **المحتوى من فوق لتحت:** `TopBar` عايم ← `Breadcrumb` ← عنوان الصفحة `h1` وفي نهاية نفس السطر الإجراءات (ثانوي ثم أساسي واحد) ← المحتوى (KPI ثم جداول أو تابات).
- أقصى عرض للمحتوى 1440px، والمسافات بين البلوكات `space-4`.
- **الموبايل والتابلت (< 1024px):** القايمة الجانبية بتستخبى وبتفتح كـ `Drawer` من زرار القايمة في `TopBar`.
- `EmergencyBanner` (لو موجود) فوق الـ TopBar على عرض الصفحة كلها. `Alert` واحد بالكتير جوه المحتوى.
- الوحدات المقفولة للمدرسة مش بتظهر في القايمة خالص؛ والعناصر حسب صلاحيات الدور.
- **الاتجاه:** القايمة في البداية (يمين في العربي، شمال في الإنجليزي) بـ grid منطقي، مش `left/right`.
- لما الصفحة تتسكرول: الـ TopBar ثابت والمحتوى بيعدي تحته مغبّش.
''')

# ---------------------------------------------------------------- PortalShell
w('PortalShell', page('الصفحات', 700, 'بوابة ولي الأمر والطالب على الموبايل (PWA)', '''
.ph{width:375px;margin:auto;min-height:660px;border-radius:36px;border:1px solid var(--glass-border);background:var(--surface-page);position:relative;overflow:hidden;padding:18px 16px 96px;font-size:16px;line-height:26px}
.hdr{display:flex;align-items:center;gap:10px;margin-bottom:14px}.hdr .t small{display:block;font-size:13px;color:var(--ink-muted);line-height:18px}.hdr .t b{font:700 20px/28px var(--font-sans)}
.circ{width:44px;height:44px;border-radius:50%;display:grid;place-items:center;position:relative;margin-inline-start:auto;border:1px solid var(--glass-border);background:var(--glass)}
.circ .dot{position:absolute;top:10px;inset-inline-end:11px;width:8px;height:8px;border-radius:50%;background:var(--flame);box-shadow:0 0 0 2px var(--surface-card)}
.kids{display:flex;gap:8px;margin-bottom:14px}.kid{display:flex;align-items:center;gap:8px;height:44px;padding:0 14px 0 6px;padding-inline:6px 14px;border-radius:999px;border:1px solid var(--glass-border);font:500 14px var(--font-sans);background:var(--glass)}
.kid .av{width:32px;height:32px;font-size:12px}.kid.on{background:var(--primary-tint);color:var(--primary);border-color:transparent}
.cc{border-radius:var(--radius-xl);padding:16px;margin-bottom:12px}
.stat{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;text-align:center}.stat div{border-radius:14px;padding:10px 4px;background:color-mix(in oklab,var(--surface-card) 60%,transparent)}.stat b{display:block;font:700 20px/26px var(--font-sans)}.stat span{font-size:12px;color:var(--ink-muted)}
.li{display:flex;align-items:center;gap:12px;min-height:56px;border-bottom:1px solid var(--divider)}.li:last-child{border:0}.li .ico{width:22px;height:22px;color:var(--primary)}.li .x{flex:1}.li small{display:block;font-size:13px;color:var(--ink-muted);line-height:18px}
.bn{position:absolute;inset-inline:12px;bottom:12px;border-radius:var(--radius-xl);display:flex;justify-content:space-around;padding:6px}
.it{display:flex;flex-direction:column;align-items:center;gap:2px;min-width:58px;min-height:52px;justify-content:center;font:500 11px/14px var(--font-sans);color:var(--ink-muted);border-radius:18px}.it svg{width:22px;height:22px}.it.on{color:var(--primary);background:color-mix(in oklab,var(--primary-tint) 85%,transparent)}
''', '<div class="stage"><div class="ph">'
 f'<div class="hdr"><div class="t"><small>صباح الخير</small><b>أ. أحمد</b></div><span class="circ" aria-label="الإشعارات، فيه جديد">{ic("bell")}<i class="dot"></i></span></div>'
 '<div class="kids" role="tablist" aria-label="الأبناء"><button class="kid on" role="tab" aria-selected="true"><span class="av g">ي</span>يوسف</button><button class="kid" role="tab" aria-selected="false"><span class="av">م</span>مريم</button></div>'
 '<div class="cc glass"><div class="hd"><b>يوسف — 10/أ</b><span class="end bd ok">حاضر النهارده</span></div>'
 '<div class="stat"><div><b class="num">96%</b><span>الحضور</span></div><div><b class="num">3.6</b><span>المعدل</span></div><div><b class="num">2</b><span>واجبات</span></div></div></div>'
 f'<div class="cc glass"><div class="li">{ic("book")}<div class="x">واجب الرياضيات<small>التسليم بكرة 8 م</small></div><span class="bd wr">مستني</span></div>'
 f'<div class="li">{ic("wallet")}<div class="x">القسط التاني<small>12,500 ج.م — قبل 15 ديسمبر</small></div><span class="bd pr">قريب</span></div>'
 f'<div class="li">{ic("bus")}<div class="x">الباص 4<small>ركب 6:52 ص</small></div></div></div>'
 '<nav class="bn glass" aria-label="التنقل">'
 + ''.join(f'<a class="it{" on" if j == 0 else ""}">{ic(i)}{t}</a>' for j, (i, t) in enumerate([('home', 'الرئيسية'), ('calendar-check', 'الحضور'), ('book', 'الدرجات'), ('wallet', 'المالية'), ('message', 'الرسايل')]))
 + '</nav></div></div>'),
'''
# PortalShell
هيكل بوابة ولي الأمر والطالب: موبايل أولًا (PWA)، وعلى الكمبيوتر نفس العمود في النص بعرض أقصى 640px.

- **من فوق:** تحية + اسم المستخدم، وجرس الإشعارات (نقطة `flame`). مفيش SideNav.
- **مبدّل الأبناء** (لولي الأمر بس): chips فيها صورة واسم، المختار `primary-tint`. التفاصيل في `ContextSwitcher`.
- **المحتوى:** `ChildCard` للابن المختار ثم قايمة «المطلوب منك» (واجبات، أقساط، موافقات) كل صف 56px على الأقل.
- `BottomNav` عايم تحت، 5 عناصر بالكتير، وبعيد عن شريط الآيفون (`env(safe-area-inset-bottom)`).
- خط `body-lg` (16/26)، ومساحة اللمس 44px على الأقل.
- الافتراضي عربي (RTL)، والطالب ممكن يغيّر للإنجليزي.
- لو النت قطع: `OfflineState` فوق المحتوى، والبيانات اللي اتشافت قبل كده تفضل ظاهرة.
''')

# ---------------------------------------------------------------- LoginPage
w('LoginPage', page('الصفحات', 560, 'صفحة الدخول: الشعار + الفورم + التحقق بخطوتين', '''
.lg{display:grid;grid-template-columns:1fr 1.1fr;min-height:520px;border-radius:var(--radius-xl);overflow:hidden;border:1px solid var(--glass-border)}
.art{background:var(--surface-sidebar);color:var(--ink-sidebar);padding:28px;display:flex;flex-direction:column;justify-content:space-between;position:relative;isolation:isolate}
.art::after{content:"";position:absolute;inset:auto -60px -80px auto;width:280px;height:280px;border-radius:50%;background:var(--gold);opacity:.14;z-index:-1}
.art img{width:120px;height:120px;object-fit:contain;background:var(--surface-card);border-radius:28px;padding:8px;box-shadow:0 20px 50px -20px rgba(0,0,0,.5)}
.art h2{margin:18px 0 6px;font:700 24px/32px var(--font-sans)}.art p{margin:0;color:var(--ink-sidebar-muted);font-size:14px}
.art small{color:var(--ink-sidebar-muted);font-size:12px}
.fm{background:var(--surface-page);padding:28px 32px;display:flex;flex-direction:column;gap:14px;justify-content:center}
.fm h1{margin:0;font:700 24px/32px var(--font-sans)}.fm .sub{margin:-8px 0 4px;color:var(--ink-muted);font-size:14px}
.top{display:flex;justify-content:flex-end}.lang{height:34px;display:inline-flex;align-items:center;gap:6px;font:500 12px var(--font-sans);color:var(--primary);background:var(--primary-tint);border-radius:999px;padding:0 12px}.lang svg{width:16px;height:16px}
.pw{position:relative}.pw .eye{position:absolute;inset-inline-end:6px;top:6px;width:32px;height:32px;border:0;border-radius:8px;background:transparent;color:var(--ink-muted);display:grid;place-items:center}
.line{display:flex;align-items:center;justify-content:space-between;font-size:13px}.line a{color:var(--primary)}
.ck{display:inline-flex;align-items:center;gap:8px}.ck i{width:18px;height:18px;border-radius:6px;background:var(--action);color:var(--on-action);display:grid;place-items:center}.ck i svg{width:14px;height:14px;stroke-width:2.5}
.or{display:flex;align-items:center;gap:10px;color:var(--ink-muted);font-size:12px}.or::before,.or::after{content:"";flex:1;height:1px;background:var(--divider)}
.b.w{width:100%}
''', '<div class="stage"><div class="lg">'
 f'<div class="art"><div><img src="{CREST}" alt="شعار مدارس أوليمبيك الدولية"><h2>مدارس أوليمبيك الدولية</h2><p>منصة المدرسة: الحضور، الدرجات، المالية، والتواصل في مكان واحد.</p></div><small>© 2026 O.I.S.</small></div>'
 f'<form class="fm" onsubmit="return false"><div class="top"><span class="lang">{ic("globe")}English</span></div><h1>تسجيل الدخول</h1><p class="sub">ادخل بالإيميل أو رقم الموبايل المسجل في المدرسة.</p>'
 '<div><label class="l" for="u">الإيميل أو رقم الموبايل</label><input id="u" class="i" dir="ltr" autocomplete="username" value="parent@ois.edu.eg"></div>'
 f'<div><label class="l" for="p">كلمة السر</label><div class="pw"><input id="p" class="i" type="password" dir="ltr" autocomplete="current-password" value="........"><button class="eye" type="button" aria-label="إظهار كلمة السر">{ic("eye")}</button></div></div>'
 f'<div class="line"><span class="ck"><i>{ic("tick")}</i>افتكرني على الجهاز ده</span><a href="#">نسيت كلمة السر؟</a></div>'
 f'<button class="b p w">تسجيل الدخول</button><div class="or">أو</div><button class="b s w" type="button">{ic("file-text")}تقديم طلب التحاق من غير حساب</button>'
 '</form></div></div>'),
'''
# LoginPage
صفحة دخول واحدة لكل البوابات؛ النظام بيوجّه المستخدم لبوابته حسب دوره بعد الدخول.

- **نصين:** لوحة الهوية (`surface-sidebar` كحلي في الوضعين + الشعار كامل على خلفية فاتحة + اسم المدرسة) والفورم على `surface-page`. على الموبايل اللوحة بتبقى هيدر صغير فوق الفورم.
- الحقول: الإيميل أو الموبايل (`dir="ltr"`)، كلمة السر بزرار إظهار، «افتكرني»، «نسيت كلمة السر».
- زرار أساسي واحد «تسجيل الدخول»، وتحته ثانوي «تقديم طلب التحاق من غير حساب» (بيفتح التقديم بـ `OtpInput`).
- **التحقق بخطوتين:** إجباري للموظفين. بعد كلمة السر نفس الكارت بيتحول لخطوة `OtpInput` (6 أرقام) مع «ابعت الكود تاني» بعد 60 ثانية.
- **الأخطاء:** رسالة واحدة عامة «البيانات مش صح» (من غير ما نقول أنهي حقل)، وبعد 5 محاولات قفل مؤقت مع الوقت المتبقي.
- مبدّل اللغة فوق. الشعار والألوان من إعدادات هوية كل مدرسة (white-label).
- الـ 3D (مجسم الشعار) مسموح هنا بس: بيتحمّل متأخر، وليه صورة ثابتة، وبيتقفل مع «تقليل الحركة».
''')

# ---------------------------------------------------------------- Icons (preview + assets/Icons)
icons_dir = os.path.join(ROOT, 'assets', 'Icons')
os.makedirs(icons_dir, exist_ok=True)
all_names = [n for _, ns in ICON_GROUPS for n in ns]
assert len(all_names) == len(set(all_names)), 'duplicate icon in groups'
for n in all_names:
    open(os.path.join(icons_dir, f'{n}.svg'), 'w').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#0F1B3D" '
        f'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">{ICONS[n]}</svg>\n')
open(os.path.join(icons_dir, 'README.md'), 'w').write(f'''# Icons
مجموعة الأيقونات الواحدة للمنصة كلها ({len(all_names)} أيقونة). كل ملف اسمه هو اسم الأيقونة اللي بيتكتب في الكود (`<Icon name="calendar-check" />`).

- 24×24، outline، خط 1.75، أطراف مدورة. بنفس روح Tabler Icons، ولو احتجنا أيقونة مش موجودة ناخدها من Tabler بنفس الخط ونضيفها هنا باسم ثابت.
- الملفات هنا مرسومة بلون `ink` الفاتح (#0F1B3D) للعرض بس. في الكود الأيقونة بتاخد `currentColor`، يعني لون الكلام اللي جنبها؛ ممنوع لون ثابت.
- المقاسات: 16 جوه الشارات والجداول، 18 في الأزرار، 20 في القايمة الجانبية، 22 في BottomNav.
- **بتتقلب مع الاتجاه:** `chev-start`، `chev-end`، `arrow-start`، `arrow-end`، `send`، `logout`. الاسم معناه البداية والنهاية (start/end) مش يمين وشمال.
- الأيقونة لوحدها (من غير كلام) لازم `aria-label` على الزرار، والأيقونة جنب كلام `aria-hidden`.

## المجموعات
''' + '\n'.join(f'- **{g}:** ' + '، '.join(f'`{n}`' for n in ns) for g, ns in ICON_GROUPS) + '\n')

w('Icons', page('الأساسيات', 900, f'{len(all_names)} أيقونة بأسمائها — نفس الملفات في Assets ← Icons', '''
.gp{margin-bottom:14px}.gp h3{margin:0 0 8px;font:700 13px var(--font-sans);color:var(--ink-muted)}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(96px,1fr));gap:8px}
.t{display:flex;flex-direction:column;align-items:center;gap:6px;padding:12px 4px 8px;border-radius:14px;border:1px solid var(--glass-border);background:var(--glass);font:400 11px var(--font-sans);color:var(--ink-muted);direction:ltr}
.t svg{width:22px;height:22px;color:var(--ink)}
.t.fl svg{color:var(--primary)}
''', '<div class="stage">' + ''.join(
    f'<div class="gp"><h3>{g}</h3><div class="g">' + ''.join(
        f'<div class="t{" fl" if "اتجاهات" in g else ""}" title="{n}">{ic(n)}{n}</div>' for n in ns) + '</div></div>'
    for g, ns in ICON_GROUPS) + '</div>'),
f'''
# Icons
كتالوج الأيقونات: {len(all_names)} أيقونة بأسمائها، مقسومة مجموعات. نفس الملفات SVG في Assets ← Icons.

- مكوّن واحد في الكود `<Icon name="..." size={{16|18|20|22}} />` بياخد `currentColor`. ممنوع أي مكوّن يرسم أيقوناته لوحده.
- أسماء الاتجاهات start/end، وبتتقلب تلقائي في الإنجليزي (`[dir=ltr] .flip{{transform:scaleX(-1)}}`)؛ الأيقونات الزرقا في الكتالوج هي اللي بتتقلب.
- أيقونة لوحدها في زرار = `aria-label`. أيقونة جنب كلام = `aria-hidden="true"`.
- أيقونة جديدة: نفس الخط 1.75 والـ 24×24، تتضاف في `tools/kit.py` (ICONS + ICON_GROUPS) وتتولّد هنا وفي Assets.
''')

# ---------------------------------------------------------------- PdfTemplate
w('PdfTemplate', page('المستندات', 820, 'القالب الرسمي: الشعار، رقم المستند، الجدول، QR للتحقق، الختم', '''
.wrap{display:grid;grid-template-columns:1fr 200px;gap:16px;align-items:start}
.a4{aspect-ratio:1/1.414;background:var(--surface-card);color:var(--ink);border-radius:6px;box-shadow:var(--shadow-float);padding:28px 30px;display:flex;flex-direction:column;font-size:12px;line-height:18px;position:relative;overflow:hidden}
.a4::before{content:"";position:absolute;inset:0;background:url(CREST) center 55%/48% no-repeat;opacity:.05;pointer-events:none}
.top{display:flex;align-items:center;gap:12px;padding-bottom:12px;border-bottom:2px solid var(--primary)}
.top img{width:54px;height:54px;object-fit:contain}.top .n b{display:block;font:700 15px/22px var(--font-sans);color:var(--primary)}.top .n span{font-size:11px;color:var(--ink-muted);direction:ltr;display:block;text-align:start}
.top .doc{margin-inline-start:auto;text-align:end}.top .doc b{display:block;font:700 16px/24px var(--font-sans)}.top .doc span{font-size:11px;color:var(--ink-muted)}
.meta{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:14px 0}.meta div{border:1px solid var(--border);border-radius:8px;padding:6px 10px}.meta small{display:block;font-size:10px;color:var(--ink-muted)}.meta b{font-weight:500}
table{width:100%;border-collapse:collapse;font-size:12px}th{text-align:start;font-weight:500;color:var(--ink-muted);background:var(--primary-tint);padding:6px 8px}th:first-child{border-start-start-radius:6px;border-end-start-radius:6px}th:last-child{border-start-end-radius:6px;border-end-end-radius:6px}
td{padding:7px 8px;border-bottom:1px solid var(--border)}td.n{text-align:end;font-variant-numeric:tabular-nums}
.tot td{border:0;font-weight:700;font-size:13px}
.ft{margin-top:auto;display:flex;align-items:flex-end;gap:14px;padding-top:12px;border-top:1px solid var(--border)}
.qrw{display:flex;gap:8px;align-items:flex-end}.qrw svg{color:var(--ink)}.qrw small{display:block;font-size:10px;color:var(--ink-muted);max-width:130px}.qrw code{font:500 11px var(--font-sans);direction:ltr;display:block}
.sig{margin-inline-start:auto;text-align:center;font-size:11px;color:var(--ink-muted)}.sig i{display:block;width:120px;border-bottom:1px solid var(--ink-muted);height:30px;margin-bottom:4px}
.stamp{width:64px;height:64px;border-radius:50%;border:2px dashed var(--primary);color:var(--primary);display:grid;place-items:center;font:700 10px var(--font-sans);transform:rotate(-12deg);text-align:center;line-height:12px}
.pg{position:absolute;bottom:10px;inset-inline:30px;display:flex;justify-content:space-between;font-size:10px;color:var(--ink-muted)}
.side h3{margin:0 0 8px;font:700 13px var(--font-sans)}.side .it{display:flex;gap:10px;align-items:center;padding:10px;border-radius:14px;margin-bottom:8px;font-size:13px}.side .it svg{color:var(--primary)}
'''.replace('CREST', CREST), '<div class="stage"><div class="wrap"><div class="a4" role="document" aria-label="معاينة إيصال رسمي">'
 f'<div class="top"><img src="{CREST}" alt=""><div class="n"><b>مدارس أوليمبيك الدولية</b><span>Olympic International Schools</span></div>'
 '<div class="doc"><b>إيصال استلام نقدية</b><span>رقم RC-2026-004812</span></div></div>'
 '<div class="meta"><div><small>الطالب</small><b>يوسف أحمد محمد</b></div><div><small>الصف</small><b>العاشر — 10/أ</b></div><div><small>التاريخ</small><b>3 ديسمبر 2026</b></div></div>'
 '<table><thead><tr><th>البند</th><th>الفترة</th><th style="text-align:end">المبلغ (ج.م)</th></tr></thead><tbody>'
 '<tr><td>المصروفات الدراسية — القسط التاني</td><td>الترم الأول</td><td class="n">12,500.00</td></tr>'
 '<tr><td>اشتراك الباص</td><td>ديسمبر</td><td class="n">1,800.00</td></tr>'
 '<tr class="tot"><td>الإجمالي</td><td></td><td class="n">14,300.00</td></tr></tbody></table>'
 '<p class="mu" style="margin:10px 0 0">طريقة الدفع: نقدي — الخزنة الرئيسية. استلمه: أ. سارة محمود.</p>'
 f'<div class="ft"><div class="qrw">{qr(11, size=72)}<div><small>امسح الكود أو ادخل على</small><code>verify.ois.edu.eg</code><small>كود التحقق</small><code>7KQ2-M9XD</code></div></div>'
 '<div class="stamp">ختم<br>المدرسة</div><div class="sig"><i></i>توقيع المسؤول</div></div>'
 '<div class="pg"><span>اتطبع 3/12/2026 10:42 — بواسطة سارة محمود</span><span>صفحة 1 من 1</span></div></div>'
 '<div class="side"><h3>بيستخدم القالب ده</h3>'
 + ''.join(f'<div class="it glass">{ic(i)}{t}</div>' for i, t in [('certificate', 'الشهادات'), ('receipt', 'الإيصالات'), ('file-text', 'كشف الدرجات'), ('id-card', 'كارت الطالب'), ('printer', 'خطاب الإنذار'), ('chart', 'التقارير')])
 + '</div></div></div>'),
'''
# PdfTemplate
القالب الرسمي لأي مستند بيطلع من النظام: الإيصالات، الشهادات، كشف الدرجات، كارت الطالب، خطابات الإنذار، والتقارير المصدّرة.

- **الهيدر:** الشعار + اسم المدرسة بالعربي والإنجليزي، وفي النهاية نوع المستند ورقمه. خط `primary` 2px تحته.
- **البيانات الأساسية:** 3 خانات (الطالب، الصف، التاريخ) أو حسب المستند.
- **الجدول:** رأس `primary-tint`، الأرقام في النهاية `tabular-nums`، والإجمالي bold.
- **الفوتر:** QR للتحقق + رابط `verify.<دومين المدرسة>` + كود قصير يتكتب بإيدك، والختم، والتوقيع. صفحة التحقق بتعرض بيانات المستند من السيرفر (مش من الـ QR)، ومن غير أي بيانات حساسة.
- **سطر الطباعة:** وقت الطباعة ومين طبع، و«صفحة X من Y».
- علامة مائية للشعار 5%، ولو المستند ملغي: كلمة «ملغي» كبيرة مايلة بـ `flame` 20% وسبب الإلغاء في الفوتر.
- بيتطبع دايمًا بقيم الوضع الفاتح، A4 بهوامش 15mm (كارت الطالب CR80 في `IdCard`).
- اللغة حسب لغة المستخدم أو اختيار المستند (الشهادات ممكن ثنائية اللغة)، والأرقام والتواريخ والفلوس بـ `Intl` حسب المدرسة.
- **محتاجين من المدرسة:** نسخة SVG من الشعار بخلفية شفافة (الحالي PNG)، وصورة الختم والتوقيعات المعتمدة.
''')

# ---------------------------------------------------------------- Skeleton
w('Skeleton', page('الحالات', 330, 'التحميل: كروت، جدول، وبروفايل', '''
.g{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:12px}
.k{border-radius:var(--radius-lg);padding:14px}
.s{display:block;border-radius:8px;background:color-mix(in oklab,var(--ink) 11%,transparent);position:relative;overflow:hidden}
.s::after{content:"";position:absolute;inset:0;transform:translateX(100%);background:linear-gradient(90deg,transparent,color-mix(in oklab,var(--surface-card) 70%,transparent),transparent);animation:sh 1.4s infinite}
@keyframes sh{to{transform:translateX(-100%)}}
.t{border-radius:var(--radius-xl);padding:16px}.r{display:flex;align-items:center;gap:12px;padding:10px 0;border-bottom:1px solid var(--divider)}.r:last-child{border:0}
.c{border-radius:50%}
''', '<div class="stage" aria-busy="true" aria-live="polite"><span class="mu" style="position:absolute;width:1px;height:1px;overflow:hidden">جاري التحميل</span><div class="g">'
 + '<div class="k glass"><span class="s" style="width:50%;height:12px"></span><span class="s" style="width:70%;height:26px;margin-top:10px"></span><span class="s" style="width:40%;height:10px;margin-top:10px"></span></div>' * 3
 + '</div><div class="t glass"><div class="r" style="padding-top:0"><span class="s" style="width:30%;height:14px"></span><span class="s" style="width:80px;height:30px;margin-inline-start:auto;border-radius:10px"></span></div>'
 + ''.join(f'<div class="r"><span class="s c" style="width:32px;height:32px"></span><span class="s" style="width:{w_}%;height:12px"></span><span class="s" style="width:60px;height:20px;margin-inline-start:auto;border-radius:999px"></span></div>' for w_ in (38, 30, 44))
 + '</div></div>'),
'''
# Skeleton
مكان المحتوى وهو بيتحمّل: نفس شكل المحتوى الحقيقي بمستطيلات رمادي.

- اللون `ink` بشفافية 8%، والحواف زي العنصر الحقيقي (دواير للصور، pill للشارات). لمعة بتعدي في اتجاه القراية كل 1.4 ثانية، وبتقف مع «تقليل الحركة».
- بيظهر بس لو التحميل أطول من 300ms (عشان مايرمّشش)، ونفس مقاسات المحتوى عشان الصفحة ماتتنططش.
- `aria-busy="true"` على المنطقة، ونص مخفي «جاري التحميل» للقارئ الآلي.
- الجداول: 5 صفوف skeleton والرأس الحقيقي ظاهر. الرسوم: مستطيل بحجم الرسم.
- لو اتأخر أكتر من 10 ثواني: رسالة «التحميل بياخد وقت أطول من العادي» وزرار «إعادة المحاولة».
''')

# ---------------------------------------------------------------- ErrorPage
def err(code, icon, tone, title, text, b1, b2):
    return (f'<div class="e glass"><span class="ic" style="background:var(--{tone}-tint);color:var(--{tone}{"-ink" if tone in ("gold","flame") else ""})">{ic(icon)}</span>'
            f'<span class="code num">{code}</span><h3>{title}</h3><p>{text}</p><div class="row" style="justify-content:center"><button class="b s">{b2}</button><button class="b p">{b1}</button></div></div>')
w('ErrorPage', page('الحالات', 330, 'مش مسموح (403)، مش موجودة (404)، حصلت مشكلة (500)', '''
.g{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.e{border-radius:var(--radius-xl);padding:24px 18px;text-align:center;display:flex;flex-direction:column;align-items:center}
.ic{width:56px;height:56px;border-radius:18px;display:grid;place-items:center;margin-bottom:8px}.ic svg{width:26px;height:26px}
.code{font:700 12px var(--font-sans);color:var(--ink-muted);letter-spacing:.1em}
h3{margin:4px 0 6px;font:700 16px/24px var(--font-sans)}p{margin:0 0 16px;font-size:13px;line-height:20px;color:var(--ink-muted)}
.e .b{height:38px;padding:0 14px;font-size:13px}
''', '<div class="stage"><div class="g">'
 + err('403', 'lock', 'gold', 'مش مسموح لك تفتح الصفحة دي', 'الصفحة دي لدور تاني. لو محتاجها اطلب الصلاحية من مدير النظام.', 'الرجوع للرئيسية', 'طلب صلاحية')
 + err('404', 'search', 'primary', 'الصفحة مش موجودة', 'ممكن الرابط اتغير أو العنصر اتحذف. جرّب البحث.', 'الرجوع للرئيسية', 'بحث')
 + err('500', 'alert', 'flame', 'حصلت مشكلة عندنا', 'إحنا عرفنا بالمشكلة. جرّب تاني بعد شوية. كود المشكلة: 8F2A-11', 'إعادة المحاولة', 'نسخ الكود')
 + '</div></div>'),
'''
# ErrorPage
صفحات الأخطاء جوه الهيكل (السايد بار والتوب بار يفضلوا ظاهرين)، فالمستخدم مايتوهش.

- **403:** مربع `gold-tint` وقفل. «مش مسموح لك...» + سبب بسيط + «طلب صلاحية» (ثانوي) و«الرجوع للرئيسية» (أساسي). مانقولش إيه اللي جوه الصفحة.
- **404:** مربع `primary-tint` وبحث. لو الرابط لعنصر محذوف (طالب، إيصال): «العنصر ده اتحذف» من غير تفاصيل.
- **500:** مربع `flame-tint`. كود قصير للمشكلة (correlation id) وزرار نسخه، عشان الدعم يلاقي اللوج.
- الوحدة المقفولة للمدرسة بترجع 404 (مش 403) عشان ماتبانش.
- العنوان بيقول إيه اللي حصل، والسطر التاني تعمل إيه. زرار أساسي واحد.
- للشاشات من غير نت شوف `OfflineState`.
''')

# ---------------------------------------------------------------- OfflineState
w('OfflineState', page('الحالات', 560, 'مفيش إنترنت: الشغل بيتحفظ على الجهاز ويتبعت لوحده', '''
.wrap{display:grid;grid-template-columns:340px 1fr;gap:16px;align-items:start}
.ph{border-radius:32px;border:1px solid var(--glass-border);padding:14px;min-height:500px;background:var(--surface-page);position:relative}
.bar{display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:16px;background:var(--warning-tint);color:var(--warning);font:500 13px/18px var(--font-sans);margin-bottom:12px}
.bar small{display:block;font-weight:400;color:var(--ink)}
.q{border-radius:var(--radius-xl);padding:14px}
.it{display:flex;align-items:center;gap:10px;padding:10px 0;border-bottom:1px solid var(--divider);font-size:14px}.it:last-child{border:0}.it .x{flex:1}.it small{display:block;color:var(--ink-muted);font-size:12px}
.st{display:inline-flex;align-items:center;gap:4px;font-size:12px;color:var(--ink-muted)}.st svg{width:15px;height:15px}
.st.ok{color:var(--success)}
.toast{position:absolute;inset-inline:14px;bottom:14px;display:flex;gap:10px;align-items:center;padding:12px 14px;border-radius:16px;font-size:13px}.toast svg{color:var(--success)}
.side .c{border-radius:var(--radius-xl);padding:16px;margin-bottom:12px}
.chip{display:inline-flex;align-items:center;gap:6px;height:30px;padding:0 12px;border-radius:999px;font:500 12px var(--font-sans)}
''', '<div class="stage"><div class="wrap"><div class="ph">'
 f'<div class="bar" role="status">{ic("wifi-off")}<div>مفيش إنترنت<small>النتايج بتتحفظ على الجهاز وهتتبعت أول ما النت يرجع.</small></div></div>'
 '<div class="q glass"><div class="hd"><b>اختبار السرعة 30م — U14</b><span class="end bd wr">3 مستنية الرفع</span></div>'
 + ''.join(f'<div class="it"><span class="av">{a}</span><div class="x">{n}<small>{v}</small></div><span class="st{" ok" if ok else ""}">{ic("check" if ok else "cloud-up")}{"اتبعتت" if ok else "على الجهاز"}</span></div>'
           for a, n, v, ok in [('ع', 'عمر خالد', '4.82 ث', True), ('ك', 'كريم حسن', '5.10 ث', False), ('ز', 'زياد سامي', '4.95 ث', False), ('ي', 'يوسف أحمد', '5.31 ث', False)])
 + f'</div><div class="toast glass" role="status">{ic("refresh")}رجع النت — جاري رفع 3 نتايج…</div></div>'
 '<div class="side"><div class="c glass"><div class="hd"><b>شريط الحالة في الصفحة</b></div><div class="row">'
 f'<span class="chip" style="background:var(--warning-tint);color:var(--warning)">{ic("wifi-off")}مفيش إنترنت</span>'
 f'<span class="chip" style="background:var(--primary-tint);color:var(--primary)">{ic("refresh")}بيرفع 3…</span>'
 f'<span class="chip" style="background:var(--success-tint);color:var(--success)">{ic("check")}كله اتبعت</span>'
 f'<span class="chip" style="background:var(--flame-tint);color:var(--flame-ink)">{ic("alert")}1 مارفعش — راجعه</span></div></div>'
 '<div class="c glass"><div class="hd"><b>الشاشات اللي بتشتغل من غير نت</b></div><p class="mu" style="margin:0;font-size:13px;line-height:22px">إدخال نتايج الاختبارات في الملعب، والحضور السريع للفصل، ومسح QR الحضور (بيتحفظ بوقت المسح). الباقي بيعرض آخر نسخة اتشافت مع «آخر تحديث من 12 دقيقة» ومن غير أزرار حفظ.</p></div></div>'
 '</div></div>'),
'''
# OfflineState
حالة «مفيش إنترنت». أهم حالة للمدرب في الملعب: بيدخل النتايج من غير نت والنظام بيرفعها لوحده لما النت يرجع.

- **الشريط:** `warning-tint` + أيقونة `wifi-off` فوق المحتوى (مش Dialog). `role="status"`. مش `flame` لأن الشغل مش ضايع.
- **كل عنصر محفوظ محليًا** عليه حالة: «على الجهاز» ← «بيرفع» ← «اتبعتت» ✓. لو السيرفر رفض (تعارض أو تحقق): شارة `flame` «مارفعش — راجعه» والعنصر يفضل لحد ما يتصلح.
- لما النت يرجع: Toast «رجع النت — جاري رفع 3 نتايج» ثم «كله اتبعت».
- **الشاشات اللي بتشتغل أوفلاين** (PWA + IndexedDB): `QuickEntry` للاختبارات والحضور، و`QrScan`. كل إدخال بيتحفظ بوقته الأصلي على الجهاز، والسيرفر هو اللي بيحكم في التعارض.
- **باقي الشاشات:** بتعرض آخر بيانات اتشافت + «آخر تحديث من X دقيقة»، وأزرار الحفظ معطلة مع السبب.
- مفيش بيانات حساسة (عيادة، أخصائي، مالية تفصيلية) بتتخزن على الجهاز.
''')

print('m1 ok')
