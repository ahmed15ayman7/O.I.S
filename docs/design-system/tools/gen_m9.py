"""Modules 3: sports, clinic, residence, bus, library, events, system settings, and the mobile app as a PWA."""
import os, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import w, ic, qr, CREST, P as CDIR
from kit2 import *

SP, MD, BL, EV, GN, APP = 'الرياضة', 'العيادة', 'الباص والمكتبة', 'الفعاليات', 'عام', 'تطبيق الموبايل'

def rowbar(p, k, txt):
    return f'<div class="row" style="flex-wrap:nowrap">{bar(p, k)}<span class="num">{txt}</span></div>'

def dots(v, n=5):
    return '<span class="end">' + ''.join(f'<span class="sc{" gd" if j < v else ""}">{j+1}</span>' for j in range(n)) + '</span>'

# ================================================================ Sports
CAT = [('ball', 'كرة القدم', 'جماعي', '11 · 22', 'بنين'), ('ball', 'كرة السلة', 'جماعي', '5 · 12', 'بنين وبنات'), ('trophy', 'الجمباز', 'فردي', '—', 'بنين وبنات'), ('dumbbell', 'السباحة', 'فردي', '—', 'بنين وبنات'), ('ball', 'الكرة الطايرة', 'جماعي', '6 · 14', 'بنات')]
w('SportsCatalog', scr(
 H('الرياضات', '9 رياضات · بيضيفها مدير الرياضة والمدربين', btn('رياضة جديدة', 'p', 'plus'))
 + '<div class="g21">' + T(['الرياضة', 'النوع', 'الملعب · القايمة', 'المراحل', 'لـ'], [[f'<div class="row" style="flex-wrap:nowrap">{ic(i)}{n}</div>', t, f'<span class="num">{p}</span>', 'U12 · U14 · U16 · U18', g] for i, n, t, p, g in CAT])
 + P('كرة السلة', fld('الاسم (عربي / English)', '<div class="g2">' + inp('كرة السلة') + inp('Basketball', ltr=True) + '</div>') + fld('النوع', seg(['جماعي', 'فردي'], 0))
     + '<div class="g2">' + fld('في الملعب', inp('5')) + fld('أقصى قايمة', inp('12')) + '</div>' + fld('لـ', seg(['بنين', 'بنات', 'الاتنين'], 2)) + fld('الأيقونة', '<div class="chips">' + ''.join(f'<span class="chip">{ic(x)}</span>' for x in ['ball', 'trophy', 'dumbbell', 'whistle']) + '</div>')) + '</div>',
 group=SP, subtitle='كتالوج الرياضات: النوع، عدد اللاعبين، المراحل، والجنس'),
'''
# SportsCatalog
الرياضات اللي المدرسة بتدعمها.

- **بيضيفها:** مدير الرياضة والمدربين.
- **الحقول:** الاسم عربي وإنجليزي، الأيقونة، فردي أو جماعي، عدد اللاعبين في الملعب وأقصى قايمة، المراحل، وبنين / بنات / الاتنين.
- كل رياضة ليها أوزان درجات (`SportsGradeWeights`) واختبارات خاصة (`TestBattery`).
''')

w('TournamentSetup', scr(
 H('بطولة جديدة', 'دوري الفصول · كرة القدم الخماسية · Grade 7 – 9')
 + steps(['البيانات', 'النظام', 'الفرق', 'الجدول'], 1)
 + '<div class="g2">' + P('النظام', fld('شكل البطولة', seg(['دوري', 'خروج المغلوب', 'مجموعات ثم خروج'], 2)) + '<div class="g2">' + fld('المجموعات', inp('3')) + fld('بيتأهل من كل مجموعة', inp('2')) + '</div>'
     + fld('اللاعبين في الملعب', inp('5')) + '<div class="hint">' + ic('info') + 'بيغطّي على عدد الرياضة (11)، والنظام بيمنع الزيادة.</div>')
 + P('المعاينة', ''.join(f'<div class="li"><b style="width:76px">المجموعة {g}</b><div class="chips">' + ''.join(f'<span class="chip">{t}</span>' for t in ts) + '</div></div>' for g, ts in [('أ', ['7/أ', '8/ب', '9/ج']), ('ب', ['7/ب', '8/أ', '9/أ']), ('ج', ['7/ج', '8/ج', '9/ب'])]) + '<div class="hint">' + ic('refresh') + '9 فرق · 9 ماتشات مجموعات + 3 أدوار خروج</div>') + '</div>'
 + ft(btn('السابق', 'g', 'arrow-start'), btn('التالي: الفرق', 'p')),
 group=SP, subtitle='إعداد البطولة الداخلية: النظام، المجموعات، وعدد اللاعبين'),
'''
# TournamentSetup
إنشاء بطولة داخلية بين الفصول.

- **النظام:** دوري، خروج المغلوب، أو مجموعات ثم خروج. الجدول بيتولّد تلقائي (`LeagueTable`، `Bracket`).
- **عدد اللاعبين:** كل بطولة ليها عددها (خماسي مثلًا) بيغطّي على الرياضة، والنظام بيمنع تسجيل أكتر.
- **الفرق:** فريق لكل فصل بالاسم والشعار واللون والكابتن والمدرب (`TeamCard`).
- النتايج والترتيب في بوابة المدرب والموقع العام وبوابة الطالب.
''')

