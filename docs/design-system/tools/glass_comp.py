import os
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from glass_common import page,ic
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','components')+'/'
def w(name,html,readme=None):
    os.makedirs(P+name,exist_ok=True);open(P+name+'/preview.html','w').write(html)
    if readme: open(P+name+'/README.md','w').write(readme)

# ---------- Button
w('Button',page('<!-- @dsCard group="الإجراءات" height=210 subtitle="أساسي، ثانوي، شفاف، خطر، أيقونة، زجاج، معطل" -->','''
.row{display:flex;gap:10px;flex-wrap:wrap;align-items:center}.row+.row{margin-top:14px}
.b{font:500 14px/20px var(--font-sans);height:42px;padding:0 18px;border-radius:12px;border:0;cursor:pointer;display:inline-flex;gap:8px;align-items:center;transition:transform .12s,box-shadow .15s,background .15s}
.b:active{transform:translateY(1px)}
.p{background:var(--action);color:var(--on-action);box-shadow:0 8px 20px -10px var(--action),inset 0 1px 0 rgba(255,255,255,.18)}.p:hover{background:var(--action-hover)}
.s{background:var(--primary-tint);color:var(--primary)}.s:hover{background:color-mix(in oklab,var(--primary-tint) 80%,var(--primary))}
.g{background:transparent;color:var(--primary)}.g:hover{background:color-mix(in oklab,var(--primary) 8%,transparent)}
.d{background:var(--flame);color:var(--on-flame);box-shadow:0 8px 20px -10px var(--flame)}
.o{width:42px;padding:0;justify-content:center;background:var(--surface-card);color:var(--ink);border:1px solid var(--border);box-shadow:inset 0 1px 0 var(--glass-highlight)}
.gl{color:var(--ink)}
.b[disabled]{opacity:.45;cursor:not-allowed;box-shadow:none}
.sm{height:34px;padding:0 12px;font-size:13px;border-radius:10px}
''','<div class="stage"><div class="row">'
+f'<button class="b p">{ic("calendar-check")}تسجيل الحضور</button>'
+f'<button class="b s">{ic("download")}تصدير</button>'
+'<button class="b g">إلغاء</button>'
+f'<button class="b d">{ic("flame")}مراجعة الآن</button></div><div class="row">'
+f'<button class="b o" aria-label="إضافة">{ic("plus")}</button>'
+f'<button class="b gl glass">{ic("filter")}فلترة</button>'
+'<button class="b p sm">حفظ</button><button class="b s sm">مسودة</button>'
+'<button class="b p" disabled>اعتماد الدرجات</button></div></div>'),
'''# Button
الأزرار بالشكل الجديد: ارتفاع 42px، حواف 12px، ولمعة خفيفة من فوق.

- **أساسي** (`action` / `on-action`): كحلي في الفاتح وذهبي في الغامق، وتحته ظل ناعم بنفس اللون. واحد بس في كل منطقة.
- **ثانوي** (`primary-tint` + `primary`)، **شفاف** (كلام `primary` من غير خلفية)، **خطر** (`flame` + `on-flame`) للإجراءات المستعجلة أو اللي مش بترجع.
- **أيقونة بس:** مربع 42px بخلفية `surface-card` وإطار، ولازم `aria-label`.
- **زجاج:** للأزرار اللي فوق صورة أو خلفية ملونة (فلترة فوق خريطة، إجراء فوق صورة الطالب).
- **صغير:** 34px لصفوف الجداول والأدوات.
- **معطل:** شفافية 45% من غير ظل، ومعاه سبب مكتوب جنبه أو في التلميح.
- الضغط بينزل الزرار 1px؛ حلقة التركيز `focus`.
''')

# ---------- Badge
w('Badge',page('<!-- @dsCard group="الحالات" height=120 subtitle="حاضر، متأخر، غائب، ذهبي، معلومة، زجاج" -->','''
.row{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.c{display:inline-flex;align-items:center;gap:6px;font:500 12px/18px var(--font-sans);padding:3px 10px 3px 12px;border-radius:var(--radius-pill);border:1px solid color-mix(in oklab,currentColor 18%,transparent)}
.c::before{content:"";width:6px;height:6px;border-radius:50%;background:currentColor}
.ph{position:relative;height:56px;width:150px;border-radius:12px;overflow:hidden;background:linear-gradient(135deg,var(--primary),var(--chart-3))}
.ph .c{position:absolute;inset-block-start:8px;inset-inline-start:8px;color:var(--ink)}
''','<div class="stage"><div class="row">'
'<span class="c" style="background:var(--success-tint);color:var(--success)">حاضر</span>'
'<span class="c" style="background:var(--warning-tint);color:var(--warning)">متأخر</span>'
'<span class="c" style="background:var(--flame-tint);color:var(--flame-ink)">غائب</span>'
'<span class="c" style="background:var(--gold-tint);color:var(--gold-ink)">الصف العاشر</span>'
'<span class="c" style="background:var(--primary-tint);color:var(--primary)">قيد المراجعة</span>'
'<span class="ph"><span class="c glass">منتخب A</span></span></div></div>'),
'''# Badge
شارة حالة: pill فيها نقطة بلون الحالة + الكلمة، وإطار خفيف من نفس اللون.

- حاضر `success`، متأخر `warning`، غائب `flame-ink` على `flame-tint`، الصف أو الترم `gold-ink` على `gold-tint`، قيد المراجعة `primary` على `primary-tint`.
- الكلمة مكتوبة دايمًا، فاللون مش هو الوسيلة الوحيدة.
- **زجاج:** شارة فوق صورة أو خلفية ملونة (صورة اللاعب، لوجو الفريق) بخلفية `glass` وكلام `ink`.
''')

