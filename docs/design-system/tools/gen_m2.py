"""MVP 2: input controls."""
import os, sys, calendar
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import page, w, ic

G = 'النماذج'
TICK = "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='3.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12.5l4.5 4.5L19 7.5'/%3E%3C/svg%3E\")"
CHOICE = '''
.opt{display:flex;align-items:flex-start;gap:10px;min-height:32px;font-size:14px;line-height:22px;cursor:pointer}
.opt small{display:block;font-size:12px;color:var(--ink-muted);line-height:18px}
input.cb,input.rd{appearance:none;-webkit-appearance:none;margin:2px 0 0;flex:none;width:20px;height:20px;border:1.5px solid var(--border-strong);background:var(--surface-card);display:grid;place-items:center;cursor:pointer;transition:background .15s,border-color .15s}
input.cb{border-radius:6px}input.rd{border-radius:50%}
input.cb:hover,input.rd:hover{border-color:var(--primary)}
input.cb:checked,input.cb:indeterminate{background:var(--action);border-color:var(--action)}
input.cb:checked::after{content:"";width:14px;height:14px;background:var(--on-action);-webkit-mask:TICK center/contain no-repeat;mask:TICK center/contain no-repeat}
input.cb:indeterminate::after{content:"";width:10px;height:2px;border-radius:2px;background:var(--on-action)}
input.rd:checked{border-color:var(--action);border-width:6px}
input:disabled{opacity:.45;cursor:not-allowed}.opt:has(input:disabled){color:var(--ink-muted);cursor:not-allowed}
input.cb:focus-visible,input.rd:focus-visible{outline:2px solid var(--focus);outline-offset:2px}
.err input.cb{border-color:var(--flame)}
'''.replace('TICK', TICK)

# ---------------------------------------------------------------- Checkbox
w('Checkbox', page(G, 290, 'مجموعة، اختيار الكل (نص)، معطل، خطأ', CHOICE + '''
.g{display:grid;grid-template-columns:1fr 1fr;gap:12px}.c{border-radius:var(--radius-xl);padding:16px}
fieldset{border:0;margin:0;padding:0;display:flex;flex-direction:column;gap:6px}legend{font:500 13px var(--font-sans);margin-bottom:8px;padding:0}
.sub{padding-inline-start:30px;display:flex;flex-direction:column;gap:6px}
''', '<div class="stage"><div class="g"><div class="c glass"><fieldset><legend>ابعت إشعار الغياب عن طريق</legend>'
 '<label class="opt"><input class="cb" type="checkbox" checked>التطبيق<small></small></label>'
 '<label class="opt"><input class="cb" type="checkbox" checked><span>رسالة SMS<small>بتتحسب من رصيد الرسايل</small></span></label>'
 '<label class="opt"><input class="cb" type="checkbox"><span>الإيميل</span></label>'
 '<label class="opt"><input class="cb" type="checkbox" checked disabled><span>سجل الطالب<small>إجباري، مش بيتشال</small></span></label></fieldset></div>'
 '<div class="c glass"><fieldset><legend>الفصول اللي هيوصلها الإعلان</legend>'
 '<label class="opt"><input class="cb" type="checkbox" id="all"><span>الصف العاشر كله</span></label><div class="sub">'
 '<label class="opt"><input class="cb" type="checkbox" checked>10/أ</label><label class="opt"><input class="cb" type="checkbox" checked>10/ب</label><label class="opt"><input class="cb" type="checkbox">10/ج</label></div></fieldset>'
 '<div class="err" style="margin-top:12px;padding-top:12px;border-top:1px solid var(--divider)"><label class="opt"><input class="cb" type="checkbox" aria-invalid="true" aria-describedby="e1"><span>أوافق على لايحة المدرسة</span></label>'
 f'<div class="hint" id="e1" role="alert">{ic("alert")}لازم توافق على اللايحة عشان تكمل التقديم.</div></div></div></div></div>',
 "document.getElementById('all').indeterminate=true"),
'''
# Checkbox
اختيار حاجة أو أكتر من قايمة، أو موافقة واحدة.

- مربع 20px بحواف `radius-sm` (6px)، وإطار `border-strong`. المختار خلفية `action` وعلامة `on-action`، يعني كحلي في الفاتح وذهبي في الغامق زي الزرار الأساسي.
- **نص اختيار (indeterminate):** لما «اختار الكل» بعض اللي تحته مختار؛ شَرطة بدل العلامة.
- الكلام كله جزء من الـ label (الضغط عليه بيختار)، ومساحة الضغط 32px على الأقل (44px على الموبايل).
- المجموعة جوه `fieldset` + `legend` بالسؤال. وصف صغير تحت الاختيار بـ `ink-muted` لو محتاج.
- **معطل:** 45% + سبب مكتوب («إجباري، مش بيتشال»).
- **خطأ:** إطار `flame` ورسالة `flame-ink` تحت المجموعة.
- لاختيار واحد بس من كذا حاجة استخدم `RadioGroup`، ولإعداد بيشتغل فورًا استخدم `Switch`.
''')

# ---------------------------------------------------------------- RadioGroup
w('RadioGroup', page(G, 300, 'دواير عادية وكروت اختيار', CHOICE + '''
.g{display:grid;grid-template-columns:1fr 1.4fr;gap:12px}.c{border-radius:var(--radius-xl);padding:16px}
fieldset{border:0;margin:0;padding:0;display:flex;flex-direction:column;gap:6px}legend{font:500 13px var(--font-sans);margin-bottom:8px;padding:0}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.cd{position:relative;border:1.5px solid var(--border);border-radius:16px;padding:12px;cursor:pointer;background:var(--surface-card);display:flex;flex-direction:column;gap:4px;font-size:13px}
.cd input{position:absolute;top:12px;inset-inline-end:12px;margin:0}
.cd b{font:700 15px var(--font-sans)}.cd .num{font:700 18px var(--font-sans)}.cd small{color:var(--ink-muted);font-size:12px}
.cd:has(input:checked){border-color:var(--action);background:color-mix(in oklab,var(--primary-tint) 60%,var(--surface-card))}
.cd .bd{align-self:flex-start;margin-top:4px}
''', '<div class="stage"><div class="g"><div class="c glass"><fieldset><legend>طريقة الدفع</legend>'
 '<label class="opt"><input class="rd" type="radio" name="p" checked>نقدي في الخزنة</label>'
 '<label class="opt"><input class="rd" type="radio" name="p"><span>تحويل بنكي<small>هتحتاج ترفع صورة التحويل</small></span></label>'
 '<label class="opt"><input class="rd" type="radio" name="p">فوري</label>'
 '<label class="opt"><input class="rd" type="radio" name="p" disabled><span>بطاقة<small>مش متاحة في المدرسة دي</small></span></label></fieldset></div>'
 '<div class="c glass"><fieldset><legend>خطة السداد</legend><div class="cards">'
 '<label class="cd"><input class="rd" type="radio" name="q"><b>دفعة واحدة</b><span class="num">48,000</span><small>ج.م قبل 1 سبتمبر</small><span class="bd ok">خصم 5%</span></label>'
 '<label class="cd"><input class="rd" type="radio" name="q" checked><b>قسطين</b><span class="num">25,250</span><small>ج.م × 2</small></label>'
 '<label class="cd"><input class="rd" type="radio" name="q"><b>4 أقساط</b><span class="num">12,900</span><small>ج.م × 4</small></label>'
 '</div></fieldset></div></div></div>'),
'''
# RadioGroup
اختيار واحد بس من 2–6 اختيارات ظاهرة كلها. أكتر من 6 استخدم قايمة (`FormField` select أو `Combobox`).

- دايرة 20px؛ المختار إطار سميك 6px بلون `action` (النقطة في النص بلون الخلفية).
- **كروت الاختيار:** لما كل اختيار ليه تفاصيل (خطة أقساط، باقة، نوع اشتراك). الكارت كله بيتضغط، والمختار إطار `action` وخلفية `primary-tint` خفيفة. شارة صغيرة للميزة («خصم 5%»).
- `fieldset` + `legend`، والأسهم بتتنقل جوه المجموعة (سلوك الراديو الطبيعي).
- اختيار افتراضي واحد لو فيه اختيار منطقي؛ من غير افتراضي لو الاختيار مهم (لازم المستخدم يقرر).
- المعطل بيفضل ظاهر مع سبب، عشان المستخدم يعرف إنه موجود.
''')

