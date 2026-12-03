"""MVP 3: navigation, overlays, and decision/state components."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import page, w, ic

N, S = 'التنقل', 'الحالات'
MENU = '''
.mn{padding:6px;min-width:220px}
.mi{display:flex;align-items:center;gap:10px;height:38px;padding:0 10px;border-radius:10px;font-size:14px;color:var(--ink);cursor:pointer}
.mi .ico{color:var(--ink-muted)}.mi kbd{margin-inline-start:auto;font:500 11px var(--font-sans);color:var(--ink-muted);direction:ltr}
.mi:hover,.mi.act{background:color-mix(in oklab,var(--primary) 8%,transparent)}
.mi.dg,.mi.dg .ico{color:var(--flame-ink)}
.mi[aria-disabled=true]{opacity:.45;cursor:not-allowed}
.sep{height:1px;background:var(--divider);margin:6px 4px}
.mh{font-size:11px;color:var(--ink-muted);padding:6px 10px 2px}
'''

# ---------------------------------------------------------------- DropdownMenu
w('DropdownMenu', page(N, 380, 'قايمة منسدلة من زرار، وقايمة إجراءات جنب صف', MENU + '''
.g{display:grid;grid-template-columns:1fr 1.3fr;gap:16px;align-items:start}
.tr{display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:16px;font-size:14px}.tr .x{flex:1}.tr small{display:block;font-size:12px;color:var(--ink-muted)}
.anc{position:relative}.anc .mn{position:absolute;inset-inline-end:0;top:46px;z-index:2}
''', '<div class="stage"><div class="g"><div>'
 f'<button class="b s" aria-haspopup="menu" aria-expanded="true">{ic("download")}تصدير{ic("chev-down")}</button>'
 '<div class="mn pop" role="menu" style="margin-top:8px">'
 f'<div class="mi act" role="menuitem">{ic("file-text")}PDF</div><div class="mi" role="menuitem">{ic("grid")}Excel</div>'
 f'<div class="mi" role="menuitem">{ic("printer")}طباعة<kbd>Ctrl P</kbd></div><div class="sep"></div>'
 f'<div class="mi" role="menuitem">{ic("clock")}جدولة التقرير…</div></div></div>'
 f'<div class="anc"><div class="tr glass"><span class="av g">ي</span><div class="x">يوسف أحمد محمد<small>10/أ · 2026-0412</small></div><span class="bd ok">منتظم</span><button class="b g sm ic" aria-label="إجراءات يوسف أحمد" aria-haspopup="menu" aria-expanded="true" style="background:var(--primary-tint)">{ic("dots")}</button></div>'
 '<div class="mn pop" role="menu"><div class="mh">يوسف أحمد</div>'
 f'<div class="mi" role="menuitem">{ic("eye")}عرض الملف</div><div class="mi" role="menuitem">{ic("edit")}تعديل البيانات</div>'
 f'<div class="mi" role="menuitem">{ic("message")}مراسلة ولي الأمر</div><div class="mi" role="menuitem" aria-disabled="true">{ic("switch")}نقل لفصل تاني</div>'
 f'<div class="sep"></div><div class="mi dg" role="menuitem">{ic("user-x")}سحب الملف…</div></div></div>'
 '</div></div>'),
'''
# DropdownMenu
قايمة بتفتح من زرار: اختيارات التصدير، إجراءات الصف في الجداول («⋮»)، إجراءات الكارت.

- popover زجاج `blur-lg` + `shadow-popover`، حواف 16px، عرض 220px على الأقل. بتفتح تحت الزرار ومحاذية لنهايته، وبتتقلب لفوق لو مفيش مكان.
- **العنصر:** 38px (44px على الموبايل)، أيقونة `ink-muted` + الكلام + اختصار الكيبورد في النهاية لو موجود.
- مجموعات بفاصل `divider`، وعنوان صغير للمجموعة لو القايمة لعنصر معيّن (اسم الطالب).
- **الخطر** (حذف، سحب، إلغاء) آخر عنصر، كلام `flame-ink`، وبيفتح `Dialog` تأكيد. ونقط «…» في آخر الاسم لو هيطلب حاجة تانية.
- **المعطل:** ظاهر 45% مع تلميح بالسبب، والإجراءات اللي ملهاش صلاحية بتختفي خالص.
- **زرار الإجراءات:** «⋮» مربع 34px، `aria-label` فيه اسم العنصر. على الموبايل القايمة بتفتح bottom sheet.
- `role="menu"`/`menuitem`، الأسهم بتتنقل، Esc بيقفل ويرجّع التركيز للزرار. حركة فتح 150ms (opacity + scale 0.98).
''')

# ---------------------------------------------------------------- CommandPalette
w('CommandPalette', page(N, 470, 'بحث سريع Ctrl K: صفحات، طلاب، إجراءات', MENU + '''
.o{position:relative;min-height:430px;border-radius:var(--radius-lg);overflow:hidden;display:flex;justify-content:center;padding-top:28px}
.sc{position:absolute;inset:0;background:var(--scrim);-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px)}
.cp{position:relative;width:100%;max-width:560px;align-self:flex-start;border-radius:var(--radius-xl);box-shadow:var(--shadow-float),inset 0 1px 0 var(--glass-highlight)}
.q{display:flex;align-items:center;gap:10px;height:56px;padding:0 18px;border-bottom:1px solid var(--divider);font-size:16px}
.q .ico{width:20px;height:20px;color:var(--ink-muted)}.q kbd{margin-inline-start:auto;font:500 11px var(--font-sans);border:1px solid var(--border);border-radius:6px;padding:1px 6px;color:var(--ink-muted)}
.res{padding:6px 8px 8px}
.mi small{color:var(--ink-muted);font-size:12px;margin-inline-start:6px}
.mi .av{width:26px;height:26px;font-size:11px}
.ft{display:flex;gap:14px;padding:8px 16px;border-top:1px solid var(--divider);font-size:11px;color:var(--ink-muted)}.ft kbd{font:500 10px var(--font-sans);border:1px solid var(--border);border-radius:4px;padding:0 4px}
mark{background:var(--gold-tint);color:var(--gold-ink);border-radius:4px;padding:0 2px}
''', '<div class="stage"><div class="o"><div class="sc"></div><div class="cp glass" role="dialog" aria-modal="true" aria-label="بحث سريع">'
 f'<div class="q">{ic("search")}<span>حض</span><kbd>Esc</kbd></div><div class="res" role="listbox">'
 '<div class="mh">صفحات</div>'
 f'<div class="mi act" role="option">{ic("calendar-check")}<span><mark>حض</mark>ور اليوم</span><small>الحضور</small><kbd>↵</kbd></div>'
 f'<div class="mi" role="option">{ic("chart")}<span>تقرير ال<mark>حض</mark>ور الشهري</span><small>التقارير</small></div>'
 '<div class="mh">إجراءات</div>'
 f'<div class="mi" role="option">{ic("plus")}<span>تسجيل <mark>حض</mark>ور حصة</span></div>'
 f'<div class="mi" role="option">{ic("file-text")}<span>طلب إذن <mark>حض</mark>ور متأخر</span></div>'
 '<div class="mh">طلاب</div>'
 '<div class="mi" role="option"><span class="av">ح</span><span><mark>حس</mark>ام <mark>حض</mark>ري</span><small>8/ب</small></div>'
 '</div><div class="ft"><span><kbd>↑↓</kbd> تنقل</span><span><kbd>↵</kbd> فتح</span><span><kbd>Ctrl K</kbd> فتح وقفل</span></div></div></div></div>'),
'''
# CommandPalette
البحث السريع اللي بيفتح بـ Ctrl K (⌘K على الماك) أو من خانة البحث في `TopBar`. أسرع طريق لأي صفحة أو طالب أو إجراء.

- نافذة زجاج 560px فوق الصفحة (مش في النص: 15% من فوق)، وستارة `scrim` + blur 4px.
- **خانة البحث:** 56px، خط 16px، وEsc في النهاية. النتايج بتتحدث وانت بتكتب (debounce 150ms).
- **المجموعات بالترتيب:** صفحات ← إجراءات ← طلاب ← موظفين ← فصول. أول نتيجة مختارة تلقائي، وEnter يفتحها.
- الجزء المطابق `gold-tint`، وجنب كل نتيجة مكانها (القسم أو الفصل) بـ `ink-muted`.
- قبل الكتابة: «آخر حاجات فتحتها» و«اختصارات» حسب الدور.
- النتايج حسب صلاحيات المستخدم والوحدات المفعّلة للمدرسة بس.
- `role="dialog"` + `listbox`، الأسهم بتتنقل، والتركيز بيرجع لمكانه بعد القفل.
- على الموبايل: شاشة كاملة من زرار البحث.
''')

# ---------------------------------------------------------------- Drawer
w('Drawer', page(N, 470, 'درج جانبي لتفاصيل صف من غير ما تسيب الصفحة', '''
.o{position:relative;min-height:430px;border-radius:var(--radius-lg);overflow:hidden}
.bgp{position:absolute;inset:0;padding:16px;display:flex;flex-direction:column;gap:8px}.bgp i{height:44px;border-radius:14px;background:var(--glass);border:1px solid var(--glass-border)}.bgp i.on{outline:2px solid var(--primary)}
.sc{position:absolute;inset:0;background:var(--scrim)}
.dr{position:absolute;inset-block:10px;inset-inline-end:10px;width:380px;border-radius:var(--radius-xl);display:flex;flex-direction:column;box-shadow:var(--shadow-float),inset 0 1px 0 var(--glass-highlight);-webkit-backdrop-filter:blur(var(--blur-lg)) saturate(1.5);backdrop-filter:blur(var(--blur-lg)) saturate(1.5)}
.dh{display:flex;align-items:center;gap:12px;padding:16px;border-bottom:1px solid var(--divider)}.dh b{display:block;font:700 16px/24px var(--font-sans)}.dh small{color:var(--ink-muted);font-size:12px}
.dh .x{margin-inline-start:auto}
.db{padding:14px 16px;flex:1;overflow:auto;font-size:14px}
.kv{display:grid;grid-template-columns:110px 1fr;gap:8px 12px;margin-bottom:14px}.kv dt{color:var(--ink-muted);font-size:13px}.kv dd{margin:0}
.sec{margin-top:4px}
.df{display:flex;gap:8px;padding:12px 16px;border-top:1px solid var(--divider)}.df .sp{flex:1}
''', '<div class="stage"><div class="o"><div class="bgp"><i></i><i class="on"></i><i></i><i></i><i></i><i></i><i></i></div><div class="sc"></div>'
 '<aside class="dr glass" role="dialog" aria-modal="true" aria-labelledby="dt">'
 f'<div class="dh"><span class="av g">م</span><div><b id="dt">مريم سامح</b><small>طلب إجازة عارضة · 3 أيام</small></div><button class="b g sm ic x" aria-label="قفل">{ic("x")}</button></div>'
 '<div class="db"><dl class="kv"><dt>الفترة</dt><dd>14 – 16 ديسمبر</dd><dt>الرصيد بعدها</dt><dd>4 من 7 أيام</dd><dt>البديل</dt><dd>أ. هالة محمود</dd><dt>الحالة</dt><dd><span class="bd pr">قيد المراجعة</span></dd></dl>'
 '<div class="sec">السبب</div><p style="margin:4px 0 0;line-height:22px">ظرف عائلي، وهسلّم خطة الحصص للبديلة قبلها بيوم.</p></div>'
 f'<div class="df"><button class="b g">{ic("chev-start")}السابق</button><span class="sp"></span><button class="b s">رفض</button><button class="b p">موافقة</button></div></aside></div></div>'),
'''
# Drawer
درج بيطلع من نهاية الشاشة: تفاصيل صف من جدول، مراجعة طلب، فلاتر متقدمة، والقايمة الجانبية على موبايل الموظفين (من البداية).

- زجاج `blur-lg` + `shadow-float`، حواف `radius-xl`، وبعيد 10px عن حواف الشاشة. عرض 380px (تفاصيل) أو 560px (فورم). على الموبايل شاشة كاملة.
- بيطلع من **النهاية** (شمال في العربي، يمين في الإنجليزي)، والقايمة الجانبية على الموبايل من **البداية**.
- **الهيدر:** صورة أو أيقونة + العنوان + سطر صغير + X. **الجسم** بيتسكرول لوحده. **الفوتر** ثابت فيه الإجراءات: أساسي واحد في النهاية.
- «السابق/التالي» للتنقل بين صفوف الجدول من غير ما يتقفل.
- ستارة `scrim` (من غير blur عشان الجدول يبان)، والصف المفتوح متعلّم في الجدول. الرابط بيتغير (`?row=...`) عشان ينفع يتبعت.
- `role="dialog"`، التركيز جواه، Esc والضغط برا بيقفلوا (إلا لو فيه تعديلات مش محفوظة: تأكيد). حركة 200ms translate + opacity.
''')

# ---------------------------------------------------------------- Breadcrumb
w('Breadcrumb', page(N, 200, 'مسار الصفحة، ومختصر لما يطول', '''
.c{display:flex;flex-direction:column;gap:14px}
ol{display:flex;align-items:center;flex-wrap:wrap;gap:4px;list-style:none;margin:0;padding:0;font-size:13px}
ol li{display:flex;align-items:center;gap:4px}
ol a{color:var(--ink-muted);text-decoration:none;padding:4px 6px;border-radius:8px}ol a:hover{color:var(--primary);background:color-mix(in oklab,var(--primary) 8%,transparent)}
ol li svg{width:14px;height:14px;color:var(--ink-muted)}
ol [aria-current]{color:var(--ink);font-weight:500;padding:4px 6px}
.more{width:28px;height:26px;border:0;border-radius:8px;background:color-mix(in oklab,var(--ink) 6%,transparent);color:var(--ink-muted);display:grid;place-items:center}.more svg{transform:rotate(90deg)}
.box{padding:12px 16px;border-radius:var(--radius-xl)}
''', '<div class="stage"><div class="c"><div class="box glass"><nav aria-label="مسار الصفحة"><ol>'
 f'<li><a href="#">{ic("home")}</a>{ic("chev-end")}</li><li><a href="#">الطلاب</a>{ic("chev-end")}</li><li><a href="#">الصف العاشر</a>{ic("chev-end")}</li><li><span aria-current="page">يوسف أحمد محمد</span></li></ol></nav></div>'
 '<div class="box glass"><nav aria-label="مسار الصفحة"><ol>'
 f'<li><a href="#">{ic("home")}</a>{ic("chev-end")}</li><li><button class="more" aria-label="باقي المسار">{ic("dots")}</button>{ic("chev-end")}</li><li><a href="#">فريق U14</a>{ic("chev-end")}</li><li><span aria-current="page">اختبار السرعة 30م</span></li></ol></nav></div></div></div>'),
'''
# Breadcrumb
مسار الصفحة فوق العنوان في بوابات الموظفين: بيقول انت فين ويرجّعك خطوة.

- كلام `caption`/13px `ink-muted`، والصفحة الحالية `ink` 500 ومش رابط (`aria-current="page"`).
- الفاصل `chev-end` 14px (بيتقلب مع الاتجاه)، والبداية أيقونة الرئيسية بـ `aria-label`.
- أكتر من 4 مستويات: الأول والآخر 2 ظاهرين، والباقي ورا «…» بيفتح `DropdownMenu`.
- الأسماء الطويلة بتتقص بـ «…» عند 24 حرف مع tooltip بالاسم كامل.
- على الموبايل بيبقى رابط واحد «‹ الرجوع لـ الطلاب».
- `<nav aria-label>` + `<ol>`.
''')

# ---------------------------------------------------------------- Tooltip
w('Tooltip', page(N, 210, 'تلميح قصير على أيقونة أو زرار معطل', '''
.g{display:flex;gap:56px;align-items:flex-end;justify-content:center;padding-top:60px}
.w{position:relative;display:inline-flex}
.tt{position:absolute;bottom:calc(100% + 10px);left:50%;transform:translateX(-50%);white-space:nowrap;padding:6px 10px;border-radius:10px;font:500 12px/18px var(--font-sans);background:var(--ink);color:var(--surface-card);box-shadow:var(--shadow-popover)}
.tt::after{content:"";position:absolute;top:100%;left:50%;margin-left:-5px;border:5px solid transparent;border-top-color:var(--ink)}
.tt.gl{background:var(--glass);color:var(--ink);border:1px solid var(--glass-border);-webkit-backdrop-filter:blur(var(--blur-sm));backdrop-filter:blur(var(--blur-sm))}
.tt.gl::after{display:none}
.tt kbd{font:500 11px var(--font-sans);opacity:.7;margin-inline-start:6px}
''', '<div class="stage"><div class="g">'
 f'<span class="w"><button class="b o ic" aria-label="طباعة" aria-describedby="t1">{ic("printer")}</button><span class="tt" role="tooltip" id="t1">طباعة<kbd>Ctrl P</kbd></span></span>'
 f'<span class="w"><button class="b p" disabled aria-describedby="t2">اعتماد الدرجات</button><span class="tt" role="tooltip" id="t2">لسه 3 طلاب من غير درجة</span></span>'
 '<span class="w"><span class="bd fl" tabindex="0" aria-describedby="t3">غائب</span><span class="tt gl" role="tooltip" id="t3">غياب من غير عذر — 3 ديسمبر</span></span>'
 '</div></div>'),
'''
# Tooltip
تلميح نصي قصير (سطر واحد) بيظهر مع hover أو التركيز: اسم زرار الأيقونة، سبب تعطيل زرار، تفاصيل شارة.

- **الافتراضي:** خلفية `ink` وكلام `surface-card` (عكس الصفحة، فبيبان في الوضعين)، حواف 10px، 12px، وسهم صغير.
- **زجاج:** فوق الرسوم والخرايط (`glass` + `blur-sm`)، من غير سهم.
- بيظهر بعد 400ms hover أو فورًا مع التركيز بالكيبورد، وبيختفي مع Esc. `role="tooltip"` + `aria-describedby`.
- **كلام بس:** مفيش روابط أو أزرار جوه التلميح؛ لو محتاج كده استخدم `Popover`.
- مش بيشيل معلومة مهمة لوحده؛ على الموبايل مفيش hover، فالمعلومة الأساسية لازم تبقى ظاهرة.
- الزرار المعطل بياخد التلميح على عنصر حواليه (المعطل مش بياخد تركيز).
''')

# ---------------------------------------------------------------- Popover
w('Popover', page(N, 320, 'كارت صغير عايم فيه تفاصيل وإجراءات', '''
.g{display:flex;gap:16px;align-items:flex-start;justify-content:center}
.w{display:flex;flex-direction:column;align-items:flex-start;gap:10px}
.pv{width:290px;padding:14px;position:relative}
.pv::before{content:"";position:absolute;top:-7px;inset-inline-start:22px;width:12px;height:12px;transform:rotate(45deg);background:inherit;border-inline-start:1px solid var(--glass-border);border-top:1px solid var(--glass-border)}
.pv .hd{margin-bottom:10px;padding-bottom:10px}
.kv{display:grid;grid-template-columns:auto 1fr;gap:6px 12px;font-size:13px;margin:0}.kv dt{color:var(--ink-muted)}.kv dd{margin:0}
.ac{display:flex;gap:6px;margin-top:12px}
.lk{color:var(--primary);font-weight:500;text-decoration:underline;text-underline-offset:3px;cursor:pointer;font-size:14px}
''', '<div class="stage"><div class="g"><div class="w"><span class="lk" aria-haspopup="dialog" aria-expanded="true">أ. هالة محمود</span>'
 '<div class="pv pop" role="dialog" aria-label="أ. هالة محمود"><div class="hd"><span class="av g">هـ</span><div><b>أ. هالة محمود</b><br><small>معلمة رياضيات · الثانوي</small></div></div>'
 '<dl class="kv"><dt>الحصة الجاية</dt><dd>10/ب — الحصة 3</dd><dt>المكتب</dt><dd>مبنى B، الدور 2</dd><dt>الحالة</dt><dd><span class="bd ok">موجودة</span></dd></dl>'
 f'<div class="ac"><button class="b s sm">{ic("message")}رسالة</button><button class="b g sm">عرض الملف</button></div></div></div></div></div>'),
'''
# Popover
كارت صغير عايم بيفتح بالضغط (مش hover): ملخص شخص، تفاصيل خانة في جدول الحصص، فلتر سريع، شرح رقم في KPI.

- زجاج `blur-lg` + `shadow-popover`، حواف 16px، عرض 260–320px، وسهم ناحية العنصر اللي فتحه.
- هيدر (صورة + اسم + وصف) ثم بيانات قصيرة `dl`، ثم إجراءين بالكتير (صغيرين).
- بيتقفل بـ Esc أو الضغط برا، والتركيز بيرجع للعنصر. `aria-haspopup` + `aria-expanded`.
- لو المحتوى أكتر من كده استخدم `Drawer`، ولو سطر كلام بس استخدم `Tooltip`.
- بيتحط تلقائي في المكان المتاح (تحت ثم فوق)، وعلى الموبايل بيبقى bottom sheet.
''')

# ---------------------------------------------------------------- ContextSwitcher
w('ContextSwitcher', page(N, 380, 'التبديل بين الأبناء، وبين الأدوار، وبين اللغات', MENU + '''
.g{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;align-items:start}
.c{border-radius:var(--radius-xl);padding:14px}
.c h4{margin:0 0 10px;font:500 12px var(--font-sans);color:var(--ink-muted)}
.kid{display:flex;align-items:center;gap:10px;padding:8px;border-radius:14px;font-size:14px;cursor:pointer}.kid small{display:block;font-size:12px;color:var(--ink-muted)}
.kid.on{background:var(--primary-tint)}.kid.on b{color:var(--primary)}.kid b{font-weight:500}
.kid .ck{margin-inline-start:auto;color:var(--primary)}
.dot{width:8px;height:8px;border-radius:50%;background:var(--flame);margin-inline-start:auto}
.rl{display:flex;align-items:center;gap:10px;padding:10px;border-radius:14px;border:1px solid var(--border);margin-bottom:8px;font-size:14px}.rl small{display:block;font-size:12px;color:var(--ink-muted)}
.rl.on{border-color:var(--action);background:color-mix(in oklab,var(--primary-tint) 60%,transparent)}
.rl .ri{width:36px;height:36px;border-radius:12px;display:grid;place-items:center;background:var(--primary-tint);color:var(--primary)}
.seg{display:grid;grid-template-columns:1fr 1fr;padding:3px;border-radius:14px;background:color-mix(in oklab,var(--ink) 5%,transparent);margin-bottom:10px}
.seg button{height:38px;border:0;border-radius:11px;background:transparent;font:500 14px var(--font-sans);color:var(--ink-muted)}.seg button.on{background:var(--surface-card);color:var(--ink);box-shadow:var(--shadow-card)}
''', '<div class="stage"><div class="g">'
 '<div class="c glass"><h4>الأبناء (ولي الأمر)</h4>'
 f'<div class="kid on" role="option" aria-selected="true"><span class="av g">ي</span><div><b>يوسف</b><small>10/أ — الثانوي</small></div><span class="ck">{ic("tick")}</span></div>'
 '<div class="kid" role="option" aria-selected="false"><span class="av">م</span><div><b>مريم</b><small>5/ب — الابتدائي</small></div><span class="dot" aria-label="فيه جديد"></span></div>'
 '<div class="kid" role="option" aria-selected="false"><span class="av">س</span><div><b>سليم</b><small>KG2 — طلب قبول</small></div></div></div>'
 '<div class="c glass"><h4>الدور</h4>'
 f'<div class="rl on"><span class="ri">{ic("school")}</span><div>معلم<small>رياضيات · 4 فصول</small></div></div>'
 f'<div class="rl"><span class="ri">{ic("users")}</span><div>ولي أمر<small>يوسف ومريم</small></div></div>'
 '<p class="mu" style="font-size:12px;margin:4px 0 0">التبديل بيغيّر البوابة كلها، والإشعارات منفصلة لكل دور.</p></div>'
 '<div class="c glass"><h4>اللغة</h4><div class="seg" role="radiogroup" aria-label="اللغة"><button class="on" role="radio" aria-checked="true">العربية</button><button role="radio" aria-checked="false" lang="en">English</button></div>'
 '<h4>المظهر</h4><div class="seg" role="radiogroup" aria-label="المظهر"><button role="radio" aria-checked="false">' + ic('sun') + '</button><button class="on" role="radio" aria-checked="true">تلقائي</button></div></div>'
 '</div></div>'),
'''
# ContextSwitcher
المبدّلات اللي بتغيّر «سياق» الشاشة كلها.

- **الأبناء (ولي الأمر):** في `PortalShell` chips أفقية فوق؛ ولو أكتر من 3 قايمة. المختار `primary-tint` وعلامة ✓، وابن عنده جديد نقطة `flame`. الاختيار بيتفتكر على الجهاز. ابن لسه في مرحلة القبول بيظهر بحالته.
- **الأدوار:** لشخص ليه أكتر من دور (معلم وولي أمر في نفس الوقت). من قايمة المستخدم في `TopBar`. كارت لكل دور بأيقونة ووصف، والحالي إطار `action`. التبديل بيفتح بوابة الدور التاني من غير تسجيل دخول تاني، والصلاحيات ماتتخلطش.
- **اللغة:** segmented عربي / English. بيقلب الاتجاه فورًا ويتحفظ في حساب المستخدم. اسم كل لغة مكتوب بلغتها (`lang="en"`).
- **المظهر:** فاتح / غامق / تلقائي (حسب الجهاز).
- كل تبديل بيعلن للقارئ الآلي («اتبدّل لـ مريم»)، والصفحة بتحتفظ بنفس القسم لو موجود في السياق الجديد.
''')

# ---------------------------------------------------------------- NotificationPanel
notes = [('flame', 'alert', 'يوسف اتسجل غايب', 'الحصة 1 — من غير عذر. لو فيه عذر ارفعه.', 'من 5 دقايق', True, 'رفع عذر'),
         ('primary', 'file-text', 'طلب إجازة جديد', 'مريم سامح — 3 أيام، مستني موافقتك', 'من 40 دقيقة', True, ''),
         ('gold', 'trophy', 'يوسف اتختار في منتخب U14', 'أ. عمر فتحي ضافه لقايمة البطولة', 'امبارح', False, ''),
         ('success', 'check', 'اتأكد الدفع', 'القسط التاني — 12,500 ج.م', 'امبارح', False, '')]
w('NotificationPanel', page(N, 520, 'لوحة الإشعارات من الجرس: مقروء وجديد، وإجراء سريع', '''
.wrap{display:flex;flex-direction:column;align-items:flex-end;gap:8px}
.bell{position:relative;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:var(--primary-tint);color:var(--primary)}
.bell .n{position:absolute;top:-2px;inset-inline-end:-2px;min-width:18px;height:18px;border-radius:999px;background:var(--flame);color:var(--on-flame);font:700 10px/18px var(--font-sans);text-align:center;padding:0 4px;box-shadow:0 0 0 2px var(--surface-card)}
.pn{width:400px;border-radius:var(--radius-xl);padding:0;overflow:hidden}
.ph{display:flex;align-items:center;gap:8px;padding:14px 16px 10px}.ph b{font:700 16px var(--font-sans)}.ph a{margin-inline-start:auto;font-size:12px;color:var(--primary)}
.tb{display:flex;gap:4px;padding:0 12px 10px;border-bottom:1px solid var(--divider)}.tb button{height:30px;padding:0 12px;border-radius:999px;border:0;background:transparent;font:500 12px var(--font-sans);color:var(--ink-muted)}.tb .on{background:var(--primary-tint);color:var(--primary)}
.it{display:flex;gap:12px;padding:12px 16px;border-bottom:1px solid var(--divider);position:relative}
.it.new{background:color-mix(in oklab,var(--primary-tint) 40%,transparent)}
.it.new::after{content:"";position:absolute;top:18px;inset-inline-end:14px;width:8px;height:8px;border-radius:50%;background:var(--primary)}
.ic2{width:36px;height:36px;border-radius:12px;display:grid;place-items:center;flex:none}
.it b{display:block;font:500 14px/20px var(--font-sans)}.it p{margin:2px 0 0;font-size:13px;color:var(--ink-muted);line-height:20px}.it small{font-size:11px;color:var(--ink-muted)}
.it .b{margin-top:8px}
.pf{padding:10px 16px;text-align:center;font-size:13px}.pf a{color:var(--primary)}
''', '<div class="stage"><div class="wrap">'
 f'<span class="bell" aria-label="الإشعارات، 2 جديد">{ic("bell")}<span class="n">2</span></span>'
 '<div class="pn pop" role="dialog" aria-label="الإشعارات"><div class="ph"><b>الإشعارات</b><a href="#">تعليم الكل كمقروء</a></div>'
 '<div class="tb"><button class="on">الكل</button><button>محتاج إجراء</button><button>يوسف</button><button>مريم</button></div>'
 + ''.join(
     f'<div class="it{" new" if new else ""}"><span class="ic2" style="background:var(--{t}-tint);color:var(--{t}{"-ink" if t in ("flame", "gold") else ""})">{ic(i)}</span>'
     f'<div><b>{h}</b><p>{p}</p><small>{tm}</small>{f"<br><button class=\'b s sm\'>{a}</button>" if a else ""}</div></div>'
     for t, i, h, p, tm, new, a in notes)
 + '<div class="pf"><a href="#">كل الإشعارات</a></div></div></div></div>'),
'''
# NotificationPanel
اللوحة اللي بتفتح من الجرس في `TopBar` (وصفحة كاملة في `BottomNav` على الموبايل).

- popover زجاج 400px، حواف `radius-xl`. هيدر: «الإشعارات» + «تعليم الكل كمقروء». فلاتر chips: الكل، محتاج إجراء، وحسب الابن لولي الأمر.
- **الإشعار:** مربع أيقونة بلون النوع (`flame` للعاجل زي الغياب والإنذار، `primary` للطلبات، `gold` للإنجازات، `success` للتأكيدات)، عنوان، سطر تفاصيل، والوقت النسبي.
- **الجديد:** خلفية `primary-tint` خفيفة ونقطة `primary`. عدد الجديد على الجرس شارة `flame`.
- **إجراء سريع** جوه الإشعار لو ليه خطوة واحدة (رفع عذر، موافقة)، والضغط على الإشعار نفسه بيفتح مكانه.
- آخر 20 إشعار، و«كل الإشعارات» بتفتح الصفحة بالفلاتر والتاريخ.
- الإشعارات بتوصل لحظيًا (SignalR) والعدد بيتحدث من غير reload، والقارئ الآلي بيعلن العدد مش كل إشعار.
- قنوات الإرسال (تطبيق، SMS، إيميل) من إعدادات المستخدم بـ `Switch`؛ العاجل (غياب، طوارئ) مش بيتقفل.
''')

# ---------------------------------------------------------------- ApprovalRequest
w('ApprovalRequest', page(S, 470, 'طلب ← موافقة أو رفض بسبب، بنفس الشكل في كل الأقسام', '''
.g{display:grid;grid-template-columns:1.2fr 1fr;gap:14px;align-items:start}
.c{border-radius:var(--radius-xl);padding:16px}
.kv{display:grid;grid-template-columns:120px 1fr;gap:8px 12px;font-size:14px;margin:0 0 12px}.kv dt{color:var(--ink-muted);font-size:13px}.kv dd{margin:0}
.ch{display:flex;gap:6px;align-items:center;font-size:12px;color:var(--ink-muted);padding:10px 12px;border-radius:12px;background:color-mix(in oklab,var(--ink) 4%,transparent);margin-bottom:12px}.ch svg{width:15px;height:15px}
.ac{display:flex;gap:8px;padding-top:12px;border-top:1px solid var(--divider)}.ac .sp{flex:1}
.rs{border:1px solid color-mix(in oklab,var(--flame) 35%,transparent)}
textarea.i{height:88px;padding:10px 14px;line-height:22px;resize:none}
.res{border-radius:var(--radius-xl);padding:14px;display:flex;gap:12px;margin-top:12px}.res b{display:block;font:500 14px var(--font-sans)}.res p{margin:2px 0 0;font-size:13px;color:var(--ink-muted)}
.ic2{width:36px;height:36px;border-radius:12px;display:grid;place-items:center;flex:none}
''', '<div class="stage"><div class="g"><div class="c glass"><div class="hd"><span class="av g">م</span><div><b>طلب إجازة عارضة</b><br><small>مريم سامح · معلمة علوم · اتقدم امبارح 9:14 م</small></div><span class="end bd pr">قيد المراجعة</span></div>'
 '<dl class="kv"><dt>الفترة</dt><dd>14 – 16 ديسمبر (3 أيام دراسة)</dd><dt>الرصيد</dt><dd>7 ← 4 أيام</dd><dt>البديل المقترح</dt><dd>أ. هالة محمود <span class="bd ok">متاحة</span></dd><dt>السبب</dt><dd>ظرف عائلي</dd></dl>'
 f'<div class="ch">{ic("info")}المرحلة 1 من 2: رئيس القسم ← بعدين شؤون الموظفين</div>'
 f'<div class="ac"><button class="b g">{ic("message")}استفسار</button><span class="sp"></span><button class="b s" style="color:var(--flame-ink);background:var(--flame-tint)">رفض…</button><button class="b p">{ic("check")}موافقة</button></div></div>'
 '<div><div class="c glass rs"><div class="hd"><b>رفض الطلب</b></div><div class="err"><label class="l" for="r">سبب الرفض <span style="color:var(--flame)">*</span></label><textarea class="i" id="r" aria-invalid="true" aria-describedby="re"></textarea>'
 f'<div class="hint" id="re" role="alert">{ic("alert")}اكتب السبب؛ صاحبة الطلب هتشوفه.</div></div>'
 '<div class="ac" style="margin-top:12px"><span class="sp"></span><button class="b g">إلغاء</button><button class="b d">تأكيد الرفض</button></div></div>'
 f'<div class="res glass"><span class="ic2" style="background:var(--success-tint);color:var(--success)">{ic("check")}</span><div><b>اتوافق على الطلب</b><p>أ. خالد رمضان (رئيس القسم) — 3 ديسمبر 10:02 ص</p></div></div></div>'
 '</div></div>'),
'''
# ApprovalRequest
النمط الواحد لأي «طلب ← موافقة أو رفض»: الإجازات، القبول، تعديل الحصص، الإنذار النهائي، إلغاء الإيصال، تغيير الاسم، تعديل درجة بعد الاعتماد.

- **الكارت:** صاحب الطلب (صورة + اسم + دور + وقت التقديم)، نوع الطلب، شارة الحالة، والبيانات المهمة في `dl` (اللي هيتغير قبل وبعد: «الرصيد 7 ← 4»).
- **سلسلة الموافقة:** سطر بيقول المرحلة الحالية ومين بعدها («المرحلة 1 من 2: رئيس القسم ← شؤون الموظفين»). التفاصيل في `StatusTimeline`.
- **الإجراءات:** «موافقة» أساسي في النهاية، «رفض…» بخلفية `flame-tint` (مش أحمر كامل لحد التأكيد)، و«استفسار» شفاف بيرجّع الطلب لصاحبه بسؤال.
- **الرفض:** بيفتح فورم صغير، السبب إجباري ومكتوب لمين هيشوفه، والتأكيد زرار خطر.
- **النتيجة:** كارت بأيقونة `success` أو `flame`، مين قرر ونيابة عن مين، والوقت. القرار مش بيتعدل؛ التصحيح بطلب جديد.
- الحالات (شارات): مسودة `mu`، قيد المراجعة `pr`، محتاج رد `wr`، اتوافق `ok`، اترفض `fl`، اتلغى `mu`.
- في الجداول نفس الإجراءات بتظهر في `Drawer`، ومعاها موافقة جماعية للطلبات البسيطة (مع `Dialog` بالعدد).
''')

# ---------------------------------------------------------------- StatusTimeline
tl = [('ok', 'check', 'اتقدم الطلب', 'أحمد محمد (ولي الأمر)', '1 ديسمبر 7:40 م', ''),
      ('ok', 'file-text', 'المستندات اتراجعت', 'سارة علي — شؤون الطلاب', '2 ديسمبر 11:05 ص', ''),
      ('ok', 'calendar-check', 'اتحدد ميعاد المقابلة', 'نيابة عن أ. منى حسين، بواسطة سارة علي', '2 ديسمبر 11:20 ص', 'نيابة'),
      ('cur', 'clock', 'المقابلة', '7 ديسمبر 10:30 ص', 'مستني', ''),
      ('', 'flag', 'القرار النهائي', 'مدير المرحلة', '', '')]
w('StatusTimeline', page(S, 470, 'مسار الطلب، وسجل «مين عمل إيه ونيابة عن مين»', '''
.g{display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:start}
.c{border-radius:var(--radius-xl);padding:16px}
ol{list-style:none;margin:0;padding:0}
.st{display:flex;gap:12px;position:relative;padding-bottom:16px}
.st::before{content:"";position:absolute;top:32px;bottom:0;inset-inline-start:15px;width:2px;background:var(--border)}
.st:last-child::before{display:none}.st.ok::before{background:var(--action)}
.n{width:32px;height:32px;border-radius:50%;flex:none;display:grid;place-items:center;background:var(--surface-card);border:1.5px solid var(--border-strong);color:var(--ink-muted);position:relative}.n svg{width:16px;height:16px}
.ok .n{background:var(--action);border-color:var(--action);color:var(--on-action)}
.cur .n{border-color:var(--action);color:var(--primary);box-shadow:0 0 0 4px color-mix(in oklab,var(--focus) 25%,transparent)}
.st b{display:block;font:500 14px/22px var(--font-sans)}.st small{display:block;font-size:12px;color:var(--ink-muted);line-height:18px}
.st:not(.ok):not(.cur) b{color:var(--ink-muted)}
.lg{font-size:13px}
.lr{display:grid;grid-template-columns:auto 1fr;gap:10px;padding:10px 0;border-bottom:1px solid var(--divider)}.lr:last-child{border:0}
.lr .av{width:30px;height:30px;font-size:11px}
.lr b{font-weight:500}.lr .mu{font-size:12px}
.ob{display:inline-flex;align-items:center;gap:4px;font-size:11px;padding:1px 8px;border-radius:999px;background:var(--gold-tint);color:var(--gold-ink);margin-inline-start:4px}
.df{display:flex;gap:6px;margin-top:4px;font-size:12px;flex-wrap:wrap}.df s{color:var(--ink-muted)}.df ins{text-decoration:none;color:var(--ink);font-weight:500}
''', '<div class="stage"><div class="g"><div class="c glass"><div class="hd"><b>طلب التحاق — سليم أحمد</b><span class="end bd pr">KG2</span></div><ol>'
 + ''.join(f'<li class="st {c}"{" aria-current=step" if c == "cur" else ""}><span class="n">{ic(i)}</span><div><b>{t}</b><small>{who}</small><small>{when}</small></div></li>' for c, i, t, who, when, _ in tl)
 + '</ol></div><div class="c glass lg"><div class="hd"><b>سجل التعديلات</b><small class="end">ملف يوسف أحمد</small></div>'
 '<div class="lr"><span class="av">س</span><div><b>سارة علي</b> عدّلت رقم موبايل ولي الأمر<div class="df"><s dir="ltr">0100 123 4567</s>←<ins dir="ltr">0101 987 6543</ins></div><span class="mu">النهارده 9:12 ص · من الإدارة</span></div></div>'
 '<div class="lr"><span class="av g">م</span><div><b>محمد عادل</b> سجّل غياب الحصة 1<span class="ob">' + ic('user', style='width:12px;height:12px') + 'نيابة عن أ. هالة</span><br><span class="mu">النهارده 8:05 ص · الموبايل</span></div></div>'
 '<div class="lr"><span class="av">ن</span><div><b>النظام</b> بعت إشعار غياب لولي الأمر<br><span class="mu">النهارده 8:05 ص · تلقائي</span></div></div>'
 '<div class="lr"><span class="av">خ</span><div><b>خالد رمضان</b> اعتمد درجات الشهر<br><span class="mu">امبارح 3:40 م</span></div></div></div></div></div>'),
'''
# StatusTimeline
خط زمني عمودي لحاجتين: **مسار الطلب** (فين وصل وإيه الجاي) و**سجل التعديلات** (مين عمل إيه، إمتى، ونيابة عن مين).

- **المسار:** دواير 32px بأيقونة المرحلة، وخط بينها. اللي خلص `action`، الحالي إطار `action` + هالة `focus` + «مستني»، والجاي رمادي. تحت كل مرحلة: مين والوقت. نفس منطق `Stepper` بس للعرض.
- مرحلة اترفضت: دايرة `flame-tint` وعلامة X والسبب تحتها، والمراحل بعدها بتختفي.
- **السجل:** صف لكل حدث: صورة الشخص (أو «النظام»)، الجملة «سارة علي عدّلت رقم موبايل ولي الأمر»، والقيمة القديمة مشطوبة ← الجديدة، والوقت والمصدر (الإدارة، الموبايل، تلقائي).
- **نيابة عن:** شارة `gold-tint` «نيابة عن أ. هالة» لما حد عمل الإجراء مكان صاحبه (المدير بيسجل حضور مكان المعلم). الاتنين بيتسجلوا.
- السجل للقراية بس، ومش بيتمسح (Audit). القيم الحساسة (تشخيص، مرتب) بتظهر «اتعدّلت» من غير القيمة للي ملوش صلاحية.
- الأحدث فوق في السجل، والأقدم فوق في المسار.
''')

# ---------------------------------------------------------------- LockedState
w('LockedState', page(S, 380, 'شاشة مقفولة أو للقراية بس: حصة اتقفلت، درجات اتعتمدت', '''
.g{display:grid;grid-template-columns:1.3fr 1fr;gap:14px;align-items:start}
.c{border-radius:var(--radius-xl);padding:16px}
.lb{display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:14px;background:color-mix(in oklab,var(--ink) 5%,transparent);font-size:13px;margin-bottom:12px}
.lb .ico{color:var(--gold-ink)}.lb b{font-weight:500}.lb .b{margin-inline-start:auto}
.tr{display:grid;grid-template-columns:1fr 80px 80px;align-items:center;padding:9px 4px;border-bottom:1px solid var(--divider);font-size:14px}.tr:last-child{border:0}.tr.h{font-size:12px;color:var(--ink-muted)}
.cell{height:36px;border-radius:10px;display:flex;align-items:center;justify-content:center;font-variant-numeric:tabular-nums;background:color-mix(in oklab,var(--ink) 4%,transparent);color:var(--ink);border:1px dashed var(--border)}
.lc{text-align:center;display:flex;flex-direction:column;align-items:center}
.ic2{width:56px;height:56px;border-radius:18px;display:grid;place-items:center;background:var(--gold-tint);color:var(--gold-ink);margin-bottom:10px}.ic2 svg{width:26px;height:26px}
.lc h3{margin:0 0 6px;font:700 16px/24px var(--font-sans)}.lc p{margin:0 0 14px;font-size:13px;color:var(--ink-muted);line-height:20px}
''', '<div class="stage"><div class="g"><div class="c glass"><div class="hd"><b>درجات شهر نوفمبر — 10/أ</b><span class="end bd gd">اتعتمدت</span></div>'
 f'<div class="lb">{ic("lock")}<span><b>للقراية بس.</b> اتعتمدت 28 نوفمبر بواسطة أ. خالد رمضان.</span><button class="b s sm">طلب تعديل</button></div>'
 '<div class="tr h"><span>الطالب</span><span>الشفوي</span><span>التحريري</span></div>'
 + ''.join(f'<div class="tr"><span>{n}</span><span class="cell">{a}</span><span class="cell">{b}</span></div>' for n, a, b in [('يوسف أحمد', 18, 37), ('مريم سامح', 20, 39), ('عمر خالد', 15, 31)])
 + f'</div><div class="c glass lc"><span class="ic2">{ic("clock")}</span><h3>الحصة اتقفلت</h3><p>تسجيل الحضور للحصة 1 بيتقفل بعد 30 دقيقة من بدايتها. أي تعديل محتاج موافقة الوكيل.</p>'
 '<div class="row" style="justify-content:center"><button class="b s">عرض الحضور</button><button class="b p">طلب تعديل</button></div></div></div></div>'),
'''
# LockedState
عرض بيانات اتقفلت ومش بتتعدل: درجات اتعتمدت، حصة عدّى وقت تسجيلها، إيصال اتصدر، سنة دراسية اتقفلت، فترة رواتب اتصرفت.

- **شريط القفل** فوق المحتوى: أيقونة `lock` `gold-ink` على خلفية خفيفة، «للقراية بس» + ليه ومين وإمتى، وفي النهاية «طلب تعديل» ثانوي (بيفتح `ApprovalRequest`).
- **الخانات:** نفس مكانها ومقاسها، بس خلفية خفيفة وإطار متقطع ومن غير هالة تركيز. القيم تفضل مقروءة وتتنسخ، ومش باهتة.
- **شاشة مقفولة كاملة** (مفيش حاجة تتعرض): أيقونة في مربع `gold-tint`، عنوان «الحصة اتقفلت»، القاعدة بالأرقام، وإجراء.
- شارة الحالة `gold` «اتعتمدت» جنب العنوان.
- لون القفل ذهبي مش أحمر: ده وضع طبيعي ومقصود مش خطأ.
- السيرفر هو اللي بيرفض التعديل؛ الواجهة بس بتوضح.
''')

# ---------------------------------------------------------------- ConfidentialField
w('ConfidentialField', page(S, 380, 'بيانات سرية: ملاحظات الأخصائي وتشخيص العيادة', '''
.g{display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:start}
.c{border-radius:var(--radius-xl);padding:16px}
.cf{border-radius:16px;border:1px solid color-mix(in oklab,var(--primary) 25%,transparent);background:color-mix(in oklab,var(--primary-tint) 40%,transparent);padding:12px 14px;font-size:14px;line-height:22px}
.cf .t{display:flex;align-items:center;gap:6px;font:500 12px var(--font-sans);color:var(--primary);margin-bottom:6px}.cf .t svg{width:15px;height:15px}
.cf .t .b{margin-inline-start:auto}
.mask{display:flex;gap:6px;flex-wrap:wrap;margin:6px 0}.mask i{height:12px;border-radius:6px;background:color-mix(in oklab,var(--ink) 12%,transparent)}
.who{font-size:12px;color:var(--ink-muted);margin-top:8px;display:flex;gap:6px;align-items:center}.who svg{width:14px;height:14px}
.kv{display:grid;grid-template-columns:110px 1fr;gap:8px 12px;font-size:14px;margin:0 0 12px}.kv dt{color:var(--ink-muted);font-size:13px}.kv dd{margin:0}
.no{display:flex;gap:10px;align-items:center;font-size:13px;color:var(--ink-muted);padding:12px;border-radius:14px;border:1px dashed var(--border-strong)}
''', '<div class="stage"><div class="g"><div class="c glass"><div class="hd"><b>زيارة العيادة — 2 ديسمبر</b><small class="end">بيشوفها: الطبيب، الممرضة</small></div>'
 '<dl class="kv"><dt>الشكوى</dt><dd>صداع ودوخة</dd><dt>الإجراء</dt><dd>راحة 30 دقيقة، رجع الفصل</dd></dl>'
 f'<div class="cf" aria-label="بيانات سرية"><div class="t">{ic("shield")}التشخيص — سري</div>انخفاض في السكر بعد مجهود، محتاج متابعة مع ولي الأمر ومراجعة النظام الغذائي.'
 f'<div class="who">{ic("eye")}اتفتح 3 مرات · آخرهم د. رانيا 10:14 ص</div></div></div>'
 '<div class="c glass"><div class="hd"><b>ملف يوسف — الأخصائي الاجتماعي</b></div>'
 f'<div class="cf"><div class="t">{ic("eye-off")}ملاحظات الأخصائي — سري<button class="b g sm">{ic("eye")}إظهار</button></div><div class="mask" aria-hidden="true"><i style="width:80%"></i><i style="width:55%"></i><i style="width:65%"></i></div>'
 f'<div class="who">{ic("info")}الإظهار بيتسجل في السجل باسمك</div></div>'
 f'<div class="no" style="margin-top:12px">{ic("lock")}فيه ملاحظات سرية مش متاحة لدورك (المعلم).</div></div></div></div>'),
'''
# ConfidentialField
بيانات سرية جوه شاشة عادية: تشخيص العيادة، ملاحظات الأخصائي الاجتماعي أو النفسي، أسباب الإعفاء، المرتبات.

- **الصندوق:** إطار `primary` 25% وخلفية `primary-tint` خفيفة، وعنوان صغير بأيقونة `shield` + «سري». لون هادي عمدًا (مش أحمر).
- فوق الكارت: مين بيشوف البيانات دي («بيشوفها: الطبيب، الممرضة»).
- **مخفي لحد الضغط:** في الشاشات اللي ممكن حد جنبك يشوفها (ملف الطالب)، المحتوى مستطيلات رمادي وزرار «إظهار»؛ الإظهار بيتسجل باسم الشخص.
- **مش متاح لدورك:** سطر بإطار متقطع «فيه ملاحظات سرية مش متاحة لدورك»، من غير أي تفاصيل أو عدد.
- سجل الفتح تحت الصندوق («اتفتح 3 مرات · آخرهم...»).
- مش بتطلع في التصدير ولا الطباعة ولا البحث ولا الإشعارات، ومش بتتخزن على الجهاز (أوفلاين). السيرفر بيرجعها بس للأدوار المسموحة.
''')

# ---------------------------------------------------------------- EmergencyBanner
w('EmergencyBanner', page(S, 260, 'شريط طوارئ فوق كل البوابات: إغلاق المدرسة، إخلاء', '''
.eb{display:flex;align-items:center;gap:12px;padding:12px 16px;border-radius:18px;background:var(--flame);color:var(--on-flame);box-shadow:0 12px 30px -14px var(--flame)}
.eb .ic2{width:36px;height:36px;border-radius:12px;display:grid;place-items:center;background:color-mix(in oklab,var(--on-flame) 18%,transparent);flex:none}
.eb b{display:block;font:700 15px/22px var(--font-sans)}.eb span{font-size:13px;opacity:.95}
.eb .b{margin-inline-start:auto;background:var(--on-flame);color:var(--flame);flex:none}
.eb .x{width:32px;height:32px;border:0;border-radius:50%;background:transparent;color:inherit;display:grid;place-items:center;opacity:.8}
.pg{margin-top:10px;border-radius:var(--radius-xl);height:120px;padding:12px;display:flex;gap:10px}.pg i{flex:1;border-radius:16px;background:color-mix(in oklab,var(--ink) 5%,transparent)}
.inf{margin-top:12px;display:flex;align-items:center;gap:12px;padding:10px 16px;border-radius:18px;background:var(--warning-tint);color:var(--ink);font-size:13px}.inf .ico{color:var(--warning)}.inf b{font-weight:500}
''', '<div class="stage"><div class="eb" role="alert">'
 f'<span class="ic2">{ic("megaphone")}</span><div><b>المدرسة مقفولة النهارده بسبب الأحوال الجوية</b><span>الدراسة أونلاين حسب الجدول. الباصات مش هتتحرك.</span></div>'
 '<button class="b sm">التفاصيل</button></div><div class="pg glass"><i></i><i></i><i></i></div>'
 f'<div class="inf" role="status">{ic("warn")}<span><b>تغيير مواعيد بكرة:</b> الخروج الساعة 12 الظهر بسبب الامتحانات.</span><button class="b g sm" style="margin-inline-start:auto">قفل</button></div></div>'),
'''
# EmergencyBanner
شريط فوق كل البوابات (موظفين، ولي أمر، طالب، والموقع العام لو اتحدد) لحدث بيمس المدرسة كلها.

- **طوارئ:** خلفية `flame` وكلام `on-flame` على عرض الصفحة فوق `TopBar`، أيقونة `megaphone`، عنوان عريض + سطر يقول تعمل إيه، و«التفاصيل». **مش بيتقفل** لحد ما الإدارة تنهيه. `role="alert"`.
- ده المكان الوحيد اللي `flame` بيبقى فيه خلفية كبيرة، لأنه طوارئ فعلًا. شريط واحد بس.
- **تنبيه عام مهم** (مش طوارئ): `warning-tint`، بيتقفل لكل مستخدم ومش بيرجع.
- بيتبعت معاه إشعار Push + SMS لكل أولياء الأمور والموظفين (حسب نوعه)، وبيتسجل مين أنشأه.
- بيتعمل من لوحة الإدارة بصلاحية خاصة، ليه وقت بداية ونهاية، ونص بالعربي والإنجليزي.
- على الموبايل بيبقى فوق المحتوى ومش بيغطي `BottomNav`.
''')

# ---------------------------------------------------------------- Progress
w('Progress', page(S, 300, 'شريط تقدم، Spinner، زرار بيحمّل، ومهمة في الخلفية', '''
.g{display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:start}
.c{border-radius:var(--radius-xl);padding:16px;display:flex;flex-direction:column;gap:14px}
.pl{display:flex;justify-content:space-between;font-size:13px;margin-bottom:6px}.pl b{font-variant-numeric:tabular-nums}
.pb{height:8px;border-radius:8px;background:color-mix(in oklab,var(--ink) 8%,transparent);overflow:hidden}.pb i{display:block;height:100%;border-radius:8px;background:var(--action)}
.pb.ok i{background:var(--success)}.pb.wr i{background:var(--warning)}
.pb.ind i{width:35%;animation:ind 1.2s infinite cubic-bezier(.4,0,.2,1)}@keyframes ind{from{transform:translateX(120%)}to{transform:translateX(-320%)}}
.sp{width:20px;height:20px;border-radius:50%;border:2.5px solid color-mix(in oklab,currentColor 25%,transparent);border-top-color:currentColor;animation:spin .8s linear infinite;flex:none}
.sp.lg{width:32px;height:32px;border-width:3px;color:var(--primary)}
@keyframes spin{to{transform:rotate(360deg)}}
.b .sp{width:16px;height:16px;border-width:2px}
.job{display:flex;align-items:center;gap:12px;padding:10px 12px;border-radius:14px;background:color-mix(in oklab,var(--ink) 4%,transparent);font-size:13px}.job .x{flex:1}.job small{display:block;color:var(--ink-muted);font-size:12px}
''', '<div class="stage"><div class="g"><div class="c glass">'
 '<div><div class="pl"><span>تحصيل الرسوم</span><b>68%</b></div><div class="pb" role="progressbar" aria-valuenow="68" aria-valuemin="0" aria-valuemax="100" aria-label="تحصيل الرسوم"><i style="width:68%"></i></div></div>'
 '<div><div class="pl"><span>تقدّم المنهج</span><b>92%</b></div><div class="pb ok" role="progressbar" aria-valuenow="92" aria-valuemin="0" aria-valuemax="100" aria-label="تقدّم المنهج"><i style="width:92%"></i></div></div>'
 '<div><div class="pl"><span>رفع ملف الطلاب</span><b class="mu">جاري…</b></div><div class="pb ind" role="progressbar" aria-label="رفع ملف الطلاب"><i></i></div></div></div>'
 '<div class="c glass"><div class="row"><button class="b p" disabled aria-busy="true" style="opacity:.85"><span class="sp"></span>جاري الحفظ…</button><button class="b s"><span class="sp"></span>تصدير</button><span class="sp lg" role="status" aria-label="جاري التحميل"></span></div>'
 '<div class="job"><span class="sp" style="color:var(--primary)"></span><div class="x">تقرير الحضور السنوي (Excel)<small>بيتجهز في الخلفية · هيوصلك إشعار لما يخلص</small></div><button class="b g sm">إلغاء</button></div>'
 f'<div class="job"><span style="color:var(--success)">{ic("check")}</span><div class="x">كشوف الدرجات — 412 ملف PDF<small>خلص من دقيقتين</small></div><button class="b s sm">{ic("download")}تحميل</button></div></div></div></div>'),
'''
# Progress
بيبيّن إن فيه حاجة شغالة أو قد إيه خلص.

- **شريط التقدم:** 8px، مسار `ink` 8%، والملو `action` (أو `success` لما يوصل المستهدف، `warning` لو متأخر). الاسم والنسبة فوقه. `role="progressbar"` + القيم.
- **غير محدد:** نفس الشريط وقطعة بتتحرك، لما مانعرفش المدة.
- **Spinner:** دايرة بخط 2.5px بلون الكلام. 20px جنب الكلام، 32px في نص منطقة بتتحمّل (لو الـ `Skeleton` مش مناسب).
- **زرار بيحمّل:** الـ spinner مكان الأيقونة والكلام بيتغير («جاري الحفظ…»)، والزرار معطل عشان مايتضغطش مرتين، ومقاسه مايتغيرش. `aria-busy`.
- **مهمة في الخلفية** (تقارير كبيرة، شهادات، استيراد): صف فيه spinner والاسم و«هيوصلك إشعار لما يخلص»، وبعدها زرار «تحميل». المستخدم يكمل شغله عادي (Hangfire).
- مع «تقليل الحركة» الـ spinner والشريط غير المحدد بيقفوا، والكلام («جاري…») هو اللي بيوضح.
''')

print('m3 ok')