# ---------- Alert
w('Alert',page('<!-- @dsCard group="الحالات" height=170 subtitle="تنبيه عاجل ومعلومة" -->','''
.w{display:grid;gap:10px}
.a{display:flex;align-items:center;gap:12px;border-radius:var(--radius-lg);padding:10px 14px;font:400 14px/22px var(--font-sans);border:1px solid;box-shadow:inset 0 1px 0 var(--glass-highlight)}
.chip{width:32px;height:32px;border-radius:10px;display:grid;place-items:center;flex:none}
.a a{color:inherit;font-weight:500;margin-inline-start:auto;text-decoration:none;padding:4px 10px;border-radius:8px;background:color-mix(in oklab,currentColor 10%,transparent)}
.x{background:none;border:0;color:inherit;opacity:.6;cursor:pointer;padding:4px;display:grid}
''','<div class="stage"><div class="w">'
f'<div class="a" role="alert" style="background:var(--flame-tint);color:var(--flame-ink);border-color:color-mix(in oklab,var(--flame) 40%,transparent)"><span class="chip" style="background:var(--flame);color:var(--on-flame)">{ic("flame")}</span>3 طلاب وصلوا لحد الإنذار الأول في الغياب<a href="#">مراجعة</a></div>'
f'<div class="a" style="background:var(--primary-tint);color:var(--primary);border-color:color-mix(in oklab,var(--primary) 18%,transparent)"><span class="chip" style="background:color-mix(in oklab,var(--primary) 14%,transparent)">{ic("info")}</span>موعد قفل رصد الدرجات يوم الخميس<a href="#">التفاصيل</a><button class="x" aria-label="إخفاء">{ic("x")}</button></div>'
'</div></div>'),
'''# Alert
شريط تنبيه فوق محتوى الصفحة لحاجة محتاجة تتشاف أو تتعمل.

- حواف 14px، والأيقونة جوه مربع صغير ملون، والإجراء زرار صغير في الآخر.
- **عاجل:** `flame-tint` + `flame-ink`، والمربع `flame` بأيقونة `on-flame`. واحد بس في الصفحة، ومش بيتقفل لحد ما يتحل.
- **معلومة:** `primary-tint` + `primary`، وممكن تتقفل بـ X.
- العاجل `role="alert"`.
''')

# ---------- KpiCard
w('KpiCard',page('<!-- @dsCard group="البيانات" height=180 subtitle="مؤشر عادي ومؤشر مقلق" -->','''
.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:14px}
.k{padding:16px 18px;position:relative;overflow:hidden;border-radius:var(--radius-lg)}
.top{display:flex;justify-content:space-between;align-items:center;padding-bottom:10px;border-bottom:1px solid var(--divider)}
.l{font:400 13px/18px var(--font-sans);color:var(--ink-muted)}
.chip{width:34px;height:34px;border-radius:11px;display:grid;place-items:center;background:var(--primary-tint);color:var(--primary)}
.n{font:700 30px/38px var(--font-sans);color:var(--ink);margin-top:8px;font-variant-numeric:tabular-nums}
.t{display:inline-flex;align-items:center;gap:4px;font-size:12px;padding:2px 8px;border-radius:var(--radius-pill);margin-top:4px}
.t svg{width:14px;height:14px}
.bad{border-color:color-mix(in oklab,var(--flame) 35%,var(--border))}
.bad::after{content:"";position:absolute;inset-inline-start:0;inset-block:14px;width:3px;border-radius:3px;background:var(--flame)}
''','<div class="stage"><div class="g">'
f'<div class="k card"><div class="top"><span class="l">حضور النهارده</span><span class="chip">{ic("users")}</span></div><div class="n">96%</div><span class="t" style="background:var(--success-tint);color:var(--success)">{ic("trend-up")}412 من 429</span></div>'
f'<div class="k card bad"><div class="top"><span class="l">غياب بدون عذر</span><span class="chip" style="background:var(--flame-tint);color:var(--flame-ink)">{ic("flame")}</span></div><div class="n" style="color:var(--flame-ink)">11</div><span class="t" style="background:var(--flame-tint);color:var(--flame-ink)">{ic("trend-up")}+4 عن امبارح</span></div>'
f'<div class="k card"><div class="top"><span class="l">درجات منتظرة</span><span class="chip" style="background:var(--gold-tint);color:var(--gold-ink)">{ic("clock")}</span></div><div class="n">23</div><span class="t" style="background:var(--primary-tint);color:var(--primary)">للاعتماد</span></div>'
'</div></div>'),
'''# KpiCard
كارت مؤشر في لوحة الدور: اسم، أيقونة في مربع ملون، رقم كبير، وشارة سياق تحته.

- كارت بالشكل الجديد (`radius-lg` 16px، `shadow-card`، لمعة من فوق).
- الأيقونة في مربع 34px بـ `primary-tint`؛ الذهبي للحاجات المنتظرة.
- **المؤشر المقلق** (واحد بس في الصف): الرقم `flame-ink`، وشارة `flame-tint`، وخط `flame` 3px على الجانب الداخلي.
- الضغط على الكارت يفتح التقرير بتاعه. لو الاتجاه مهم استخدم SparkKpi.
''')