# ---------------------------------------------------------------- Switch
w('Switch', page(G, 290, 'إعدادات بتتطبق فورًا، معطل بقفل', '''
.c{border-radius:var(--radius-xl);padding:6px 16px;max-width:560px}
.r{display:flex;align-items:center;gap:14px;padding:12px 0;border-bottom:1px solid var(--divider);font-size:14px}.r:last-child{border:0}.r .x{flex:1}.r small{display:block;color:var(--ink-muted);font-size:12px;line-height:18px}
.sw{flex:none;width:44px;height:26px;border-radius:999px;border:0;padding:3px;background:var(--border-strong);cursor:pointer;display:flex;transition:background .2s}
.sw i{width:20px;height:20px;border-radius:50%;background:var(--surface-card);box-shadow:0 1px 3px rgba(15,27,61,.3);transition:transform .2s cubic-bezier(.2,.7,.2,1)}
.sw[aria-checked=true]{background:var(--action)}.sw[aria-checked=true] i{margin-inline-start:auto;background:var(--on-action)}
.sw:disabled{opacity:.45;cursor:not-allowed}
.lk{display:inline-flex;gap:4px;align-items:center;color:var(--ink-muted);font-size:12px}.lk svg{width:14px;height:14px}
''', '<div class="stage"><div class="c glass">'
 + ''.join(f'<div class="r"><div class="x" id="s{j}">{t}<small>{d}</small></div>{extra}<button class="sw" role="switch" aria-checked="{"true" if on else "false"}" aria-labelledby="s{j}"{" disabled" if dis else ""}><i></i></button></div>'
           for j, (t, d, on, dis, extra) in enumerate([
               ('إشعار الغياب الفوري', 'ولي الأمر بيوصله إشعار أول ما الطالب يتسجل غايب', True, False, ''),
               ('إظهار الدرجات قبل الاعتماد', 'الطالب وولي الأمر يشوفوا الدرجات كـ «مبدئية»', False, False, ''),
               ('الوضع الغامق', 'بيتبع إعداد الجهاز لو مقفول', False, False, ''),
               ('التحقق بخطوتين', 'إجباري لكل الموظفين', True, True, f'<span class="lk">{ic("lock")}مدير النظام</span>')]))
 + '</div></div>',
 "document.querySelectorAll('.sw').forEach(s=>s.addEventListener('click',()=>s.setAttribute('aria-checked',s.getAttribute('aria-checked')!=='true')))"),
'''
# Switch
مفتاح لإعداد بيتطبق فورًا من غير زرار حفظ (تشغيل وقفل). لو التغيير محتاج «حفظ» استخدم `Checkbox`.

- 44×26، المقفول `border-strong` والمفتوح `action`، والدايرة بتتحرك ناحية النهاية (بتتقلب مع اتجاه الصفحة).
- `role="switch"` و`aria-checked`، والاسم من الكلام اللي جنبه (`aria-labelledby`).
- الصف: الاسم + وصف بيقول هيحصل إيه، والمفتاح في النهاية. صفوف بينها `divider`.
- **معطل:** 45% + قفل صغير وسبب (مين بيتحكم فيه).
- بعد التغيير Toast قصير لو التأثير مش ظاهر في نفس الصفحة («إشعار الغياب اتشغّل»). لو فشل الحفظ المفتاح بيرجع مكانه ورسالة خطأ.
''')

# ---------------------------------------------------------------- Textarea
w('Textarea', page(G, 300, 'عدّاد حروف، خطأ، للقراية بس', '''
.g{display:grid;grid-template-columns:1fr 1fr;gap:12px}.c{border-radius:var(--radius-xl);padding:16px}
textarea.i{height:auto;min-height:112px;padding:10px 14px;line-height:22px;resize:vertical;display:block}
.cnt{margin-inline-start:auto;font-variant-numeric:tabular-nums}
.ro{background:color-mix(in oklab,var(--ink) 4%,transparent);border-style:dashed;box-shadow:none;color:var(--ink)}
''', '<div class="stage"><div class="g"><div class="c glass"><label class="l" for="t1">سبب طلب الإجازة</label>'
 '<textarea class="i f" id="t1" maxlength="500" aria-describedby="h1">عندي ميعاد في السفارة يوم الخميس الصبح، ومحتاج أخرج الساعة 10.</textarea>'
 '<div class="hint" id="h1">اكتب السبب بشكل مختصر؛ هيوصل لمديرك المباشر.<span class="cnt" id="n" dir="ltr">71 / 500</span></div></div>'
 '<div class="c glass"><div class="err"><label class="l" for="t2">سبب رفض الطلب <span style="color:var(--flame)">*</span></label>'
 f'<textarea class="i" id="t2" aria-invalid="true" aria-describedby="h2"></textarea><div class="hint" id="h2" role="alert">{ic("alert")}اكتب سبب الرفض؛ ولي الأمر هيشوفه.</div></div>'
 '<label class="l" style="margin-top:12px">ملاحظة المعلم (للقراية بس)</label><div class="i ro" style="height:auto;padding:10px 14px;line-height:22px">مستواه اتحسن في الكتابة، محتاج تركيز أكتر في المسائل الكلامية.</div></div></div></div>',
 "const t=document.getElementById('t1'),n=document.getElementById('n');t.addEventListener('input',()=>n.textContent=t.value.length+' / 500')"),
'''
# Textarea
نص طويل: أسباب الطلبات، الملاحظات، رسالة الرفض، وصف المخالفة.

- نفس شكل `FormField`: حواف 12px وإطار `border-strong` وهالة التركيز. ارتفاع أول 112px (4 سطور)، وبيكبر لوحده لحد 8 سطور وبعدها scroll.
- **العدّاد** في نهاية سطر المساعدة لما فيه حد أقصى («71 / 500»)، وبيتحول `warning` آخر 10% و`flame-ink` لو عدّى.
- **إجباري مع الرفض:** أي رفض في النظام (إجازة، قبول، تعديل) سببه إجباري، والرسالة بتقول مين هيشوفه.
- **للقراية بس:** خلفية خفيفة وإطار متقطع، من غير هالة تركيز؛ الكلام يتنسخ عادي.
- اتجاه النص بيتحدد من أول حرف (`dir="auto"`) عشان العربي والإنجليزي يتكتبوا صح.
''')

