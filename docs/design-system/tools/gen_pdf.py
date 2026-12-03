"""PdfCard: any PDF (lesson, homework, material, certificate, receipt) shows its first page as a card and opens in the in-system viewer."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import w, page, ic, CREST

CSS = '''
@keyframes popIn{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.stage{display:flex;flex-direction:column;gap:18px}
.sec2{font:700 13px var(--font-sans);color:var(--ink-muted)}
.pdp{width:46em;aspect-ratio:46/65;background:var(--qr-bg);color:var(--qr-ink);padding:3em 3.2em 2.4em;display:flex;flex-direction:column;gap:.9em;text-align:start;overflow:hidden;flex:none;box-shadow:0 .2em .6em color-mix(in srgb,var(--qr-ink) 18%,transparent)}
.pdp .phd{display:flex;align-items:center;gap:.9em;padding-block-end:.8em;border-block-end:.18em solid var(--qr-eye)}
.pdp .phd img{width:3.4em;height:3.4em;object-fit:contain}
.pdp .phd span{flex:1;display:flex;flex-direction:column;line-height:1.3}
.pdp .phd b{font-size:1.1em}.pdp .phd small{font-size:.8em;opacity:.7}
.pdp .phd em{font-style:normal;font-weight:700;font-size:.85em;padding:.3em .9em;border-radius:1em;background:var(--gold-tint);color:var(--gold-ink)}
.pdp .pt{font-size:2em;line-height:1.25;font-weight:700}
.pdp .ps{font-size:.95em;opacity:.7}
.pdp .r{font-size:1.08em;line-height:1.75;margin:0}
.pdp .fig{height:11em;border:.15em dashed color-mix(in srgb,var(--qr-ink) 35%,transparent);border-radius:.8em;position:relative;display:grid;place-items:center;font-size:.9em}
.pdp .fig i{position:absolute;border-radius:50%;background:var(--gold-tint);border:.15em solid var(--qr-eye);width:5em;height:5em;inset-block-start:1.4em;inset-inline-start:3em}
.pdp .sk{flex:1;min-height:2em;background:repeating-linear-gradient(to bottom,color-mix(in srgb,var(--qr-ink) 11%,transparent) 0 .55em,transparent .55em 1.75em)}
.pdp .pf{display:flex;justify-content:space-between;font-size:.78em;opacity:.6;padding-block-start:.6em;border-block-start:.08em solid color-mix(in srgb,var(--qr-ink) 20%,transparent)}
.pdtag{display:inline-grid;place-items:center;font:700 11px/1 var(--font-sans);letter-spacing:.06em;padding:5px 8px;border-radius:7px;background:var(--flame);color:var(--on-flame);flex:none}
.pdgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:16px}
.pdc{display:flex;flex-direction:column;min-width:0;border-radius:var(--radius-xl);background:var(--surface-card);border:1px solid var(--border);box-shadow:var(--shadow-card);overflow:hidden;animation:popIn .3s both}
.pdth{position:relative;display:block;width:100%;aspect-ratio:4/3;padding:14px 14px 0;border:0;background:var(--divider);overflow:hidden;cursor:zoom-in;container-type:inline-size}
.pdth .pdp{font-size:calc((100cqw - 28px) / 46)}
.pdth::after{content:"";position:absolute;inset-inline:0;bottom:0;height:34%;background:linear-gradient(to top,var(--divider),transparent)}
.pdth .pdtag{position:absolute;inset-block-start:10px;inset-inline-end:10px;z-index:1}
.pdth .pv{position:absolute;inset:0;z-index:2;display:grid;place-items:center;background:color-mix(in srgb,var(--qr-ink) 45%,transparent)}
.pdth .pv span{display:inline-flex;align-items:center;gap:6px;padding:10px 16px;border-radius:999px;background:var(--surface-card);color:var(--ink);font:700 14px var(--font-sans)}
.pdm{display:flex;flex-direction:column;gap:4px;padding:12px 14px 14px;font-size:14px}
.pdm small{font-size:12px;color:var(--ink-muted)}
.pda{display:flex;gap:6px;margin-block-start:6px;flex-wrap:wrap}.pda .b{flex:1 1 auto}.pda .b.ic{flex:none}
.pdc.rw{flex-direction:row}
.pdc.rw .pdth{width:112px;flex:none;aspect-ratio:auto;min-height:132px;padding:10px 10px 0}
.pdc.rw .pdth .pdp{font-size:calc((100cqw - 20px) / 46)}
.pdc.rw .pdm{flex:1;justify-content:center}
.vw{height:520px;display:flex;flex-direction:column;border-radius:var(--radius-xl);overflow:hidden;background:var(--surface-page);border:1px solid var(--border);box-shadow:var(--shadow-float)}
.pvt{display:flex;align-items:center;gap:8px;padding:10px 12px;background:var(--surface-card);border-block-end:1px solid var(--divider);flex-wrap:wrap;font-size:14px}
.pvt .tt{flex:1 1 160px;min-width:0;display:flex;flex-direction:column}.pvt .tt small{font-size:12px;color:var(--ink-muted)}
.pvz{display:inline-flex;align-items:center;border-radius:999px;background:var(--divider);padding:3px}
.pvz span{min-width:40px;height:36px;border-radius:999px;display:grid;place-items:center;font:700 13px/1 var(--font-sans);padding:0 8px}
.pvb{flex:1;display:flex;min-height:0}
.pvs{width:120px;flex:none;padding:14px 12px;display:flex;flex-direction:column;gap:12px;border-inline-end:1px solid var(--divider);background:var(--surface-card);align-items:center;font:600 12px var(--font-sans);color:var(--ink-muted)}
.pvs .pdp{font-size:2px;outline:2px solid transparent;outline-offset:3px}
.pvs .on{color:var(--primary)}.pvs .on .pdp{outline-color:var(--gold)}
.pvs div{display:flex;flex-direction:column;align-items:center;gap:6px}
.pvm{flex:1;overflow:hidden;padding:20px 16px;display:flex;flex-direction:column;align-items:center;gap:20px;container-type:inline-size;background:color-mix(in srgb,var(--ink) 7%,var(--surface-page))}
.pvm .pdp{font-size:calc(min(11px,(100cqw - 32px) / 46))}
'''
def paper(t, sub, subj, rows, n=1, of=3, fig=None, ltr=False):
    head = (f'<div class="phd"><img src="{CREST}" alt=""><span><b>مدارس أوليمبيك الدولية</b><small>Olympic International Schools</small></span><em>{subj}</em></div><div class="pt">{t}</div><div class="ps">{sub}</div>'
            if n == 1 else f'<div class="ps" style="font-weight:700">{t} · تابع</div>')
    return (f'<div class="pdp"{" dir=ltr" if ltr else ""}>{head}' + ''.join(f'<p class="r">{r}</p>' for r in rows)
            + (f'<div class="fig"><i></i>{fig}</div>' if fig else '') + f'<div class="sk"></div><div class="pf"><span>O.I.S. · 2026–2027</span><span class="num">{n} / {of}</span></div></div>')
def card(p, t, meta, row=False, hover=False):
    return (f'<article class="pdc{" rw" if row else ""}"><button type="button" class="pdth" aria-label="معاينة {t}">{p}<span class="pdtag">PDF</span>'
            + (f'<span class="pv"><span>{ic("eye")}عرض</span></span>' if hover else '') + '</button>'
            f'<div class="pdm"><b>{t}</b><small>{meta}</small><div class="pda"><button class="b sm p" type="button">{ic("eye")}عرض</button>'
            f'<button class="b sm s" type="button">{ic("expand")}شاشة كاملة</button><button class="b sm g ic" type="button" aria-label="تنزيل">{ic("download")}</button></div></div></article>')
D1 = ('شرح الكسور العشرية', 'الصف 8 · الوحدة 4 · أ. منى فؤاد', 'رياضيات', ['أهداف الدرس:', '• تقرأ الكسر العشري وتكتبه بالكلمات.', '• تجمع وتطرح بمحاذاة الفاصلة.', 'مثال: 3.45 = ثلاثة وخمسة وأربعون من مائة.'])
D2 = ('دورة الماء: نموذج الرسم', 'الصف 8 · الوحدة 2 · أ. كريم حسن', 'علوم', ['ارسم دورة الماء على ورقة A4 واكتب اسم كل مرحلة.', '1) التبخر  2) التكاثف  3) الهطول'])
D3 = ('Reading: The Old Lighthouse', 'Grade 8 · Unit 3 · Ms. Laila Adel', 'English', ['Every night for forty years, Mr. Hamdy climbed the hundred and twelve steps of the old lighthouse.'])
D4 = ('شهادة الربع الأول 2026–2027', 'يوسف أحمد سامي · الصف 8 / ب', 'شؤون الطلاب', ['رياضيات: 91% · A', 'علوم: 90% · A', 'English: 84% · B', 'المعدل 3.62 · لوحة الشرف'])
grid = ('<div class="pdgrid">'
  + card(paper(*D1, of=4), D1[0], '4 صفحات · 2.4 ميجا', hover=True)
  + card(paper(*D2, of=2, fig='شكل 1: دورة الماء'), D2[0], 'صفحتان · 1.1 ميجا')
  + card(paper(*D3, ltr=True), D3[0], '3 صفحات · 640 KB') + '</div>')
rows = ('<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px">'
  + card(paper(*D2, of=2, fig='شكل 1'), 'نموذج-الرسم.pdf', 'مرفق الواجب · صفحتان · 1.1 ميجا', row=True)
  + card(paper(*D4, of=1), D4[0], 'صفحة · 340 ك.ب', row=True) + '</div>')
pages = [paper(*D1, n=1, of=4), paper(D1[0], '', '', ['القيمة المكانية: الآحاد · الأعشار · الأجزاء من مائة.'], n=2, of=4, fig='شكل 2: خط الأعداد'), paper(D1[0], '', '', ['الجمع والطرح بمحاذاة الفاصلة.'], n=3, of=4)]
viewer = ('<div class="vw" role="dialog" aria-label="عارض PDF"><div class="pvt">'
  f'<button class="b g ic" type="button" aria-label="إغلاق">{ic("x")}</button><span class="pdtag">PDF</span>'
  f'<div class="tt"><b>{D1[0]}</b><small>رياضيات · 4 صفحات · 2.4 ميجا</small></div>'
  f'<div class="pvz" role="group" aria-label="التكبير"><span>{ic("zoom-out")}</span><span class="num">100%</span><span>{ic("zoom-in")}</span></div>'
  f'<button class="b g ic" type="button" aria-label="طباعة">{ic("printer")}</button><button class="b g ic" type="button" aria-label="تنزيل">{ic("download")}</button>'
  f'<button class="b s" type="button">{ic("expand")}شاشة كاملة</button></div><div class="pvb"><nav class="pvs" aria-label="الصفحات">'
  + ''.join(f'<div class="{"on" if i == 0 else ""}">{p}<span class="num">{i + 1}</span></div>' for i, p in enumerate(pages))
  + '</nav><div class="pvm">' + pages[0] + pages[1] + '</div></div></div>')
body = (f'<div class="stage"><span class="sec2">كارت الملف: الصفحة الأولى معاينة (والأول عليه حالة المرور)</span>{grid}'
        f'<span class="sec2">نسخة السطر: جوه درج الواجب، الموبايل، الشهادات والإيصالات</span>{rows}'
        f'<span class="sec2">العارض جوه النظام (بيفتح فوق الصفحة، وفي الشاشة الكاملة من غير هوامش)</span>{viewer}</div>')

w('PdfCard', page('المستندات', 1400, 'أي PDF بيظهر كارت بمعاينة صفحته الأولى، ويتفتح في عارض جوه النظام أو شاشة كاملة', CSS, body), '''
# PdfCard
أي حاجة فيها PDF (شرح درس، مرفق واجب، مادة، حل طالب، شهادة، إيصال) بتظهر **كارت عليه الصفحة الأولى من الملف**، مش سطر فيه اسم الملف. والضغط بيفتح الملف **جوه النظام**، مش بينزّله ولا بيفتح تاب جديد.

## الكارت
- **المعاينة:** الصفحة الأولى الحقيقية (من السيرفر: صورة مصغّرة للصفحة الأولى بتتولّد عند الرفع وتتخزن جنب الملف)، بنسبة 4:3 من أعلى الصفحة، وتحتها تلاشي لـ `divider`.
- شارة **PDF** بلون `flame` / `on-flame` في الركن.
- عند المرور أو التركيز بالكيبورد: طبقة `qr-ink` 45% وعليها «عرض».
- تحت: العنوان (سطرين بحد أقصى)، وبعده عدد الصفحات والحجم بـ `ink-muted`.
- 3 أزرار: **عرض** (أساسي)، **شاشة كاملة** (ثانوي)، **تنزيل** (أيقونة بـ `aria-label`).
- الضغط على المعاينة نفسها = «عرض».

## الأشكال
- **كارت** في شبكة `auto-fill, minmax(210px, 1fr)`: صفحة المواد عند الطالب والمعلم.
- **سطر** (`.rw`): معاينة عرضها 112px جنب البيانات. للأماكن الضيقة: درج الواجب، الموبايل، شهادة الربع، الإيصال، حل الطالب في التصحيح.
- الملفات اللي مش PDF (عرض، فيديو، صورة) بتاخد نفس الكارت بأيقونة النوع بدل المعاينة، وزرار «فتح».

## العارض جوه النظام
- بيفتح فوق الصفحة (`scrim`) بهامش 24px وأركان `radius-xl`. على الموبايل بيملا الشاشة.
- **الشريط:** إغلاق، شارة PDF، العنوان والبيانات، التكبير (− / النسبة / +، من 50% لـ 250%، والضغط على النسبة يرجّعها «ملاءمة العرض»)، طباعة، تنزيل، **شاشة كاملة**.
- **الشاشة الكاملة:** العارض بيشيل الهوامش، وبيطلب `requestFullscreen()` من المتصفح. لو المتصفح رفض (زي جوه iframe) بيفضل مالي الصفحة. الزرار بيبقى «خروج من الشاشة الكاملة»، و`Esc` بيخرج.
- **جنب الصفحات** (ديسكتوب بس): مصغّرات كل الصفحات، والحالية عليها إطار `gold`، والضغط بيروح للصفحة.
- الصفحات تحت بعض، والصفحة بعرض 46em وبتصغر لحد ما تلائم عرض الشاشة، والتكبير بيضرب في ده.
- الورقة نفسها `qr-bg` أبيض والكلام `qr-ink` في الوضعين، زي الورق الحقيقي (نفس قيم الـ QR الثابتة). الهيدر من `PdfTemplate`: الشعار، اسم المدرسة، المادة في شارة `gold-tint`، وخط `qr-eye` تحته.

## القواعد
- الملف بيتعرض من رابط موقّع قصير العمر من السيرفر، والصلاحية نفسها بتاعة التنزيل (اللي مش مسموحله ينزّل مش هيشوف).
- الملفات الطبية بعلامة مائية وكل فتح بيتسجل (`ois-security`).
- `role="dialog"` و`aria-modal`، والتركيز بيتحبس جوه العارض ويرجع للكارت بعد الإغلاق. كل أزرار الأيقونات ليها `aria-label`.
- الكلام عربي وإنجليزي، والملفات الإنجليزي بتتعرض `dir="ltr"`.
- في الكود: `pdf.js` بيرسم الصفحات، والمصغّرات من الصفحة الأولى بتتولّد مرة واحدة عند الرفع.
''')