# ---------- ChildCard
w('ChildCard',page('<!-- @dsCard group="البيانات" height=260 subtitle="كارت ابن في رئيسية ولي الأمر" -->','''
.c{max-width:380px;padding:18px}
.h{display:flex;align-items:center;gap:12px;padding-bottom:14px;margin-block-end:14px;border-bottom:1px solid var(--divider)}
.av{width:48px;height:48px;border-radius:16px;background:linear-gradient(135deg,var(--primary),var(--chart-1));color:#fff;display:grid;place-items:center;font:700 18px var(--font-sans);box-shadow:0 8px 18px -10px var(--primary)}
.n{font:700 16px/24px var(--font-sans)}.s{font-size:12px;color:var(--ink-muted)}
.go{margin-inline-start:auto;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:var(--primary-tint);color:var(--primary)}
.go svg{transform:scaleX(-1)}
.r{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin-block-end:12px}
.k{background:color-mix(in oklab,var(--primary) 7%,transparent);border-radius:14px;padding:10px 6px;text-align:center}
.k b{display:block;font:700 18px/24px var(--font-sans);font-variant-numeric:tabular-nums}.k span{font-size:12px;color:var(--ink-muted)}
.al{display:flex;gap:8px;align-items:center;background:var(--flame-tint);color:var(--flame-ink);border-radius:12px;padding:8px 10px;font-size:13px}
''','<div class="stage"><div class="c card">'
f'<div class="h"><span class="av">ي</span><div><div class="n">يوسف أحمد</div><div class="s">الصف العاشر · 10/أ</div></div><a class="go" href="#" aria-label="تفاصيل يوسف">{ic("chev-start")}</a></div>'
'<div class="r"><div class="k"><b>96%</b><span>الحضور</span></div><div class="k"><b>3.62</b><span>GPA</span></div><div class="k"><b>2,500</b><span>مستحق ج.م</span></div></div>'
f'<div class="al">{ic("flame","ico","color:var(--flame)")}واجب الرياضيات متأخر يوم</div>'
'</div></div>'),
'''# ChildCard
كارت لكل ابن في رئيسية ولي الأمر، والضغط عليه بيفتح تفاصيله.

- كارت بالشكل الجديد، والصورة مربع بحواف 16px (صورة الطالب أو أول حرف على تدرج `primary` → `chart-1`).
- 3 أرقام في مربعات خفيفة: الحضور، GPA، المستحق.
- تنبيه واحد بس تحت لو فيه حاجة مستعجلة (`flame-tint`).
- زرار الدخول دايرة `primary-tint` والسهم بيتقلب مع الاتجاه.
''')