# ---------------------------------------------------------------- DatePicker
cal = calendar.Calendar(firstweekday=5)  # week starts Saturday
weeks = cal.monthdayscalendar(2026, 12)
holidays = {25}
rng = (13, 17)
cells = ''
for wk in weeks:
    for k, d in enumerate(wk):
        if d == 0:
            cells += '<span></span>'; continue
        cls = []
        if k in (0, 6): cls.append('we')  # Saturday, Friday
        if rng[0] <= d <= rng[1]: cls.append('in')
        if d == rng[0]: cls.append('st')
        if d == rng[1]: cls.append('en')
        if d == 3: cls.append('td')
        dot = '<i></i>' if d in holidays else ''
        cells += f'<button class="{" ".join(cls)}" tabindex="-1" aria-label="{d} ديسمبر">{d}{dot}</button>'
w('DatePicker', page(G, 470, 'تاريخ واحد وفترة: تقويم، إجازات، اختصارات', '''
.g{display:grid;grid-template-columns:1fr 340px;gap:16px;align-items:start}
.f{display:flex;flex-direction:column;gap:14px}
.i{white-space:nowrap}.i .ico{color:var(--ink-muted);margin-inline-start:auto}
.pk{padding:14px;width:330px}
.mh{display:flex;align-items:center;gap:6px;margin-bottom:10px}.mh b{font:700 15px var(--font-sans);margin-inline-end:auto}
.nv{width:32px;height:32px;border-radius:10px;border:0;background:transparent;color:var(--ink);display:grid;place-items:center}
.dw,.dd{display:grid;grid-template-columns:repeat(7,1fr);text-align:center}
.dw span{font-size:11px;color:var(--ink-muted);padding:4px 0}
.dd button{position:relative;height:38px;border:0;background:transparent;font:500 13px var(--font-sans);color:var(--ink);border-radius:10px;font-variant-numeric:tabular-nums}
.dd button:hover{background:color-mix(in oklab,var(--primary) 8%,transparent)}
.dd .we{color:var(--ink-muted)}
.dd .in{background:var(--primary-tint);border-radius:0;color:var(--primary)}
.dd .st,.dd .en{background:var(--action);color:var(--on-action)}
.dd .st{border-start-start-radius:10px;border-end-start-radius:10px}.dd .en{border-start-end-radius:10px;border-end-end-radius:10px}
.dd .td{box-shadow:inset 0 0 0 1.5px var(--primary)}
.dd i{position:absolute;bottom:4px;left:50%;width:5px;height:5px;margin-left:-2.5px;border-radius:50%;background:var(--gold)}
.pre{display:flex;gap:6px;flex-wrap:wrap;padding-bottom:10px;margin-bottom:10px;border-bottom:1px solid var(--divider)}
.pre button{height:28px;padding:0 10px;border-radius:999px;border:1px solid var(--border);background:transparent;font:500 12px var(--font-sans);color:var(--ink)}
.pre button.on{background:var(--primary-tint);color:var(--primary);border-color:transparent}
.ft{display:flex;align-items:center;gap:8px;margin-top:10px;padding-top:10px;border-top:1px solid var(--divider);font-size:12px}
.lg{display:flex;align-items:center;gap:6px;color:var(--ink-muted)}.lg i{width:6px;height:6px;border-radius:50%;background:var(--gold)}
''', '<div class="stage"><div class="g"><div class="f">'
 f'<div><label class="l">تاريخ الميلاد</label><div class="i">15 / 03 / 2014{ic("calendar")}</div><div class="hint">يوم / شهر / سنة</div></div>'
 f'<div><label class="l">فترة الإجازة</label><div class="i f">13 – 17 ديسمبر 2026{ic("calendar")}</div><div class="hint">5 أيام، منها 3 أيام دراسة</div></div>'
 f'<div class="err"><label class="l">آخر ميعاد للتقديم</label><div class="i">30 / 02 / 2027{ic("calendar")}</div><div class="hint" role="alert">{ic("alert")}التاريخ ده مش موجود. اختار من التقويم.</div></div></div>'
 '<div class="pk pop" role="dialog" aria-label="اختيار فترة"><div class="pre"><button>النهارده</button><button class="on">الأسبوع ده</button><button>الشهر ده</button><button>الترم الأول</button></div>'
 f'<div class="mh"><b>ديسمبر 2026</b><button class="nv" aria-label="الشهر اللي فات">{ic("chev-start")}</button><button class="nv" aria-label="الشهر الجاي">{ic("chev-end")}</button></div>'
 '<div class="dw">' + ''.join(f'<span>{d}</span>' for d in ['سبت', 'حد', 'اتنين', 'تلات', 'أربع', 'خميس', 'جمعة']) + '</div>'
 f'<div class="dd" role="grid">{cells}</div>'
 '<div class="ft"><span class="lg"><i></i>إجازة رسمية</span><span style="flex:1"></span><button class="b g sm">مسح</button><button class="b p sm">تأكيد الفترة</button></div></div>'
 '</div></div>'),
'''
# DatePicker
اختيار تاريخ أو فترة: الإجازات، المواعيد، الرحلات، فترات القبول، الفلاتر.

- **الحقل:** نفس `FormField`، وأيقونة `calendar` في النهاية. ينفع تكتب التاريخ بإيدك (يوم/شهر/سنة) أو تفتح التقويم.
- **التقويم:** popover زجاج `blur-lg`. الأسبوع بيبدأ السبت (حسب إعداد المدرسة)، والويك إند (الجمعة والسبت) `ink-muted`، والنهارده إطار `primary`، والإجازات الرسمية نقطة `gold` من تقويم المدرسة.
- **الفترة:** البداية والنهاية `action`، واللي بينهم `primary-tint`. تحت الحقل: عدد الأيام وعدد أيام الدراسة فيها.
- **اختصارات** فوق التقويم حسب الشاشة: النهارده، الأسبوع ده، الشهر ده، الترم الأول.
- حد أدنى وأقصى (مثلًا مفيش إجازة في الماضي)؛ الأيام برا الحد معطلة ومش بتتختار.
- الكيبورد: الأسهم بين الأيام، PageUp/PageDown بين الشهور، Enter للاختيار، Esc للقفل. `role="grid"`.
- التواريخ بتتعرض بـ `Intl.DateTimeFormat` حسب لغة المدرسة، وبتتبعت للسيرفر ISO.
- على الموبايل: التقويم بيفتح من تحت (bottom sheet) بعرض الشاشة.
''')

