"""MVP 4: domain components — attendance, academic, admissions, finance, communication."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import page, w, ic, qr, CREST

AT, AC, AD, FI, CO = 'الحضور', 'الأكاديمي', 'القبول', 'المالية', 'التواصل'

# ================================================================ Attendance
w('QrScan', page(AT, 560, 'مسح QR الحضور، ورسالة لو الـ GPS مقفول', '''
.g{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.ph{border-radius:30px;border:1px solid var(--glass-border);overflow:hidden;min-height:520px;position:relative;background:var(--surface-sidebar);color:var(--ink-sidebar)}
.cam{position:absolute;inset:0;background:radial-gradient(circle at 50% 40%,color-mix(in oklab,var(--ink-sidebar) 14%,transparent),transparent 70%)}
.vf{position:absolute;top:110px;left:50%;width:220px;height:220px;margin-left:-110px;border-radius:28px;box-shadow:0 0 0 999px color-mix(in oklab,var(--surface-sidebar) 55%,transparent)}
.vf i{position:absolute;width:40px;height:40px;border:4px solid var(--gold)}
.vf i:nth-child(1){top:0;left:0;border-right:0;border-bottom:0;border-top-left-radius:28px}.vf i:nth-child(2){top:0;right:0;border-left:0;border-bottom:0;border-top-right-radius:28px}
.vf i:nth-child(3){bottom:0;left:0;border-right:0;border-top:0;border-bottom-left-radius:28px}.vf i:nth-child(4){bottom:0;right:0;border-left:0;border-top:0;border-bottom-right-radius:28px}
.vf .ln{position:absolute;inset-inline:16px;top:50%;height:2px;background:var(--gold);box-shadow:0 0 12px var(--gold);animation:sc 2s ease-in-out infinite alternate}@keyframes sc{from{top:12%}to{top:88%}}
.tp{position:absolute;top:18px;inset-inline:16px;display:flex;align-items:center;gap:10px}.tp b{font:700 16px var(--font-sans)}.tp small{display:block;font-size:12px;color:var(--ink-sidebar-muted)}
.tp .b{margin-inline-start:auto;background:color-mix(in oklab,var(--ink-sidebar) 14%,transparent);color:var(--ink-sidebar)}
.hint2{position:absolute;top:350px;inset-inline:0;text-align:center;font-size:14px;color:var(--ink-sidebar-muted)}
.res{position:absolute;inset-inline:12px;bottom:12px;border-radius:22px;padding:14px;color:var(--ink);display:flex;gap:12px;align-items:center}
.res .ic2{width:44px;height:44px;border-radius:14px;display:grid;place-items:center;background:var(--success-tint);color:var(--success)}
.res b{display:block;font:700 15px var(--font-sans)}.res small{color:var(--ink-muted);font-size:12px}
.gps{background:var(--surface-page);color:var(--ink);padding:20px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}
.gps .ic2{width:64px;height:64px;border-radius:20px;display:grid;place-items:center;background:var(--warning-tint);color:var(--warning);margin-bottom:12px}.gps .ic2 svg{width:30px;height:30px}
.gps h3{margin:0 0 6px;font:700 18px/26px var(--font-sans)}.gps p{margin:0 0 16px;color:var(--ink-muted);font-size:14px;line-height:22px}
.gps ol{text-align:start;font-size:14px;line-height:26px;margin:0 0 16px;padding-inline-start:20px}
.gps .b{width:100%;margin-bottom:8px;height:48px}
''', '<div class="stage"><div class="g"><div class="ph"><div class="cam"></div><div class="vf"><i></i><i></i><i></i><i></i><span class="ln"></span></div>'
 f'<div class="tp"><div><b>حضور الحصة 1</b><small>10/أ · الطلاب بيعرضوا الكود</small></div><button class="b sm ic" aria-label="الفلاش">{ic("sun")}</button></div>'
 '<div class="hint2">وجّه الكاميرا على كود الطالب</div>'
 f'<div class="res glass" role="status"><span class="ic2">{ic("check")}</span><div><b>يوسف أحمد — حاضر</b><small>8:02 ص · 18 من 26</small></div><span class="bd ok" style="margin-inline-start:auto">في المعاد</span></div></div>'
 f'<div class="ph gps"><span class="ic2">{ic("gps-off")}</span><h3>الموقع مقفول</h3><p>عشان نتأكد إنك جوه المدرسة لازم نعرف موقعك وقت المسح بس.</p>'
 '<ol><li>افتح الإعدادات ← الخصوصية ← الموقع</li><li>اسمح لـ «O.I.S.» وقت الاستخدام</li><li>ارجع واضغط «جرّب تاني»</li></ol>'
 '<button class="b p">جرّب تاني</button><button class="b g">تسجيل الحضور يدوي</button></div></div></div>'),
'''
# QrScan
مسح QR للحضور من الموبايل: المعلم بيمسح كروت الطلاب (أو الطالب بيمسح كود الفصل)، والموظف بيمسح كود البوابة.

- **الكاميرا شاشة كاملة** على خلفية كحلي، وإطار مربع بأركان `gold` وخط مسح بيتحرك (بيقف مع «تقليل الحركة»). الجزء برا الإطار متغطي.
- فوق: اسم الحصة أو البوابة، وزرار الفلاش.
- **نتيجة كل مسح:** كارت زجاج تحت بيظهر 2 ثانية: ✓ + الاسم + الحالة + الوقت + العدّاد «18 من 26»، واهتزاز خفيف. متأخر شارة `warning`. كود مش معروف أو اتمسح قبل كده: كارت `flame` بالسبب.
- **الـ GPS مقفول:** شاشة بأيقونة `gps-off` في مربع `warning-tint`، ليه محتاجين الموقع («وقت المسح بس»)، 3 خطوات لفتحه، «جرّب تاني» أساسي و«تسجيل الحضور يدوي» شفاف.
- برا نطاق المدرسة: «انت برا المدرسة (450 م)» والمسح مش بيتحسب.
- **أوفلاين:** المسح بيتحفظ بوقته على الجهاز ويتبعت بعدين (`OfflineState`).
- الكاميرا والموقع بيتطلبوا وقت الاستخدام بس، ومفيش صور بتتحفظ.
''')

STAT = [('p', 'حاضر', 'ok'), ('l', 'متأخر', 'wr'), ('a', 'غائب', 'fl'), ('e', 'بعذر', 'pr'), ('s', 'موقوف', 'mu')]
rows = [('يوسف أحمد', ['p', 'p', 'l', 'p', 'p'], 'p'), ('مريم سامح', ['p', 'a', 'a', 'e', 'p'], 'a'), ('عمر خالد', ['p', 'p', 'p', 'p', 'p'], 'p'),
        ('زياد سامي', ['s', 's', 's', 'p', 'p'], 'l'), ('ليلى ماجد', ['e', 'p', 'p', 'p', 'p'], 'e')]
lab = {c: (t, k) for c, t, k in STAT}
w('AttendanceSheet', page(AT, 470, 'جدول حضور الفصل بالحالات الخمسة', '''
.c{border-radius:var(--radius-xl);padding:14px 16px}
.tb{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:12px}
.tb .bd{cursor:pointer}.tb .bd b{font-variant-numeric:tabular-nums;margin-inline-start:2px}
table{width:100%;border-collapse:collapse;font-size:13px}
th{font-weight:500;color:var(--ink-muted);font-size:12px;text-align:center;padding:6px 4px;border-bottom:1px solid var(--divider)}th:first-child{text-align:start}
td{padding:7px 4px;border-bottom:1px solid var(--divider);text-align:center}td:first-child{text-align:start}
tr:last-child td{border:0}
.dt{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:10px;font:700 12px var(--font-sans)}
.dt.p{background:var(--success-tint);color:var(--success)}.dt.l{background:var(--warning-tint);color:var(--warning)}.dt.a{background:var(--flame-tint);color:var(--flame-ink)}.dt.e{background:var(--primary-tint);color:var(--primary)}.dt.s{background:color-mix(in oklab,var(--ink) 7%,transparent);color:var(--ink-muted)}
.today{background:color-mix(in oklab,var(--primary-tint) 45%,transparent)}
.sel{display:inline-flex;align-items:center;gap:4px;height:32px;padding:0 8px;border-radius:10px;border:1px solid var(--border-strong);background:var(--surface-card);font:500 12px var(--font-sans)}.sel svg{width:14px;height:14px;color:var(--ink-muted)}
.pct{font-variant-numeric:tabular-nums}.pct.bad{color:var(--flame-ink);font-weight:700}
.nm{display:flex;align-items:center;gap:8px}.nm .av{width:28px;height:28px;font-size:11px}
''', '<div class="stage"><div class="c glass"><div class="hd"><b>حضور 10/أ — الأسبوع ده</b><small>الحصة 1</small><span class="end"><button class="b s sm">' + ic('download') + 'تصدير</button></span></div>'
 '<div class="tb" aria-label="مفتاح الحالات">' + ''.join(f'<span class="bd {k}">{t} <b>{n}</b></span>' for (c, t, k), n in zip(STAT, [19, 3, 2, 1, 1])) + '</div>'
 '<table><thead><tr><th>الطالب</th>' + ''.join(f'<th>{d}</th>' for d in ['حد', 'اتنين', 'تلات', 'أربع']) + '<th class="today">خميس (النهارده)</th><th>الشهر</th></tr></thead><tbody>'
 + ''.join(
     f'<tr><td><div class="nm"><span class="av">{n[0]}</span>{n}</div></td>'
     + ''.join(f'<td><span class="dt {s}" title="{lab[s][0]}" aria-label="{lab[s][0]}">{lab[s][0][0]}</span></td>' for s in d[:4])
     + f'<td class="today"><span class="sel">{lab[t][0]}{ic("chev-down")}</span></td><td class="pct{" bad" if n == "مريم سامح" else ""}">{"78%" if n == "مريم سامح" else "96%"}</td></tr>'
     for n, d, t in rows)
 + '</tbody></table></div></div>'),
'''
# AttendanceSheet
جدول حضور الفصل: صف لكل طالب، وعمود لكل يوم (أو حصة)، بالحالات الخمسة.

- **الحالات وألوانها** (نفس `Badge`): حاضر `success`، متأخر `warning`، غائب `flame`، بعذر `primary`، موقوف `ink-muted`. في الخانة مربع 30px بأول حرف، والاسم كامل في `aria-label` والتلميح، والمفتاح فوق الجدول بالأعداد (بيفلتر لما تضغط).
- **بعذر:** بيتحط من إذن أو تقرير عيادة متوافق عليه. **موقوف:** من قرار انضباط أو العيادة («موقوف عن الاختبارات»). الاتنين مش بيتختاروا يدوي.
- عمود النهارده مميز `primary-tint` وفيه قايمة للتعديل لحد ما الحصة تتقفل (بعدها `LockedState`).
- عمود «الشهر» بالنسبة، وتحت حد الإنذار (إعداد المدرسة) بيبقى `flame-ink` bold.
- رأس الجدول ثابت، وعمود الاسم ثابت في التمرير الأفقي. على الموبايل الإدخال بـ `QuickEntry`.
- الضغط على خانة يفتح `Popover`: مين سجّل وإمتى والعذر.
''')

w('WarningLetter', page(AT, 760, 'خطاب الإنذار المطبوع على القالب الرسمي', '''
.a4{aspect-ratio:1/1.414;max-width:520px;margin:auto;background:var(--surface-card);border-radius:6px;box-shadow:var(--shadow-float);padding:28px 32px;display:flex;flex-direction:column;font-size:13px;line-height:24px;color:var(--ink)}
.top{display:flex;align-items:center;gap:12px;padding-bottom:10px;border-bottom:2px solid var(--primary)}.top img{width:48px;height:48px;object-fit:contain}
.top b{display:block;font:700 14px/20px var(--font-sans);color:var(--primary)}.top span{font-size:11px;color:var(--ink-muted)}
.top .no{margin-inline-start:auto;text-align:end;font-size:11px;color:var(--ink-muted);line-height:16px}
.lv{align-self:center;margin:16px 0 8px;padding:4px 16px;border-radius:999px;border:1.5px solid var(--flame);color:var(--flame-ink);font:700 14px var(--font-sans)}
h2{margin:0 0 12px;text-align:center;font:700 18px/26px var(--font-sans)}
p{margin:0 0 10px}
table{width:100%;border-collapse:collapse;font-size:12px;margin:4px 0 12px}th{background:var(--primary-tint);font-weight:500;padding:5px 8px;text-align:start}td{padding:5px 8px;border-bottom:1px solid var(--border)}
.sg{margin-top:auto;display:grid;grid-template-columns:1fr 1fr 80px;gap:12px;align-items:end;font-size:11px;color:var(--ink-muted);text-align:center}
.sg i{display:block;border-bottom:1px solid var(--ink-muted);height:28px;margin-bottom:4px}
.sg svg{color:var(--ink)}
.cut{margin-top:10px;border-top:1px dashed var(--border-strong);padding-top:8px;font-size:11px;color:var(--ink-muted)}
''', f'<div class="stage"><div class="a4" role="document"><div class="top"><img src="{CREST}" alt=""><div><b>مدارس أوليمبيك الدولية</b><span>شؤون الطلاب</span></div><div class="no">رقم WL-2026-0318<br>3 ديسمبر 2026</div></div>'
 '<span class="lv">إنذار تاني</span><h2>إنذار غياب</h2>'
 '<p>السيد ولي أمر الطالبة / <b>مريم سامح عبد الله</b> — الصف العاشر 10/أ</p>'
 '<p>نحيطكم علمًا بأن الطالبة تغيبت <b>8 أيام</b> من غير عذر مقبول خلال الترم الأول، بنسبة غياب <b>12%</b>. لائحة المدرسة بتحدد 15% كحد أقصى، وبعده الطالبة تتحرم من دخول امتحان آخر الترم.</p>'
 '<table><thead><tr><th>التاريخ</th><th>اليوم</th><th>الحالة</th></tr></thead><tbody><tr><td>24/11</td><td>الاتنين</td><td>غائب</td></tr><tr><td>25/11</td><td>التلات</td><td>غائب</td></tr><tr><td>1/12</td><td>الاتنين</td><td>غائب</td></tr></tbody></table>'
 '<p>برجاء الحضور لمقابلة الأخصائي الاجتماعي خلال أسبوع من تاريخه.</p>'
 f'<div class="sg"><div><i></i>الأخصائي الاجتماعي</div><div><i></i>مدير المرحلة</div><div>{qr(29, size=64)}</div></div>'
 '<div class="cut">✂ يتقطع ويرجع للمدرسة: استلمت الإنذار — اسم ولي الأمر: ______________ التوقيع: ________</div></div></div>'),
'''
# WarningLetter
خطاب الإنذار (غياب، سلوك، مالية) المطبوع على `PdfTemplate`، ونسخته بتوصل ولي الأمر في البوابة.

- **الدرجة** في pill بإطار `flame` («إنذار أول / تاني / نهائي»)، والعنوان في النص.
- النص من قالب لكل نوع إنذار، والأرقام (الأيام، النسبة، الحد الأقصى) بتتملا من النظام وbold.
- جدول بالأيام أو المخالفات اللي سببت الإنذار.
- **التوقيعات:** الأخصائي ومدير المرحلة (حسب سلسلة الموافقة)، وQR للتحقق.
- **إيصال الاستلام:** جزء بيتقطع تحت، أو «استلمت» في البوابة اللي بتتسجل كإقرار.
- **الإنذار النهائي** محتاج موافقة (`ApprovalRequest`) قبل الطباعة والإرسال.
- بيتبعت في نفس الوقت كإشعار `flame` لولي الأمر، ونسخة في ملف الطالب.
''')

# ================================================================ Academic
days = ['الأحد', 'الاتنين', 'التلات', 'الأربع', 'الخميس']
periods = ['1', '2', '3', '4', '5']
TT = {(0, 0): ('رياضيات', 'هالة', 1), (0, 1): ('عربي', 'سمير', 2), (0, 2): ('علوم', 'مريم', 3), (1, 0): ('إنجليزي', 'سارة', 2), (1, 1): ('رياضيات', 'هالة', 1),
      (1, 3): ('تربية رياضية', 'عمر', 3), (2, 0): ('علوم', 'مريم', 3), (2, 2): ('رياضيات', 'هالة', 1), (3, 1): ('عربي', 'سمير', 2), (3, 2): ('دراسات', 'نادر', 2),
      (4, 0): ('رياضيات', 'هالة', 1), (4, 3): ('حاسب', 'أمير', 3), (2, 4): ('إنجليزي', 'سارة', 2)}
cells = ''
for p in range(5):
    cells += f'<div class="ph2">الحصة {periods[p]}</div>'
    for d in range(5):
        if (d, p) == (3, 2):
            cells += '<div class="slot conf"><div class="ls cl" draggable="true"><b>رياضيات</b><small>أ. هالة</small></div><span class="cf">' + ic('alert') + 'أ. هالة عندها 10/ب</span></div>'
        elif (d, p) == (1, 2):
            cells += '<div class="slot drop"><span>افلت هنا</span></div>'
        elif (d, p) in TT:
            s, t, c = TT[(d, p)]
            cells += f'<div class="slot"><div class="ls c{c}" draggable="true"><b>{s}</b><small>أ. {t}</small></div></div>'
        else:
            cells += '<div class="slot"></div>'
w('TimetableBuilder', page(AC, 560, 'جدول الحصص بالسحب والإفلات مع كشف التعارض', '''
.wrap{display:grid;grid-template-columns:1fr 170px;gap:12px}
.c{border-radius:var(--radius-xl);padding:14px}
.gr{display:grid;grid-template-columns:64px repeat(5,1fr);gap:6px}
.dh{font:500 12px var(--font-sans);color:var(--ink-muted);text-align:center;padding:4px 0}
.ph2{font:500 11px var(--font-sans);color:var(--ink-muted);display:flex;align-items:center}
.slot{min-height:58px;border-radius:12px;border:1px dashed color-mix(in oklab,var(--ink) 12%,transparent);position:relative}
.slot.drop{border:1.5px dashed var(--primary);background:color-mix(in oklab,var(--primary-tint) 60%,transparent);display:grid;place-items:center;font-size:11px;color:var(--primary)}
.ls{position:absolute;inset:3px;border-radius:10px;padding:6px 8px;font-size:12px;line-height:16px;cursor:grab;border-inline-start:3px solid}
.ls b{display:block;font-weight:700}.ls small{color:var(--ink-muted);font-size:11px}
.c1{background:color-mix(in oklab,var(--chart-1) 14%,var(--surface-card));border-color:var(--chart-1)}
.c2{background:color-mix(in oklab,var(--chart-2) 16%,var(--surface-card));border-color:var(--chart-2)}
.c3{background:color-mix(in oklab,var(--chart-3) 14%,var(--surface-card));border-color:var(--chart-3)}
.conf{border:1.5px solid var(--flame)}.conf .ls{background:var(--flame-tint);border-color:var(--flame);inset-block-end:20px}
.cf{position:absolute;bottom:2px;inset-inline:6px;font-size:10px;color:var(--flame-ink);display:flex;gap:2px;align-items:center;white-space:nowrap;overflow:hidden}.cf svg{width:12px;height:12px}
.side h4{margin:0 0 8px;font:500 12px var(--font-sans);color:var(--ink-muted)}
.pool{display:flex;flex-direction:column;gap:6px}
.pool .ls{position:relative;inset:auto;display:flex;justify-content:space-between;align-items:center}.pool .ls em{font-style:normal;font:700 11px var(--font-sans);color:var(--ink-muted)}
.sum{margin-top:12px;padding:10px;border-radius:14px;background:var(--flame-tint);color:var(--flame-ink);font-size:12px;line-height:18px;display:flex;gap:6px}.sum svg{width:16px;height:16px;flex:none}
''', '<div class="stage"><div class="wrap"><div class="c glass"><div class="hd"><b>جدول 10/أ — الترم الأول</b><span class="end row"><span class="bd fl">1 تعارض</span><button class="b s sm">نسخة مسودة</button><button class="b p sm">نشر الجدول</button></span></div>'
 '<div class="gr"><span></span>' + ''.join(f'<div class="dh">{d}</div>' for d in days) + cells + '</div></div>'
 '<div class="c glass side"><h4>حصص لسه ماتحطتش</h4><div class="pool">'
 '<div class="ls c1" draggable="true"><span><b>رياضيات</b><small>أ. هالة</small></span><em>×1</em></div>'
 '<div class="ls c2" draggable="true"><span><b>عربي</b><small>أ. سمير</small></span><em>×2</em></div>'
 '<div class="ls c3" draggable="true"><span><b>فنون</b><small>أ. دينا</small></span><em>×1</em></div></div>'
 f'<div class="sum">{ic("alert")}الأربع، الحصة 3: أ. هالة عندها حصة في 10/ب في نفس الوقت.</div></div></div></div>'),
'''
# TimetableBuilder
بناء جدول الحصص بالسحب والإفلات، مع كشف التعارض لحظيًا. أكبر مكوّن في الأكاديمي.

- **الشبكة:** أيام الدراسة أعمدة (من إعداد المدرسة)، والحصص صفوف بمواعيدها. الخانة الفاضية إطار متقطع خفيف.
- **كارت الحصة:** المادة bold + اسم المعلم، وخط ملون في البداية + خلفية خفيفة من نفس اللون. الألوان من `chart-1..3` حسب **القسم** (علمي، لغات، أنشطة) مش لكل مادة، والاسم مكتوب دايمًا.
- **الحصص اللي لسه ماتحطتش:** عمود جانبي بالعدد المتبقي لكل مادة («×2») حسب الخطة الأسبوعية.
- **السحب:** الخانة المسموحة إطار `primary` متقطع وخلفية `primary-tint` و«افلت هنا». الخانة اللي هتعمل تعارض بتتعلّم `flame` قبل الإفلات.
- **التعارض:** (نفس المعلم في فصلين، نفس القاعة، معلم في يوم إجازته، أكتر من الحد اليومي) الخانة إطار `flame` وسطر السبب، وشارة العدد فوق، وملخص في الجنب. «نشر الجدول» معطل لحد ما التعارضات تتحل.
- مسودة لحد النشر؛ النشر بيبعت إشعار للمعلمين والطلاب، والتعديل بعده بـ `ApprovalRequest`.
- **عرض المعلم / القاعة:** نفس الشبكة بفلتر.
- **الكيبورد:** Space يمسك الحصة، الأسهم تحركها، Space يفلتها، Esc يلغي. وكل خانة ليها قايمة «نقل إلى…» كبديل للسحب. على الموبايل للعرض بس.
''')

w('AssignmentCard', page(AC, 330, 'كارت الواجب: التسليم، الحالة، وتمديد الموعد', '''
.g{display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:start}
.c{border-radius:var(--radius-xl);padding:16px}
.sb{width:40px;height:40px;border-radius:12px;display:grid;place-items:center;background:color-mix(in oklab,var(--chart-1) 14%,transparent);color:var(--chart-1)}
.due{display:flex;align-items:center;gap:8px;font-size:13px;margin:4px 0 12px}.due svg{width:16px;height:16px;color:var(--ink-muted)}
.due s{color:var(--ink-muted)}.due b{font-weight:500}
.pr{display:flex;justify-content:space-between;font-size:12px;color:var(--ink-muted);margin-bottom:6px}.pr b{color:var(--ink);font-variant-numeric:tabular-nums}
.pb{height:8px;border-radius:8px;background:color-mix(in oklab,var(--ink) 8%,transparent);display:flex;overflow:hidden;gap:2px}.pb i{height:100%}
.lg{display:flex;gap:12px;font-size:11px;color:var(--ink-muted);margin-top:6px}.lg i{display:inline-block;width:8px;height:8px;border-radius:2px;margin-inline-end:4px}
.ac{display:flex;gap:8px;margin-top:14px;padding-top:12px;border-top:1px solid var(--divider)}
.ext{margin-top:10px;padding:10px 12px;border-radius:14px;background:var(--gold-tint);color:var(--gold-ink);font-size:12px;display:flex;gap:6px}.ext svg{width:15px;height:15px}
''', '<div class="stage"><div class="g"><div class="c glass">'
 f'<div class="hd"><span class="sb">{ic("book")}</span><div><b>مسائل الكسور — الوحدة 3</b><br><small>رياضيات · 10/أ · 20 درجة</small></div><span class="end bd wr">مفتوح</span></div>'
 f'<div class="due">{ic("calendar")}التسليم: <s>5 ديسمبر</s><b>7 ديسمبر 8 م</b><span class="bd gd">اتمد يومين</span></div>'
 '<div class="pr"><span>اتسلّم</span><b>18 من 26</b></div><div class="pb" role="img" aria-label="اتسلم 15 في المعاد، 3 متأخر، 8 لسه"><i style="width:58%;background:var(--success)"></i><i style="width:11%;background:var(--warning)"></i></div>'
 '<div class="lg"><span><i style="background:var(--success)"></i>في المعاد 15</span><span><i style="background:var(--warning)"></i>متأخر 3</span><span><i style="background:color-mix(in oklab,var(--ink) 15%,transparent)"></i>لسه 8</span></div>'
 f'<div class="ac"><button class="b s sm">{ic("calendar-plus")}تمديد الموعد</button><button class="b g sm">تذكير اللي لسه</button><span style="flex:1"></span><button class="b p sm">تصحيح</button></div></div>'
 '<div class="c glass"><div class="hd"><span class="sb">' + ic('book') + '</span><div><b>مسائل الكسور — الوحدة 3</b><br><small>رياضيات · أ. هالة</small></div></div>'
 f'<div class="due">{ic("clock")}<b>فاضل يومين</b> — الاتنين 7 ديسمبر 8 م</div>'
 f'<div class="row"><button class="b p">{ic("upload")}تسليم الواجب</button><button class="b g">عرض المرفقات</button></div>'
 f'<div class="ext">{ic("info")}المعلمة مدّت الموعد يومين لكل الفصل.</div></div></div></div>'),
'''
# AssignmentCard
كارت الواجب: نسخة المعلم (متابعة التسليم) ونسخة الطالب وولي الأمر (المطلوب وإمتى).

- **الهيدر:** أيقونة المادة في مربع بلون القسم، العنوان، المادة والفصل والدرجة، وشارة الحالة: مسودة، مفتوح `wr`، اتقفل `mu`، اتصحح `ok`. للطالب: مستني `wr`، اتسلم `ok`، متأخر `fl`، اتصحح بالدرجة `gd`.
- **الموعد:** تاريخ ووقت. لو اتمد: القديم مشطوب والجديد bold + شارة `gold` «اتمد يومين». للطالب: «فاضل يومين» ولو أقل من 24 ساعة `warning`.
- **التسليم (للمعلم):** شريط مقسوم في المعاد `success` / متأخر `warning` / لسه رمادي، والأرقام مكتوبة تحت.
- **تمديد الموعد:** لكل الفصل أو لطلاب معيّنين (مع `Combobox`)، والسبب اختياري؛ بيبعت إشعار. التمديد الفردي بيظهر للطالب ده بس.
- **إجراءات المعلم:** تمديد، تذكير اللي لسه (إشعار)، وتصحيح أساسي. **الطالب:** تسليم (بـ `FileUpload`) أساسي.
- التسليم بعد الموعد مسموح أو لا حسب إعداد المادة، والمتأخر بيتعلّم.
''')

subs = ['شفوي /10', 'أعمال /20', 'شهري /30', 'المجموع /60']
gb = [('يوسف أحمد', [9, 18, 27], ''), ('مريم سامح', [10, 19, 28], ''), ('عمر خالد', [7, 15, None], 'miss'), ('زياد سامي', [6, 12, 14], 'low'), ('ليلى ماجد', [8, 'غ', 25], 'abs')]
def gcell(v):
    if v is None: return '<td><span class="gi f">—</span></td>'
    if v == 'غ': return '<td><span class="gi ab" title="غائب بعذر">غ</span></td>'
    return f'<td><span class="gi">{v}</span></td>'
w('Gradebook', page(AC, 420, 'كشف الدرجات: إدخال بالمكوّنات، المجموع، والاعتماد', '''
.c{border-radius:var(--radius-xl);padding:14px 16px}
table{width:100%;border-collapse:collapse;font-size:13px}
th{font-weight:500;color:var(--ink-muted);font-size:12px;padding:6px;border-bottom:1px solid var(--divider);text-align:center}th:first-child{text-align:start}
td{padding:6px;border-bottom:1px solid var(--divider);text-align:center}td:first-child{text-align:start}tr:last-child td{border:0}
.gi{display:inline-grid;place-items:center;width:54px;height:34px;border-radius:10px;border:1px solid var(--border-strong);background:var(--surface-card);font-variant-numeric:tabular-nums;font-weight:500}
.gi.f{border-color:var(--primary);box-shadow:0 0 0 3px color-mix(in oklab,var(--focus) 30%,transparent);color:var(--ink-muted)}
.gi.ab{background:var(--primary-tint);color:var(--primary);border-color:transparent}
.tot{font:700 14px var(--font-sans);font-variant-numeric:tabular-nums}.tot.low{color:var(--flame-ink)}
.gr{font:500 12px var(--font-sans)}
.ft{display:flex;align-items:center;gap:8px;margin-top:12px;padding-top:12px;border-top:1px solid var(--divider);font-size:12px;color:var(--ink-muted)}.ft .sp{flex:1}
.st{display:flex;gap:16px;font-size:12px;color:var(--ink-muted)}.st b{color:var(--ink);font-variant-numeric:tabular-nums}
''', '<div class="stage"><div class="c glass"><div class="hd"><b>درجات شهر نوفمبر — رياضيات 10/أ</b><span class="end bd wr">مسودة</span></div>'
 '<div class="st"><span>المتوسط <b>21.8 / 30</b></span><span>أعلى <b>28</b></span><span>تحت النجاح <b>1</b></span><span>ناقص <b>1</b></span></div>'
 '<table style="margin-top:8px"><thead><tr><th>الطالب</th>' + ''.join(f'<th>{s}</th>' for s in subs) + '<th>التقدير</th></tr></thead><tbody>'
 + ''.join(
     f'<tr><td>{n}</td>' + ''.join(gcell(v) for v in vs)
     + (lambda t: f'<td class="tot{" low" if t < 36 else ""}">{t if None not in vs else "—"}</td>')(sum(v for v in vs if isinstance(v, int)))
     + f'<td class="gr">{ {"": "ممتاز", "miss": "—", "low": "ضعيف", "abs": "جيد جدًا"}[k] if n != "مريم سامح" else "ممتاز"}</td></tr>'
     for n, vs, k in gb)
 + f'</tbody></table><div class="ft">{ic("info")}بيتحفظ لوحده · آخر حفظ 10:41<span class="sp"></span><button class="b s sm">{ic("upload")}استيراد Excel</button><button class="b p sm" disabled title="عمر خالد من غير درجة شهري">إرسال للاعتماد</button></div></div></div>'),
'''
# Gradebook
كشف الدرجات للمعلم: إدخال درجات مكوّنات التقييم (شفوي، أعمال، شهري، امتحان) لفصل كامل، والمجموع والتقدير بيتحسبوا لوحدهم.

- **الأعمدة** من خطة التقييم للمادة والمرحلة (إعداد المدرسة)، وفي الرأس الدرجة العظمى لكل مكوّن.
- **الخانة:** 54×34، أرقام `tabular-nums`. Tab وEnter بينقلوا للخانة اللي بعدها (Enter لتحت زي Excel). أكبر من العظمى: إطار `flame` ورسالة. فاضية: «—».
- **غ** (غائب بعذر) خلفية `primary-tint`، وبتتحسب حسب قاعدة المدرسة (إعادة أو نسبة).
- **المجموع** bold، وتحت حد النجاح `flame-ink`. **التقدير** بالكلام حسب سلم المدرسة (والـ GPA للثانوي).
- **الملخص فوق:** المتوسط، أعلى درجة، تحت النجاح، ناقص.
- **الحالات:** مسودة (بيتحفظ لوحده) ← إرسال للاعتماد (معطل لو فيه ناقص، والتلميح بيقول مين) ← معتمد (`LockedState`، والتعديل بـ `ApprovalRequest`).
- الطالب وولي الأمر بيشوفوا الدرجات بعد الاعتماد بس (أو «مبدئية» لو المدرسة مفعّلة الإعداد).
- استيراد وتصدير Excel بنفس الأعمدة.
''')

seats = ''
taken = {(0, 1): 'ي.أ 10/أ', (0, 2): 'م.س 9/ب', (0, 3): 'ع.خ 10/أ', (1, 1): 'ل.م 9/ب', (1, 2): 'ز.س 10/أ', (1, 3): 'ه.ع 9/ب', (2, 1): 'ك.ح 10/أ', (2, 2): 'ن.ر 9/ب'}
for r in range(4):
    for c_ in range(5):
        if (r, c_) == (2, 3):
            seats += '<span class="st me" title="المقعد المختار">ر.ف 10/أ<small>C4</small></span>'
        elif (r, c_) == (3, 4):
            seats += '<span class="st x" aria-label="مقعد مش متاح"></span>'
        elif (r, c_) in taken:
            v = taken[(r, c_)]
            seats += f'<span class="st {"a" if "10" in v else "b"}">{v}<small>{"ABCD"[r]}{c_+1}</small></span>'
        else:
            seats += f'<span class="st e"><small>{"ABCD"[r]}{c_+1}</small></span>'
w('ExamSeating', page(AC, 470, 'توزيع اللجان والمقاعد: خريطة القاعة والمراقبين', '''
.g{display:grid;grid-template-columns:1.5fr 1fr;gap:14px;align-items:start}
.c{border-radius:var(--radius-xl);padding:14px 16px}
.board{text-align:center;font-size:11px;color:var(--ink-muted);padding:6px;border-radius:10px;background:color-mix(in oklab,var(--ink) 6%,transparent);margin-bottom:12px}
.map{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
.st{height:54px;border-radius:12px;display:flex;flex-direction:column;align-items:center;justify-content:center;font:500 11px/14px var(--font-sans);border:1px solid transparent}
.st small{font-size:10px;color:var(--ink-muted);direction:ltr}
.st.a{background:color-mix(in oklab,var(--chart-1) 14%,var(--surface-card));border-color:color-mix(in oklab,var(--chart-1) 35%,transparent)}
.st.b{background:color-mix(in oklab,var(--chart-3) 14%,var(--surface-card));border-color:color-mix(in oklab,var(--chart-3) 35%,transparent)}
.st.e{border:1px dashed var(--border-strong)}
.st.x{background:repeating-linear-gradient(45deg,transparent 0 6px,color-mix(in oklab,var(--ink) 8%,transparent) 6px 8px)}
.st.me{background:var(--action);color:var(--on-action)}.st.me small{color:inherit;opacity:.8}
.lg{display:flex;gap:14px;font-size:12px;color:var(--ink-muted);margin-top:12px}.lg i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-inline-end:6px;vertical-align:-1px}
.kv{display:grid;grid-template-columns:auto 1fr;gap:8px 12px;font-size:13px;margin:0 0 12px}.kv dt{color:var(--ink-muted)}.kv dd{margin:0}
.pr{display:flex;align-items:center;gap:8px;padding:8px 0;border-bottom:1px solid var(--divider);font-size:13px}.pr:last-child{border:0}.pr .av{width:28px;height:28px;font-size:11px}
.warn{display:flex;gap:6px;padding:10px;border-radius:12px;background:var(--warning-tint);color:var(--ink);font-size:12px;margin-top:10px}.warn svg{color:var(--warning);width:16px;height:16px;flex:none}
''', '<div class="stage"><div class="g"><div class="c glass"><div class="hd"><b>لجنة 4 — قاعة B-12</b><small>امتحان الرياضيات · الأحد 10 يناير</small><span class="end bd pr">18 / 20</span></div>'
 f'<div class="board">السبورة / المراقب</div><div class="map" dir="ltr">{seats}</div>'
 '<div class="lg"><span><i style="background:color-mix(in oklab,var(--chart-1) 35%,var(--surface-card))"></i>العاشر</span><span><i style="background:color-mix(in oklab,var(--chart-3) 35%,var(--surface-card))"></i>التاسع</span><span><i style="border:1px dashed var(--border-strong)"></i>فاضي</span></div></div>'
 '<div class="c glass"><div class="hd"><b>بيانات اللجنة</b></div><dl class="kv"><dt>الصفوف</dt><dd>العاشر + التاسع (بالتبادل)</dd><dt>الوقت</dt><dd>9:00 – 11:00 ص</dd></dl>'
 '<div class="pr"><span class="av g">ن</span>أ. نادر سعيد<span class="bd pr" style="margin-inline-start:auto">رئيس اللجنة</span></div>'
 '<div class="pr"><span class="av">د</span>أ. دينا فؤاد<span class="bd mu" style="margin-inline-start:auto">مراقب</span></div>'
 f'<div class="warn">{ic("warn")}2 طلاب ليهم ترتيبات خاصة (وقت إضافي) — اتحطوا في لجنة 9.</div>'
 f'<div class="row" style="margin-top:12px"><button class="b s sm">{ic("printer")}كشوف الأسماء</button><button class="b s sm">{ic("printer")}ملصقات المقاعد</button></div></div></div></div>'),
'''
# ExamSeating
توزيع الطلاب على اللجان والمقاعد، والمراقبين على اللجان.

- **خريطة القاعة:** شبكة مقاعد بأرقام ثابتة (A1، B3...) من الشمال لليمين زي القاعة الحقيقية، والسبورة فوق.
- **المقعد:** الحروف الأولى والفصل. الصفوف بالتبادل (عاشر/تاسع) بلونين من `chart-1` و`chart-3` بخلفية خفيفة، والمفتاح تحت. الفاضي متقطع، والمش متاح مخطط، والمختار `action`.
- التوزيع التلقائي (أبجدي أو برقم الجلوس، بالتبادل بين الصفوف) وبعدين تعديل بالسحب بين المقاعد.
- **الجنب:** الصفوف، الوقت، رئيس اللجنة والمراقبين (من غير تعارض مع حصصهم)، وتنبيه `warning` للطلاب اللي ليهم ترتيبات خاصة أو «موقوف عن الاختبارات» من العيادة.
- **الطباعة:** كشف أسماء لكل لجنة، وملصقات المقاعد (اسم + رقم جلوس + QR)، على `PdfTemplate`.
- الطالب وولي الأمر بيشوفوا: اللجنة، القاعة، رقم المقعد، والميعاد.
''')

# ================================================================ Admissions
cols = [('طلب جديد', 'pr', [('سليم أحمد', 'KG2', 'امبارح', '')]),
        ('المستندات', 'wr', [('نور حسام', 'G1', 'من 3 أيام', 'ناقص شهادة'), ('آدم وليد', 'KG1', 'النهارده', '')]),
        ('المقابلة', 'gd', [('جنى طارق', 'G4', '7 ديسمبر', ''), ('مالك سمير', 'KG2', '8 ديسمبر', '')]),
        ('القرار', 'ok', [('ريم خالد', 'G2', 'مقبول', '')])]
w('KanbanBoard', page(AD, 440, 'مراحل الطلب: Kanban للقبول (ونفس الشكل للتوظيف)', '''
.bd2{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.col{border-radius:var(--radius-xl);padding:10px;min-height:380px;background:color-mix(in oklab,var(--ink) 3%,transparent);border:1px solid var(--glass-border)}
.ch{display:flex;align-items:center;gap:6px;padding:2px 4px 10px;font:700 13px var(--font-sans)}.ch .n{margin-inline-start:auto;font:500 12px var(--font-sans);color:var(--ink-muted);font-variant-numeric:tabular-nums}
.ch i{width:8px;height:8px;border-radius:50%}
.kc{border-radius:16px;padding:10px 12px;margin-bottom:8px;cursor:grab;font-size:13px}
.kc .t{display:flex;align-items:center;gap:8px}.kc .av{width:28px;height:28px;font-size:11px}.kc b{font-weight:500}
.kc .m{display:flex;align-items:center;gap:6px;margin-top:8px;font-size:11px;color:var(--ink-muted)}.kc .m svg{width:13px;height:13px}
.kc .fl2{margin-top:6px;font-size:11px;color:var(--flame-ink);display:flex;gap:4px;align-items:center}.kc .fl2 svg{width:13px;height:13px}
.kc.drag{transform:rotate(-2deg);box-shadow:var(--shadow-float);outline:2px solid var(--primary)}
.ghost{height:58px;border-radius:16px;border:1.5px dashed var(--primary);background:color-mix(in oklab,var(--primary-tint) 50%,transparent)}
.kc .tag{margin-inline-start:auto;font:500 11px var(--font-sans);color:var(--gold-ink);background:var(--gold-tint);border-radius:999px;padding:0 8px}
''', '<div class="stage"><div class="bd2">'
 + ''.join(
     f'<section class="col" aria-label="{n}"><div class="ch"><i style="background:var(--{ {"pr": "primary", "wr": "warning", "gd": "gold", "ok": "success"}[k]})"></i>{n}<span class="n">{len(cs) + (12 if k == "pr" else 0)}</span></div>'
     + ''.join(
         f'<div class="kc glass{" drag" if (cn == "جنى طارق") else ""}" tabindex="0"><div class="t"><span class="av">{cn[0]}</span><b>{cn}</b><span class="tag">{g}</span></div>'
         f'<div class="m">{ic("clock")}{tm}</div>{f"<div class=fl2>{ic('alert')}{fl}</div>" if fl else ""}</div>'
         for cn, g, tm, fl in cs)
     + ('<div class="ghost"></div>' if k == 'ok' else '') + '</section>'
     for n, k, cs in cols)
 + '</div></div>'),
'''
# KanbanBoard
لوحة مراحل بالأعمدة، للطلبات اللي بتعدي بمراحل: **القبول** (طلب جديد ← المستندات ← المقابلة ← القرار) و**التوظيف في الموارد البشرية** (متقدم ← فرز ← مقابلة ← عرض ← تعيين). نفس المكوّن، والمراحل من إعداد كل مسار.

- **العمود:** خلفية خفيفة جدًا وحواف `radius-xl`، الهيدر نقطة بلون المرحلة + الاسم + العدد.
- **الكارت:** زجاج 16px: صورة أو حروف أولى، الاسم، شارة `gold` (الصف أو الوظيفة)، ووقت آخر حركة. مشكلة (مستند ناقص، مقابلة اتأجلت) سطر `flame-ink` بأيقونة.
- **السحب:** الكارت المسحوب مايل شوية + `shadow-float` + إطار `primary`، ومكان الإفلات إطار متقطع `primary`. النقل لمرحلة فيها شرط (القرار محتاج تقييم المقابلة) بيفتح الفورم المطلوب أو بيترفض بسبب.
- **بديل للسحب:** قايمة «نقل إلى…» على كل كارت، والكيبورد (Space ثم الأسهم).
- كل نقل بيتسجل في `StatusTimeline` وبيبعت الإشعار المناسب لولي الأمر أو المتقدم.
- الضغط على الكارت بيفتح `ApplicantCard` في `Drawer`. فوق اللوحة فلاتر (السنة، الصف، المسؤول) وبحث.
- على الموبايل: عمود واحد وتابات بالمراحل.
''')

w('ApplicantCard', page(AD, 420, 'كارت المتقدّم: البيانات، المستندات، التقييم، والقرار', '''
.c{border-radius:var(--radius-xl);padding:16px;max-width:620px}
.top{display:flex;gap:14px;align-items:center;padding-bottom:14px;border-bottom:1px solid var(--divider)}
.ph2{width:64px;height:64px;border-radius:20px;background:var(--gold-tint);color:var(--gold-ink);display:grid;place-items:center;font:700 22px var(--font-sans)}
.top b{display:block;font:700 18px/26px var(--font-sans)}.top small{color:var(--ink-muted);font-size:13px}
.top .bd{margin-inline-start:auto}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:16px;padding-top:14px}
h4{margin:0 0 8px;font:500 12px var(--font-sans);color:var(--ink-muted)}
.kv{display:grid;grid-template-columns:auto 1fr;gap:6px 12px;font-size:13px;margin:0}.kv dt{color:var(--ink-muted)}.kv dd{margin:0}
.doc{display:flex;align-items:center;gap:8px;font-size:13px;padding:6px 0}.doc svg{width:16px;height:16px}.doc .ok{color:var(--success)}.doc .no{color:var(--flame-ink)}
.score{display:flex;align-items:baseline;gap:6px;margin-top:10px}.score b{font:700 28px/34px var(--font-sans);font-variant-numeric:tabular-nums}.score span{font-size:12px;color:var(--ink-muted)}
.ac{display:flex;gap:8px;margin-top:14px;padding-top:12px;border-top:1px solid var(--divider)}.ac .sp{flex:1}
.sib{display:inline-flex;gap:4px;align-items:center;font-size:12px;color:var(--primary)}
''', '<div class="stage"><div class="c glass"><div class="top"><span class="ph2">ج</span><div><b>جنى طارق محمود</b><small>تقديم للصف الرابع · 2027/2028 · رقم AP-1182</small><br>'
 f'<span class="sib">{ic("users")}أخت لطالب حالي (آدم — 8/ب)</span></div><span class="bd gd">المقابلة</span></div>'
 '<div class="cols"><div><h4>البيانات</h4><dl class="kv"><dt>تاريخ الميلاد</dt><dd>12/04/2018 (8 سنين)</dd><dt>المدرسة الحالية</dt><dd>مدرسة النيل</dd><dt>ولي الأمر</dt><dd>طارق محمود · <span dir="ltr">0100 222 3344</span></dd></dl>'
 '<h4 style="margin-top:12px">المستندات</h4>'
 f'<div class="doc"><span class="ok">{ic("check")}</span>شهادة الميلاد</div><div class="doc"><span class="ok">{ic("check")}</span>آخر شهادة دراسية</div><div class="doc"><span class="no">{ic("alert")}</span>الكارت الصحي — ناقص</div></div>'
 '<div><h4>التقييم</h4><dl class="kv"><dt>اختبار القبول</dt><dd>42 / 50</dd><dt>المقابلة</dt><dd>7 ديسمبر 10:30 — أ. منى</dd></dl>'
 '<div class="score"><b>4.0</b><span>/ 5 متوسط تقييم المقابلة</span></div></div></div>'
 f'<div class="ac"><button class="b g sm">{ic("message")}مراسلة ولي الأمر</button><span class="sp"></span><button class="b s sm" style="background:var(--flame-tint);color:var(--flame-ink)">اعتذار…</button><button class="b s sm">قايمة الانتظار</button><button class="b p sm">قبول</button></div></div></div>'),
'''
# ApplicantCard
ملف المتقدّم للقبول (بيفتح من `KanbanBoard` في `Drawer` أو صفحة). نفس الفكرة لمتقدّم الوظيفة في الموارد البشرية.

- **الهيدر:** صورة أو الحرف الأول في مربع `gold-tint`، الاسم كامل، الصف المطلوب والسنة ورقم الطلب، وشارة المرحلة. علاقة مهمة تحت الاسم (إخوات في المدرسة، ابن موظف) بلون `primary` لأنها بتأثر في الأولوية والخصم.
- **البيانات:** `dl` مختصرة. **المستندات:** ✓ `success` أو «ناقص» `flame-ink` لكل مستند، والضغط بيفتح الملف.
- **التقييم:** درجة اختبار القبول، ميعاد المقابلة، ومتوسط `Rating` بخط `number`.
- **القرار:** «قبول» أساسي، «قايمة الانتظار» ثانوي، «اعتذار…» بخلفية `flame-tint` وسبب إجباري (والرسالة لولي الأمر من قالب مهذب). كل قرار بيمر بـ `ApprovalRequest` لو المدرسة محتاجة موافقة المدير.
- المقبول بيتحول لطالب بعد دفع رسوم الحجز، وبياناته بتتنقل من غير إعادة إدخال.
''')

trk = [('ok', 'اتقدم الطلب', '1 ديسمبر'), ('ok', 'المستندات اتراجعت', '2 ديسمبر'), ('cur', 'المقابلة', 'الاتنين 7 ديسمبر 10:30 ص'), ('', 'القرار', 'خلال أسبوع من المقابلة'), ('', 'دفع رسوم الحجز', '')]
w('ApplicationTracker', page(AD, 600, 'صفحة متابعة الطلب لولي الأمر على الموبايل', '''
.ph{width:360px;margin:auto;border-radius:30px;border:1px solid var(--glass-border);padding:16px;background:var(--surface-page);font-size:15px;line-height:24px}
.hdr{text-align:center;margin-bottom:14px}.hdr small{display:block;color:var(--ink-muted);font-size:13px}.hdr b{font:700 20px/28px var(--font-sans)}
.hdr code{font:500 12px var(--font-sans);direction:ltr;display:inline-block;padding:2px 10px;border-radius:999px;background:color-mix(in oklab,var(--ink) 6%,transparent);margin-top:4px}
.nx{border-radius:var(--radius-xl);padding:14px;margin-bottom:12px;border:1px solid color-mix(in oklab,var(--gold) 45%,transparent)}
.nx h4{margin:0 0 4px;font:700 15px var(--font-sans)}.nx p{margin:0 0 10px;font-size:14px;color:var(--ink-muted)}
.nx .b{width:100%}
.tl{border-radius:var(--radius-xl);padding:14px}
ol{list-style:none;margin:0;padding:0}
.st{display:flex;gap:12px;position:relative;padding-bottom:14px}
.st::before{content:"";position:absolute;top:28px;bottom:0;inset-inline-start:13px;width:2px;background:var(--border)}.st:last-child::before{display:none}.st.ok::before{background:var(--action)}
.n{width:28px;height:28px;border-radius:50%;flex:none;display:grid;place-items:center;background:var(--surface-card);border:1.5px solid var(--border-strong)}.n svg{width:14px;height:14px;stroke-width:2.5}
.ok .n{background:var(--action);border-color:var(--action);color:var(--on-action)}.cur .n{border-color:var(--action);box-shadow:0 0 0 4px color-mix(in oklab,var(--focus) 25%,transparent)}.cur .n::after{content:"";width:10px;height:10px;border-radius:50%;background:var(--action)}
.st b{display:block;font-weight:500}.st small{display:block;font-size:13px;color:var(--ink-muted)}.st:not(.ok):not(.cur) b{color:var(--ink-muted)}
.help{text-align:center;font-size:13px;color:var(--ink-muted);margin-top:12px}.help a{color:var(--primary)}
''', '<div class="stage"><div class="ph"><div class="hdr"><small>طلب التحاق</small><b>جنى طارق — الصف الرابع</b><br><code>AP-1182</code></div>'
 f'<div class="nx glass"><h4>المطلوب منك دلوقتي</h4><p>ارفع الكارت الصحي قبل المقابلة يوم الاتنين.</p><button class="b p">{ic("upload")}رفع الكارت الصحي</button></div>'
 '<div class="tl glass"><ol>' + ''.join(f'<li class="st {c}"{" aria-current=step" if c == "cur" else ""}><span class="n">{ic("tick") if c == "ok" else ""}</span><div><b>{t}</b><small>{d}</small></div></li>' for c, t, d in trk)
 + '</ol></div><div class="help">عندك سؤال؟ <a href="#">كلّم شؤون القبول</a></div></div></div>'),
'''
# ApplicationTracker
صفحة متابعة الطلب لولي الأمر (بعد التقديم، بالدخول أو برابط + `OtpInput` من غير حساب). موبايل أولًا.

- **فوق:** اسم الطفل والصف ورقم الطلب (`dir="ltr"`) عشان يقدر يذكره في التليفون.
- **«المطلوب منك دلوقتي»:** كارت بإطار `gold` وزرار أساسي واحد (رفع مستند، تأكيد ميعاد، دفع رسوم الحجز). لو مفيش حاجة مطلوبة: «مش مطلوب منك حاجة دلوقتي، هنبلغك».
- **المسار:** نفس `StatusTimeline` بحجم أصغر وكلام لولي الأمر (من غير أسماء الموظفين). الحالية «إمتى» واضحة.
- **النتيجة:** مقبول = كارت `success` وخطوة الدفع. قايمة الانتظار = ترتيبه لو المدرسة بتعرضه. اعتذار = رسالة مهذبة من غير تفاصيل التقييم.
- كل تغيير بيوصل إشعار (SMS/إيميل) فيه رابط الصفحة دي. `body-lg`.
''')

# ================================================================ Finance
inst = [('القسط الأول', '1 سبتمبر', '12,500', 'ok', 'مدفوع'), ('القسط التاني', '15 ديسمبر', '12,500', 'pr', 'قيد المراجعة'),
        ('القسط التالت', '1 مارس', '12,000', 'mu', 'لسه'), ('القسط الرابع', '15 أبريل', '11,000', 'mu', 'لسه')]
w('Invoice', page(FI, 470, 'الفاتورة والأقساط وحالة الدفع', '''
.g{display:grid;grid-template-columns:1fr 1.25fr;gap:14px;align-items:start}
.c{border-radius:var(--radius-xl);padding:16px}
.big{font:700 28px/34px var(--font-sans);font-variant-numeric:tabular-nums}.big small{font:500 13px var(--font-sans);color:var(--ink-muted);margin-inline-start:4px}
.pb{height:10px;border-radius:10px;background:color-mix(in oklab,var(--ink) 8%,transparent);display:flex;overflow:hidden;margin:12px 0 6px;gap:2px}.pb i{height:100%}
.lg{display:flex;gap:12px;font-size:12px;color:var(--ink-muted);flex-wrap:wrap}.lg i{display:inline-block;width:8px;height:8px;border-radius:2px;margin-inline-end:4px}.lg b{color:var(--ink);font-variant-numeric:tabular-nums}
.ln{display:flex;justify-content:space-between;font-size:13px;padding:7px 0;border-bottom:1px solid var(--divider)}.ln:last-child{border:0}.ln .num{font-weight:500}
.ln.dis .num{color:var(--success)}
.ir{display:grid;grid-template-columns:28px 1fr auto auto;gap:10px;align-items:center;padding:10px 0;border-bottom:1px solid var(--divider);font-size:13px}.ir:last-child{border:0}
.ir .k{width:28px;height:28px;border-radius:50%;display:grid;place-items:center;font:700 12px var(--font-sans);background:color-mix(in oklab,var(--ink) 6%,transparent);color:var(--ink-muted)}
.ir.ok .k{background:var(--success-tint);color:var(--success)}.ir.nx{background:color-mix(in oklab,var(--primary-tint) 40%,transparent);border-radius:12px;padding-inline:8px}
.ir b{font-weight:500}.ir small{display:block;color:var(--ink-muted);font-size:12px}
.ir .num{font-weight:700}
''', '<div class="stage"><div class="g"><div class="c glass"><div class="hd"><b>مصروفات 2026/2027</b><small class="end">يوسف — 10/أ</small></div>'
 '<div class="mu" style="font-size:12px">المتبقي</div><div class="big">35,500<small>ج.م من 48,000</small></div>'
 '<div class="pb" role="img" aria-label="مدفوع 12,500، قيد المراجعة 12,500، متبقي 23,000"><i style="width:26%;background:var(--success)"></i><i style="width:26%;background:var(--primary)"></i></div>'
 '<div class="lg"><span><i style="background:var(--success)"></i>مدفوع <b>12,500</b></span><span><i style="background:var(--primary)"></i>قيد المراجعة <b>12,500</b></span><span><i style="background:color-mix(in oklab,var(--ink) 15%,transparent)"></i>لسه <b>23,000</b></span></div>'
 '<div style="margin-top:12px"><div class="ln"><span>المصروفات الدراسية</span><span class="num">45,000</span></div><div class="ln"><span>الكتب والزي</span><span class="num">5,400</span></div><div class="ln dis"><span>خصم إخوات 5%</span><span class="num">−2,400</span></div></div></div>'
 '<div class="c glass"><div class="hd"><b>الأقساط</b><span class="end"><button class="b p sm">' + ic('wallet') + 'دفع القسط التاني</button></span></div>'
 + ''.join(f'<div class="ir {k}{" nx" if j == 1 else ""}"><span class="k">{ic("tick") if k == "ok" else j+1}</span><div><b>{n}</b><small>قبل {d}</small></div><span class="num">{a}</span><span class="bd {k}">{s}</span></div>' for j, (n, d, a, k, s) in enumerate(inst))
 + '</div></div></div>'),
'''
# Invoice
الفاتورة السنوية للطالب وأقساطها وحالة كل قسط. نفس المكوّن في بوابة ولي الأمر (للدفع) وفي المالية (للمتابعة).

- **الملخص:** المتبقي بخط `number` والإجمالي جنبه، وشريط مقسوم: مدفوع `success` / قيد المراجعة `primary` / لسه رمادي، والأرقام مكتوبة تحت.
- **البنود:** المصروفات، الكتب والزي، الباص، الأنشطة، والخصومات بالسالب `success` (إخوات، تفوق، موظف).
- **الأقساط:** صف لكل قسط: الرقم في دايرة (✓ لو مدفوع)، الاسم وآخر ميعاد، المبلغ، والحالة.
- **حالات الدفع** (موحدة في المالية كلها): لسه `mu`، قريب (أقل من 7 أيام) `wr`، متأخر `fl`، قيد المراجعة `pr` (تحويل اترفع ومستني)، مدفوع `ok`، جزئي `wr`، ملغي `mu`.
- القسط الجاي مميز بخلفية `primary-tint`، وزرار الدفع الأساسي له بس.
- الفلوس بـ `Intl.NumberFormat` بعملة المدرسة، `tabular-nums`، ومحاذية للنهاية.
''')

w('Receipt', page(FI, 380, 'الإيصال الرقمي: بيانات الدفع، QR، وإلغاء بطلب', '''
.g{display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:start}
.r{border-radius:var(--radius-xl);padding:18px;position:relative;overflow:hidden}
.r::after{content:"";position:absolute;inset-inline:0;bottom:0;height:10px;background:radial-gradient(circle at 8px -2px,transparent 7px,var(--surface-page) 7.5px) 0 0/16px 10px repeat-x}
.ok2{width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:var(--success-tint);color:var(--success);margin:0 auto 8px}
.amt{text-align:center;font:700 28px/34px var(--font-sans);font-variant-numeric:tabular-nums}.amt small{font-size:13px;color:var(--ink-muted)}
.sub{text-align:center;font-size:12px;color:var(--ink-muted);margin-bottom:12px}
.kv{display:grid;grid-template-columns:auto 1fr;gap:6px 12px;font-size:13px;margin:0;padding-top:12px;border-top:1px dashed var(--border-strong)}.kv dt{color:var(--ink-muted)}.kv dd{margin:0;text-align:end}
.q{display:flex;align-items:center;gap:10px;margin-top:12px;font-size:12px;color:var(--ink-muted)}.q svg{color:var(--ink)}
.void{position:relative}.void .stamp{position:absolute;top:44%;left:50%;transform:translate(-50%,-50%) rotate(-14deg);font:700 34px var(--font-sans);color:var(--flame);opacity:.35;border:3px solid var(--flame);border-radius:12px;padding:0 14px;pointer-events:none}
.void .amt{text-decoration:line-through;color:var(--ink-muted)}
.why{margin-top:10px;padding:10px;border-radius:12px;background:var(--flame-tint);color:var(--flame-ink);font-size:12px}
''', '<div class="stage"><div class="g"><div class="r glass">'
 f'<span class="ok2">{ic("check")}</span><div class="amt">12,500 <small>ج.م</small></div><div class="sub">القسط التاني — يوسف أحمد</div>'
 '<dl class="kv"><dt>رقم الإيصال</dt><dd dir="ltr">RC-2026-004812</dd><dt>التاريخ</dt><dd>3 ديسمبر 2026 10:40 ص</dd><dt>الطريقة</dt><dd>نقدي — الخزنة الرئيسية</dd><dt>استلمه</dt><dd>سارة محمود</dd></dl>'
 f'<div class="q">{qr(5, size=56)}<span>للتحقق امسح الكود<br>كود 7KQ2-M9XD</span><span style="flex:1"></span><button class="b s sm">{ic("download")}PDF</button></div></div>'
 '<div class="r glass void"><span class="stamp">ملغي</span>'
 f'<span class="ok2" style="background:var(--flame-tint);color:var(--flame-ink)">{ic("x")}</span><div class="amt">1,800 <small>ج.م</small></div><div class="sub">اشتراك الباص — ديسمبر</div>'
 '<dl class="kv"><dt>رقم الإيصال</dt><dd dir="ltr">RC-2026-004790</dd><dt>اتلغى</dt><dd>3 ديسمبر — بموافقة م. المالية</dd></dl>'
 '<div class="why">السبب: اتدفع مرتين بالغلط، والمبلغ اترحّل للقسط الجاي.</div></div></div></div>'),
'''
# Receipt
الإيصال الرقمي بعد أي دفع (في البوابة والمالية)، ونسخته المطبوعة على `PdfTemplate`.

- **فوق:** ✓ في دايرة `success`، المبلغ بخط `number`، والبند واسم الطالب.
- **التفاصيل** بعد خط متقطع: رقم الإيصال (`dir="ltr"`)، التاريخ والوقت، طريقة الدفع والخزنة أو البنك، ومين استلم.
- **QR + كود قصير** للتحقق، وزرار PDF. الحافة السفلية متقطعة زي الإيصال الورق.
- **الإيصال ما بيتحذفش.** الإلغاء بـ `ApprovalRequest` (مدير المالية) وسبب إجباري؛ بعدها: ختم «ملغي» مايل `flame` شفاف، المبلغ مشطوب، وسطر السبب ومين وافق. رقمه بيفضل محجوز في التسلسل.
- أرقام الإيصالات متسلسلة لكل خزنة وسنة، ومش بتتكرر.
''')

w('TransferReview', page(FI, 440, 'تحويل بنكي «قيد المراجعة»: ولي الأمر يرفع، والمالية تراجع', '''
.g{display:grid;grid-template-columns:1fr 1.3fr;gap:14px;align-items:start}
.c{border-radius:var(--radius-xl);padding:16px}
.st{display:flex;gap:12px;align-items:center;padding:12px;border-radius:16px;background:var(--primary-tint);color:var(--primary);margin-bottom:12px}.st b{display:block;font:700 14px var(--font-sans)}.st small{color:var(--ink);font-size:12px}
.st .ic2{width:40px;height:40px;border-radius:12px;display:grid;place-items:center;background:var(--surface-card)}
.kv{display:grid;grid-template-columns:auto 1fr;gap:6px 12px;font-size:13px;margin:0}.kv dt{color:var(--ink-muted)}.kv dd{margin:0}
.img{aspect-ratio:4/3;border-radius:16px;background:color-mix(in oklab,var(--ink) 6%,transparent);display:grid;place-items:center;color:var(--ink-muted);position:relative;border:1px solid var(--border)}
.img .sl{width:70%;background:var(--surface-card);border-radius:8px;padding:12px;font-size:11px;line-height:18px;color:var(--ink);box-shadow:var(--shadow-card)}
.img .zm{position:absolute;bottom:8px;inset-inline-end:8px}
.cmp{display:grid;grid-template-columns:1fr auto 1fr;gap:6px 10px;font-size:13px;margin:12px 0;align-items:center}.cmp .h{font-size:11px;color:var(--ink-muted)}
.cmp .m{color:var(--success)}.cmp .x{color:var(--flame-ink)}.cmp svg{width:15px;height:15px}
.ac{display:flex;gap:8px;padding-top:12px;border-top:1px solid var(--divider)}.ac .sp{flex:1}
''', '<div class="stage"><div class="g"><div class="c glass">'
 f'<div class="st"><span class="ic2">{ic("hourglass")}</span><div><b>قيد المراجعة</b><small>المالية بتراجع التحويل خلال يومين عمل</small></div></div>'
 '<dl class="kv"><dt>المبلغ</dt><dd class="num">12,500 ج.م</dd><dt>البند</dt><dd>القسط التاني</dd><dt>اترفع</dt><dd>2 ديسمبر 9:12 م</dd></dl>'
 '<p class="mu" style="font-size:12px;margin:12px 0 0">القسط بيبان «قيد المراجعة» ومش بيتحسب متأخر لحد القرار.</p></div>'
 '<div class="c glass"><div class="hd"><b>مراجعة تحويل — يوسف أحمد</b><span class="end bd pr">قيد المراجعة</span></div>'
 f'<div class="img"><div class="sl"><b>بنك مصر</b><br>تحويل لحظي<br>المبلغ: 12,500.00 EGP<br>المرجع: 88213400917</div><button class="b o sm ic zm" aria-label="تكبير">{ic("search")}</button></div>'
 '<div class="cmp"><span class="h">المطلوب</span><span></span><span class="h">في الإيصال</span>'
 f'<span class="num">12,500</span><span class="m">{ic("check")}</span><span class="num">12,500.00</span>'
 f'<span>حساب المدرسة</span><span class="m">{ic("check")}</span><span>…4471</span>'
 f'<span>المرجع</span><span class="x">{ic("alert")}</span><span>مش لاقيينه في كشف البنك لسه</span></div>'
 '<div class="ac"><button class="b s sm" style="background:var(--flame-tint);color:var(--flame-ink)">رفض…</button><button class="b g sm">طلب صورة أوضح</button><span class="sp"></span><button class="b p sm">تأكيد الاستلام</button></div></div></div></div>'),
'''
# TransferReview
الدفع بالتحويل البنكي: ولي الأمر بيرفع صورة التحويل (`FileUpload`)، والقسط بيبقى «قيد المراجعة» لحد ما المالية تأكد.

- **عند ولي الأمر:** كارت `primary-tint` بأيقونة `hourglass` + «قيد المراجعة» + المدة المتوقعة، وبيانات اللي اترفع. القسط مش بيتحسب متأخر في الفترة دي.
- **عند المالية:** صورة الإيصال كبيرة بزرار تكبير، وجنبها مقارنة «المطلوب ↔ في الإيصال» (المبلغ، الحساب، المرجع) بعلامة ✓ `success` أو تنبيه `flame-ink`.
- **الإجراءات:** «تأكيد الاستلام» أساسي (بيعمل `Receipt` وبيبلّغ ولي الأمر)، «طلب صورة أوضح» (بيرجّع الطلب)، و«رفض…» بسبب إجباري.
- المبلغ الجزئي: تأكيد بالمبلغ الفعلي، والباقي بيفضل على القسط.
- قايمة المراجعة في المالية: `DataTable` بالأقدم أولًا، والطلب اللي عدّى المدة شارة `warning`.
''')

w('CashClose', page(FI, 470, 'إقفال الخزنة اليومي: المتوقع والفعلي والفرق', '''
.g{display:grid;grid-template-columns:1.2fr 1fr;gap:14px;align-items:start}
.c{border-radius:var(--radius-xl);padding:16px}
.ln{display:grid;grid-template-columns:1fr auto;gap:8px;padding:8px 0;border-bottom:1px solid var(--divider);font-size:13px}.ln:last-child{border:0}.ln .num{font-weight:500}
.ln small{color:var(--ink-muted);font-size:12px;margin-inline-start:4px}
.tot{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:12px}
.tot div{border-radius:14px;padding:10px;background:color-mix(in oklab,var(--ink) 4%,transparent)}.tot span{display:block;font-size:11px;color:var(--ink-muted)}.tot b{font:700 18px/24px var(--font-sans);font-variant-numeric:tabular-nums}
.tot .df{background:var(--flame-tint)}.tot .df b{color:var(--flame-ink)}
.den{display:grid;grid-template-columns:auto 70px 1fr;gap:6px 10px;align-items:center;font-size:13px}
.den .i{height:34px;padding:0 8px;justify-content:center;font-variant-numeric:tabular-nums}
.den .num{text-align:end;color:var(--ink-muted)}
.ac{display:flex;gap:8px;margin-top:14px;padding-top:12px;border-top:1px solid var(--divider)}.ac .sp{flex:1}
.err2 .i{border-color:var(--flame)}
''', '<div class="stage"><div class="g"><div class="c glass"><div class="hd"><b>إقفال الخزنة الرئيسية</b><small>الخميس 3 ديسمبر · سارة محمود</small><span class="end bd wr">مفتوحة</span></div>'
 '<div class="ln"><span>رصيد أول اليوم</span><span class="num">5,000</span></div>'
 '<div class="ln"><span>تحصيل نقدي<small>23 إيصال</small></span><span class="num">186,300</span></div>'
 '<div class="ln"><span>مصروفات نثرية<small>3 أذون</small></span><span class="num">−1,250</span></div>'
 '<div class="ln"><span>توريد للبنك</span><span class="num">−150,000</span></div>'
 '<div class="tot"><div><span>المتوقع</span><b>40,050</b></div><div><span>الفعلي (العد)</span><b>39,850</b></div><div class="df"><span>الفرق</span><b>−200</b></div></div></div>'
 '<div class="c glass"><div class="hd"><b>عد النقدية</b></div><div class="den">'
 + ''.join(f'<span>{d} ج.م ×</span><span class="i">{n}</span><span class="num">{d*n:,}</span>' for d, n in [(200, 150), (100, 85), (50, 26), (20, 15), (10, 10)])
 + f'</div><div class="err" style="margin-top:12px"><label class="l">سبب الفرق <span style="color:var(--flame)">*</span></label><div class="i ph">اكتب سبب العجز…</div><div class="hint">{ic("alert")}فيه عجز 200 ج.م؛ السبب إجباري قبل الإقفال.</div></div>'
 f'<div class="ac"><span class="sp"></span><button class="b s sm">{ic("printer")}طباعة المحضر</button><button class="b p sm" disabled>{ic("lock")}إقفال الخزنة</button></div></div></div></div>'),
'''
# CashClose
إقفال الخزنة آخر اليوم: مطابقة المتوقع (من النظام) مع الفعلي (العد).

- **الحركة:** رصيد أول اليوم، التحصيل النقدي بعدد الإيصالات، المصروفات النثرية، التوريد للبنك. كل سطر بيفتح تفاصيله.
- **3 خانات:** المتوقع، الفعلي، والفرق. الفرق صفر `success`، عجز أو زيادة خلفية `flame-tint` ورقم `flame-ink` بالإشارة.
- **عد النقدية:** فئة × عدد = مبلغ، والمجموع بيروح للفعلي لوحده.
- **فيه فرق:** السبب إجباري، والإقفال بيحتاج موافقة مدير المالية (`ApprovalRequest`) لو الفرق أكبر من الحد المسموح.
- **بعد الإقفال:** `LockedState` لليوم ده، محضر مطبوع على `PdfTemplate` بالتوقيعات، ورصيد بكرة بيبدأ من الفعلي. مفيش إيصال نقدي جديد على يوم مقفول.
- الأرقام `tabular-nums` ومحاذية للنهاية.
''')

# ================================================================ Communication
w('ChatThread', page(CO, 520, 'محادثة بين ولي الأمر والمعلم بعلامة القراية', '''
.c{border-radius:var(--radius-xl);max-width:560px;display:flex;flex-direction:column;min-height:480px;overflow:hidden;padding:0}
.ch{display:flex;align-items:center;gap:10px;padding:12px 14px;border-bottom:1px solid var(--divider)}.ch b{display:block;font:700 14px var(--font-sans)}.ch small{font-size:12px;color:var(--ink-muted)}
.ch .bd{margin-inline-start:auto}
.ms{flex:1;padding:14px;display:flex;flex-direction:column;gap:8px}
.day{align-self:center;font-size:11px;color:var(--ink-muted);padding:2px 10px;border-radius:999px;background:color-mix(in oklab,var(--ink) 5%,transparent)}
.m{max-width:76%;padding:8px 12px;border-radius:18px;font-size:14px;line-height:22px}
.m .t{display:flex;align-items:center;gap:4px;justify-content:flex-end;font-size:10px;margin-top:2px;opacity:.8}.m .t svg{width:14px;height:14px}
.in{align-self:flex-start;background:var(--surface-card);border:1px solid var(--border);border-end-start-radius:6px}
.out{align-self:flex-end;background:var(--action);color:var(--on-action);border-end-end-radius:6px}
.rd{color:inherit}
.att{display:flex;align-items:center;gap:8px;padding:6px 8px;border-radius:12px;background:color-mix(in oklab,currentColor 10%,transparent);margin-bottom:4px;font-size:12px}
.ty{align-self:flex-start;font-size:12px;color:var(--ink-muted)}
.cmp{display:flex;gap:8px;align-items:center;padding:10px;border-top:1px solid var(--divider)}
.cmp .i{flex:1;height:42px;border-radius:999px}
.note{font-size:11px;color:var(--ink-muted);text-align:center;padding:0 14px 8px}
''', '<div class="stage"><div class="c glass"><div class="ch"><span class="av g">هـ</span><div><b>أ. هالة محمود</b><small>رياضيات · بخصوص يوسف (10/أ)</small></div><span class="bd mu">الرد خلال يوم عمل</span></div>'
 '<div class="ms" aria-live="polite"><span class="day">امبارح</span>'
 f'<div class="m out">صباح الخير يا أستاذة، يوسف مش فاهم مسائل الكسور في الواجب. ممكن نعرف نذاكرها إزاي؟<div class="t">9:12 م <span class="rd" aria-label="اتقرت">{ic("check")}</span></div></div>'
 f'<div class="m in"><div class="att">{ic("file-text")}شرح-الكسور.pdf</div>أهلًا بحضرتك. ده ملخص الدرس، وهراجع معاه بكرة في الحصة.<div class="t">8:05 ص</div></div>'
 '<span class="day">النهارده</span>'
 f'<div class="m out">شكرًا جدًا 🙏<div class="t">8:20 ص <span aria-label="اتبعتت، لسه ماتقرتش">{ic("tick")}</span></div></div>'
 '<span class="ty">أ. هالة بتكتب…</span></div>'
 f'<div class="cmp"><button class="b g ic" aria-label="إرفاق ملف">{ic("paperclip")}</button><div class="i ph">اكتب رسالة…</div><button class="b p ic" aria-label="إرسال">{ic("send")}</button></div>'
 '<div class="note">المحادثات بتتحفظ، والإدارة تقدر تراجعها لو فيه شكوى.</div></div></div>'),
'''
# ChatThread
محادثة نصية بين ولي الأمر والمعلم (أو الأخصائي، أو الإدارة) بخصوص طالب معيّن.

- **الهيدر:** صورة ودور الطرف التاني، و«بخصوص يوسف (10/أ)»، وشارة وقت الرد المتوقع.
- **الفقاعات:** المبعوتة في النهاية بخلفية `action`، والواصلة في البداية `surface-card` بإطار. حواف 18px والركن ناحية المرسل 6px. فاصل اليوم في النص.
- **علامة القراية:** ✓ واحدة = اتبعتت، ✓ في دايرة = اتقرت، والوقت جنبها. `aria-label` بيقول الحالة بالكلام.
- «بيكتب…» و الرسايل الجديدة بتوصل لحظيًا (SignalR)، والمنطقة `aria-live="polite"`.
- **المرفقات:** صور وPDF بـ `FileUpload` (10 ميجا)، بتظهر كصف جوه الفقاعة.
- **الكتابة:** إرفاق، الخانة (pill)، وزرار إرسال أساسي. Enter يبعت وShift+Enter سطر جديد.
- سطر صغير إن المحادثة محفوظة ومراجَعة. المعلم ممكن يحدد ساعات الرد، وبرّاها رسالة تلقائية.
- مفيش محادثة بين ولي أمر وولي أمر، ولا بين طالب ومعلم من غير إعداد المدرسة.
''')

w('AnnouncementComposer', page(CO, 520, 'إنشاء إعلان واختيار الجمهور بالعدد', '''
.g{display:grid;grid-template-columns:1.3fr 1fr;gap:14px;align-items:start}
.c{border-radius:var(--radius-xl);padding:16px}
.f{margin-bottom:12px}
textarea.i{height:100px;padding:10px 14px;line-height:22px;resize:none}
.aud{display:flex;flex-wrap:wrap;gap:6px}
.ch2{display:inline-flex;align-items:center;gap:6px;height:32px;padding:0 12px;border-radius:999px;border:1px solid var(--border);font:500 13px var(--font-sans);background:var(--surface-card)}
.ch2.on{background:var(--primary-tint);color:var(--primary);border-color:transparent}.ch2 svg{width:15px;height:15px}
.chn{display:flex;gap:14px;font-size:13px}.chn label{display:flex;gap:6px;align-items:center}
.cb{width:18px;height:18px;border-radius:6px;display:grid;place-items:center;background:var(--action);color:var(--on-action)}.cb svg{width:13px;height:13px;stroke-width:2.6}
.cb.off{background:transparent;border:1.5px solid var(--border-strong)}
.rc{border-radius:16px;padding:12px;background:color-mix(in oklab,var(--primary-tint) 50%,transparent);margin-bottom:12px}
.rc b{font:700 24px/30px var(--font-sans);font-variant-numeric:tabular-nums;color:var(--primary)}.rc span{font-size:12px;color:var(--ink-muted);display:block}
.pv{border-radius:16px;padding:12px;border:1px solid var(--border);background:var(--surface-card)}
.pv .t{display:flex;gap:8px;align-items:center;font-size:12px;color:var(--ink-muted);margin-bottom:6px}.pv .t svg{width:15px;height:15px;color:var(--primary)}
.pv b{display:block;font-size:14px}.pv p{margin:4px 0 0;font-size:13px;color:var(--ink-muted);line-height:20px}
.ac{display:flex;gap:8px;margin-top:12px}.ac .b{flex:1}
''', '<div class="stage"><div class="g"><div class="c glass"><div class="hd"><b>إعلان جديد</b></div>'
 '<div class="f"><label class="l">العنوان</label><div class="i f">رحلة الصف العاشر للأقصر</div></div>'
 '<div class="f"><label class="l">النص</label><textarea class="i">الرحلة من 20 لـ 22 يناير. آخر ميعاد للموافقة والدفع 10 يناير. التفاصيل في المرفق.</textarea></div>'
 '<div class="f"><label class="l">الجمهور</label><div class="aud">'
 f'<span class="ch2 on">{ic("users")}أولياء أمور العاشر</span><span class="ch2 on">{ic("school")}طلاب العاشر</span><span class="ch2">{ic("briefcase")}معلمين العاشر</span><span class="ch2">{ic("plus")}فلتر تاني</span></div></div>'
 f'<div class="f"><label class="l">قنوات الإرسال</label><div class="chn"><label><span class="cb">{ic("tick")}</span>التطبيق</label><label><span class="cb">{ic("tick")}</span>SMS</label><label><span class="cb off"></span>الإيميل</label></div></div>'
 '<div class="f"><label class="l">مع الإعلان</label><div class="aud"><span class="ch2 on">' + ic('clipboard-check') + 'طلب موافقة ولي الأمر</span><span class="ch2">' + ic('paperclip') + 'مرفق</span></div></div></div>'
 '<div class="c glass"><div class="rc"><b>184</b><span>ولي أمر + 96 طالب هيوصلهم · 184 رسالة SMS من الرصيد</span></div>'
 f'<div class="pv"><div class="t">{ic("megaphone")}معاينة الإشعار</div><b>رحلة الصف العاشر للأقصر</b><p>الرحلة من 20 لـ 22 يناير. آخر ميعاد للموافقة والدفع 10 يناير…</p></div>'
 f'<div class="ac"><button class="b s">{ic("clock")}جدولة</button><button class="b p">{ic("send")}إرسال</button></div></div></div></div>'),
'''
# AnnouncementComposer
إنشاء إعلان (أو رسالة جماعية) واختيار مين يوصله.

- **المحتوى:** عنوان + نص + مرفق اختياري، بالعربي والإنجليزي (تاب لكل لغة، والمستلم بيشوف لغته).
- **الجمهور:** chips للمجموعات الجاهزة (أولياء أمور، طلاب، معلمين) × (مدرسة كلها، مرحلة، صف، فصل، فريق، باص)، و«فلتر تاني» للأفراد بـ `Combobox`. اللي بيقدر يختاره حسب صلاحيته (المعلم = فصوله بس).
- **العدد الحي:** كارت `primary-tint` بعدد اللي هيوصلهم، وتكلفة الـ SMS من رصيد المدرسة قبل الإرسال.
- **القنوات:** التطبيق دايمًا، وSMS والإيميل اختياري.
- **إضافات:** «طلب موافقة ولي الأمر» (بيعمل `ConsentForm` مع الإعلان ومتابعة مين وافق).
- **المعاينة:** شكل الإشعار على الموبايل.
- «إرسال» أساسي و«جدولة» ثانوي (بـ `DatePicker` و`TimePicker`). الإرسال لأكتر من 500 أو للمدرسة كلها محتاج موافقة (`ApprovalRequest`).
- بعد الإرسال: إحصائية وصل / اتقرا لكل قناة.
''')

w('ConsentForm', page(CO, 540, 'موافقة ولي الأمر على رحلة أو نشر صور', '''
.g{display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:start}
.ph{border-radius:30px;border:1px solid var(--glass-border);padding:16px;background:var(--surface-page);font-size:15px;line-height:24px}
.hdr{display:flex;gap:10px;align-items:center;margin-bottom:12px}.hdr .ic2{width:44px;height:44px;border-radius:14px;display:grid;place-items:center;background:var(--gold-tint);color:var(--gold-ink)}
.hdr b{display:block;font:700 16px/22px var(--font-sans)}.hdr small{font-size:12px;color:var(--ink-muted)}
.kv{display:grid;grid-template-columns:auto 1fr;gap:4px 12px;font-size:14px;margin:0 0 12px}.kv dt{color:var(--ink-muted)}.kv dd{margin:0}
.ch{display:flex;flex-direction:column;gap:8px;margin-bottom:12px}
.op{display:flex;gap:10px;align-items:center;padding:12px;border-radius:16px;border:1.5px solid var(--border);background:var(--surface-card);font-size:14px}
.op .r{width:20px;height:20px;border-radius:50%;border:1.5px solid var(--border-strong);flex:none}
.op.on{border-color:var(--action);background:color-mix(in oklab,var(--primary-tint) 55%,var(--surface-card))}.op.on .r{border:6px solid var(--action)}
.sig{font-size:12px;color:var(--ink-muted);margin-bottom:10px;display:flex;gap:6px}.sig svg{width:15px;height:15px}
.ph .b{width:100%;height:48px}
.c{border-radius:var(--radius-xl);padding:16px}
.pr{display:flex;justify-content:space-between;font-size:13px;margin-bottom:6px}.pr b{font-variant-numeric:tabular-nums}
.pb{height:10px;border-radius:10px;background:color-mix(in oklab,var(--ink) 8%,transparent);display:flex;overflow:hidden;gap:2px;margin-bottom:8px}
.lg{display:flex;gap:12px;font-size:12px;color:var(--ink-muted);margin-bottom:12px}.lg i{display:inline-block;width:8px;height:8px;border-radius:2px;margin-inline-end:4px}
.rw{display:flex;align-items:center;gap:8px;padding:8px 0;border-bottom:1px solid var(--divider);font-size:13px}.rw:last-child{border:0}.rw .bd{margin-inline-start:auto}.rw .av{width:28px;height:28px;font-size:11px}
''', '<div class="stage"><div class="g"><div class="ph">'
 f'<div class="hdr"><span class="ic2">{ic("bus")}</span><div><b>موافقة على رحلة الأقصر</b><small>يوسف · آخر ميعاد 10 يناير</small></div></div>'
 '<dl class="kv"><dt>المواعيد</dt><dd>20 – 22 يناير</dd><dt>التكلفة</dt><dd>4,500 ج.م (بتتضاف للفاتورة)</dd><dt>المشرفين</dt><dd>أ. نادر، أ. دينا</dd></dl>'
 '<div class="ch" role="radiogroup" aria-label="القرار"><div class="op on" role="radio" aria-checked="true"><span class="r"></span>موافق إن يوسف يشترك</div><div class="op" role="radio" aria-checked="false"><span class="r"></span>مش موافق</div></div>'
 f'<div class="sig">{ic("shield-check")}موافقتك بتتسجل باسمك (أحمد محمد) والوقت، وتقدر تلغيها لحد 10 يناير.</div>'
 '<button class="b p">تأكيد الموافقة</button></div>'
 '<div class="c glass"><div class="hd"><b>متابعة الموافقات — رحلة الأقصر</b></div>'
 '<div class="pr"><span>ردّوا</span><b>71 من 96</b></div><div class="pb" role="img" aria-label="64 وافق، 7 رفض، 25 لسه"><i style="width:67%;background:var(--success)"></i><i style="width:7%;background:var(--flame)"></i></div>'
 '<div class="lg"><span><i style="background:var(--success)"></i>وافق 64</span><span><i style="background:var(--flame)"></i>رفض 7</span><span><i style="background:color-mix(in oklab,var(--ink) 15%,transparent)"></i>لسه 25</span></div>'
 '<div class="rw"><span class="av">ي</span>يوسف أحمد<span class="bd ok">وافق</span></div><div class="rw"><span class="av">ل</span>ليلى ماجد<span class="bd fl">رفض</span></div><div class="rw"><span class="av">ز</span>زياد سامي<span class="bd mu">لسه</span></div>'
 f'<button class="b s sm" style="margin-top:10px">{ic("bell")}تذكير الـ 25</button></div></div></div>'),
'''
# ConsentForm
موافقة ولي الأمر على حاجة بعينها: رحلة، نشاط، نشر صور الطالب، علاج في العيادة، استخدام بيانات.

- **عند ولي الأمر (موبايل):** أيقونة النوع في مربع `gold-tint`، العنوان، اسم الابن وآخر ميعاد، والتفاصيل المهمة (مواعيد، تكلفة، مشرفين) في `dl`.
- **الاختيار:** كارتين كبار (موافق / مش موافق) من غير اختيار افتراضي، وزرار «تأكيد» أساسي. الرفض ممكن يطلب سبب اختياري.
- **الإقرار:** سطر بيقول إن الموافقة بتتسجل بالاسم والوقت، وإمتى ممكن تتلغي.
- **موافقة النشر (الخصوصية):** مرة في السنة من ملف الطالب، وليها أثر في `PhotoAlbum` (الطالب اللي مش موافق مش بيظهر في الصور المنشورة).
- **عند المدرسة:** شريط مقسوم وافق `success` / رفض `flame` / لسه، والأرقام مكتوبة، وقايمة بالحالة لكل طالب، و«تذكير اللي لسه».
- لو التكلفة موجودة، الموافقة بتضيف البند للفاتورة لوحدها.
''')

print('m4 ok')