# ---------- DataTable
w('DataTable',page('<!-- @dsCard group="البيانات" height=380 subtitle="فلاتر، رأس ثابت، شارات، ترقيم" -->','''
.c{overflow:hidden}
.bar{display:flex;gap:8px;align-items:center;padding:14px 16px;flex-wrap:wrap;border-bottom:1px solid var(--divider)}
.f{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--glass-border);border-radius:var(--radius-pill);height:34px;padding:0 12px;font-size:13px;color:var(--ink);background:transparent}
.f.on{background:var(--primary-tint);color:var(--primary);border-color:transparent}
.f svg{width:16px;height:16px}
.sr{display:flex;align-items:center;gap:6px;height:34px;padding:0 12px;border-radius:var(--radius-pill);background:color-mix(in oklab,var(--ink) 5%,transparent);color:var(--ink-muted);font-size:13px;min-width:180px}
.sr svg{width:16px;height:16px}
.b2{margin-inline-start:auto;display:inline-flex;align-items:center;gap:6px;background:var(--primary-tint);color:var(--primary);border-radius:10px;height:34px;padding:0 12px;font:500 13px var(--font-sans)}
.b2 svg{width:16px;height:16px}
table{width:100%;border-collapse:separate;border-spacing:0;font-size:14px;font-variant-numeric:tabular-nums}
th{position:sticky;top:0;background:transparent;text-align:start;font:500 12px/18px var(--font-sans);color:var(--ink-muted);padding:10px 14px}
td{padding:12px 14px;border-top:1px solid var(--divider)}
tbody tr:hover td{background:color-mix(in oklab,var(--primary) 5%,transparent)}
.nm{display:flex;align-items:center;gap:10px}.av{width:28px;height:28px;border-radius:9px;background:var(--primary-tint);color:var(--primary);display:grid;place-items:center;font:700 12px var(--font-sans)}
.bd{display:inline-flex;align-items:center;gap:6px;font-size:12px;padding:2px 10px;border-radius:var(--radius-pill)}.bd::before{content:"";width:6px;height:6px;border-radius:50%;background:currentColor}
.pg{display:flex;justify-content:space-between;align-items:center;padding:10px 14px;font-size:12px;color:var(--ink-muted);border-top:1px solid var(--divider)}
.pg span.n{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:10px;margin-inline-start:4px}
.pg .on{background:var(--action);color:var(--on-action)}
''','<div class="stage"><div class="c card">'
f'<div class="bar"><span class="sr">{ic("search")}ابحث باسم الطالب</span><span class="f on">{ic("filter")}الصف: العاشر</span><span class="f">الحالة: الكل{ic("chev-down")}</span><span class="f">{ic("bookmark")}فلاتري</span><span class="b2">{ic("download")}تصدير</span></div>'
'<table><thead><tr><th>الطالب</th><th>الفصل</th><th>وقت التسجيل</th><th>الحالة</th></tr></thead><tbody>'
'<tr><td><span class="nm"><span class="av">ي</span>يوسف أحمد</span></td><td>10/أ</td><td>07:52</td><td><span class="bd" style="background:var(--success-tint);color:var(--success)">حاضر</span></td></tr>'
'<tr><td><span class="nm"><span class="av">م</span>ملك حسن</span></td><td>10/ب</td><td>—</td><td><span class="bd" style="background:var(--flame-tint);color:var(--flame-ink)">غائب</span></td></tr>'
'<tr><td><span class="nm"><span class="av">ع</span>عمر خالد</span></td><td>10/أ</td><td>08:21</td><td><span class="bd" style="background:var(--warning-tint);color:var(--warning)">متأخر</span></td></tr>'
'</tbody></table><div class="pg"><span>عرض 1–3 من 429</span><span><span class="n on">1</span><span class="n">2</span><span class="n">3</span></span></div></div></div>'),
'''# DataTable
الجدول الأساسي لكل قوايم النظام (طلاب، حضور، مدفوعات).

- كارت بالشكل الجديد، والجدول جواه من غير إطار خارجي تاني.
- **شريط الأدوات:** بحث pill، وفلاتر pill (المفعّل بـ `primary-tint`)، و«فلاتري» المحفوظة، والتصدير زرار ثانوي في الآخر.
- **الرأس** ثابت بخلفية أغمق شوية من الكارت، والصفوف بينهم خط `border` والـ hover تظليل `primary` 4%.
- الاسم معاه صورة صغيرة أو أول حرف، والحالة Badge.
- الترقيم مربعات 30px، والصفحة الحالية `action`.
- الأرقام `tabular-nums`. على الموبايل الصف بيتحول لكارت.
''')

# ---------- Tabs (segmented glass)
w('Tabs',page('<!-- @dsCard group="التنقل" height=170 subtitle="تابات مقسّمة بزجاج + خط تحت" -->','''
.seg{position:relative;display:inline-flex;gap:2px;padding:4px;border-radius:var(--radius-pill)}
.seg button{position:relative;z-index:1;border:0;background:none;height:36px;padding:0 16px;border-radius:var(--radius-pill);font:500 13px var(--font-sans);color:var(--ink-muted);cursor:pointer;display:inline-flex;align-items:center;gap:6px;transition:color .2s}
.seg button[aria-selected=true]{color:var(--ink)}
.pill{position:absolute;z-index:0;top:4px;height:36px;border-radius:var(--radius-pill);background:var(--surface-card);box-shadow:0 4px 12px -6px rgba(15,27,61,.3),inset 0 1px 0 var(--glass-highlight);transition:inset-inline-start .25s cubic-bezier(.2,.7,.2,1),width .25s}
.c{font-size:11px;background:var(--flame);color:var(--on-flame);border-radius:var(--radius-pill);padding:0 6px;line-height:18px}
.ul{display:flex;gap:4px;border-block-end:1px solid var(--border);margin-top:18px}
.ul span{padding:10px 14px;font:500 13px var(--font-sans);color:var(--ink-muted);border-block-end:2px solid transparent;margin-block-end:-1px}
.ul .on{color:var(--primary);border-color:var(--primary)}
@media (prefers-reduced-motion:reduce){.pill{transition:none}}
''','<div class="stage"><div class="seg glass" role="tablist" id="sg"><span class="pill" id="pl"></span>'
'<button role="tab" aria-selected="true">البيانات</button><button role="tab" aria-selected="false">الحضور</button><button role="tab" aria-selected="false">الدرجات</button><button role="tab" aria-selected="false">السلوك<span class="c">2</span></button><button role="tab" aria-selected="false">المالية</button></div>'
'<div class="ul" role="tablist"><span class="on">الكل</span><span>المدفوع</span><span>المتأخر</span></div></div>',
'''const sg=document.getElementById('sg'),pl=document.getElementById('pl'),bs=[...sg.querySelectorAll('button')];
function mv(b){const r=b.getBoundingClientRect(),s=sg.getBoundingClientRect();pl.style.width=r.width+'px';pl.style.insetInlineStart=(getComputedStyle(sg).direction==='rtl'?s.right-r.right:r.left-s.left)+'px'}
bs.forEach(b=>b.addEventListener('click',()=>{bs.forEach(x=>x.setAttribute('aria-selected',x===b));mv(b)}));
mv(bs[0]);(document.fonts?document.fonts.ready:Promise.resolve()).then(()=>mv(sg.querySelector('[aria-selected=true]')));'''),
'''# Tabs
نوعين:

- **مقسّمة (أساسي):** حاوية pill زجاج، والتاب المختار pill بيضا (`surface-card`) بتتزحلق لمكانها في 250ms. لتابات ملف الطالب وفلاتر الصفحة. العدد على التاب شارة `flame` صغيرة.
- **خط تحت:** للتابات جوه كارت أو جدول (الكل/المدفوع/المتأخر)، والمختار خط `primary` 2px.
- `role="tablist"` و`aria-selected`، والأسهم بتتنقل بين التابات. مع «تقليل الحركة» الـ pill بتنط من غير زحلقة.
''')