# ---------------------------------------------------------------- TimePicker
slots = [('08:00', '08:45', 'الحصة 1', ''), ('08:50', '09:35', 'الحصة 2', 'on'), ('09:40', '10:25', 'الحصة 3', ''), ('10:25', '10:50', 'الفسحة', 'br'), ('10:50', '11:35', 'الحصة 4', 'busy')]
w('TimePicker', page(G, 360, 'وقت بالدقايق، أو اختيار حصة من اليوم الدراسي', '''
.g{display:grid;grid-template-columns:1fr 1fr;gap:16px;align-items:start}
.i .ico{color:var(--ink-muted);margin-inline-start:auto}
.tp{padding:12px;margin-top:8px;display:flex;gap:8px;direction:ltr}
.col{flex:1;display:flex;flex-direction:column;gap:2px;max-height:180px;overflow:hidden}
.col span{font-size:11px;color:var(--ink-muted);text-align:center;padding-bottom:4px}
.col button{height:34px;border:0;border-radius:10px;background:transparent;font:500 14px var(--font-sans);color:var(--ink);font-variant-numeric:tabular-nums}
.col button.on{background:var(--action);color:var(--on-action)}
.sl{padding:6px;margin-top:8px}
.s{display:flex;align-items:center;gap:10px;padding:8px 10px;border-radius:12px;font-size:13px;cursor:pointer}
.s .t{font-variant-numeric:tabular-nums;color:var(--ink-muted);direction:ltr;min-width:96px;text-align:end}
.s.on{background:var(--primary-tint);color:var(--primary)}.s.on .t{color:var(--primary)}
.s.br{color:var(--ink-muted);cursor:default}.s.busy{cursor:not-allowed}.s.busy b{font-weight:400;color:var(--ink-muted)}
.s .bd{margin-inline-start:auto}
''', '<div class="stage"><div class="g"><div>'
 f'<label class="l">ميعاد المقابلة</label><div class="i f ltr" style="direction:ltr;justify-content:space-between"><span>10:30 AM</span>{ic("clock")}</div>'
 '<div class="tp pop"><div class="col"><span>ساعة</span>' + ''.join(f'<button class="{"on" if h == 10 else ""}">{h:02d}</button>' for h in range(8, 13)) + '</div>'
 '<div class="col"><span>دقيقة</span>' + ''.join(f'<button class="{"on" if m == 30 else ""}">{m:02d}</button>' for m in range(0, 60, 15)) + '</div>'
 '<div class="col"><span>&nbsp;</span><button class="on">AM</button><button>PM</button></div></div></div>'
 f'<div><label class="l">الحصة</label><div class="i f">الحصة 2 — 08:50 إلى 09:35{ic("chev-down")}</div><div class="sl pop" role="listbox">'
 + ''.join(f'<div class="s {c}" role="option" aria-selected="{"true" if c == "on" else "false"}"{" aria-disabled=true" if c in ("br", "busy") else ""}><b>{n}</b><span class="t">{a} – {b}</span>{"<span class=\'bd fl\'>فيها حصة</span>" if c == "busy" else ""}</div>' for a, b, n, c in slots)
 + '</div></div></div></div>'),
'''
# TimePicker
اختيار وقت: مواعيد المقابلات، الاجتماعات، الرحلات، الإذن.

- **وقت حر:** الحقل بيقبل الكتابة (`10:30`) أو قايمة بأعمدة: ساعة، دقيقة بخطوة 5 أو 15، وص/م. الأرقام دايمًا من الشمال لليمين (`dir="ltr"`) حتى في العربي.
- **اختيار حصة:** في الجداول والحضور والإذن الوقت بيتختار من حصص اليوم الدراسي للمدرسة مش ساعة حرة. الحصة اللي عليها حجز شارة `flame` «فيها حصة» ومعطلة، والفسحة `ink-muted`.
- **فترة وقت:** حقلين «من» و«إلى»، والنهاية لازم بعد البداية؛ المدة مكتوبة تحت («45 دقيقة»).
- نظام 12 أو 24 ساعة حسب إعداد المدرسة، والتخزين بتوقيت المدرسة.
- على الموبايل بيفتح bottom sheet بأعمدة بتتسحب.
''')

# ---------------------------------------------------------------- Combobox
w('Combobox', page(G, 420, 'بحث بالاقتراحات + اختيار أكتر من حاجة', '''
.c{max-width:520px}
.ms{height:auto;min-height:44px;flex-wrap:wrap;padding:6px 8px;gap:6px}
.chip{display:inline-flex;align-items:center;gap:6px;height:30px;padding:0 4px 0 10px;padding-inline:4px 10px;border-radius:999px;background:var(--primary-tint);color:var(--primary);font:500 13px var(--font-sans)}
.chip .av{width:22px;height:22px;font-size:10px}
.chip button{width:20px;height:20px;border:0;border-radius:50%;background:transparent;color:inherit;display:grid;place-items:center;padding:0}.chip button svg{width:14px;height:14px}
.ms input{flex:1;min-width:120px;border:0;background:transparent;font:400 14px var(--font-sans);color:var(--ink);outline:0;height:30px}
.ls{padding:6px;margin-top:8px}
.gh{font-size:11px;color:var(--ink-muted);padding:8px 10px 4px}
.o{display:flex;align-items:center;gap:10px;padding:8px 10px;border-radius:12px;font-size:14px}
.o small{display:block;font-size:12px;color:var(--ink-muted)}
.o mark{background:var(--gold-tint);color:var(--gold-ink);border-radius:4px;padding:0 2px}
.o.act{background:color-mix(in oklab,var(--primary) 8%,transparent)}
.o .ck{margin-inline-start:auto;color:var(--primary)}
.ft{display:flex;gap:12px;justify-content:space-between;padding:8px 10px 4px;margin-top:4px;border-top:1px solid var(--divider);font-size:11px;color:var(--ink-muted)}
kbd{font:500 10px var(--font-sans);border:1px solid var(--border);border-radius:4px;padding:0 4px}
''', '<div class="stage"><div class="c"><label class="l" for="q">الطلاب المشاركين في الرحلة</label>'
 '<div class="i f ms" role="combobox" aria-expanded="true" aria-controls="ls">'
 f'<span class="chip"><span class="av g">ي</span>يوسف أحمد<button aria-label="شيل يوسف أحمد">{ic("x")}</button></span>'
 f'<span class="chip"><span class="av">م</span>مريم سامح<button aria-label="شيل مريم سامح">{ic("x")}</button></span>'
 '<input id="q" value="عمر" aria-autocomplete="list"></div>'
 '<div class="ls pop" id="ls" role="listbox" aria-multiselectable="true"><div class="gh">طلاب (3)</div>'
 f'<div class="o act" role="option" aria-selected="false"><span class="av">ع</span><div><mark>عمر</mark> خالد السيد<small>10/أ · 2026-0412</small></div></div>'
 f'<div class="o" role="option" aria-selected="true"><span class="av">ع</span><div><mark>عمر</mark> ياسر<small>10/ب · 2026-0533</small></div><span class="ck">{ic("tick")}</span></div>'
 f'<div class="o" role="option" aria-selected="false"><span class="av">ع</span><div>عبد الله <mark>عمر</mark><small>9/ج · 2026-0128</small></div></div>'
 '<div class="gh">موظفين (1)</div>'
 '<div class="o" role="option" aria-selected="false"><span class="av g">ع</span><div>أ. <mark>عمر</mark> فتحي<small>مدرب كرة القدم</small></div></div>'
 '<div class="ft"><span><kbd>↑↓</kbd> تنقل · <kbd>Enter</kbd> اختيار · <kbd>Esc</kbd> قفل</span><span>2 مختارين</span></div></div></div></div>'),
'''
# Combobox
حقل بحث بيقترح وانت بتكتب: اختيار طالب أو موظف أو فصل أو كتاب، وواحد أو أكتر.

- بيبدأ يقترح بعد حرفين، والبحث بالاسم بالعربي أو الإنجليزي أو بالرقم (كود الطالب، الرقم القومي) من غير تشكيل أو همزات.
- **الاقتراح:** صورة أو حروف أولى، الاسم والجزء المطابق `gold-tint`، وسطر صغير يفرّق بين الأسماء المتشابهة (الفصل + الكود، أو الوظيفة).
- **مجموعات** لو البحث في أكتر من نوع (طلاب، موظفين)، بعدد كل مجموعة.
- **أكتر من اختيار:** المختارين chips جوه الحقل بزرار X، والقايمة فيها علامة على المختار. Backspace في الحقل الفاضي بيشيل آخر chip.
- النتايج حسب صلاحيات المستخدم (المعلم يشوف طلاب فصوله بس).
- مفيش نتايج: «مفيش نتايج لـ "..."» + اقتراح (مثلًا «دوّر في الطلاب المسحوبين»).
- `role="combobox"` و`listbox`، والأسهم بتتنقل، والاختيار الحالي `aria-activedescendant`.
''')

