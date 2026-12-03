"""QrCode: the branded, scannable QR used on cards, certificates, receipts and attendance."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import w, page, ic
import qr as Q

CSS = '''
.stage{display:grid;gap:16px}
.row4{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.tile{border-radius:var(--radius-xl);padding:18px;display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center}
.tile small{font-size:12px;color:var(--ink-muted)}
.qrcard{background:var(--qr-bg);border-radius:22px;padding:14px 14px 12px;display:inline-flex;flex-direction:column;align-items:center;gap:8px;box-shadow:var(--shadow-card)}
.qrcard b{font:700 15px/1.2 var(--font-sans);color:var(--qr-ink)}
.qrcard code{font:600 14px/1 var(--font-sans);letter-spacing:.08em;direction:ltr;color:var(--qr-ink);background:var(--gold-tint);border-radius:999px;padding:6px 12px}
.navy{background:var(--qr-ink);border-radius:var(--radius-xl);padding:18px;display:flex;align-items:center;gap:16px;color:var(--qr-bg)}
.navy p{margin:0;font-size:13px;line-height:1.6;opacity:.9}
.navy b{display:block;font-size:16px;margin-bottom:4px}
.sizes{display:flex;flex-wrap:wrap;align-items:flex-end;gap:18px;justify-content:center}
.sizes span{display:flex;flex-direction:column;align-items:center;gap:6px;font-size:11px;color:var(--ink-muted)}
.qrc{display:block}
'''
c1, c2 = Q.code(7), Q.code(21)
body = ('<div class="stage">'
 '<div class="row4">'
 f'<div class="tile card">{Q.svg("OIS:" + c1, size=200)}<small>الأساسي: كارت أبيض</small></div>'
 f'<div class="tile card"><div class="qrcard">{Q.svg("https://verify.ois.edu.eg/" + c2, size=180, card=False)}<b>امسح للتحقق</b><code>{c2}</code></div><small>للشهادات والإيصالات</small></div>'
 f'<div class="tile card" style="grid-column:1/-1"><div class="navy" style="width:100%">{Q.svg("OIS:" + Q.code(33), size=150)}<div><b>كارت الحضور</b><p>على سطح كحلي أو في الوضع الغامق الكارت بيفضل أبيض والألوان ثابتة، عشان الكاميرا تقراه.</p></div></div><small>على خلفية غامقة</small></div>'
 '</div>'
 '<div class="card" style="padding:18px"><div class="sizes">'
 + ''.join(f'<span>{Q.svg("OIS:" + Q.code(40 + s), size=s, card=s >= 48)}{s} px</span>' for s in (48, 72, 96, 128, 160))
 + '</div></div></div>')

w('QrCode', page('عام', 560, 'كود QR بلوجو المدرسة وألوانها، بيتقري فعلًا', CSS, body), f'''
# QrCode
كود QR الموحد في المنصة: كارت الطالب، الشهادات، الإيصالات، خطابات الإنذار، كود الفصل، والبوابة. كود حقيقي بيتقري (مستوى تصحيح H)، مش رسمة.

## الشكل
- **النقط** مربعات صغيرة بلون `qr-ink` (كحلي اللوجو).
- **العيون التلاتة:** حلقة مربعة بأركان مدورة `qr-ink`، وفي نصها مربع مدور `qr-eye` (ذهبي).
- **النص:** دايرة `qr-bg` بيضا فيها لوجو المدرسة واضح، بإطار `qr-ink` وحلقة `qr-eye` جوه. اللوجو على دايرة بيضا بحلقة كحلي وذهبي، وبيغطي حوالي 13% من الكود، ومستوى H بيستحمل لحد 30%.
- **الخلفية:** كارت `qr-bg` أبيض بأركان مدورة، ومنطقة هادية حوالين الكود.
- **مع النص:** «امسح للتحقق» وتحته كود التحقق (زي `{c2}`) في شارة `gold-tint`، عشان اللي معاهوش كاميرا يدخل الكود بإيده.

## الألوان
`qr-ink` و`qr-eye` و`qr-bg` ليهم **نفس القيمة في الفاتح والغامق**. الكود لازم يفضل غامق على فاتح عشان أي كاميرا تقراه، فمفيش عكس ألوان في الوضع الغامق.

## المقاسات
- أقل مقاس 48 px على الشاشة، والأفضل 120 px أو أكتر للمسح السريع، و2 سم في الطباعة.
- تحت 48 px الكارت بيتشال والمنطقة الهادية بتبقى وحدة واحدة.
- اللوجو ممكن يتشال في المقاسات الصغيرة جدًا، والكود بيفضل شغال.

## المحتوى
- كارت الطالب وكود البوابة: **معرّف مبهم موقّع** بس (مفيش اسم ولا رقم قومي جوه الكود).
- الشهادات والإيصالات: رابط التحقق `verify.ois.edu.eg/<الكود>`، والصفحة بتقول «صالح» أو «ملغي».
- كود الحضور اللي بيتغير كل 30 ثانية بيترسم من جديد بنفس الشكل.

## في الكود
- التصميم: `tools/qr.py` (`svg(text, size, crest, label, card)`) هو اللي بيولد كل الأكواد في المعاينات.
- التطبيق: مكتبة QR بمستوى H، وبعدين نفس الرسم: النقط والعيون واللوجو من التوكنز.
- `role="img"` و`aria-label` («رمز QR للتحقق»)، والكود المكتوب جنبه دايمًا للي مش بيقدر يمسح.
''')