# ---------- Toast
w('Toast',page('<!-- @dsCard group="الحالات" height=200 subtitle="نجاح وخطأ، زجاج عايم" -->','''
.s{display:grid;gap:10px;max-width:400px}
.x{display:flex;align-items:center;gap:12px;border-radius:16px;padding:10px 12px;font-size:14px}
.chip{width:34px;height:34px;border-radius:11px;display:grid;place-items:center;flex:none}
.x b{display:block;font-weight:500}.x small{display:block;color:var(--ink-muted);font-size:12px}
.x a{margin-inline-start:auto;color:var(--primary);font:500 13px var(--font-sans);text-decoration:none}
.cl{background:none;border:0;color:var(--ink-muted);cursor:pointer;display:grid;padding:4px;margin-inline-start:auto}
.bgx{position:absolute;inset-block-start:20px;inset-inline-end:40px;width:160px;height:120px;border-radius:20px;background:linear-gradient(135deg,var(--gold),var(--flame));opacity:.5;z-index:-1}
''','<div class="stage"><div class="s" aria-live="polite">'
f'<div class="x glass"><span class="chip" style="background:var(--success-tint);color:var(--success)">{ic("check")}</span><div><b>تم تسجيل الحضور</b><small>28 طالب في 10/أ</small></div><a href="#">تراجع</a></div>'
f'<div class="x glass" role="alert"><span class="chip" style="background:var(--flame-tint);color:var(--flame-ink)">{ic("warn")}</span><div><b>الملف كبير</b><small>أكبر من 10 ميجا. اختار ملف أصغر.</small></div><button class="cl" aria-label="إغلاق">{ic("x")}</button></div>'
'</div></div>'),
'''# Toast
رسالة قصيرة بعد إجراء، بتظهر تحت الشاشة في نص الصفحة (أو فوق على الموبايل) وتختفي بعد 5 ثواني.

- **زجاج عايم:** `glass` + `blur-md`، حواف 16px، و`shadow-popover`.
- الأيقونة في مربع ملون: نجاح `success-tint`، خطأ `flame-tint`.
- سطر عنوان + سطر تفاصيل، وإجراء واحد بالكتير («تراجع») أو زرار قفل.
- الخطأ مش بيختفي لوحده، و`role="alert"`. الباقي `aria-live="polite"`.
- 3 بالكتير فوق بعض، والأقدم بيمشي.
''')

# ---------- TopBar
w('TopBar',page('<!-- @dsCard group="التنقل" height=150 subtitle="شريط عايم زجاج: بحث، إشعارات، اللغة، المستخدم" -->','''
.stage{padding-top:22px;padding-bottom:22px}
.blob{position:absolute;inset-block-start:10px;inset-inline-start:30%;width:220px;height:90px;border-radius:30px;background:linear-gradient(90deg,var(--chart-1),var(--chart-3));opacity:.45;z-index:-1;filter:blur(2px)}
.t{display:flex;align-items:center;gap:10px;border-radius:var(--radius-xl);padding:8px 10px 8px 14px;padding-inline:14px 10px}
.ttl b{display:block;font:700 16px/22px var(--font-sans)}.ttl small{color:var(--ink-muted);font-size:12px}
.s{flex:1;display:flex;align-items:center;gap:8px;height:40px;border-radius:var(--radius-pill);padding:0 14px;color:var(--ink-muted);font-size:13px;max-width:340px;min-width:220px;white-space:nowrap;margin-inline-start:16px;background:color-mix(in oklab,var(--surface-card) 70%,transparent);border:1px solid var(--glass-border)}
.s kbd{margin-inline-start:auto;font:500 11px var(--font-sans);border:1px solid var(--border);border-radius:6px;padding:1px 6px;direction:ltr}
.ib{position:relative;width:40px;height:40px;display:grid;place-items:center;border-radius:50%;color:var(--ink);background:color-mix(in oklab,var(--surface-card) 70%,transparent);border:1px solid var(--glass-border)}
.dot{position:absolute;inset-block-start:8px;inset-inline-end:9px;width:8px;height:8px;border-radius:50%;background:var(--flame);box-shadow:0 0 0 2px var(--surface-card)}
.lang{height:40px;display:inline-flex;align-items:center;gap:6px;font:500 12px var(--font-sans);color:var(--primary);background:var(--primary-tint);border-radius:var(--radius-pill);padding:0 12px}
.lang svg{width:16px;height:16px}
.av{width:40px;height:40px;border-radius:50%;background:var(--gold);color:var(--on-gold);display:grid;place-items:center;font:700 13px var(--font-sans);box-shadow:0 0 0 3px color-mix(in oklab,var(--gold) 25%,transparent)}
.sp{flex:1}
''','<div class="stage"><div class="t glass">'
'<div class="ttl"><b>لوحة التحكم</b><small>الخميس 3 ديسمبر</small></div>'
f'<div class="s">{ic("search")}ابحث عن طالب أو موظف<kbd>Ctrl K</kbd></div><span class="sp"></span>'
f'<span class="lang">{ic("globe")}EN</span>'
f'<span class="ib" aria-label="الإشعارات، فيه جديد">{ic("bell")}<span class="dot"></span></span>'
'<span class="av">م ع</span></div></div>'),
'''# TopBar
شريط عايم زجاج فوق المحتوى، بنفس روح القايمة الجانبية.

- `glass` + `blur-md`، حواف `radius-xl` (24px)، وبعيد عن حواف الصفحة 16px. لما الصفحة تتسكرول المحتوى بيعدي تحته مغبّش.
- **من البداية:** عنوان الصفحة وتاريخ اليوم، ثم البحث (pill، واختصار Ctrl K)، ثم اللغة، الإشعارات (نقطة `flame` لو فيه جديد)، صورة المستخدم بحلقة ذهبي.
- الأزرار دواير 40px بخلفية شبه شفافة.
- على الموبايل: البحث بيبقى أيقونة، والعنوان بس.
''')