# ---------------------------------------------------------------- FileUpload
w('FileUpload', page(G, 420, 'سحب وإفلات، 10 ميجا بالكتير، جاري الرفع، خطأ', '''
.c{max-width:560px}
.dz{border:1.5px dashed var(--border-strong);border-radius:var(--radius-xl);padding:22px;text-align:center;background:var(--glass);transition:border-color .15s,background .15s}
.dz.ov{border-color:var(--primary);background:color-mix(in oklab,var(--primary-tint) 70%,transparent)}
.dz .ic{width:48px;height:48px;border-radius:16px;display:inline-grid;place-items:center;background:var(--primary-tint);color:var(--primary);margin-bottom:8px}.dz .ic svg{width:24px;height:24px}
.dz b{display:block;font:500 14px var(--font-sans)}.dz b a{color:var(--primary);text-decoration:underline}.dz small{color:var(--ink-muted);font-size:12px}
.fl{display:flex;flex-direction:column;gap:8px;margin-top:12px}
.f{display:flex;align-items:center;gap:12px;padding:10px 12px;border-radius:16px}
.th{width:40px;height:40px;border-radius:10px;display:grid;place-items:center;background:var(--primary-tint);color:var(--primary);flex:none}
.f .x{flex:1;min-width:0;font-size:13px}.f .x b{display:block;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;direction:ltr;text-align:start}.f .x small{color:var(--ink-muted);font-size:12px}
.bar{height:4px;border-radius:4px;background:color-mix(in oklab,var(--ink) 8%,transparent);margin-top:6px;overflow:hidden}.bar i{display:block;height:100%;width:64%;background:var(--primary);border-radius:4px}
.f.er{border:1px solid color-mix(in oklab,var(--flame) 40%,transparent)}.f.er .th{background:var(--flame-tint);color:var(--flame-ink)}.f.er small{color:var(--flame-ink)}
.ok{color:var(--success)}
''', '<div class="stage"><div class="c"><label class="l">صورة إيصال التحويل البنكي <span style="color:var(--flame)">*</span></label>'
 f'<div class="dz" id="dz" tabindex="0" role="button" aria-describedby="dzh"><span class="ic">{ic("cloud-up")}</span><b>اسحب الملف هنا أو <a>اختار من الجهاز</a></b><small id="dzh">PDF أو JPG أو PNG — 10 ميجا بالكتير</small></div>'
 '<div class="fl" aria-live="polite">'
 f'<div class="f glass"><span class="th">{ic("image")}</span><div class="x"><b>transfer-dec-2026.jpg</b><small>1.8 ميجا · اترفع</small></div><span class="ok">{ic("check")}</span><button class="b g sm ic" aria-label="حذف الملف">{ic("trash")}</button></div>'
 f'<div class="f glass"><span class="th">{ic("file-text")}</span><div class="x"><b>birth-certificate.pdf</b><small>جاري الرفع… 64%</small><div class="bar" role="progressbar" aria-valuenow="64" aria-valuemin="0" aria-valuemax="100"><i></i></div></div><button class="b g sm ic" aria-label="إلغاء الرفع">{ic("x")}</button></div>'
 f'<div class="f glass er" role="alert"><span class="th">{ic("alert")}</span><div class="x"><b>scan-all-pages.pdf</b><small>الملف 14 ميجا، أكبر من 10 ميجا. اختار ملف أصغر أو قسّمه.</small></div><button class="b s sm">اختيار ملف تاني</button></div>'
 '</div></div></div>',
 "const d=document.getElementById('dz');['dragenter','dragover'].forEach(e=>d.addEventListener(e,v=>{v.preventDefault();d.classList.add('ov')}));['dragleave','drop'].forEach(e=>d.addEventListener(e,v=>{v.preventDefault();d.classList.remove('ov')}))"),
'''
# FileUpload
رفع الملفات: إثبات التحويل البنكي، مستندات التقديم، السير الذاتية، المرفقات.

- **منطقة السحب:** إطار متقطع وحواف `radius-xl`، أيقونة `cloud-up`، «اسحب الملف هنا أو اختار من الجهاز»، وتحتها الأنواع والحجم المسموح. لما ملف يتسحب فوقها: إطار `primary` وخلفية `primary-tint`.
- الحد الأقصى 10 ميجا للملف (إعداد لكل مدرسة)، والأنواع حسب الحقل. الفحص على الجهاز قبل الرفع وعلى السيرفر بعده (نوع الملف الحقيقي، مش الامتداد بس).
- **كل ملف صف:** صورة مصغرة أو أيقونة النوع، الاسم (`dir="ltr"`)، الحجم والحالة، وزرار حذف أو إلغاء.
- **جاري الرفع:** شريط `primary` بالنسبة. **اترفع:** ✓ `success`. **خطأ:** إطار `flame`، والرسالة بتقول السبب والحل («الملف 14 ميجا، أكبر من 10 ميجا. اختار ملف أصغر أو قسّمه.»).
- **الموبايل:** زرار «صوّر بالكاميرا» جنب «اختار ملف» للإيصالات والمستندات.
- الملفات الحساسة (هوية، تقارير طبية) مش بتتعرض بصورة مصغرة للي ملوش صلاحية، وبتتحمّل برابط مؤقت.
- `aria-live` على القايمة عشان القارئ الآلي يقول النتيجة.
''')