SQ = [('A', 'الفريق الأساسي', 12, 12), ('B', 'احتياطي', 10, 12), ('C', 'احتياطي', 7, 12)]
w('SchoolTeams', scr(
 H('فرق المدرسة', 'كرة السلة · U16 بنات', btn('نقل لاعبة', 's', 'switch'))
 + '<div class="g3">' + ''.join(P(f'فريق {t}', f'<div class="mu" style="font-size:12px;margin-bottom:6px">{d}</div>' + rowbar(n * 100 // m, 'gd' if t == 'A' else 'ok', f'{n}/{m}')
     + ''.join(li('user', 'pr', p, s) for p, s in ([('مريم سامح', 'لاعبة ارتكاز · كابتن'), ('هنا يوسف', 'صانعة لعب')] if t == 'A' else [('ملك رأفت', 'جناح')] if t == 'B' else [('نور علي', 'جناح')]))) for t, d, n, m in SQ) + '</div>'
 + P('سجل النقل', ''.join(li('switch', 'pr', t, s) for t, s in [('ملك رأفت: C ← B', '3 ديسمبر · كوتش هبة · أداء الاختبارات'), ('سلمى حسن: A ← B', '20 نوفمبر · كوتش هبة · إصابة')])),
 group=SP, subtitle='فرق المدرسة A وB وC لكل رياضة ومرحلة، ونقل اللاعبين بسجل'),
'''
# SchoolTeams
فرق المدرسة الرسمية لكل رياضة ومرحلة.

- **الفرق:** عددها من الإعدادات. A الأساسي و B وC احتياطي، وكل فريق بقايمته (أقصى عدد من الرياضة).
- **النقل:** المدرب بينقل اللاعبين بين الفرق، وكل نقلة بتتسجل بالتاريخ والسبب.
- اللاعب من غير تصريح طبي ساري مينفعش يتضاف لماتش.
''')

FITIC = {'السرعة': 'fit-speed', 'القوة': 'fit-strength', 'التحمّل': 'fit-endurance', 'التحمل': 'fit-endurance', 'الرشاقة': 'fit-agility', 'المرونة': 'fit-flexibility', 'التوازن': 'fit-balance', 'الاتزان': 'fit-balance', 'التوافق': 'fit-coordination', 'القياسات': 'fit-body', 'اختبارات اللعبة': 'fit-skill'}
def FI(name, label, sz=26):
    return f'<span style="display:inline-flex;align-items:center;gap:6px"><span style="width:{sz}px;height:{sz}px;border-radius:8px;display:grid;place-items:center;background:var(--primary-tint);color:var(--primary);flex:none">{ic(name, style="width:16px;height:16px")}</span>{label}</span>'
TB = [('السرعة', 'عدو 30 م', 'ث', 'أقل أحسن', '4.9', '4.4'), ('القوة', 'الوثب العمودي', 'سم', 'أعلى أحسن', '38', '48'), ('الرشاقة', 'T-test', 'ث', 'أقل أحسن', '11.2', '10.1'), ('التحمّل', 'Beep test', 'مستوى', 'أعلى أحسن', '7', '10'), ('المرونة', 'Sit-and-reach', 'سم', 'أعلى أحسن', '22', '32'), ('التوازن', 'الوقوف على رجل', 'ث', 'أعلى أحسن', '20', '45'), ('التوافق', 'نط الحبل 30 ث', 'مرة', 'أعلى أحسن', '50', '70'), ('اختبارات اللعبة', 'Arrowhead (كرة القدم)', 'ث', 'أقل أحسن', '9.2', '8.1')]
w('TestBattery', scr(
 H('بطارية الاختبارات', 'U16 · بنين · من دليل اكتشاف الموهوبين', seg(['بنين', 'بنات'], 0) + btn('اختبار جديد', 'p', 'plus'))
 + T(['الفئة', 'الاختبار', 'الوحدة', 'الاتجاه', 'الحد الأدنى', 'المثالي'], [[f'<span style="display:inline-flex;align-items:center;gap:6px"><span style="width:30px;height:30px;border-radius:10px;display:grid;place-items:center;background:var(--primary-tint);color:var(--primary)">{ic(FITIC.get(c, "fit-skill"))}</span>{c}</span>', n, u, d, f'<span class="num">{a}</span>', f'<b class="num" style="color:var(--gold-ink)">{b}</b>'] for c, n, u, d, a, b in TB])
 + '<div class="g3" style="margin-top:12px">' + note('fl', 'trend-down', '<b>أقل من الحد الأدنى</b> بيفتح تنبيه تدريب خاص.') + note('ok', 'check', '<b>مقبول</b> بين الأدنى والمثالي.') + note('gd', 'star', '<b>مثالي</b> أو أحسن.') + '</div>',
 group=SP, subtitle='الاختبارات البدنية بالفئة والوحدة والحد الأدنى والمثالي حسب السن والجنس'),
'''
# TestBattery
بطارية الاختبارات البدنية لمدير الرياضة.

- **أيقونة الفئة** جنب اسمها من مجموعة «الاختبارات البدنية» في `Icons` (`fit-speed`، `fit-strength`، `fit-endurance`، `fit-agility`، `fit-flexibility`، `fit-balance`، `fit-coordination`، `fit-body`، `fit-skill`). الاختبار الجديد بياخد أيقونة فئته تلقائي.
- **البداية:** من الأدلة (عدو 30 م، وثب عمودي، T-test، Beep test، Sit-and-reach؛ والجمباز: ضغط، تعلّق، بلانك، اتزان، نط حبل).
- **اختبار جديد:** الاسم، الوحدة، الأقل أحسن أو الأعلى، الفئة، والرياضات اللي بيخدمها (لمصفوفة الترشيح).
- **الحدود:** أدنى ومثالي لكل سن وجنس. من غير حدود النتيجة بتتحفظ من غير تقييم.
- **التقييم:** أقل من الأدنى `flame`، مقبول، مثالي `gold`.
''')

FE = [('يوسف أحمد', '4.62', '4.55', 'ok'), ('آدم علي', '5.10', '5.02', 'fl'), ('كريم سامي', '4.38', '—', 'gd'), ('علي فؤاد', '', '', '')]
w('FieldTestEntry', mob([
 phone('عدو 30 م', 'U16 · 14 لاعب · محاولتين', '<div style="margin:0 12px 8px;font-size:13px">' + FI('fit-speed', 'السرعة · الأقل أحسن') + '</div><div class="note wr" style="margin:0 12px 8px">' + ic('wifi-off') + '<div>من غير نت · هيترفع تلقائي</div></div>'
   + '<div class="mcard">' + ''.join(f'<div class="li"><div>{n}</div><span class="end" style="display:flex;gap:6px"><span class="i" style="width:56px;height:34px;padding:0 6px;font-size:13px">{a or "<span class=ph>1</span>"}</span><span class="i" style="width:56px;height:34px;padding:0 6px;font-size:13px">{b or "<span class=ph>2</span>"}</span>{B(k, {"ok": "مقبول", "fl": "أدنى", "gd": "مثالي"}[k]) if k else ""}</span></div>' for n, a, b, k in FE) + '</div>'
   + '<button class="b p wide">حفظ</button>'),
 phone('كريم سامي', 'عدو 30 م · رقم شخصي جديد', '<div class="mcard" style="text-align:center">' + ic('star', style='width:34px;height:34px;color:var(--gold)') + '<b style="display:block;font-size:22px;margin:6px 0" class="num">4.38 ث</b><span class="mu" style="font-size:12.5px">أحسن من آخر مرة بـ 0.21 ث</span></div>'
   + '<div class="mcard">' + kv([('أحسن محاولة', 'بتتحفظ تلقائي'), ('الإشعار', 'للمدرب واللاعب')]) + '</div>')],
 group=SP, subtitle='إدخال الاختبارات في الملعب من الموبايل من غير نت، ومحاولتين والأحسن بيتحفظ'),
'''
# FieldTestEntry
إدخال نتايج الاختبار في الملعب (PWA).

- **القايمة كلها** في شاشة واحدة، ومحاولتين لكل لاعب، والأحسن بيتحفظ.
- **من غير نت:** بيتحفظ على الجهاز ويترفع لما النت يرجع.
- **التقييم فورًا:** حسب الحدود (أدنى `flame`، مقبول، مثالي `gold`).
- **رقم شخصي جديد:** نجمة ذهبية وإشعار للمدرب واللاعب.
- اللاعب اللي تصريحه منتهي أو مصاب «موقوف عن الاختبارات» ومش بيظهر في الإدخال.
- الإدخال من الكمبيوتر بعد الحصة واستيراد Excel/CSV متاحين.
''')

w('TalentPathway', scr(
 H('مسار الموهوبين', 'كرة السلة · ترشيحات 2027/2026', B('pr', '3 مستنيين اعتماد'))
 + '<div class="g21">' + T(['اللاعب', 'المستوى', 'المرشّح', 'الحالة'], [
     {'cls': 'hl', 'r': ['كريم سامي · U16', B('gd', 'متقدم'), 'كوتش أحمد', btn('مراجعة', 'p')]},
     ['هنا يوسف · U14', B('ok', 'متوسط'), 'كوتش هبة', B('ok', 'اتعتمد')], ['آدم علي · U16', B('mu', 'مبتدئ'), 'كوتش أحمد', B('fl', 'اترفض')]])
 + P('كريم سامي', kv([(FI('fit-speed', 'السرعة'), B('gd', 'مثالي')), (FI('fit-strength', 'القوة'), B('gd', 'مثالي')), (FI('fit-agility', 'الرشاقة'), B('ok', 'مقبول')), ('الترشيح المقترح', 'كرة السلة · كرة الطايرة')])
     + note('pr', 'info', 'الطالب بيفضل في المسار العام، وولي الأمر بيوصله إشعار.') + ft('', btn('رفض', 's') + btn('اعتماد', 'p'))) + '</div>',
 group=SP, subtitle='ترشيح المدرب لمسار الموهوبين واعتماد مدير الرياضة'),
'''
# TalentPathway
مسار الموهوبين.

- **المستوى:** مبتدئ / متوسط / متقدم، النظام بيقترحه من النتايج والمدرب بيأكده.
- **الترشيح:** المدرب بيرشّح، ومدير الرياضة بيعتمد. الطالب بيفضل في المسار العام، وولي الأمر بيوصله إشعار.
- **الرياضة المقترحة:** من مصفوفة معايير القبول (كل اختبار مربوط بالرياضات اللي بيخدمها)، والقرار للمدرب باسمه.
''')

w('SportsReports', scr(
 H('تقارير الرياضة', 'PDF بهوية المدرسة', btn('تصدير', 'p', 'download'))
 + '<div class="g12">' + P('النوع', ''.join(li(i, 'pr' if j else 'gd', t, s) for j, (i, t, s) in enumerate([('file-text', 'Scorecard', 'بشكل الدليل'), ('user', 'تقرير لاعب كامل', ''), ('chart', 'مقارنة فصل / فريق', ''), ('trophy', 'تقرير بطولة', '')])))
 + P('Scorecard · كريم سامي', '<div style="border:1px solid var(--border);border-radius:12px;padding:12px"><div class="row"><img src="' + CREST + '" style="width:30px" alt=""><b>Talent Scorecard</b><span class="mu" style="margin-inline-start:auto;font-size:12px">U16 · بنين</span></div>'
     + T(['الاختبار', 'النتيجة', 'التقييم'], [[FI('fit-speed', 'عدو 30 م'), '4.38', B('gd', 'مثالي')], [FI('fit-strength', 'الوثب العمودي'), '49', B('gd', 'مثالي')], [FI('fit-agility', 'T-test'), '10.6', B('ok', 'مقبول')], [FI('fit-endurance', 'Beep test'), '9', B('ok', 'مقبول')]], num=(1,)) + '</div>') + '</div>',
 group=SP, subtitle='تقارير الرياضة: Scorecard، تقرير اللاعب، المقارنة، والبطولة'),
'''
# SportsReports
تقارير الرياضة PDF بهوية المدرسة.

- **Scorecard** بشكل دليل اكتشاف الموهوبين.
- **تقرير لاعب كامل:** القياسات، الاختبارات بالموجات، المستوى، الخطط.
- **مقارنة فصل أو فريق** و**تقرير بطولة**.
- القياسات الجسمية مش بتظهر في أي تقرير بيشوفه طلاب تانيين.
''')

GW = [('الجمباز', [('الحضور والانضباط', 20), ('الاختبارات البدنية', 30), ('الأداء المهاري', 35), ('النفسي والسلوكي', 15)]), ('كرة السلة', [('العملي', 50), ('اللياقة', 20), ('المشاركة', 20), ('النظري', 10)])]
w('SportsGradeWeights', scr(
 H('أوزان درجات التربية الرياضية', 'لكل رياضة · الساعات المعتمدة 0.5 في السنة', btn('حفظ', 'p'))
 + '<div class="g2">' + ''.join(P(s, ''.join(f'<div class="li"><div>{n}</div><span class="end" style="display:flex;gap:8px;align-items:center;min-width:150px">{bar(v, "gd")}<span class="num">{v}%</span></span></div>' for n, v in ws) + '<div class="li"><b>المجموع</b><span class="end"><b class="num">100%</b></span></div>', B('ok', 'خطة الجمباز') if s == 'الجمباز' else B('mu', 'الافتراضي')) for s, ws in GW) + '</div>'
 + note('pr', 'info', 'نتايج الاختبارات البدنية بتتحول لدرجة تلقائي حسب الحدود وبتملا نصيبها. المدرب يقدر يعدّل بسبب مكتوب.'),
 group=SP, subtitle='أوزان درجة التربية الرياضية لكل رياضة'),
'''
# SportsGradeWeights
أوزان درجة التربية الرياضية (بتدخل في المعدل).

- **لكل رياضة:** الجمباز بخطته (الحضور 20، الاختبارات 30، المهاري 35، النفسي 15)، والباقي افتراضي (عملي 50، لياقة 20، مشاركة 20، نظري 10) لحد ما مدير الرياضة يغيّر.
- المجموع لازم 100%.
- الاختبارات البدنية بتتحول لدرجة تلقائي، والتعديل بسبب مكتوب.
- الاعتماد: مدير الرياضة ← المنسق.
''')

PG = [('مريم سامح', 18, 27, 33, 14, None), ('هنا يوسف', 19, 25, 30, 13, None), ('سلمى حسن', None, None, None, None, 'معفاة طبيًا · تقييم نظري')]
w('PeGradebook', scr(
 H('درجات التربية الرياضية', 'الجمباز · 10/أ · الربع التاني', btn('إرسال للمدير', 'p', 'send'))
 + T(['الطالبة', 'الحضور 20', 'الاختبارات 30', 'المهاري 35', 'النفسي 15', 'المجموع'], [
     {'cls': 'hl' if x else '', 'r': [n] + ([f'<span class="num">{a}</span>', f'<span class="num">{b}</span> ' + ic('lock', style='width:12px;height:12px;color:var(--ink-muted)'), f'<span class="num">{c}</span>', f'<span class="num">{d}</span>', f'<b class="num">{a+b+c+d}</b>'] if not x else [{'html': ''}] * 0 + ['—', '—', '—', '—', B('pr', x)])} for n, a, b, c, d, x in PG], num=(1, 2, 3, 4))
 + '<div class="hint">' + ic('lock') + 'عمود الاختبارات بيتملي تلقائي من نتايج الاختبارات البدنية.</div>',
 group=SP, subtitle='كشف درجات التربية الرياضية بأوزان الرياضة والإعفاء الطبي'),
'''
# PeGradebook
كشف درجات التربية الرياضية للمدرب.

- **الأعمدة** من أوزان الرياضة (`SportsGradeWeights`).
- عمود الاختبارات البدنية تلقائي (قفل)، والتعديل بسبب مكتوب.
- **المعفى طبيًا:** تقييم نظري أو خارج المعدل حسب الحالة.
- لاعبي الفرق ممكن ياخدوا درجة إضافية بحد أقصى.
- الاعتماد: مدير الرياضة ← المنسق، زي المعلمين.
''')

RTP = ['راحة', 'نشاط خفيف', 'تدريب بدون التحام', 'تدريب كامل', 'ماتش']
w('InjuryReport', scr(
 H('إصابة', 'كريم سامي · كرة السلة · التواء كاحل · 4 ديسمبر', B('fl', 'موقوف عن الاختبارات'))
 + '<div class="g2">' + P('التسجيل', kv([('سجّلها', 'كوتش أحمد · في التدريب'), ('العيادة', 'اتبعتت تلقائي · ن. سارة'), ('ولي الأمر', 'وصله إشعار')]) + fld('الوصف', ta('وقع على الكاحل اليمين بعد قفزة.')))
 + P('الرجوع للعب', steps(RTP, 2) + note('pr', 'stethoscope', 'كل مرحلة بتتفتح بموافقة <b>الممرضة</b>، والقيد بيتشال بعد المرحلة الأخيرة.')) + '</div>',
 group=SP, subtitle='تسجيل الإصابة وإيقاف الاختبارات ومراحل الرجوع للعب'),
'''
# InjuryReport
إصابة لاعب.

- **التسجيل:** من المدرب، وبتروح العيادة تلقائي وولي الأمر بيوصله إشعار.
- **الإيقاف:** «موقوف عن الاختبارات» (`flame`) لحد ما الممرضة تأذن.
- **الرجوع للعب:** 5 مراحل (راحة ← نشاط خفيف ← تدريب بدون التحام ← تدريب كامل ← ماتش)، كل مرحلة بموافقة الممرضة.
- التشخيص التفصيلي عند العيادة بس، والمدرب بيشوف الحالة والمرحلة.
''')

# ================================================================ Clinic
w('HealthRecord', scr(
 H('الملف الصحي', 'مريم سامح · 10/أ · العيادة بس', btn('تحميل PDF', 'o', 'download') + btn('زيارة جديدة', 'p', 'plus'))
 + '<div class="g3">' + P('أساسي', kv([('فصيلة الدم', 'O+'), ('الحساسية', B('fl', 'فول سوداني')), ('أمراض مزمنة', 'ربو خفيف'), ('أدوية دائمة', 'بخاخ عند اللزوم')]))
 + P('التطعيمات', ''.join(ck(s, t, e) for s, t, e in [('dn', 'الثلاثي', '2016'), ('dn', 'MMR', '2015'), ('wt', 'الإنفلونزا', 'موسم 2026')]))
 + P('الكشف الدوري', kv([('الطول', '158 سم'), ('الوزن', '49 كجم'), ('النظر', '6/6'), ('آخر كشف', 'أكتوبر 2026')]) + '<div class="hint">' + ic('heart-pulse') + 'التصريح الرياضي ساري لآخر السنة.</div>') + '</div>'
 + P('الزيارات', T(['التاريخ', 'السبب', 'الإجراء', 'ولي الأمر'], [['9 ديسمبر', 'صداع', 'راحة + مسكن', B('ok', 'اتبلّغ')], ['2 نوفمبر', 'ضيق تنفس بسيط', 'البخاخ · رجعت الفصل', B('ok', 'اتبلّغ')]])),
 group=MD, subtitle='الملف الصحي الكامل للممرضة: الحساسية، التطعيمات، الكشف، والزيارات'),
'''
# HealthRecord
الملف الصحي للطالب، للممرضة.

- **أساسي:** فصيلة الدم، الحساسية (`flame`، وبتنبّه في خطة التغذية)، الأمراض المزمنة، الأدوية.
- **التطعيمات والكشف الدوري** و**الزيارات** (`ClinicVisit`).
- ولي الأمر بيشوف الزيارات والأدوية والتطعيمات والكشف والتصريح الرياضي، من غير ملاحظات الممرضة الداخلية.
- شؤون الطلاب مش بتشوف التشخيص أبدًا. الـ PDF للممرضة وولي الأمر والمدير بس، بعلامة مائية ومسجّل.
''')

w('MedicalAccessLog', scr(
 H('سجل الاطلاع الطبي', 'مين فتح أو حمّل ملف صحي', btn('تصدير', 'o', 'download'))
 + T(['الوقت', 'المستخدم', 'الدور', 'الطالب', 'الإجراء'], [
     ['9 ديسمبر 10:14', 'ن. سارة', 'الممرضة', 'مريم سامح', 'فتح الملف'], ['9 ديسمبر 09:02', 'سامح عبد الله', 'ولي الأمر', 'مريم سامح', 'تحميل PDF'],
     {'cls': 'hl', 'r': ['8 ديسمبر 13:40', 'أ. هاني', 'المالية', 'آدم علي', B('fl', 'محاولة مرفوضة')]}, ['7 ديسمبر 11:20', 'أ. هالة', 'المدير', 'كريم سامي', 'فتح الإصابة']])
 + '<div class="hint">' + ic('shield') + 'المحاولات المرفوضة بتبعت تنبيه للمدير. السجل مش بيتعدّل ولا بيتمسح.</div>',
 group=MD, subtitle='سجل كل اطلاع أو تحميل لملف طبي، والمحاولات المرفوضة'),
'''
# MedicalAccessLog
سجل الاطلاع على البيانات الطبية.

- كل فتح وكل تحميل PDF بيتسجل: الوقت، المستخدم، الدور، الطالب، الإجراء.
- المحاولات المرفوضة `flame` وبتبعت تنبيه للمدير.
- للمدير والممرضة، والسجل append-only.
''')

w('HealthUpdateReview', scr(
 H('تحديثات الاستبيان الطبي', 'تأكيد سنوي من أولياء الأمور · 2027/2026', B('wr', '12 مستني مراجعة'))
 + '<div class="g21">' + T(['الطالب', 'التغيير', 'اتبعت'], [{'cls': 'hl', 'r': ['عمر عبد الله · 6/ب', 'حساسية جديدة: البنسلين', 'امبارح']}, ['ليلى حسن · 12/أ', 'دوا جديد: فيتامين د', '3 ديسمبر'], ['يوسف أحمد · 7/أ', 'مفيش تغيير (تأكيد)', '2 ديسمبر']])
 + P('عمر عبد الله', '<div class="li"><div class="mu">قبل</div><span class="end">مفيش حساسية</span></div><div class="li"><div class="mu">بعد</div><span class="end">' + B('fl', 'البنسلين') + '</span></div>' + fld('المستند', '<div class="chips"><span class="chip">' + ic('file') + 'تقرير.pdf</span></div>') + ft('', btn('استفسار', 's') + btn('اعتماد', 'p'))) + '</div>',
 group=MD, subtitle='مراجعة الممرضة لتغييرات الاستبيان الطبي من أولياء الأمور'),
'''
# HealthUpdateReview
مراجعة تحديثات الاستبيان الطبي.

- ولي الأمر بيملا الاستبيان عند القيد ويأكده كل سنة.
- أي تغيير بيروح للممرضة: قبل / بعد، والمستند. «اعتماد» بيحدّث الملف الصحي، و«استفسار» بيبعت سؤال لولي الأمر.
- الحساسية الجديدة بتنبّه المدرب لو فيه خطة تغذية.
''')

# ================================================================ Residence (disabled)
w('ResidenceList', scr(
 '<div class="lockbar" style="margin-bottom:12px">' + ic('lock') + 'وحدة السكن <b>متوقفة</b> لحد ما المبنى يفتح. التفعيل من لوحة المطورين.</div>'
 + H('السكن', 'قايمة الطلاب ورسوم السكن', btn('إضافة طالب', 'p', 'plus', dis=True))
 + '<div style="opacity:.55;pointer-events:none">' + T(['الطالب', 'الصف', 'رسوم السكن', 'الأقساط'], [['مروان سمير', '11/ب', '45,000', '3 أقساط'], ['يحيى حسن', '10/أ', '45,000', '3 أقساط']], num=(2,)) + '</div>'
 + '<div class="hint">' + ic('info') + 'قايمة طلاب بس من غير غرف. الرسوم بند منفصل في الفاتورة.</div>',
 group=SA if False else 'شؤون الطلاب', subtitle='السكن: قايمة طلاب ورسوم، والوحدة متوقفة حاليًا'),
'''
# ResidenceList
وحدة السكن: متبنية بس **متوقفة** لحد ما المبنى يفتح.

- لما تتفعل: قايمة الطلاب المقيمين بس، **من غير غرف**، ورسوم السكن بند منفصل بأقساط.
- مفيش تمام ليلي ولا تصاريح خروج (خارج النطاق).
- وهي متوقفة: الشاشة بتظهر بقفل وكل الإجراءات disabled.
''')

# ================================================================ Bus
w('RouteManager', scr(
 H('خطوط الباص', '6 خطوط · 214 طالب مشترك', btn('خط جديد', 'p', 'plus'))
 + '<div class="g21">' + T(['الخط', 'المحطات', 'الطلاب', 'السعة', 'الاشتراك'], [['خط 1 · المعادي', '7', '38', rowbar(95, 'wr', '38/40'), '14,000'], ['خط 3 · التجمع', '5', '42', rowbar(100, 'fl', '42/42'), '12,000'], ['خط 4 · الرحاب', '6', '29', rowbar(72, 'ok', '29/40'), '12,000']], num=(1,))
 + P('خط 3 · المحطات', ''.join(li('map-pin', 'pr', s, t, f'<span class="num">{n}</span>') for s, t, n in [('التسعين', '6:25', '9'), ('الجامعة الأمريكية', '6:35', '12'), ('النرجس', '6:45', '11'), ('المدرسة', '7:20', '')]) + '<div class="hint">' + ic('info') + 'نص اشتراك مسموح. تغيير الخط بطلب والسعر بيتحدّث.</div>') + '</div>',
 group=BL, subtitle='إدارة خطوط الباص والمحطات والمواعيد والسعة والاشتراك'),
'''
# RouteManager
خطوط الباص لشؤون الطلاب.

- **الخط:** المحطات بالمواعيد، الطلاب، السعة (المليان `flame`)، وسعر الاشتراك حسب المنطقة.
- كل طالب على خط ومحطة. نص اشتراك مسموح.
- تغيير الخط بطلب من ولي الأمر، الشؤون بتوافق، والسعر بيتحدّث في الفاتورة.
- مفيش تتبع GPS في المرحلة الأولى.
''')

w('BusScanMode', mob([
 phone('خط 3 · الصبح', 'مشرف الباص · 28 من 42 ركبوا', '<div class="mcard" style="text-align:center;padding:18px"><div style="width:160px;height:160px;margin:auto;border-radius:18px;border:2px dashed var(--primary);display:grid;place-items:center;color:var(--primary)">' + ic('scan', style='width:48px;height:48px') + '</div><div class="mu" style="margin-top:8px;font-size:12.5px">وجّه الكاميرا لكارت الطالب</div></div>'
   + '<div class="mcard">' + ''.join(f'<div class="li"><div>{n}</div><span class="end">{B(k, t)}</span></div>' for n, k, t in [('مريم سامح', 'ok', 'ركبت 6:36'), ('عمر عبد الله', 'ok', 'ركب 6:36'), ('ليلى حسن', 'mu', 'مش هتركب النهارده'), ('آدم علي', 'wr', 'لسه')]) + '</div>'),
 phone('', '', '<div class="mcard" style="text-align:center;padding:22px">' + ic('check', style='width:44px;height:44px;color:var(--success)') + '<b style="display:block;font-size:20px;margin-top:6px">مريم سامح</b><span class="mu">10/أ · محطة الجامعة الأمريكية</span><div style="margin-top:10px">' + B('ok', 'ركبت · ولي الأمر اتبلّغ') + '</div></div>'
   + '<div class="mcard" style="text-align:center;padding:16px;border-color:var(--flame)">' + ic('x', style='width:30px;height:30px;color:var(--flame)') + '<b style="display:block;margin-top:4px">كارت ملغي</b><span class="mu" style="font-size:12px">اتعمل بدل فاقد · بلّغ الشؤون</span></div>')],
 group=BL, subtitle='وضع المسح لمشرف الباص: ركب / نزل، وإشعار ولي الأمر'),
'''
# BusScanMode
شاشة مشرف الباص (دور محدود: المسح بس).

- **المسح:** كارت الطالب أو الطالب بيمسح كود الباص، وولي الأمر بيوصله «ركب / نزل».
- **القايمة:** ركب، لسه، و«مش هيركب النهارده» (من ولي الأمر).
- الكارت الملغي (بدل فاقد) بيترفض بـ `flame`.
- بيشتغل من غير نت ويرفع بعدين. مش شايف أي بيانات تانية عن الطالب.
''')

# ================================================================ Library
w('LibraryCatalog', scr(
 H('كتالوج المكتبة', '4,812 نسخة · 3,120 عنوان', btn('استيراد Excel', 'o', 'upload') + btn('كتاب جديد', 'p', 'plus'))
 + '<div class="g21">' + T(['العنوان', 'المؤلف', 'النسخ', 'المتاح'], [['Wonder', 'R. J. Palacio', '4', B('ok', '2')], ['رجال في الشمس', 'غسان كنفاني', '3', B('mu', '0')], ['A Brief History of Time', 'S. Hawking', '2', B('ok', '1')]], num=(2,))
 + P('Wonder', kv([('ISBN', '<span class="ltr">978-0375869020</span>'), ('التصنيف', 'روايات · إنجليزي')]) + T(['النسخة', 'الحالة'], [['<code>LIB-00412</code>', B('ok', 'متاحة')], ['<code>LIB-00413</code>', B('pr', 'معارة · مريم')], ['<code>LIB-00414</code>', B('fl', 'مفقودة')]]) + btn('طباعة باركود', 'g', 'barcode')) + '</div>',
 group=BL, subtitle='كتالوج المكتبة بالعناوين والنسخ والباركود والاستيراد'),
'''
# LibraryCatalog
كتالوج المكتبة.

- **العنوان:** المؤلف، ISBN اختياري، التصنيف، وعدد النسخ والمتاح.
- **النسخة:** باركود داخلي لكل نسخة، والحالة (متاحة، معارة، مفقودة).
- استيراد Excel. مفيش حجز ولا جرد في المرحلة الأولى.
''')

w('LoanDesk', scr(
 H('الإعارة', 'امسح كارت الطالب أو الموظف ثم الكتاب', B('ok', 'جاهز للمسح'))
 + '<div class="g2">' + P('مريم سامح · 10/أ', ''.join(li('book', k, t, s, e) for k, t, s, e in [('pr', 'Wonder', 'من 1 ديسمبر', btn('إرجاع', 's')), ('wr', 'رجال في الشمس', 'من 3 نوفمبر', btn('إرجاع', 's'))]) + '<div class="hint">' + ic('info') + 'مفيش حد للإعارة ولا غرامات تأخير.</div>')
 + P('كتاب مفقود', kv([('النسخة', '<code>LIB-00414</code>'), ('السعر', '350 ج.م')]) + note('wr', 'wallet', 'السعر بيتضاف على حساب الطالب بإيصال منفصل.') + ft('', btn('تسجيل كمفقود', 's'))) + '</div>'
 + '<div style="margin-top:12px">' + note('fl', 'lock', 'الإعارة المفتوحة بتوقف <b>إخلاء الطرف</b> لحد ما الكتاب يرجع أو يتحسب.') + '</div>',
 group=BL, subtitle='الإعارة والإرجاع بالمسح، والكتاب المفقود على حساب الطالب'),
'''
# LoanDesk
مكتب الإعارة.

- **المسح:** كارت الطالب أو الموظف، ثم باركود الكتاب.
- مفيش حد للإعارة ولا غرامات.
- **المفقود:** سعره بيتضاف على حساب الطالب بإيصال منفصل.
- الإعارة المفتوحة بتوقف إخلاء الطرف (`WithdrawalClearance`).
''')

# ================================================================ Events
w('EventEditor', scr(
 H('فعالية جديدة', 'بتتنشر بعد اعتماد منسق العمليات الأكاديمي', B('gd', 'مسودة'))
 + '<div class="g21">' + P('', fld('العنوان', inp('اليوم الرياضي السنوي')) + '<div class="g2">' + fld('التاريخ', inp('الخميس 20 فبراير')) + fld('المكان', inp('الملاعب')) + '</div>'
     + fld('المشاركين', '<div class="chips"><span class="chip">Grade 1 – 6</span><span class="chip">أولياء الأمور مدعوين</span></div>') + fld('الوصف', ta('سباقات وفقرات للفصول، وتوزيع الجوايز آخر اليوم.')))
 + P('الإعدادات', ''.join(f'<div class="li">{sw(on, t)}<div>{t}</div></div>' for on, t in [(True, 'تأكيد حضور من ولي الأمر'), (False, 'محتاجة موافقة ورسوم'), (True, 'ألبوم صور بعدها'), (True, 'تظهر في الموقع العام')]) + ft('', btn('حفظ', 's') + btn('إرسال للاعتماد', 'p'))) + '</div>',
 group=EV, subtitle='إنشاء فعالية وإرسالها لاعتماد منسق العمليات قبل النشر'),
'''
# EventEditor
إنشاء فعالية.

- **الحقول:** العنوان، التاريخ، المكان، المشاركين، الوصف.
- **الإعدادات:** تأكيد حضور (`EventRsvp`)، موافقة ورسوم (لو رحلة ← `TripManager`)، ألبوم صور، الظهور في الموقع.
- النشر بعد اعتماد منسق العمليات الأكاديمي. الفعالية بعد أسبوع من انتهائها بتروح الجاليري تلقائي.
''')

w('TripManager', scr(
 H('رحلة الأقصر وأسوان', 'Grade 10 · 18 – 21 مارس · 3,500 ج.م', B('ok', 'معتمدة'))
 + '<div class="g4" style="margin-bottom:12px">' + stat('46', 'وافقوا', 'ok') + stat('9', 'رفضوا') + stat('11', 'لسه') + stat('41', 'دفعوا', 'gd') + '</div>'
 + '<div class="g21">' + P('الموافقات', rowbar(70, 'ok', '46 من 66') + '<div class="hint">' + ic('clock') + 'آخر ميعاد 1 مارس · تذكير قبلها بيومين · اللي مردّش = مش موافق</div>'
     + T(['الطالب', 'الموافقة', 'الدفع'], [['مريم سامح', B('ok', 'وافق 2/12 9:14'), B('ok', 'اتدفع')], ['آدم علي', B('ok', 'وافق'), B('wr', 'لسه')], ['نور حسن', B('mu', 'مردّش'), '—']]))
 + P('المرافقين', ''.join(li('user-check', 'pr', n, s) for n, s in [('أ. كريم سعيد', 'مشرف'), ('أ. سلوى', 'مشرفة'), ('ن. سارة', 'الممرضة')]) + note('wr', 'warn', 'النسبة <b>1 لكل 15</b>: الـ 46 محتاجين 4 مشرفين، عندك 3.')) + '</div>',
 group=EV, subtitle='الرحلة: موافقات أولياء الأمور، الدفع، والمرافقين بنسبة الإشراف'),
'''
# TripManager
إدارة الرحلة.

- **الموافقة:** من البوابة بتوقيت، وآخر ميعاد يحدده المنظم، وتذكير قبلها بيومين، واللي مردّش = مش موافق (`ConsentForm`).
- **الدفع:** التكلفة بتتضاف للفاتورة بعد الموافقة، والطالب بيتأكد بعد الدفع.
- **المرافقين:** بيشوفوا قايمة الطلاب وأرقام الطوارئ، ونسبة الإشراف من الإعدادات بتحذير.
- الطلاب المشاركين بيتسجلوا حاضرين، واللي مش طالع بيحضر المدرسة عادي.
- الإلغاء من المدرسة: استرداد كامل أو رصيد (`RefundRequest`).
''')

w('EventRsvp', mob([
 phone('اليوم الرياضي السنوي', 'الخميس 20 فبراير · الملاعب', '<div class="mcard"><div style="height:110px;border-radius:12px;background:linear-gradient(135deg,var(--primary),var(--chart-2));display:grid;place-items:center;color:var(--on-gold)">' + ic('trophy', style='width:40px;height:40px;color:var(--gold)') + '</div><p style="font-size:13px;line-height:22px">سباقات وفقرات للفصول، وتوزيع الجوايز آخر اليوم. أولياء الأمور مدعوين.</p>'
   + kv([('الطفل', 'عمر · 6/ب'), ('الرد لحد', '15 فبراير')]) + '</div><div class="row" style="padding:0 12px"><button class="b p" style="flex:1">هحضر</button><button class="b o" style="flex:1">مش هقدر</button></div>'),
 phone('اتأكد', '', '<div class="mcard" style="text-align:center;padding:24px">' + ic('calendar-check', style='width:40px;height:40px;color:var(--success)') + '<b style="display:block;margin-top:8px">حضورك اتأكد</b><span class="mu" style="font-size:12.5px">اتضافت لتقويمك، وهيوصلك تذكير قبلها بيوم.</span></div>')],
 group=EV, subtitle='دعوة الفعالية وتأكيد الحضور من بوابة ولي الأمر'),
'''
# EventRsvp
تأكيد حضور فعالية من بوابة ولي الأمر (PWA).

- الكارت فيه الصورة والوصف والطفل وآخر ميعاد للرد.
- **هحضر / مش هقدر**، والتأكيد بيضيفها للتقويم ويبعت تذكير قبلها بيوم.
- المنظم بيشوف الأعداد لحظيًا.
''')

# ================================================================ System
INT = [('globe', 'WhatsApp Business API', 'رقم المدرسة · 14 قالب معتمد', 'ok', 'متصل'), ('cloud-up', 'Google Drive', 'المواد التعليمية', 'ok', 'متصل'), ('switch', 'ManageBac', 'آخر دفع 2:00 ص', 'wr', '3 أخطاء'), ('calendar', 'Microsoft Teams / Outlook', 'روابط الحصص والتقويم', 'ok', 'متصل'), ('clock', 'ZKTeco', 'البصمة · آخر مزامنة 2:45', 'ok', 'متصل'), ('wallet', 'بوابة الدفع', 'فيزا وميزة', 'ok', 'متصل')]
w('IntegrationsSettings', scr(
 H('التكاملات', 'إعدادات المدرسة · IT', '')
 + '<div class="g2">' + ''.join(P('', f'<div class="row" style="flex-wrap:nowrap">{ic(i)}<div><b>{n}</b><div class="mu" style="font-size:12px">{s}</div></div><span style="margin-inline-start:auto">{B(k, t)}</span></div>') for i, n, s, k, t in INT) + '</div>'
 + '<div style="margin-top:12px">' + note('wr', 'warn', '<b>ManageBac:</b> 3 طلاب مش متطابقين في الإيميل. المنصة هي المصدر، صحّح ثم «إعادة الدفع».') + '</div>',
 group=GN, subtitle='حالة التكاملات الخارجية للمدرسة والأخطاء'),
'''
# IntegrationsSettings
التكاملات الخارجية للمدرسة (IT).

- **الكروت:** واتساب، Google Drive، ManageBac (المنصة هي المصدر وبتدفع)، Teams/Outlook، ZKTeco، بوابة الدفع.
- **الحالة:** متصل `success`، أخطاء `warning` بعددها، مقطوع `flame`.
- المفاتيح والأسرار مش بتظهر هنا (عند المطورين). IT مش بيشوف بيانات شخصية.
''')

w('BackupStatus', scr(
 H('النسخ الاحتياطي', 'قاعدة بيانات المدرسة والملفات', B('ok', 'آخر نسخة من 3 ساعات'))
 + '<div class="g4" style="margin-bottom:12px">' + stat('كل 6 س', 'الجدول') + stat('30 يوم', 'الاحتفاظ') + stat('2', 'مواقع') + stat('1 ديسمبر', 'آخر اختبار استرجاع', 'ok') + '</div>'
 + T(['الوقت', 'النوع', 'الحجم', 'الحالة'], [['اليوم 12:00', 'تلقائي', '4.2 GB', B('ok', 'ناجح')], ['اليوم 06:00', 'تلقائي', '4.2 GB', B('ok', 'ناجح')], ['امبارح 18:00', 'تلقائي', '—', B('fl', 'فشل · أعيدت بنجاح 18:20')]])
 + '<div class="hint">' + ic('lock') + 'الاسترجاع من لوحة المطورين بس، بموافقة مدير المطورين.</div>',
 group=GN, subtitle='حالة النسخ الاحتياطي والاحتفاظ واختبار الاسترجاع'),
'''
# BackupStatus
حالة النسخ الاحتياطي للمدرسة (للمدير وIT، قراءة بس).

- **الأرقام:** الجدول، مدة الاحتفاظ، عدد المواقع، وآخر اختبار استرجاع.
- **السجل:** الناجح والفاشل، والفشل بيبعت تنبيه للمطورين.
- الاسترجاع من لوحة المطورين بس بموافقة مدير المطورين.
''')

# ================================================================ PWA (replaces the Flutter app)
w('PwaHome', mob([
 phone('أهلًا، سامح', 'الأربعاء 10 ديسمبر', '<div class="note pr" style="margin:0 12px 10px">' + ic('download') + '<div><b>ثبّت التطبيق</b> على الشاشة الرئيسية عشان الإشعارات.<div class="row" style="margin-top:6px"><button class="b p sm">تثبيت</button><button class="b g sm">بعدين</button></div></div></div>'
   + ''.join(f'<div class="mcard"><div class="row"><span class="av g">{c}</span><div><b>{n}</b><div class="mu" style="font-size:12px">{g}</div></div><span style="margin-inline-start:auto">{b}</span></div><div class="g3" style="margin-top:10px;font-size:12px;text-align:center">' + ''.join(f'<div><b class="num" style="display:block;font-size:15px">{v}</b><span class="mu">{t}</span></div>' for v, t in s) + '</div></div>' for c, n, g, b, s in [
     ('م', 'مريم', '10/أ', B('ok', 'ركبت الباص 6:36'), [('96%', 'حضور'), ('1', 'واجب'), ('0', 'مستحق')]), ('ع', 'عمر', '6/ب', B('wr', 'غايب الحصة 1'), [('91%', 'حضور'), ('3', 'واجبات'), ('25,920', 'مستحق')])]),
   nav=NB('الرئيسية'), end='<button class="ib" aria-label="الإشعارات">' + ic('bell') + '</button>'),
 phone('تثبيت O.I.S', 'من المتصفح', '<div class="mcard" style="text-align:center;padding:18px"><img src="' + CREST + '" style="width:64px" alt=""><b style="display:block;margin:8px 0 2px">O.I.S</b><span class="mu" style="font-size:12px">oak.ois.edu.eg</span></div>'
   + '<div class="mcard">' + ''.join(f'<div class="li"><span class="ix pr">{n}</span><div>{t}</div></div>' for n, t in [('1', 'اضغط ' + ic('send', style='width:14px;height:14px;vertical-align:-2px') + ' مشاركة في Safari'), ('2', 'اختار «إضافة للشاشة الرئيسية»'), ('3', 'افتح التطبيق ووافق على الإشعارات')]) + '</div>'
   + '<div class="hint" style="padding:0 14px">' + ic('info') + 'على أندرويد زرار «تثبيت» بيظهر لوحده.</div>')],
 group=APP, subtitle='الرئيسية في الـ PWA: كارت لكل طفل، ودعوة التثبيت على الشاشة الرئيسية'),
'''
# PwaHome
تطبيق الموبايل **PWA** (قرار النطاق 15): نفس الموقع بيتثبّت على الشاشة الرئيسية، من غير متاجر.

- **الرئيسية:** كارت لكل طفل (الحضور، الواجبات، المستحق، وآخر حدث زي «ركبت الباص») + مبدّل الأطفال.
- **التثبيت:** على أندرويد/Chrome بانر `beforeinstallprompt` بزرار «تثبيت». على iPhone (Safari) مفيش زرار تلقائي، فبنعرض خطوات «مشاركة ← إضافة للشاشة الرئيسية». «بعدين» بيخفيه 14 يوم.
- **Manifest:** الاسم، الشعار من هوية المدرسة، `theme_color` = `primary`، `display: standalone`، و`dir: rtl`.
- الشريط السفلي `BottomNav` (4 تابات) والأيقونات من مجموعة الأيقونات.
- إشعارات Web Push بعد التثبيت (على iOS لازم التطبيق يكون متثبّت، من iOS 16.4).
''')

w('PwaPatterns', mob([
 phone('الإشعارات', '', '<div class="mcard" style="text-align:center;padding:18px">' + ic('bell', style='width:38px;height:38px;color:var(--primary)') + '<b style="display:block;margin:8px 0 4px">فعّل الإشعارات</b><span class="mu" style="font-size:12.5px;line-height:20px;display:block">الغياب، الباص، النتايج، والطوارئ.<br>المتصفح هيسألك بعد ما تضغط.</span><button class="b p wide" style="margin:12px 0 0">تفعيل</button></div>'
   + '<div class="note wr" style="margin:0 12px">' + ic('warn') + '<div>الإشعارات مقفولة من المتصفح. افتحها من إعدادات الموقع.</div></div>'),
 phone('الواجبات', 'من غير نت', '<div class="note wr" style="margin:0 12px 10px">' + ic('wifi-off') + '<div>إنت أوفلاين. بتشوف آخر نسخة من 10:42، واللي هتبعته هيتبعت لما النت يرجع.</div></div>'
   + ''.join(f'<div class="mcard"><div class="row"><b>{t}</b><span style="margin-inline-start:auto">{b}</span></div><div class="mu" style="font-size:12px;margin-top:4px">{s}</div></div>' for t, s, b in [('تمارين المعادلات', 'رياضيات · الخميس', B('wr', 'في الطابور')), ('تقرير المعمل', 'علوم · الأحد', B('mu', 'محفوظ'))])
   + '<div style="position:absolute;inset-inline:12px;bottom:84px;border-radius:14px;padding:12px 14px;background:var(--ink);color:var(--surface-card);font-size:13px;display:flex;align-items:center;gap:10px;box-shadow:var(--shadow-float)">' + ic('refresh') + '<span>فيه نسخة جديدة</span><button class="b sm" style="margin-inline-start:auto;background:var(--gold);color:var(--on-gold)">تحديث</button></div>', nav=NB('الجدول')),
 phone('', '', '<div style="position:absolute;inset:0;background:var(--scrim)"></div><div style="position:absolute;inset-inline:0;bottom:0;border-radius:22px 22px 0 0;background:var(--surface-card);padding:10px 16px 22px;box-shadow:var(--shadow-float)"><div style="width:40px;height:4px;border-radius:4px;background:var(--border-strong);margin:0 auto 12px"></div>'
   + '<b>مش هيركب النهارده</b><p class="mu" style="font-size:12.5px;margin:4px 0 12px">مريم · خط 3 · الصبح</p>' + seg(['الصبح', 'المرواح', 'الاتنين'], 0) + '<button class="b p wide" style="margin:14px 0 0">تأكيد</button><button class="b g wide" style="margin:6px 0 0">إلغاء</button></div>')],
 group=APP, subtitle='أنماط الـ PWA: إذن الإشعارات، الأوفلاين وطابور الإرسال، التحديث، والـ Bottom sheet'),
'''
# PwaPatterns
أنماط تطبيق الـ PWA (بدل Flutter).

- **إذن الإشعارات:** شاشة تشرح الفايدة الأول، وطلب `Notification.requestPermission()` بعد ضغطة المستخدم بس. لو اترفض: تحذير بيشرح إزاي يفتحه من إعدادات الموقع.
- **أوفلاين:** Service Worker بيخزّن آخر نسخة من الشاشات الأساسية (الجدول، الواجبات، الكارت الرقمي). شريط `warning` بيقول آخر تحديث، واللي المستخدم بيبعته بيدخل طابور (Background Sync) ويتبعت لما النت يرجع.
- **تحديث:** لما Service Worker جديد يبقى جاهز، Snackbar «فيه نسخة جديدة · تحديث» بدل إعادة تحميل مفاجئة.
- **Bottom sheet:** بديل الـ Dialog على الموبايل للإجراءات القصيرة (زي «مش هيركب النهارده»)، بمقبض و`scrim`.
- **الكاميرا والموقع:** مسح QR بـ `getUserMedia` والـ GPS بـ Geolocation، والإذن بيتطلب وقت الاستخدام بس.
- الدخول بكلمة السر + OTP زي الويب (مفيش بصمة الجهاز في المرحلة الأولى).
''')

# remove the Flutter-era app previews
for old in ['AppGuardianHome', 'AppPatterns']:
    shutil.rmtree(os.path.join(CDIR, old), ignore_errors=True)

print('m9 ok')