# ---------- BottomNav (floating glass)
w('BottomNav',page('<!-- @dsCard group="التنقل" height=200 subtitle="قايمة سفلية عايمة زجاج — بوابة ولي الأمر والطالب" -->','''
.ph{max-width:390px;margin:auto;height:160px;border-radius:28px;position:relative;overflow:hidden;border:1px solid var(--glass-border);
 background:var(--surface-page)}
.p{position:absolute;inset-inline:12px;inset-block-end:12px;border-radius:var(--radius-xl);display:flex;justify-content:space-around;padding:6px}
.it{display:flex;flex-direction:column;align-items:center;gap:2px;min-width:58px;min-height:52px;justify-content:center;font:500 11px/14px var(--font-sans);color:var(--ink-muted);position:relative;border-radius:18px;text-decoration:none}
.it svg{width:22px;height:22px}
.on{color:var(--primary);background:color-mix(in oklab,var(--primary-tint) 85%,transparent)}
.cnt{position:absolute;inset-block-start:4px;inset-inline-end:10px;background:var(--flame);color:var(--on-flame);font:700 10px/16px var(--font-sans);border-radius:var(--radius-pill);padding:0 5px;box-shadow:0 0 0 2px var(--surface-card)}
''','<div class="stage"><div class="ph"><nav class="p glass" aria-label="التنقل">'
f'<a class="it on" aria-current="page" href="#">{ic("home")}الرئيسية</a><a class="it" href="#">{ic("calendar-check")}الحضور</a><a class="it" href="#">{ic("book")}الدرجات</a><a class="it" href="#">{ic("wallet")}المالية</a><a class="it" href="#">{ic("bell")}الإشعارات<span class="cnt">3</span></a>'
'</nav></div></div>'),
'''# BottomNav
القايمة السفلية لبوابة ولي الأمر والطالب على الموبايل: بار زجاج عايم فوق المحتوى.

- `glass` + `blur-md`، حواف `radius-xl`، وبعيدة عن الحواف 12px (وفوق شريط الآيفون السفلي).
- 5 عناصر بالكتير، كل واحد 44px على الأقل: أيقونة + اسم.
- المفتوح pill بـ `primary-tint` وكلام `primary`، و`aria-current="page"`.
- العدد على الإشعارات شارة `flame`.
''')