# ---------------------------------------------------------------- OtpInput
w('OtpInput', page(G, 330, 'كود التحقق: 6 خانات، إعادة الإرسال، خطأ', '''
.g{display:grid;grid-template-columns:1fr 1fr;gap:12px}.c{border-radius:var(--radius-xl);padding:20px;text-align:center}
.ic{width:48px;height:48px;border-radius:16px;display:inline-grid;place-items:center;background:var(--gold-tint);color:var(--gold-ink);margin-bottom:8px}.ic svg{width:24px;height:24px}
h3{margin:0 0 4px;font:700 16px/24px var(--font-sans)}p{margin:0 0 14px;font-size:13px;color:var(--ink-muted)}p b{color:var(--ink);font-weight:500;direction:ltr;unicode-bidi:isolate}
.otp{display:flex;gap:8px;justify-content:center;direction:ltr}
.otp input{width:44px;height:52px;border:1px solid var(--border-strong);border-radius:12px;background:var(--surface-card);color:var(--ink);text-align:center;font:700 22px var(--font-sans);font-variant-numeric:tabular-nums;box-shadow:inset 0 1px 2px rgba(15,27,61,.06)}
.otp input:focus{outline:0;border-color:var(--primary);box-shadow:0 0 0 4px color-mix(in oklab,var(--focus) 30%,transparent)}
.otp.bad input{border-color:var(--flame);background:color-mix(in oklab,var(--flame-tint) 40%,var(--surface-card))}
.rs{margin-top:14px;font-size:13px;color:var(--ink-muted)}.rs b{font-variant-numeric:tabular-nums;color:var(--ink)}
.msg{margin-top:10px;font-size:12px;color:var(--flame-ink);display:flex;gap:6px;justify-content:center}.msg svg{width:15px;height:15px}
''', '<div class="stage"><div class="g"><div class="c glass">'
 f'<span class="ic">{ic("shield-check")}</span><h3>ادخل كود التحقق</h3><p>بعتنا كود من 6 أرقام في رسالة لـ <b>010•••••789</b></p>'
 '<div class="otp" role="group" aria-label="كود التحقق">' + ''.join(f'<input inputmode="numeric" maxlength="1" autocomplete="{"one-time-code" if k == 0 else "off"}" aria-label="الرقم {k+1}" value="{v}">' for k, v in enumerate('4827  '))
 + '</div><div class="rs">ابعت الكود تاني بعد <b>0:42</b></div></div>'
 f'<div class="c glass"><span class="ic">{ic("key")}</span><h3>التحقق بخطوتين</h3><p>افتح تطبيق المصادقة واكتب الكود الظاهر.</p>'
 '<div class="otp bad" role="group" aria-label="كود التحقق" aria-describedby="m">' + ''.join(f'<input inputmode="numeric" maxlength="1" value="{v}" aria-label="الرقم {k+1}">' for k, v in enumerate('193055'))
 + f'</div><div class="msg" id="m" role="alert">{ic("alert")}الكود غلط. فاضل لك محاولتين.</div><div class="rs"><a style="color:var(--primary)">استخدم كود احتياطي</a></div></div></div></div>',
 """const ins=[...document.querySelectorAll('.otp:not(.bad) input')];ins[4].focus();
ins.forEach((el,i)=>{el.addEventListener('input',()=>{el.value=el.value.replace(/\\D/g,'').slice(-1);if(el.value&&ins[i+1])ins[i+1].focus()});
el.addEventListener('keydown',e=>{if(e.key==='Backspace'&&!el.value&&ins[i-1])ins[i-1].focus()});
el.addEventListener('paste',e=>{const d=(e.clipboardData.getData('text')||'').replace(/\\D/g,'').slice(0,6);if(!d)return;e.preventDefault();d.split('').forEach((c,k)=>{if(ins[k])ins[k].value=c});(ins[d.length]||ins[5]).focus()})})"""),
'''
# OtpInput
كود التحقق: التقديم من غير حساب (كود على الموبايل)، والتحقق بخطوتين الإجباري للموظفين، وتأكيد العمليات الحساسة.

- 6 خانات 44×52، الأرقام كبيرة `tabular-nums`، والخانات دايمًا من الشمال لليمين حتى في العربي.
- الكتابة بتنقل للخانة اللي بعدها، Backspace بيرجع، واللصق بيملا الكل. `autocomplete="one-time-code"` و`inputmode="numeric"` عشان الموبايل يقترح الكود من الرسالة.
- فوق: أيقونة + عنوان + لمين اتبعت الكود (الرقم مخفي جزء منه).
- **إعادة الإرسال:** عدّاد 60 ثانية وبعدها رابط «ابعت الكود تاني». بعد 3 مرات: «جرّب بعد 15 دقيقة».
- **خطأ:** كل الخانات إطار `flame` + عدد المحاولات الباقية. بعد 5 محاولات غلط: قفل مؤقت.
- **2FA:** كود من تطبيق المصادقة، ورابط «استخدم كود احتياطي». الكود صالح 5 دقايق.
- لما الخانة الأخيرة تتملا الكود بيتبعت لوحده (من غير زرار).
''')

# ---------------------------------------------------------------- Stepper
steps = [('بيانات الطالب', 'done'), ('ولي الأمر', 'done'), ('المستندات', 'cur'), ('المقابلة', 'err'), ('المراجعة والإرسال', '')]
w('Stepper', page(G, 420, 'فورم بخطوات: أفقي للكمبيوتر، ومختصر للموبايل', '''
.c{border-radius:var(--radius-xl);padding:18px}
.st{display:flex;list-style:none;margin:0 0 16px;padding:0 0 16px;border-bottom:1px solid var(--divider)}
.st li{flex:1;display:flex;flex-direction:column;align-items:center;gap:6px;position:relative;font-size:12px;color:var(--ink-muted);text-align:center}
.st li::before{content:"";position:absolute;top:15px;inset-inline-start:50%;width:100%;height:2px;background:var(--border)}
.st li:last-child::before{display:none}
.st li.done::before{background:var(--action)}
.st .n{position:relative;width:32px;height:32px;border-radius:50%;display:grid;place-items:center;font:700 13px var(--font-sans);background:var(--surface-card);border:1.5px solid var(--border-strong);color:var(--ink-muted)}
.st .done .n{background:var(--action);border-color:var(--action);color:var(--on-action)}.st .n svg{width:16px;height:16px;stroke-width:2.5}
.st .cur .n{border-color:var(--action);color:var(--primary);box-shadow:0 0 0 4px color-mix(in oklab,var(--focus) 25%,transparent)}.st .cur{color:var(--ink);font-weight:500}
.st .err .n{border-color:var(--flame);color:var(--flame-ink);background:var(--flame-tint)}.st .err{color:var(--flame-ink)}
.bd2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.ft{display:flex;gap:8px;margin-top:16px;padding-top:14px;border-top:1px solid var(--divider)}.ft .sp{flex:1}
.mb{max-width:340px;margin-top:14px;border-radius:var(--radius-xl);padding:14px}
.mb .t{display:flex;justify-content:space-between;font-size:13px;margin-bottom:8px}.mb .t b{font-weight:700}
.pb{height:6px;border-radius:6px;background:color-mix(in oklab,var(--ink) 8%,transparent)}.pb i{display:block;height:100%;width:60%;border-radius:6px;background:var(--action)}
''', '<div class="stage"><div class="c glass"><ol class="st" aria-label="خطوات التقديم">'
 + ''.join(f'<li class="{c}"{" aria-current=step" if c == "cur" else ""}><span class="n">{ic("tick") if c == "done" else ("!" if c == "err" else k+1)}</span>{t}</li>' for k, (t, c) in enumerate(steps))
 + '</ol><div class="bd2"><div><label class="l">شهادة الميلاد</label><div class="i" style="color:var(--success)">' + ic('check') + 'birth-cert.pdf</div></div>'
 '<div><label class="l">آخر شهادة دراسية</label><div class="i ph">' + ic('upload') + 'ارفع الملف</div></div></div>'
 f'<div class="ft"><button class="b g">{ic("chev-start")}السابق</button><span class="sp"></span><button class="b s">حفظ كمسودة</button><button class="b p">التالي{ic("chev-end")}</button></div></div>'
 '<div class="mb glass"><div class="t"><span>الخطوة <b>3</b> من 5</span><b>المستندات</b></div><div class="pb" role="progressbar" aria-valuenow="3" aria-valuemin="1" aria-valuemax="5" aria-label="الخطوة 3 من 5"><i></i></div></div></div>'),
'''
# Stepper
فورم طويل متقسم خطوات: استمارة التقديم، معالج نقل السنة الدراسية، إعداد مدرسة جديدة، إنشاء خطة تدريب.

- **أفقي (كمبيوتر):** دواير 32px بالأرقام وخط بينها. اللي خلص `action` بعلامة ✓، الحالية إطار `action` وهالة `focus`، اللي فيها مشكلة `flame-tint` بعلامة «!»، والجاية رمادي.
- **موبايل:** «الخطوة 3 من 5» + اسم الخطوة + شريط تقدم، من غير الدواير.
- **الأزرار تحت:** «السابق» شفاف في البداية، و«حفظ كمسودة» ثانوي و«التالي» أساسي في النهاية. آخر خطوة الأساسي بيبقى «إرسال الطلب».
- التحقق بيحصل عند «التالي» للخطوة الحالية بس؛ تقدر ترجع لأي خطوة خلصت بالضغط عليها.
- المسودة بتتحفظ لوحدها كل ما تخلص خطوة، وتقدر تكمل بعدين من نفس الجهاز أو بالدخول.
- **معالج نقل السنة:** الخطوة الأخيرة «مراجعة» بملخص كل اللي هيتغير قبل التنفيذ، وزرار التنفيذ بيفتح `Dialog` تأكيد.
- `<ol>` و`aria-current="step"`.
''')

# ---------------------------------------------------------------- Rating
crit = [('التواصل والتعبير', 4), ('الثقة بالنفس', 3), ('الاستعداد الأكاديمي', 5), ('تفاعل ولي الأمر', 4)]
labels = ['ضعيف', 'مقبول', 'جيد', 'جيد جدًا', 'ممتاز']
w('Rating', page(G, 360, 'تقييم من 1 لـ 5 لكل معيار + المتوسط', '''
.c{border-radius:var(--radius-xl);padding:16px;max-width:600px}
.r{display:flex;align-items:center;gap:12px;padding:10px 0;border-bottom:1px solid var(--divider);font-size:14px}.r .x{flex:1}
.stars{display:flex;gap:2px;direction:ltr}
.stars label{cursor:pointer;color:var(--border-strong);display:grid;place-items:center;width:34px;height:34px;border-radius:10px}
.stars label svg{width:24px;height:24px}
.stars input{position:absolute;opacity:0;width:1px;height:1px}
.stars label.on{color:var(--gold)}.stars label.on svg{fill:var(--gold)}
.stars input:focus-visible+label{outline:2px solid var(--focus)}
.lb{min-width:64px;font-size:12px;color:var(--ink-muted);text-align:end}
.av2{display:flex;align-items:center;gap:12px;margin-top:12px}.av2 .n{font:700 28px/34px var(--font-sans);font-variant-numeric:tabular-nums}.av2 small{color:var(--ink-muted);font-size:12px}
.scale{display:flex;gap:6px;margin-inline-start:auto}.scale button{width:40px;height:40px;border-radius:12px;border:1px solid var(--border);background:var(--surface-card);font:700 15px var(--font-sans);color:var(--ink)}.scale button.on{background:var(--action);color:var(--on-action);border-color:var(--action)}
''', '<div class="stage"><div class="c glass"><div class="hd"><b>تقييم مقابلة القبول — سليم ماجد</b><span class="end bd pr">KG2</span></div>'
 + ''.join(
     f'<div class="r"><span class="x" id="c{j}">{t}</span><div class="stars" role="radiogroup" aria-labelledby="c{j}">'
     + ''.join(f'<input type="radio" name="c{j}" id="c{j}s{s}" value="{s}"{" checked" if s == v else ""}><label for="c{j}s{s}" class="{"on" if s <= v else ""}" title="{labels[s-1]}" aria-label="{s} — {labels[s-1]}">{ic("star")}</label>' for s in range(1, 6))
     + f'</div><span class="lb">{v} — {labels[v-1]}</span></div>' for j, (t, v) in enumerate(crit))
 + '<div class="av2"><span class="n">4.0</span><small>المتوسط من 5<br>المقيّم: أ. منى حسين</small>'
 '<div class="scale" role="radiogroup" aria-label="التوصية النهائية">' + ''.join(f'<button role="radio" aria-checked="{"true" if s == 4 else "false"}" class="{"on" if s == 4 else ""}">{s}</button>' for s in range(1, 6)) + '</div></div></div></div>',
 """document.querySelectorAll('.stars').forEach(g=>{const ls=[...g.querySelectorAll('label')],lb=g.nextElementSibling,L=%s;
g.addEventListener('change',e=>{const v=+e.target.value;ls.forEach((l,i)=>l.classList.toggle('on',i<v));lb.textContent=v+' — '+L[v-1]})})""" % str(labels)),
'''
# Rating
تقييم من 1 لـ 5: مقابلة القبول، لجنة تحكيم المواهب، تقييم المعلم أو المدرب، استبيان رضا أولياء الأمور.

- **نجوم:** 5 نجوم 24px في مربعات 34px (44px على الموبايل). المختار `gold` ممتلي، والباقي `border-strong`. النجوم دايمًا من الشمال لليمين.
- جنب كل معيار الرقم + الوصف («4 — جيد جدًا»)، فالمعلومة مش باللون بس.
- **أرقام:** أزرار 1–5 للتوصية النهائية أو لما النجوم مش مناسبة (درجة لجنة التحكيم). المختار `action`.
- تحت: المتوسط بخط `number` واسم المقيّم. في لجنة التحكيم كل عضو بيقيّم لوحده ومش بيشوف تقييم الباقي لحد ما الكل يخلص.
- الأوصاف الخمسة ثابتة: ضعيف، مقبول، جيد، جيد جدًا، ممتاز (من ملفات الترجمة).
- كل مجموعة `radiogroup` بـ radio حقيقي، فالأسهم بتغيّر التقييم.
- معيار فاضي في فورم إجباري: إطار `flame` حوالين الصف ورسالة.
''')