# ---------- Dialog
w('Dialog',page('<!-- @dsCard group="الحالات" height=360 subtitle="نافذة تأكيد زجاج فوق ستارة مغبّشة" -->','''
.o{position:relative;min-height:320px;border-radius:var(--radius-lg);overflow:hidden;display:grid;place-items:center;padding:20px}
.bgp{position:absolute;inset:0;padding:16px;display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.bgp i{border-radius:var(--radius-xl);background:var(--glass);border:1px solid var(--glass-border)}

.sc{position:absolute;inset:0;background:var(--scrim);-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px)}
.d{position:relative;border-radius:var(--radius-xl);width:100%;max-width:420px;padding:22px;box-shadow:var(--shadow-float),inset 0 1px 0 var(--glass-highlight);-webkit-backdrop-filter:blur(var(--blur-lg)) saturate(1.5);backdrop-filter:blur(var(--blur-lg)) saturate(1.5)}
.chip{width:44px;height:44px;border-radius:14px;display:grid;place-items:center;background:var(--gold-tint);color:var(--gold-ink);margin-bottom:12px}
h3{margin:0 0 6px;font:700 17px/26px var(--font-sans)}
p{margin:0 0 20px;font-size:14px;line-height:22px;color:var(--ink-muted)}
.a{display:flex;gap:8px;justify-content:flex-end}
.b{font:500 14px var(--font-sans);height:40px;padding:0 16px;border-radius:12px;border:0;display:inline-flex;align-items:center}
.cl{position:absolute;inset-block-start:14px;inset-inline-end:14px;width:32px;height:32px;border-radius:50%;border:0;background:color-mix(in oklab,var(--ink) 6%,transparent);color:var(--ink-muted);display:grid;place-items:center}
''','<div class="stage"><div class="o"><div class="bgp"><i></i><i></i><i></i><i></i><i></i><i></i></div><div class="sc"></div>'
f'<div class="d glass" role="dialog" aria-modal="true" aria-labelledby="t"><button class="cl" aria-label="إغلاق">{ic("x")}</button><span class="chip">{ic("check")}</span>'
'<h3 id="t">اعتماد درجات الفصل 10/أ؟</h3><p>بعد الاعتماد الدرجات هتتقفل، وأي تعديل هيحتاج طلب لرئيس القسم.</p>'
'<div class="a"><button class="b" style="background:transparent;color:var(--primary)">إلغاء</button><button class="b" style="background:var(--action);color:var(--on-action)">اعتماد الدرجات</button></div>'
'</div></div></div>'),
'''# Dialog
نافذة تأكيد أو فورم قصير فوق الصفحة.

- **الستارة:** `scrim` + blur خفيف 4px، فالصفحة بتبان ورا مغبّشة.
- **النافذة:** زجاج `glass` + `blur-lg`، حواف `radius-xl`، و`shadow-float`. عرض 420px (فورم 560px).
- أيقونة في مربع فوق العنوان (ذهبي للتأكيد، `flame-tint` للحذف)، والعنوان سؤال، والنص بيقول إيه اللي هيحصل.
- الأزرار تحت في النهاية: الإلغاء شفاف، والتأكيد أساسي (أو خطر للحذف). زرار X فوق.
- `role="dialog"` و`aria-modal`، والتركيز بيفضل جواها، وEsc بيقفل.
''')

# ---------- EmptyState
w('EmptyState',page('<!-- @dsCard group="الحالات" height=280 subtitle="مفيش بيانات لسه" -->','''
.e{border:1.5px dashed var(--border-strong);border-radius:var(--radius-xl);padding:32px 24px;text-align:center;background:var(--glass);-webkit-backdrop-filter:blur(var(--blur-md));backdrop-filter:blur(var(--blur-md))}
.ic{width:64px;height:64px;border-radius:20px;background:var(--gold-tint);color:var(--gold-ink);display:inline-grid;place-items:center;margin-block-end:14px;box-shadow:0 12px 28px -12px var(--gold),inset 0 1px 0 var(--glass-highlight)}
.ic svg{width:30px;height:30px}
h3{margin:0 0 6px;font:700 17px/26px var(--font-sans)}p{margin:0 0 18px;color:var(--ink-muted);font-size:14px}
.b{font:500 14px var(--font-sans);height:42px;padding:0 18px;border-radius:12px;background:var(--action);color:var(--on-action);display:inline-flex;align-items:center;gap:8px;border:0;box-shadow:0 8px 20px -10px var(--action)}
''','<div class="stage"><div class="e">'
f'<span class="ic">{ic("calendar-plus")}</span><h3>ابدأ جدول الترم الأول</h3><p>ضيف الحصص للفصول، والنظام هينبهك لو فيه تعارض.</p>'
f'<button class="b">{ic("plus")}إنشاء الجدول</button></div></div>'),
'''# EmptyState
مكان فاضي لسه مفيهوش بيانات: دعوة للبدء، مش رسالة خطأ.

- إطار متقطع وخلفية الكارت شبه شفافة، وأيقونة كبيرة في مربع 64px بـ `gold-tint` وظل ذهبي ناعم.
- عنوان بيقول تعمل إيه + سطر بيشرح الفايدة + زرار أساسي واحد.
- لو الفلتر هو السبب: «مفيش نتايج للفلتر ده» وزرار «مسح الفلاتر» ثانوي.
''')