# ---------------------------------------------------------------- QuickEntry
st = [('عمر خالد', '4.95', '4.82', 2), ('كريم حسن', '5.10', '', 1), ('زياد سامي', '5.02', '5.21', 1), ('يوسف أحمد', '', '', 0)]
att = [('عمر خالد', 'p'), ('كريم حسن', 'l'), ('زياد سامي', 'a'), ('يوسف أحمد', 'p'), ('مالك طارق', '')]
w('QuickEntry', page(G, 600, 'إدخال سريع لفصل كامل على الموبايل: اختبار بمحاولتين، وحضور', '''
.g{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.ph{border-radius:30px;border:1px solid var(--glass-border);padding:14px;background:var(--surface-page);min-height:540px;position:relative}
.top{display:flex;align-items:center;gap:8px;margin-bottom:10px}.top b{font:700 15px/22px var(--font-sans)}.top small{display:block;font-size:12px;color:var(--ink-muted)}
.cnt{margin-inline-start:auto;font:500 12px var(--font-sans);color:var(--ink-muted)}
.rw{border-radius:18px;padding:10px 12px;margin-bottom:8px}
.nm{display:flex;align-items:center;gap:8px;font-size:14px;margin-bottom:8px}.nm .av{width:28px;height:28px;font-size:11px}
.at{display:grid;grid-template-columns:1fr 1fr 64px;gap:6px;align-items:center}
.at .i{height:44px;justify-content:center;font:700 16px var(--font-sans);font-variant-numeric:tabular-nums;padding:0 6px;direction:ltr}
.at .i small{font:400 10px var(--font-sans);color:var(--ink-muted);margin-inline-end:4px}
.at .i.best{border-color:var(--gold);box-shadow:0 0 0 3px color-mix(in oklab,var(--gold) 25%,transparent)}
.bst{text-align:center;font-size:10px;color:var(--ink-muted)}.bst b{display:block;font:700 16px var(--font-sans);color:var(--gold-ink);font-variant-numeric:tabular-nums}
.sv{position:absolute;inset-inline:14px;bottom:14px}.sv .b{width:100%;height:48px}
.seg{display:grid;grid-template-columns:repeat(3,1fr);gap:4px;padding:3px;border-radius:14px;background:color-mix(in oklab,var(--ink) 5%,transparent)}
.seg button{height:40px;border:0;border-radius:11px;background:transparent;font:500 13px var(--font-sans);color:var(--ink-muted)}
.seg .p.on{background:var(--success-tint);color:var(--success)}.seg .l.on{background:var(--warning-tint);color:var(--warning)}.seg .a.on{background:var(--flame-tint);color:var(--flame-ink)}
.all{display:flex;gap:6px;margin-bottom:10px}.all .b{flex:1}
''', '<div class="stage"><div class="g"><div class="ph">'
 '<div class="top"><span style="width:36px;height:36px;border-radius:12px;display:grid;place-items:center;background:var(--primary-tint);color:var(--primary);flex:none">' + ic('fit-speed') + '</span><div><b>اختبار السرعة 30م</b><small>فريق U14 · المحاولة الأحسن بتتحفظ</small></div><span class="cnt" dir="ltr">3 / 18</span></div>'
 + ''.join(
     f'<div class="rw glass"><div class="nm"><span class="av">{n[0]}</span>{n}</div><div class="at">'
     f'<div class="i{" best" if b == 1 and a1 else ""}"><small>1</small>{a1 or "—"}</div><div class="i{" best" if b == 2 else ""}{" f" if (a1 and not a2 and k == 1) else ""}"><small>2</small>{a2 or "—"}</div>'
     f'<div class="bst">الأحسن<b>{(min([x for x in (a1, a2) if x]) if (a1 or a2) else "—")}</b></div></div></div>'
     for k, (n, a1, a2, b) in enumerate(st))
 + '<div class="sv"><button class="b p">حفظ 3 نتايج</button></div></div>'
 '<div class="ph"><div class="top"><div><b>حضور 10/أ</b><small>الحصة 1 · الخميس 3 ديسمبر</small></div><span class="cnt" dir="ltr">4 / 26</span></div>'
 f'<div class="all"><button class="b s sm">{ic("check")}الكل حاضر</button><button class="b g sm">{ic("refresh")}زي امبارح</button></div>'
 + ''.join(
     f'<div class="rw glass"><div class="nm"><span class="av">{n[0]}</span>{n}</div><div class="seg" role="radiogroup" aria-label="حالة {n}">'
     + ''.join(f'<button class="{c}{" on" if c == s else ""}" role="radio" aria-checked="{"true" if c == s else "false"}">{t}</button>' for c, t in [('p', 'حاضر'), ('l', 'متأخر'), ('a', 'غائب')])
     + '</div></div>' for n, s in att)
 + '</div></div></div>',
 """document.querySelectorAll('.seg').forEach(g=>g.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;g.querySelectorAll('button').forEach(x=>{x.classList.toggle('on',x===b);x.setAttribute('aria-checked',x===b)})}))"""),
'''
# QuickEntry
إدخال سريع لفصل أو فريق كامل من الموبايل، بإيد واحدة، وشغال من غير نت (شوف `OfflineState`).

- **صف لكل طالب:** كارت زجاج فيه الاسم والصورة، وتحته خانات الإدخال. مساحة اللمس 44px على الأقل.
- **نتايج الاختبارات:** خانتين للمحاولة الأولى والتانية (أرقام كبيرة `tabular-nums`، كيبورد أرقام)، و«الأحسن» بيتحسب لوحده حسب نوع الاختبار (أقل وقت في الجري، أكبر رقم في الوثب) وبيتحفظ هو. الخانة الأحسن إطار `gold`.
- **الحضور:** 3 أزرار مقسومة حاضر/متأخر/غائب بألوان الشارات (`success`، `warning`، `flame`). «بعذر» و«موقوف» بييجوا من النظام (إذن أو عيادة) ومش بيتختاروا هنا. زرار «الكل حاضر» ثم تعدّل الاستثناءات.
- فوق: اسم الاختبار أو الحصة + العدّاد «3 / 18». تحت: زرار حفظ ثابت بالعدد.
- Enter أو «التالي» في كيبورد الموبايل بينقل للخانة اللي بعدها، والقيمة الغريبة (برا المدى المنطقي للاختبار) بتطلب تأكيد.
- بعد الحفظ Toast بالعدد، ولو أوفلاين الحالة «على الجهاز».
''')

print('m2 ok')