# ---------- FormField
w('FormField',page('<!-- @dsCard group="النماذج" height=320 subtitle="حقل، قايمة، خطأ، مساعدة" -->','''
.g{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;max-width:600px;padding:18px}.g .hd{grid-column:1/-1;margin:0}.g .hd b{font:700 15px var(--font-sans)}
label{display:block;font:500 13px/18px var(--font-sans);margin-block-end:6px;color:var(--ink)}
.i{width:100%;height:44px;border:1px solid var(--border-strong);border-radius:12px;background:var(--surface-card);color:var(--ink);padding:0 14px;font:400 14px var(--font-sans);box-shadow:inset 0 1px 2px rgba(15,27,61,.06);transition:border-color .15s,box-shadow .15s;appearance:none}
.i:hover{border-color:color-mix(in oklab,var(--primary) 40%,var(--border-strong))}
.i:focus{outline:0;border-color:var(--primary);box-shadow:0 0 0 4px color-mix(in oklab,var(--focus) 30%,transparent)}
.sel{position:relative}.sel svg{position:absolute;inset-inline-end:12px;top:13px;color:var(--ink-muted);pointer-events:none}
.h{display:flex;gap:6px;align-items:flex-start;font-size:12px;color:var(--ink-muted);margin-block-start:6px}.h svg{width:15px;height:15px;margin-top:1px}
.e .i{border-color:var(--flame);background:color-mix(in oklab,var(--flame-tint) 40%,var(--surface-card))}.e .h{color:var(--flame-ink)}
.req{color:var(--flame)}
''','<div class="stage"><div class="g card"><div class="hd"><b>بيانات الطالب</b><span class="sec" style="margin-inline-start:auto">الخطوة 1 من 3</span></div>'
'<div><label for="a">الاسم بالعربي <span class="req">*</span></label><input id="a" class="i" value="يوسف أحمد محمد"><div class="h">كما في شهادة الميلاد</div></div>'
'<div><label for="b">الاسم بالإنجليزي <span class="req">*</span></label><input id="b" class="i" dir="ltr" value="Youssef Ahmed"></div>'
f'<div class="e"><label for="c">الرقم القومي <span class="req">*</span></label><input id="c" class="i" dir="ltr" value="3051208" aria-invalid="true" aria-describedby="ce"><div class="h" id="ce" role="alert">{ic("alert")}الرقم القومي 14 رقم. راجعه واكتبه تاني.</div></div>'
f'<div><label for="d">الصف المطلوب</label><div class="sel"><select id="d" class="i"><option>العاشر</option></select>{ic("chev-down")}</div></div>'
'</div></div>'),
'''# FormField
الحقول: اسم فوق، الحقل، وسطر مساعدة أو خطأ تحت.

- ارتفاع 44px، حواف 12px، إطار `border-strong` وظل داخلي خفيف.
- **التركيز:** إطار `primary` + هالة `focus` 4px ناعمة.
- **الخطأ:** إطار `flame` وخلفية `flame-tint` خفيفة، والرسالة `flame-ink` بأيقونة وبتقول إيه الغلط وتعمل إيه. `aria-invalid` و`aria-describedby`.
- الإجباري نجمة `flame`. الحقول الإنجليزي `dir="ltr"`.
- القايمة نفس شكل الحقل وسهم في النهاية.
''')

# ---------- BarChart
w('BarChart',page('<!-- @dsCard group="البيانات" height=270 subtitle="رسم الحضور الأسبوعي" -->','''
.c{padding:18px;max-width:440px}
.h{display:flex;justify-content:space-between;align-items:baseline;padding-bottom:12px;margin-block-end:14px;border-bottom:1px solid var(--divider)}.h b{font:700 16px/24px var(--font-sans)}.h span{font-size:12px;color:var(--ink-muted)}
.bars{display:flex;gap:12px;align-items:flex-end;height:130px}
.b{flex:1;display:flex;flex-direction:column;align-items:center;gap:6px;font-size:11px;color:var(--ink-muted);font-variant-numeric:tabular-nums;height:100%;justify-content:flex-end}
.tr{width:100%;flex:1;display:flex;align-items:flex-end;border-radius:10px;background:color-mix(in oklab,var(--chart-other) 14%,transparent)}
.b i{display:block;width:100%;border-radius:10px;background:var(--chart-1)}
.b.low{color:var(--flame-ink);font-weight:700}.b.low i{background:var(--flame)}
.l{display:flex;gap:12px;margin-top:6px}.l span{flex:1;text-align:center;font-size:11px;color:var(--ink-muted)}
''','<div class="stage"><div class="c card" role="img" aria-label="الحضور هذا الأسبوع: الأحد 92، الاثنين 95، الثلاثاء 90، الأربعاء 97، الخميس 88 بالمية">'
'<div class="h"><b>الحضور الأسبوع ده</b><span>حد الإنذار 90%</span></div>'
'<div class="bars"><div class="b">92%<span class="tr"><i style="height:72%"></i></span></div><div class="b">95%<span class="tr"><i style="height:84%"></i></span></div><div class="b">90%<span class="tr"><i style="height:64%"></i></span></div><div class="b">97%<span class="tr"><i style="height:92%"></i></span></div><div class="b low">88%<span class="tr"><i style="height:56%"></i></span></div></div>'
'<div class="l"><span>أحد</span><span>اثنين</span><span>ثلاثاء</span><span>أربعاء</span><span>خميس</span></div></div></div>'),None)

# ---------- Cover: rounder blocks + glass panel
c=open(P+'Cover/preview.html').read()
c=c.replace('.lg{rx:var(--radius-lg)}','.lg{rx:24px}')
if 'class="gp"' not in c:
    c=c.replace('</svg>\n<div class="t">','</svg>\n<div class="gp"></div>\n<div class="t">')
    c=c.replace('.wing{','.gp{position:absolute;left:560px;top:150px;width:300px;height:96px;border-radius:24px;background:var(--glass);-webkit-backdrop-filter:blur(24px) saturate(1.5);backdrop-filter:blur(24px) saturate(1.5);border:1px solid var(--glass-border);box-shadow:var(--shadow-float),inset 0 1px 0 var(--glass-highlight)}\n.wing{')
open(P+'Cover/preview.html','w').write(c)
print('ok')
