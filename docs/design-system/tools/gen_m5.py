"""MVP 5: domain components — sports, clinic, bus & library, HR, general."""
import os, sys, calendar
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import page, w, ic, qr, CREST

SP, CL, BL, HR, GN = 'الرياضة', 'العيادة', 'الباص والمكتبة', 'الموارد البشرية', 'عام'

# ================================================================ Sports
def team_dot(c):
    return f'<span class="tm" style="background:var(--{c})"></span>'
br = {
 'r1': [(('النسور', 'chart-1', 3), ('الصقور', 'chart-3', 1)), (('الأسود', 'chart-2', 2), ('الفهود', 'chart-other', 2), 'pen'),
        (('النجوم', 'chart-3', 4), ('البرق', 'chart-1', 0)), (('الشعلة', 'chart-2', 1), ('الموج', 'chart-other', 2))],
 'r2': [(('النسور', 'chart-1', 2), ('الأسود', 'chart-2', 1)), (('النجوم', 'chart-3', None), ('الموج', 'chart-other', None), 'live')],
 'r3': [(('النسور', 'chart-1', None), ('—', 'border', None))],
}
def match(m):
    a, b = m[0], m[1]
    tag = m[2] if len(m) > 2 else ''
    def row(t, win):
        n, c, s = t
        return f'<div class="tr{" w" if win else ""}">{team_dot(c)}<span class="n">{n}</span><b class="num">{"" if s is None else s}</b></div>'
    wa = a[2] is not None and b[2] is not None and (a[2] > b[2] or (tag == 'pen' and True))
    wb = a[2] is not None and b[2] is not None and not wa
    extra = '<span class="tg">ركلات ترجيح 4-3</span>' if tag == 'pen' else ('<span class="tg lv">مباشر</span>' if tag == 'live' else '')
    return f'<div class="m">{row(a, wa)}{row(b, wb)}{extra}</div>'
w('Bracket', page(SP, 470, 'شجرة خروج المغلوب: ربع، نص، نهائي', '''
.c{border-radius:var(--radius-xl);padding:16px;overflow-x:auto}
.bk{display:grid;grid-template-columns:repeat(3,minmax(170px,1fr));gap:28px;min-width:600px}
.rd{display:flex;flex-direction:column;justify-content:space-around;gap:12px}
.hs{display:grid;grid-template-columns:repeat(3,minmax(170px,1fr));gap:28px;min-width:600px;margin-bottom:8px}.rh{font:500 12px var(--font-sans);color:var(--ink-muted);text-align:center}
.rd:last-child{justify-content:center}.cup{position:relative}
.m{position:relative;border-radius:14px;border:1px solid var(--glass-border);background:var(--surface-card);overflow:visible}
.m::after{content:"";position:absolute;top:50%;inset-inline-end:-29px;width:28px;height:1.5px;background:var(--border-strong)}
.rd:last-child .m::after{display:none}
.tr{display:flex;align-items:center;gap:8px;height:34px;padding:0 10px;font-size:13px;color:var(--ink-muted)}
.tr+.tr{border-top:1px solid var(--divider)}
.tr.w{color:var(--ink);font-weight:700}.tr.w .num{color:var(--ink)}
.tr .n{flex:1}.tr .num{font-variant-numeric:tabular-nums}
.tm{width:10px;height:10px;border-radius:3px;flex:none}
.tg{position:absolute;bottom:-9px;inset-inline-start:10px;font:500 10px/16px var(--font-sans);padding:0 6px;border-radius:999px;background:var(--gold-tint);color:var(--gold-ink)}
.tg.lv{background:var(--flame);color:var(--on-flame)}
.cup{display:flex;flex-direction:column;align-items:center;gap:6px;margin-top:10px;color:var(--gold-ink);font:700 13px var(--font-sans)}.cup svg{width:32px;height:32px}
''', '<div class="stage"><div class="c glass"><div class="hd"><b>كأس المدرسة — كرة القدم U14</b><span class="end bd gd">نص النهائي</span></div><div class="hs"><div class="rh">ربع النهائي</div><div class="rh">نص النهائي</div><div class="rh">النهائي</div></div><div class="bk">'
 + f'<div class="rd">{"".join(match(m) for m in br["r1"])}</div>'
 + f'<div class="rd">{"".join(match(m) for m in br["r2"])}</div>'
 + f'<div class="rd">{"".join(match(m) for m in br["r3"])}<div class="cup">{ic("trophy")}12 يناير</div></div>'
 + '</div></div></div>'),
'''
# Bracket
شجرة خروج المغلوب للبطولات الداخلية والخارجية (كرة، سلة، تنس، شطرنج...).

- **الأعمدة** = الأدوار (دور الـ16، ربع، نص، نهائي)، وبتتقرا من البداية للنهاية (من اليمين في العربي). خط بين كل ماتش والماتش اللي بعده.
- **الماتش:** كارت فيه الفريقين: مربع لون الفريق (من `TeamCard`) + الاسم + النتيجة. الفايز bold `ink` والخسران `ink-muted`.
- **علامات:** «ركلات ترجيح 4-3» `gold-tint`، و«مباشر» `flame` للماتش الشغال دلوقتي (الوحيد اللي بالأحمر).
- الماتش اللي لسه: من غير أرقام، والفريق اللي لسه مش معروف «—». الضغط على أي ماتش بيفتح `MatchCard`.
- النهائي فيه كأس `gold-ink` وتاريخه.
- بيتعمل تلقائي من الفرق المسجلة (قرعة أو تصنيف)، والمدرب المسؤول بس بيدخل النتايج.
- على الموبايل: تابات بالأدوار، كل دور قايمة ماتشات.
''')

lt = [(1, 'النسور', 'chart-1', 6, 5, 1, 0, 14, 4, 16, 'WWWDW'), (2, 'النجوم', 'chart-3', 6, 4, 1, 1, 11, 6, 13, 'WLWWD'),
      (3, 'الأسود', 'chart-2', 6, 3, 2, 1, 9, 7, 11, 'DWWLD'), (4, 'الموج', 'chart-other', 6, 1, 1, 4, 5, 12, 4, 'LLDWL'), (5, 'البرق', 'chart-1', 6, 0, 1, 5, 3, 13, 1, 'LDLLL')]
FM = {'W': ('ok', 'ف'), 'D': ('mu', 'ت'), 'L': ('fl', 'خ')}
w('LeagueTable', page(SP, 400, 'جدول ترتيب الدوري: النقاط والفرق والشكل الأخير', '''
.c{border-radius:var(--radius-xl);padding:14px 16px}
table{width:100%;border-collapse:collapse;font-size:13px}
th{font-weight:500;color:var(--ink-muted);font-size:12px;padding:6px;border-bottom:1px solid var(--divider);text-align:center}th.s{text-align:start}
td{padding:8px 6px;border-bottom:1px solid var(--divider);text-align:center;font-variant-numeric:tabular-nums}td.s{text-align:start}tr:last-child td{border:0}
.ps{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:8px;font-weight:700;font-size:12px}
tr.q .ps{background:var(--gold-tint);color:var(--gold-ink)}
tr.mine{background:color-mix(in oklab,var(--primary-tint) 45%,transparent)}
.tn{display:flex;align-items:center;gap:8px;font-weight:500}.tm{width:22px;height:22px;border-radius:7px;display:grid;place-items:center;color:var(--surface-card)}.tm svg{width:14px;height:14px}
.pt{font-weight:700;font-size:14px}
.fm{display:inline-flex;gap:3px}.fm span{width:18px;height:18px;border-radius:6px;display:grid;place-items:center;font:700 10px var(--font-sans)}
.fm .ok{background:var(--success-tint);color:var(--success)}.fm .mu{background:color-mix(in oklab,var(--ink) 7%,transparent);color:var(--ink-muted)}.fm .fl{background:var(--flame-tint);color:var(--flame-ink)}
.lg{display:flex;gap:14px;font-size:11px;color:var(--ink-muted);margin-top:10px}.lg i{display:inline-block;width:10px;height:10px;border-radius:3px;background:var(--gold-tint);margin-inline-end:6px;vertical-align:-1px}
''', '<div class="stage"><div class="c glass"><div class="hd"><b>دوري المدارس — كرة القدم U14</b><small class="end">الأسبوع 6 من 10</small></div>'
 '<table><thead><tr><th>#</th><th class="s">الفريق</th><th title="لعب">ل</th><th title="فوز">ف</th><th title="تعادل">ت</th><th title="خسارة">خ</th><th title="له وعليه">+/−</th><th>آخر 5</th><th>النقاط</th></tr></thead><tbody>'
 + ''.join(
     f'<tr class="{"q " if p <= 2 else ""}{"mine" if n == "النسور" else ""}"><td><span class="ps">{p}</span></td><td class="s"><span class="tn"><span class="tm" style="background:var(--{c})">{ic("shield")}</span>{n}{" <span class=\'bd pr\'>فريقنا</span>" if n == "النسور" else ""}</span></td>'
     f'<td>{pl}</td><td>{wn}</td><td>{d}</td><td>{l}</td><td dir="ltr">{gf - ga:+d}</td>'
     f'<td><span class="fm" dir="ltr">{"".join(f"<span class={FM[x][0]} title={FM[x][1]}>{FM[x][1]}</span>" for x in fm)}</span></td><td class="pt">{pts}</td></tr>'
     for p, n, c, pl, wn, d, l, gf, ga, pts, fm in lt)
 + '</tbody></table><div class="lg"><span><i></i>بيتأهل للأدوار النهائية</span><span>ف فوز · ت تعادل · خ خسارة</span></div></div></div>'),
'''
# LeagueTable
جدول ترتيب الدوري (داخلي أو بين المدارس).

- **الأعمدة:** الترتيب، الفريق، لعب، فوز، تعادل، خسارة، الفرق (+/−)، آخر 5، النقاط (bold). الأرقام `tabular-nums` في النص.
- **مناطق التأهل:** رقم الترتيب في مربع `gold-tint`، والمفتاح تحت. (منطقة الهبوط لو موجودة: `flame-tint`).
- **فريق المدرسة** مميز بخلفية `primary-tint` وشارة «فريقنا».
- **آخر 5:** مربعات صغيرة بحرف ف/ت/خ ولونها (`success`، رمادي، `flame`)، من الأقدم للأحدث من الشمال لليمين. الحرف مكتوب، فاللون مش لوحده.
- رأس الأعمدة المختصرة ليه تلميح بالاسم كامل.
- الترتيب عند التساوي حسب لايحة البطولة (الفرق ثم الأهداف ثم المواجهة).
- على الموبايل: الترتيب، الفريق، لعب، الفرق، النقاط بس.
''')

w('MatchCard', page(SP, 470, 'كارت المباراة والتشكيلة', '''
.g{display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:start}
.c{border-radius:var(--radius-xl);padding:16px}
.sc{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:10px;text-align:center;padding:6px 0 12px;border-bottom:1px solid var(--divider)}
.lg{width:52px;height:52px;border-radius:16px;display:grid;place-items:center;margin:0 auto 6px;color:var(--surface-card)}.lg svg{width:28px;height:28px}
.sc b{font:700 14px var(--font-sans)}
.res{font:700 32px/38px var(--font-sans);font-variant-numeric:tabular-nums;direction:ltr}.res small{display:block;font:500 11px var(--font-sans);color:var(--ink-muted)}
.ev{display:flex;flex-direction:column;gap:6px;padding-top:10px;font-size:13px}.ev div{display:flex;gap:8px;align-items:center}.ev .t{font-variant-numeric:tabular-nums;color:var(--ink-muted);min-width:30px}.ev svg{width:15px;height:15px}
.yc{width:10px;height:14px;border-radius:2px;background:var(--warning);display:inline-block}
.pitch{position:relative;aspect-ratio:3/4;border-radius:18px;background:color-mix(in oklab,var(--success) 16%,var(--surface-card));border:1.5px solid color-mix(in oklab,var(--success) 35%,transparent);overflow:hidden}
.pitch::before{content:"";position:absolute;inset-inline:0;top:50%;height:1.5px;background:color-mix(in oklab,var(--success) 35%,transparent)}
.pitch::after{content:"";position:absolute;top:50%;left:50%;width:70px;height:70px;margin:-35px 0 0 -35px;border-radius:50%;border:1.5px solid color-mix(in oklab,var(--success) 35%,transparent)}
.pl{position:absolute;transform:translate(-50%,-50%);display:flex;flex-direction:column;align-items:center;gap:2px;font:500 10px var(--font-sans);z-index:1;white-space:nowrap}
.pl i{width:30px;height:30px;border-radius:50%;background:var(--chart-1);color:var(--surface-card);display:grid;place-items:center;font:700 12px var(--font-sans);font-style:normal;box-shadow:0 0 0 2px var(--surface-card)}
.pl.c i{background:var(--gold);color:var(--on-gold)}
.subs{font-size:12px;color:var(--ink-muted);margin-top:10px}
''', '<div class="stage"><div class="g"><div class="c glass"><div class="hd"><b>نص النهائي — كأس المدرسة</b><span class="end bd ok">انتهت</span></div>'
 f'<div class="sc"><div><span class="lg" style="background:var(--chart-1)">{ic("shield")}</span><b>النسور</b></div><div class="res">2 - 1<small>الشوط الأول 1-0</small></div><div><span class="lg" style="background:var(--chart-2)">{ic("shield")}</span><b>الأسود</b></div></div>'
 f'<div class="ev"><div><span class="t">23\'</span>{ic("ball")}عمر خالد (النسور)</div><div><span class="t">51\'</span>{ic("ball")}كريم حسن (الأسود)</div><div><span class="t">64\'</span><span class="yc" aria-label="كارت أصفر"></span>زياد سامي (النسور)</div><div><span class="t">78\'</span>{ic("ball")}يوسف أحمد (النسور)</div></div>'
 f'<div class="row" style="margin-top:12px"><span class="mu" style="font-size:12px">{ic("map-pin", style="width:14px;height:14px;vertical-align:-2px")} ملعب المدرسة · 3 ديسمبر 4 م</span></div></div>'
 '<div class="c glass"><div class="hd"><b>تشكيلة النسور</b><small class="end">4-3-3</small></div><div class="pitch" role="img" aria-label="التشكيلة: 11 لاعب">'
 + ''.join(f'<span class="pl{" c" if cap else ""}" style="left:{x}%;top:{y}%"><i>{n}</i>{nm}</span>' for x, y, n, nm, cap in [
     (50, 90, 1, 'مالك', 0), (18, 72, 2, 'آدم', 0), (40, 75, 4, 'سليم', 0), (60, 75, 5, 'نور', 0), (82, 72, 3, 'ريان', 0),
     (28, 52, 8, 'زياد', 0), (50, 56, 6, 'يوسف', 1), (72, 52, 10, 'عمر', 0), (22, 26, 7, 'كريم', 0), (50, 20, 9, 'آسر', 0), (78, 26, 11, 'جاد', 0)])
 + '</div><div class="subs">الاحتياطي: 12 تيم، 14 فارس، 15 حمزة · الكابتن بالذهبي</div></div></div></div>'),
'''
# MatchCard
كارت المباراة (النتيجة والأحداث) والتشكيلة على الملعب.

- **النتيجة:** لوجو كل فريق في مربع بلونه (`TeamCard`) + الاسم، والنتيجة في النص بخط كبير (دايمًا «فريقنا - الخصم» من الشمال لليمين)، وتحتها الشوط الأول. شارة الحالة: جاية `pr`، مباشر `flame`، انتهت `ok`، اتأجلت `wr`.
- **الأحداث:** الدقيقة + أيقونة (جول، كارت أصفر `warning`، أحمر `flame`، تغيير) + اللاعب والفريق.
- **التشكيلة:** ملعب بلون `success` خفيف وخطوطه، واللاعبين دواير بالرقم والاسم تحتهم، والكابتن `gold`. الخطة (4-3-3) في الهيدر، والاحتياطي تحت.
- الملعب بيتعمل حسب اللعبة (كرة قدم، سلة، طايرة، يد). للألعاب الفردية: قايمة المشاركين بدل الملعب.
- التشكيلة بيعملها المدرب بالسحب، واللاعب «موقوف» أو من غير تصريح طبي سارٍ (`SportsClearance`) مش بيتحط.
- بيتشاف من ولي الأمر والطالب للقراية بس.
''')

teams = [('النسور', 'chart-1', 'U14 كرة قدم', '18 لاعب', 'أ. عمر فتحي'), ('الأسود', 'chart-2', 'U16 سلة', '12 لاعب', 'أ. سامح نبيل'), ('الموج', 'chart-3', 'سباحة مختلط', '22 لاعب', 'أ. رنا جمال')]
w('TeamCard', page(SP, 300, 'كارت الفريق باللوجو واللون', '''
.g{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.t{border-radius:var(--radius-xl);overflow:hidden;padding:0}
.bn{height:64px;position:relative}
.bn::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent,color-mix(in oklab,var(--surface-card) 30%,transparent))}
.lg{width:60px;height:60px;border-radius:18px;display:grid;place-items:center;color:var(--surface-card);margin:-30px 16px 0;position:relative;z-index:1;box-shadow:0 0 0 4px var(--surface-card),var(--shadow-card)}.lg svg{width:30px;height:30px}
.bd3{padding:10px 16px 16px}.bd3 b{display:block;font:700 16px/24px var(--font-sans)}.bd3 small{color:var(--ink-muted);font-size:12px}
.st{display:flex;gap:12px;margin-top:10px;font-size:12px;color:var(--ink-muted)}.st b{display:inline;font:700 13px var(--font-sans);color:var(--ink)}
.av3{display:flex;margin-top:10px}.av3 span{width:26px;height:26px;border-radius:50%;margin-inline-start:-6px;box-shadow:0 0 0 2px var(--surface-card);display:grid;place-items:center;font:700 10px var(--font-sans);background:var(--primary-tint);color:var(--primary)}.av3 span:first-child{margin:0}
''', '<div class="stage"><div class="g">'
 + ''.join(f'<div class="t glass"><div class="bn" style="background:color-mix(in oklab,var(--{c}) 70%,var(--surface-card))"></div><span class="lg" style="background:var(--{c})">{ic("shield")}</span>'
           f'<div class="bd3"><b>{n}</b><small>{d} · {coach}</small><div class="st"><span><b>{cnt.split()[0]}</b> لاعب</span><span><b>4</b> بطولات</span><span><b>{["70%", "55%", "—"][j]}</b> فوز</span></div>'
           '<div class="av3">' + ''.join(f'<span>{x}</span>' for x in 'عيزك') + '<span>+' + str(int(cnt.split()[0]) - 4) + '</span></div></div></div>'
           for j, (n, c, d, cnt, coach) in enumerate(teams))
 + '</div></div>'),
'''
# TeamCard
كارت الفريق في بوابة المدرب والرياضة وصفحة البطولات.

- **الهوية:** شريط فوق بلون الفريق، واللوجو في مربع 60px بحواف 18px وإطار أبيض. لو مفيش لوجو: درع بلون الفريق.
- **لون الفريق** بيتختار من ألوان الرسوم (`chart-1`، `chart-2`، `chart-3`، `chart-other`) عشان يفضل مقروء في الوضعين ومع عمى الألوان؛ مفيش لون حر. نفس اللون بيظهر في `Bracket` و`LeagueTable` و`MatchCard`.
- **البيانات:** الاسم، الفئة واللعبة، المدرب، وأرقام صغيرة (لاعبين، بطولات، نسبة الفوز).
- صور أول 4 لاعبين + العدد الباقي.
- الضغط بيفتح صفحة الفريق: التشكيلة، المواعيد، النتايج، و`PlayerProfile` لكل لاعب.
''')

crit = [('السرعة', 4), ('التحكم في الكرة', 5), ('الرؤية والتمرير', 3), ('اللياقة', 4), ('الروح والالتزام', 5)]
w('JudgingForm', page(SP, 520, 'نموذج لجنة التحكيم لاكتشاف المواهب', '''
.g{display:grid;grid-template-columns:1.4fr 1fr;gap:14px;align-items:start}
.c{border-radius:var(--radius-xl);padding:16px}
.cand{display:flex;gap:12px;align-items:center;padding-bottom:12px;border-bottom:1px solid var(--divider);margin-bottom:6px}
.cand .ph2{width:52px;height:52px;border-radius:16px;background:var(--gold-tint);color:var(--gold-ink);display:grid;place-items:center;font:700 20px var(--font-sans)}
.cand b{display:block;font:700 16px var(--font-sans)}.cand small{color:var(--ink-muted);font-size:12px}
.r{display:flex;align-items:center;gap:10px;padding:9px 0;border-bottom:1px solid var(--divider);font-size:14px}.r .x{flex:1}.r small{display:block;font-size:11px;color:var(--ink-muted)}
.sc2{display:flex;gap:4px;direction:ltr}.sc2 button{width:34px;height:34px;border-radius:10px;border:1px solid var(--border);background:var(--surface-card);font:700 13px var(--font-sans);color:var(--ink)}
.sc2 button.on{background:var(--action);color:var(--on-action);border-color:var(--action)}
.tot{display:flex;align-items:baseline;gap:8px;margin-top:12px}.tot b{font:700 28px/34px var(--font-sans);font-variant-numeric:tabular-nums}.tot span{font-size:12px;color:var(--ink-muted)}
.rec{display:flex;gap:6px;margin-top:10px}.rec .op{flex:1;text-align:center;padding:10px 6px;border-radius:14px;border:1.5px solid var(--border);font-size:13px;background:var(--surface-card)}.rec .op.on{border-color:var(--action);background:color-mix(in oklab,var(--primary-tint) 55%,var(--surface-card))}
.jd{display:flex;align-items:center;gap:8px;padding:8px 0;border-bottom:1px solid var(--divider);font-size:13px}.jd:last-child{border:0}.jd .av{width:28px;height:28px;font-size:11px}.jd .bd{margin-inline-start:auto}
.hid{margin-top:10px;padding:10px;border-radius:12px;background:color-mix(in oklab,var(--ink) 4%,transparent);font-size:12px;color:var(--ink-muted);display:flex;gap:6px}.hid svg{width:15px;height:15px}
''', '<div class="stage"><div class="g"><div class="c glass">'
 '<div class="cand"><span class="ph2">آ</span><div><b>آسر محمد — #27</b><small>اختبار اكتشاف المواهب · كرة القدم · مواليد 2013</small></div><span class="bd gd" style="margin-inline-start:auto">المرشح 27 من 64</span></div>'
 + ''.join(f'<div class="r"><div class="x">{t}<small>1 ضعيف · 5 ممتاز</small></div><div class="sc2" role="radiogroup" aria-label="{t}">'
           + ''.join(f'<button role="radio" aria-checked="{"true" if s == v else "false"}" class="{"on" if s == v else ""}">{s}</button>' for s in range(1, 6)) + '</div></div>' for t, v in crit)
 + '<div class="tot"><b>21</b><span>من 25 · تقييمك</span></div>'
 '<div class="rec" role="radiogroup" aria-label="التوصية"><div class="op" role="radio" aria-checked="false">مش دلوقتي</div><div class="op" role="radio" aria-checked="false">متابعة</div><div class="op on" role="radio" aria-checked="true">ضم للأكاديمية</div></div>'
 '<div class="row" style="margin-top:12px;justify-content:flex-end"><button class="b g sm">حفظ كمسودة</button><button class="b p sm">إرسال التقييم</button></div></div>'
 '<div class="c glass"><div class="hd"><b>اللجنة</b><small class="end">2 من 3 خلصوا</small></div>'
 '<div class="jd"><span class="av g">ع</span>أ. عمر فتحي (انت)<span class="bd wr">بيقيّم</span></div>'
 '<div class="jd"><span class="av">س</span>أ. سامح نبيل<span class="bd ok">خلص</span></div>'
 '<div class="jd"><span class="av">ر</span>أ. رنا جمال<span class="bd ok">خلصت</span></div>'
 f'<div class="hid">{ic("eye-off")}تقييمات باقي اللجنة بتظهر بعد ما الكل يخلص، عشان كل واحد يقيّم لوحده.</div></div></div></div>'),
'''
# JudgingForm
نموذج عضو لجنة التحكيم في اختبارات اكتشاف المواهب (القسم 26 في النطاق)، ونفس الفكرة لتحكيم المسابقات.

- **المرشح:** صورة أو الحرف الأول، الاسم ورقم المرشح، الاختبار واللعبة وسنة الميلاد، وترتيبه في القايمة («27 من 64»).
- **المعايير** من الـ Scorecard الخاص باللعبة (إعداد): كل معيار صف بأزرار 1–5 (`Rating` بالأرقام)، مقاسها 34px (44 على التابلت).
- **المجموع** بيتحسب لوحده بخط `number`. **التوصية** كروت: مش دلوقتي / متابعة / ضم للأكاديمية.
- **اللجنة:** قايمة الأعضاء وحالة كل واحد. تقييمات الباقيين مخفية لحد ما الكل يخلص (تقييم مستقل)، وبعدها بيظهر المتوسط والفرق بين المحكّمين.
- «إرسال التقييم» بيقفل التقييم (`LockedState`)؛ التعديل بطلب لرئيس اللجنة.
- مصمم للتابلت في الملعب: «التالي» بيفتح المرشح اللي بعده، وبيشتغل أوفلاين (`OfflineState`).
''')

days = ['حد', 'اتنين', 'تلات', 'أربع', 'خميس']
PIC = {'سرعة': 'fit-speed', 'قوة': 'fit-strength', 'راحة نشطة': 'fit-endurance', 'مهارة': 'fit-skill', 'اختبار': 'stopwatch'}
plan = {0: ('سرعة', 'chart-1', 'تكرارات 30م × 8'), 1: ('قوة', 'chart-2', 'جيم — الجزء السفلي'), 2: ('راحة نشطة', 'chart-other', 'سباحة خفيفة 20 د'), 3: ('مهارة', 'chart-3', 'تحكم وتمرير'), 4: ('اختبار', 'gold', 'اختبار السرعة 30م')}
w('TrainingPlan', page(SP, 440, 'خطة التدريب الخاص للاعب: أسبوع، أهداف، والتزام', '''
.g{display:grid;grid-template-columns:1fr 210px;gap:14px;align-items:start}
.c{border-radius:var(--radius-xl);padding:16px}
.wk{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
.d{border-radius:16px;padding:10px;min-height:150px;display:flex;flex-direction:column;gap:6px;border:1px solid var(--glass-border);background:color-mix(in oklab,var(--surface-card) 60%,transparent);font-size:12px}
.d .dn{font:500 11px var(--font-sans);color:var(--ink-muted)}
.d .ty{font:700 13px var(--font-sans);padding:3px 8px;border-radius:8px;align-self:flex-start}
.d p{margin:0;color:var(--ink-muted);line-height:18px}
.d .ok{margin-top:auto;display:flex;gap:4px;align-items:center;color:var(--success);font-size:11px}.d .ok svg{width:14px;height:14px}
.d .no{margin-top:auto;font-size:11px;color:var(--ink-muted)}
.d.td{border-color:var(--primary);box-shadow:0 0 0 3px color-mix(in oklab,var(--focus) 22%,transparent)}
.gl{display:flex;flex-direction:column;gap:12px}
.gl .pl{display:flex;justify-content:space-between;font-size:13px;margin-bottom:6px}.gl .pl b{font-variant-numeric:tabular-nums}
.pb{height:8px;border-radius:8px;background:color-mix(in oklab,var(--ink) 8%,transparent);position:relative}.pb i{display:block;height:100%;border-radius:8px;background:var(--action)}
.pb em{position:absolute;top:-3px;width:2px;height:14px;background:var(--gold-ink)}
.cm{display:flex;align-items:baseline;gap:6px;margin-top:4px}.cm b{font:700 24px var(--font-sans);font-variant-numeric:tabular-nums}.cm span{font-size:12px;color:var(--ink-muted)}
''', '<div class="stage"><div class="g"><div class="c glass"><div class="hd"><b>خطة يوسف — الأسبوع 3 من 8</b><span class="end row"><span class="bd gd">منتخب U14</span><button class="b s sm">' + ic('edit') + 'تعديل</button></span></div><div class="wk">'
 + ''.join(f'<div class="d{" td" if k == 2 else ""}"><span class="dn">{days[k]}{" · النهارده" if k == 2 else ""}</span><span class="ty" style="background:color-mix(in oklab,var(--{c}) 18%,transparent);color:var(--ink);display:inline-flex;align-items:center;gap:4px">{ic(PIC[t], style="width:14px;height:14px")}{t}</span><p>{dsc}</p>'
           + (f'<span class="ok">{ic("check")}اتعمل</span>' if k < 2 else '<span class="no">لسه</span>') + '</div>' for k, (t, c, dsc) in plan.items())
 + '</div></div><div class="c glass"><div class="hd"><b>الأهداف</b></div><div class="gl">'
 '<div><div class="pl"><span style="display:inline-flex;align-items:center;gap:6px">' + ic('fit-speed', style='width:16px;height:16px;color:var(--primary)') + 'السرعة 30م</span><b>4.82 ← 4.60 ث</b></div><div class="pb"><i style="width:62%"></i><em style="inset-inline-start:100%"></em></div></div>'
 '<div><div class="pl"><span>الوثب العريض</span><b>2.10 ← 2.25 م</b></div><div class="pb"><i style="width:40%"></i></div></div>'
 '<div><span class="mu" style="font-size:12px">الالتزام بالخطة</span><div class="cm"><b>86%</b><span>12 من 14 حصة</span></div></div></div></div></div></div>'),
'''
# TrainingPlan
خطة التدريب الخاص للاعب (أو مجموعة) في برنامج المواهب والمنتخبات: أسابيع، أهداف قابلة للقياس، ومتابعة الالتزام.

- **الأسبوع:** عمود لكل يوم تدريب، فيه نوع الحصة كشارة بلون خفيف من `chart-*` (سرعة، قوة، مهارة، راحة نشطة) والاسم مكتوب، والتفاصيل، والحالة (اتعمل ✓ `success` / لسه). النهارده إطار `primary`.
- يوم الاختبار بلون `gold` ونتيجته بتتسجل من `QuickEntry` وبتروح لـ `PlayerProfile`.
- **الأهداف:** لكل هدف القيمة الحالية ← المستهدف، وشريط تقدم. **الالتزام:** نسبة بخط `number` + العدد.
- المدرب بيعمل الخطة من قالب وبيعدّلها بالسحب بين الأيام. اللاعب وولي الأمر بيشوفوها للقراية، واللاعب يعلّم «اتعمل» لو التدريب في البيت.
- الطالب اللي عليه قيد طبي (`SportsClearance`) بيظهر تنبيه على الأيام اللي فيها مجهود.
''')

meals = [('الفطار', '7:00', 'بيض مسلوق، عيش بلدي، خيار', 520, ''), ('سناك قبل التمرين', '10:30', 'موز + زبادي', 240, ''),
         ('الغدا', '2:00', 'فراخ مشوية، رز، سلطة', 780, ''), ('بعد التمرين', '5:30', 'لبن بالشوفان والفول السوداني', 410, 'peanut')]
w('NutritionPlan', page(SP, 460, 'برنامج التغذية مع تحذير الحساسية', '''
.c{border-radius:var(--radius-xl);padding:16px;max-width:640px}
.al{display:flex;gap:10px;align-items:center;padding:10px 12px;border-radius:14px;background:var(--flame-tint);color:var(--flame-ink);font-size:13px;margin-bottom:12px}.al b{font-weight:700}
.mc{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:12px}.mc div{border-radius:14px;padding:10px;background:color-mix(in oklab,var(--ink) 4%,transparent)}.mc span{display:block;font-size:11px;color:var(--ink-muted)}.mc b{font:700 18px var(--font-sans);font-variant-numeric:tabular-nums}
.ml{display:grid;grid-template-columns:52px 1fr auto;gap:12px;align-items:center;padding:10px 0;border-bottom:1px solid var(--divider);font-size:14px}.ml:last-child{border:0}
.ml .t{font-variant-numeric:tabular-nums;color:var(--ink-muted);font-size:12px;direction:ltr;text-align:center}
.ml b{display:block;font-weight:500}.ml small{color:var(--ink-muted);font-size:12px}
.ml .kc{font-size:12px;color:var(--ink-muted);font-variant-numeric:tabular-nums}
.ml.bad{background:color-mix(in oklab,var(--flame-tint) 50%,transparent);border-radius:12px;padding-inline:8px;border:1px solid color-mix(in oklab,var(--flame) 35%,transparent)}
.ml .w{display:flex;gap:4px;align-items:center;color:var(--flame-ink);font-size:12px;margin-top:2px}.ml .w svg{width:14px;height:14px}
''', '<div class="stage"><div class="c glass"><div class="hd"><b>برنامج التغذية — يوسف أحمد</b><small>أيام التمرين · أ. ندى (أخصائية تغذية)</small></div>'
 f'<div class="al" role="alert">{ic("alert")}<span><b>حساسية: فول سوداني</b> — من ملف العيادة. أي وجبة فيها المكوّن ده بتتعلّم.</span></div>'
 '<div class="mc"><div><span>السعرات</span><b>1,950</b></div><div><span>بروتين</span><b>110 جم</b></div><div><span>مية</span><b>2.5 لتر</b></div></div>'
 + ''.join(f'<div class="ml{" bad" if a else ""}"><span class="t">{t}</span><div><b>{n}</b><small>{d}</small>'
           + (f'<div class="w">{ic("warn")}فيها فول سوداني — بدّلها بلوز أو بذور</div>' if a else '') + f'</div><span class="kc">{k} سعر</span></div>'
           for n, t, d, k, a in meals)
 + '</div></div>'),
'''
# NutritionPlan
برنامج التغذية للاعب (من أخصائي التغذية أو المدرب)، مربوط بملف العيادة للحساسية.

- **تحذير الحساسية فوق دايمًا** لو الطالب عنده حساسية مسجلة في العيادة: شريط `flame-tint` بأيقونة والاسم bold، مكتوب مصدره («من ملف العيادة»). ده من الاستخدامات المسموحة للأحمر لأنه أمان.
- **الملخص:** السعرات، البروتين، المية في 3 خانات.
- **الوجبات:** الوقت (`ltr`)، الاسم، المكوّنات، السعرات. الوجبة اللي فيها مكوّن حساسية: إطار وخلفية `flame` خفيفة + سطر تحذير بالبديل. النظام بيرفض الحفظ لحد ما الأخصائي يأكد أو يبدّل.
- أيام التمرين وأيام الراحة والمباريات برامج منفصلة (تابات).
- ولي الأمر والطالب بيشوفوه للقراية، وممكن يتطبع على `PdfTemplate`.
- بيانات الحساسية بتيجي من العيادة من غير التشخيص (`ConfidentialField`).
''')

# ================================================================ Clinic
w('ClinicVisit', page(CL, 380, 'كارت زيارة العيادة: الشكوى، الإجراء، والخروج', '''
.g{display:grid;grid-template-columns:1.3fr 1fr;gap:14px;align-items:start}
.c{border-radius:var(--radius-xl);padding:16px}
.vt{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:10px 0}.vt div{border-radius:14px;padding:8px 10px;background:color-mix(in oklab,var(--ink) 4%,transparent)}.vt span{display:block;font-size:11px;color:var(--ink-muted)}.vt b{font:700 16px var(--font-sans);font-variant-numeric:tabular-nums}
.vt .hi{background:var(--warning-tint)}.vt .hi b{color:var(--warning)}
.kv{display:grid;grid-template-columns:90px 1fr;gap:6px 12px;font-size:13px;margin:0}.kv dt{color:var(--ink-muted)}.kv dd{margin:0}
.out{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}
.hs{font-size:13px}.hs .r{display:flex;gap:8px;align-items:center;padding:8px 0;border-bottom:1px solid var(--divider)}.hs .r:last-child{border:0}.hs .r .mu{font-size:12px;margin-inline-start:auto}
.nt{display:flex;gap:6px;align-items:center;font-size:12px;color:var(--ink-muted);margin-top:10px}.nt svg{width:15px;height:15px;color:var(--success)}
''', '<div class="stage"><div class="g"><div class="c glass"><div class="hd"><span class="av">ي</span><div><b>يوسف أحمد — 10/أ</b><br><small>دخل العيادة 10:05 ص من حصة العلوم</small></div><span class="end bd wr">في العيادة</span></div>'
 '<dl class="kv"><dt>الشكوى</dt><dd>صداع ودوخة بعد الفسحة</dd></dl>'
 '<div class="vt"><div class="hi"><span>الحرارة</span><b>37.9°</b></div><div><span>الضغط</span><b dir="ltr">110/70</b></div><div><span>النبض</span><b>92</b></div></div>'
 '<dl class="kv"><dt>الإجراء</dt><dd>راحة + مية + متابعة الحرارة كل 30 دقيقة</dd></dl>'
 '<div class="out" role="radiogroup" aria-label="الخروج"><span class="bd ok">رجع الفصل</span><span class="bd pr" style="outline:2px solid var(--primary)">ولي الأمر هيستلمه</span><span class="bd fl">تحويل للمستشفى</span></div>'
 f'<div class="nt">{ic("check")}اتبعت إشعار لولي الأمر 10:12 ص</div></div>'
 '<div class="c glass hs"><div class="hd"><b>زيارات الترم</b><small class="end">4 زيارات</small></div>'
 '<div class="r">صداع<span class="mu">2 ديسمبر</span></div><div class="r">إصابة خفيفة في التمرين<span class="mu">18 نوفمبر</span></div><div class="r">مغص<span class="mu">3 نوفمبر</span></div></div></div></div>'),
'''
# ClinicVisit
كارت زيارة العيادة: بتتعمل من الممرضة أو الطبيب، والملخص بيوصل ولي الأمر والمعلم المعني.

- **الهيدر:** الطالب والفصل، جه إمتى ومنين، وشارة الحالة: في العيادة `wr`، رجع الفصل `ok`، مع ولي الأمر `pr`، اتحوّل `fl`.
- **العلامات الحيوية:** خانات صغيرة بالأرقام، والقيمة برا الطبيعي خلفية `warning-tint` (أو `flame` لو خطر).
- **الشكوى والإجراء** كلام قصير؛ **التشخيص** في `ConfidentialField` (الطبيب والممرضة بس).
- **الخروج:** اختيار واحد (رجع الفصل / ولي الأمر هيستلمه / تحويل) وبيعمل الحاجة المناسبة: يحدّث الحضور («بعذر» لو خرج)، ويبعت إشعار، وممكن يعمل «موقوف عن الاختبارات» (`StudentFlags`).
- **ولي الأمر بيشوف:** الوقت، الشكوى، الإجراء، الخروج — من غير التشخيص إلا لو الطبيب سمح.
- جنب الكارت: آخر زيارات الطالب عشان التكرار يبان.
''')

w('SportsClearance', page(CL, 330, 'تصريح ممارسة الرياضة وصلاحيته', '''
.g{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.c{border-radius:var(--radius-xl);padding:16px;text-align:center}
.ic2{width:52px;height:52px;border-radius:16px;display:inline-grid;place-items:center;margin-bottom:8px}.ic2 svg{width:26px;height:26px}
.c b{display:block;font:700 15px/22px var(--font-sans)}.c p{margin:4px 0 10px;font-size:12px;color:var(--ink-muted);line-height:18px}
.vl{font-size:12px;display:flex;justify-content:space-between;margin-bottom:6px}.vl b{display:inline;font:500 12px var(--font-sans)}
.pb{height:6px;border-radius:6px;background:color-mix(in oklab,var(--ink) 8%,transparent)}.pb i{display:block;height:100%;border-radius:6px}
''', '<div class="stage"><div class="g">'
 f'<div class="c glass"><span class="ic2" style="background:var(--success-tint);color:var(--success)">{ic("shield-check")}</span><b>لائق لكل الأنشطة</b><p>د. رانيا — كشف 1 سبتمبر</p><div class="vl"><span>صالح لحد</span><b>31 أغسطس 2027</b></div><div class="pb"><i style="width:25%;background:var(--success)"></i></div></div>'
 f'<div class="c glass"><span class="ic2" style="background:var(--warning-tint);color:var(--warning)">{ic("hourglass")}</span><b>بينتهي خلال 9 أيام</b><p>محتاج كشف تجديد قبل بطولة 12 ديسمبر</p><div class="vl"><span>صالح لحد</span><b>12 ديسمبر 2026</b></div><div class="pb"><i style="width:94%;background:var(--warning)"></i></div><button class="b s sm" style="margin-top:12px">حجز كشف</button></div>'
 f'<div class="c glass"><span class="ic2" style="background:var(--flame-tint);color:var(--flame-ink)">{ic("x")}</span><b>مش مسموح — مؤقتًا</b><p>إصابة في الركبة. ممنوع الجري والاحتكاك، مسموح السباحة الخفيفة.</p><div class="vl"><span>لحد</span><b>20 ديسمبر 2026</b></div><span class="bd fl">ممنوع من التشكيلة</span></div>'
 '</div></div>'),
'''
# SportsClearance
تصريح العيادة لممارسة الرياضة: هل الطالب لائق، وصالح لحد إمتى، وإيه الممنوع.

- **3 حالات:** لائق `success` (درع ✓)، قرّب ينتهي (أقل من 14 يوم) `warning` (ساعة رملية) مع «حجز كشف»، ومش مسموح `flame` (X) بالسبب والمدة.
- **الصلاحية:** التاريخ + شريط بيوضح فاضل قد إيه.
- **قيود جزئية:** «ممنوع الجري والاحتكاك، مسموح السباحة الخفيفة» بالكلام، من غير التشخيص.
- التصريح بيأثر تلقائي: الطالب «مش مسموح» أو منتهي التصريح مش بيتحط في `MatchCard` ولا التشكيلة، وبيظهر تحذير في `TrainingPlan` و`QuickEntry`.
- بيظهر في `PlayerProfile` وملف الطالب، وتنبيه للمدرب وولي الأمر قبل الانتهاء بأسبوعين.
''')

w('StudentFlags', page(CL, 300, 'علامات على الطالب: موقوف عن الاختبارات، حساسية، ترتيبات خاصة', '''
.c{border-radius:var(--radius-xl);padding:16px;max-width:640px}
.who{display:flex;align-items:center;gap:12px;padding-bottom:12px;border-bottom:1px solid var(--divider);margin-bottom:12px}
.who .ph2{position:relative}.who .ph2 .av{width:52px;height:52px;font-size:18px}
.who .ph2 i{position:absolute;bottom:-2px;inset-inline-end:-2px;width:20px;height:20px;border-radius:50%;background:var(--flame);color:var(--on-flame);display:grid;place-items:center;box-shadow:0 0 0 2px var(--surface-card)}.who .ph2 i svg{width:12px;height:12px;stroke-width:2.4}
.who b{display:block;font:700 16px var(--font-sans)}.who small{color:var(--ink-muted);font-size:12px}
.fl3{display:flex;flex-wrap:wrap;gap:8px}
.f{display:inline-flex;align-items:center;gap:6px;height:30px;padding:0 12px;border-radius:999px;font:500 12px var(--font-sans);border:1px solid color-mix(in oklab,currentColor 25%,transparent)}.f svg{width:15px;height:15px}
.f.st{background:var(--flame-tint);color:var(--flame-ink)}.f.md{background:var(--warning-tint);color:var(--warning)}.f.ac2{background:var(--primary-tint);color:var(--primary)}.f.gd2{background:var(--gold-tint);color:var(--gold-ink)}
.dt{margin-top:12px;padding:12px;border-radius:14px;background:var(--flame-tint);font-size:13px;line-height:20px}.dt b{color:var(--flame-ink)}
.row2{display:flex;align-items:center;gap:8px;margin-top:12px;font-size:13px}.row2 .av{width:28px;height:28px;font-size:11px}
''', '<div class="stage"><div class="c glass"><div class="who"><span class="ph2"><span class="av">ز</span><i>' + ic('x') + '</i></span><div><b>زياد سامي — 10/أ</b><small>2026-0219</small></div></div>'
 '<div class="fl3">'
 f'<span class="f st">{ic("stethoscope")}موقوف عن الاختبارات</span><span class="f md">{ic("alert")}حساسية: فول سوداني</span>'
 f'<span class="f ac2">{ic("clock")}وقت إضافي 25%</span><span class="f gd2">{ic("trophy")}منتخب U14</span></div>'
 '<div class="dt"><b>موقوف عن الاختبارات</b> من 3 لـ 10 ديسمبر بقرار العيادة (د. رانيا). الاختبارات في الفترة دي ليها ميعاد بديل، والغياب بيتسجل «موقوف» مش «غائب».</div>'
 '<div class="row2"><span class="mu" style="font-size:12px">في الجداول:</span><span class="av">ز</span>زياد سامي<span class="f st" style="height:22px;padding:0 8px">' + ic('stethoscope') + 'موقوف</span></div></div></div>'),
'''
# StudentFlags
علامات قصيرة بتظهر على الطالب في كل مكان (الملف، الجداول، الحضور، اللجان، التشكيلة) عشان محدش يفوّتها.

- **الأنواع وألوانها:** موقوف عن الاختبارات أو الأنشطة `flame` (من العيادة أو الانضباط)، صحي مهم (حساسية، ربو) `warning`، ترتيبات خاصة (وقت إضافي، مكان قريب) `primary`، تميّز (منتخب، متفوق) `gold`.
- **الشكل:** pill بأيقونة + الكلام كامل. في الجداول نسخة صغيرة 22px جنب الاسم، وعلى الصورة نقطة `flame` لو فيه منع.
- الضغط بيفتح التفاصيل: مين قرر، الفترة، والأثر على النظام («الغياب بيتسجل موقوف»).
- **بتأثر في النظام:** «موقوف عن الاختبارات» بيغيّر الحالة في `AttendanceSheet`، وبيطلّعه من `ExamSeating` لميعاد بديل، وبيمنعه في `QuickEntry` و`MatchCard`.
- كل علامة ليها تاريخ انتهاء وبتختفي لوحدها. الأسباب الطبية مش ظاهرة (`ConfidentialField`)؛ العلامة بتقول الأثر بس.
''')

# ================================================================ Bus & Library
stops = [('المدرسة', '6:30', 'done', ''), ('شارع التسعين', '6:42', 'done', '3 ركبوا'), ('النرجس 2', '6:52', 'cur', 'يوسف'), ('بيت الوطن', '7:05', '', 'مريم + 2'), ('المدرسة', '7:30', '', '')]
kids = [('يوسف أحمد', 'on', '6:52'), ('مريم سامح', 'wait', ''), ('عمر خالد', 'off', 'غايب النهارده')]
w('BusRoute', page(BL, 460, 'خط الباص بالمحطات، و«ركب / نزل» لكل طالب', '''
.g{display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:start}
.c{border-radius:var(--radius-xl);padding:16px}
ol{list-style:none;margin:0;padding:0}
.s{display:flex;gap:12px;position:relative;padding-bottom:16px}
.s::before{content:"";position:absolute;top:24px;bottom:0;inset-inline-start:11px;width:3px;border-radius:3px;background:var(--border)}.s:last-child::before{display:none}
.s.done::before{background:var(--action)}
.dt{width:24px;height:24px;border-radius:50%;flex:none;display:grid;place-items:center;background:var(--surface-card);border:2px solid var(--border-strong);position:relative;z-index:1}
.done .dt{background:var(--action);border-color:var(--action)}
.cur .dt{border-color:var(--action);background:var(--surface-card)}.cur .dt svg{width:14px;height:14px;color:var(--primary)}
.s b{display:block;font:500 14px/20px var(--font-sans)}.s small{font-size:12px;color:var(--ink-muted)}.s .tm{margin-inline-start:auto;font-variant-numeric:tabular-nums;font-size:13px;color:var(--ink-muted)}
.cur b{color:var(--primary)}
.eta{display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:14px;background:var(--primary-tint);color:var(--primary);font-size:13px;margin-bottom:12px}.eta b{font:700 18px var(--font-sans)}
.k{display:flex;align-items:center;gap:10px;padding:10px 0;border-bottom:1px solid var(--divider);font-size:14px}.k:last-child{border:0}.k .x{flex:1}.k small{display:block;font-size:12px;color:var(--ink-muted)}
.tg{display:flex;padding:3px;border-radius:12px;background:color-mix(in oklab,var(--ink) 5%,transparent)}
.tg button{height:36px;padding:0 12px;border:0;border-radius:9px;background:transparent;font:500 13px var(--font-sans);color:var(--ink-muted)}
.tg button.on{background:var(--success-tint);color:var(--success)}.tg button.on2{background:var(--primary-tint);color:var(--primary)}
''', '<div class="stage"><div class="g"><div class="c glass"><div class="hd"><b>خط 4 — رحلة الصبح</b><span class="end bd ok">ماشي</span></div>'
 f'<div class="eta">{ic("bus")}<span>هيوصل محطة <b>بيت الوطن</b> بعد 9 دقايق</span></div><ol>'
 + ''.join(f'<li class="s {c}"><span class="dt">{ic("bus") if c == "cur" else ""}</span><div><b>{n}</b><small>{d}</small></div><span class="tm">{t}</span></li>' for n, t, c, d in stops)
 + '</ol></div><div class="c glass"><div class="hd"><b>المشرفة: الطلاب</b><small class="end">14 من 18 في الباص</small></div>'
 + ''.join(f'<div class="k"><span class="av">{n[0]}</span><div class="x">{n}<small>{t or "محطة بيت الوطن"}</small></div>'
           + ('<span class="bd mu">غايب</span>' if s == 'off' else f'<div class="tg" role="radiogroup" aria-label="{n}"><button class="{"on" if s == "on" else ""}" role="radio" aria-checked="{"true" if s == "on" else "false"}">ركب</button><button role="radio" aria-checked="false">نزل</button></div>')
           + '</div>' for n, s, t in kids)
 + '</div></div></div>'),
'''
# BusRoute
خط الباص بمحطاته، ومتابعة «ركب / نزل» لكل طالب. نسخة للمشرفة (إدخال) ونسخة لولي الأمر (متابعة).

- **المحطات:** خط عمودي، المحطات اللي عدّت دواير `action` والخط بينها `action`، المحطة الحالية فيها أيقونة الباص، والجاية رمادي. جنب كل محطة الوقت المتوقع وعدد اللي بيركبوا.
- **ولي الأمر:** كارت `primary-tint` «هيوصل محطتك بعد 9 دقايق»، وإشعار لما ابنه يركب ولما ينزل. الموقع اللحظي للباص بس وقت الرحلة.
- **المشرفة:** صف لكل طالب بزرارين ركب `success` / نزل `primary`، والوقت بيتسجل لوحده. الطالب الغايب (من الحضور أو الإذن) بيظهر «غايب» ومش مطلوب.
- **تنبيه:** طالب ماركبش في محطته، أو الباص اتأخر أكتر من 10 دقايق: إشعار للإدارة وولي الأمر.
- بيشتغل أوفلاين للمشرفة (`OfflineState`). رحلة الصبح والرجوع منفصلين.
''')

w('BookCard', page(BL, 330, 'كارت الكتاب بالباركود: متاح، معار، ميعاد الرجوع', '''
.g{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
.b2{border-radius:var(--radius-xl);padding:14px;display:grid;grid-template-columns:84px 1fr;gap:14px}
.cv{width:84px;height:120px;border-radius:8px 12px 12px 8px;display:flex;flex-direction:column;justify-content:flex-end;padding:8px;font:700 11px/14px var(--font-sans);color:var(--surface-card);box-shadow:inset 4px 0 0 rgba(0,0,0,.15),var(--shadow-card)}
.b2 b{display:block;font:700 15px/22px var(--font-sans)}.b2 small{display:block;color:var(--ink-muted);font-size:12px}
.meta{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}
.bc{display:flex;align-items:center;gap:8px;margin-top:6px;font-size:11px;color:var(--ink-muted)}
.bars{display:flex;gap:1px;height:26px;align-items:stretch;color:var(--ink)}.bars i{background:currentColor}
.bc code{font:500 11px var(--font-sans);direction:ltr}
.who{display:flex;align-items:center;gap:8px;font-size:12px;margin-top:8px}.who .av{width:24px;height:24px;font-size:10px}
''', '<div class="stage"><div class="g">'
 + ''.join(
     f'<div class="b2 glass"><div class="cv" style="background:var(--{c})">{t}</div><div><b>{t}</b><small>{a}</small><div class="meta">{bd}</div>'
     '<div class="bc"><span class="bars" aria-hidden="true">' + ''.join(f'<i style="width:{w_}px"></i>' for w_ in [2, 1, 1, 3, 1, 2, 1, 1, 2, 3, 1, 1, 2, 1, 3, 1, 2]) + f'</span><code>{code}</code></div>{extra}</div></div>'
     for t, a, c, bd, code, extra in [
         ('مغامرات في الفضاء', 'أحمد خالد توفيق · خيال علمي', 'chart-1', '<span class="bd ok">متاح 2 من 3</span><span class="bd mu">رف C-14</span>', 'LIB-004812', ''),
         ('علوم الصف العاشر', 'وزارة التربية والتعليم · مرجع', 'chart-3', '<span class="bd fl">متأخر 3 أيام</span>', 'LIB-001207',
          '<div class="who"><span class="av">م</span>مريم سامح · كان المفروض يرجع 30 نوفمبر</div>')])
 + '</div></div>'),
'''
# BookCard
كارت الكتاب في المكتبة: البحث، الإعارة، والإرجاع بالباركود.

- **الغلاف:** صورة الغلاف، ولو مفيش: مستطيل بلون التصنيف من `chart-*` والعنوان عليه.
- **البيانات:** العنوان، المؤلف والتصنيف، والحالة: متاح (عدد النسخ) `ok`، معار `pr` بميعاد الرجوع، متأخر `fl` بعدد الأيام، محجوز `gd`. والمكان على الرف.
- **الباركود:** رقم النسخة `dir="ltr"` تحته؛ أمين المكتبة بيمسحه بالكاميرا أو قارئ باركود للإعارة والإرجاع في خطوة واحدة.
- **المعار:** مين معاه وإمتى المفروض يرجع. المتأخر بيبعت تذكير لولي الأمر، والغرامة (لو المدرسة مفعّلاها) بتتضاف للفاتورة.
- الطالب يقدر يحجز كتاب معار من البوابة ويتبلّغ لما يرجع.
''')

# ================================================================ HR
w('ContractAlerts', page(HR, 400, 'تنبيهات العقود وفترة الاختبار', '''
.c{border-radius:var(--radius-xl);padding:14px 16px;max-width:680px}
.sm2{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:12px}.sm2 div{border-radius:14px;padding:10px}.sm2 span{display:block;font-size:11px;color:var(--ink-muted)}.sm2 b{font:700 22px var(--font-sans);font-variant-numeric:tabular-nums}
.r{display:grid;grid-template-columns:auto 1fr auto auto;gap:12px;align-items:center;padding:10px 0;border-bottom:1px solid var(--divider);font-size:14px}.r:last-child{border:0}
.r small{display:block;font-size:12px;color:var(--ink-muted)}
.cd{text-align:center;min-width:58px;padding:4px 6px;border-radius:12px}.cd b{display:block;font:700 18px/22px var(--font-sans);font-variant-numeric:tabular-nums}.cd span{font-size:10px}
.cd.fl{background:var(--flame-tint);color:var(--flame-ink)}.cd.wr{background:var(--warning-tint);color:var(--warning)}.cd.pr{background:var(--primary-tint);color:var(--primary)}
''', '<div class="stage"><div class="c glass"><div class="hd"><b>العقود والتجربة — الشهر ده</b><span class="end"><button class="b s sm">' + ic('filter') + 'فلترة</button></span></div>'
 '<div class="sm2"><div style="background:var(--flame-tint)"><span>عقود بتنتهي خلال 30 يوم</span><b style="color:var(--flame-ink)">3</b></div><div style="background:var(--warning-tint)"><span>فترة تجربة بتخلص</span><b style="color:var(--warning)">2</b></div><div style="background:var(--primary-tint)"><span>مستندات ناقصة</span><b style="color:var(--primary)">4</b></div></div>'
 + ''.join(f'<div class="r"><span class="av">{n[3] if n.startswith("أ.") else n[0]}</span><div>{n}<small>{d}</small></div><span class="cd {k}"><b>{dd}</b><span>يوم</span></span><button class="b {"p" if j == 0 else "s"} sm">{a}</button></div>'
           for j, (n, d, dd, k, a) in enumerate([
               ('أ. سمير عادل', 'معلم عربي · العقد بينتهي 10 ديسمبر', 7, 'fl', 'تجديد'),
               ('أ. دينا فؤاد', 'معلمة فنون · فترة التجربة بتخلص 15 ديسمبر', 12, 'wr', 'تقييم التجربة'),
               ('أ. أمير حسن', 'معلم حاسب · العقد بينتهي 31 ديسمبر', 28, 'fl', 'تجديد'),
               ('أ. رنا جمال', 'مدربة سباحة · الشهادة الصحية ناقصة', 0, 'pr', 'طلب المستند')]))
 + '</div></div>'),
'''
# ContractAlerts
تنبيهات الموارد البشرية: العقود اللي بتنتهي، فترة التجربة اللي بتخلص، والمستندات الناقصة أو المنتهية (فيش، شهادة صحية، تصريح عمل).

- **ملخص فوق:** 3 خانات بالعدد، لون كل نوع: عقد بينتهي `flame` (لأنه محتاج قرار)، تجربة `warning`، مستندات `primary`.
- **الصف:** الموظف، الوظيفة والحدث والتاريخ، **عدّاد الأيام** في مربع ملون (كبير وواضح)، وإجراء واحد (تجديد، تقييم التجربة، طلب المستند). أقرب حاجة فوق، وأول صف بس زراره أساسي.
- **المواعيد:** تنبيه قبل 60 و30 و7 أيام للعقود، وقبل 14 يوم للتجربة (إعداد المدرسة)، بإشعار لمسؤول الـ HR والمدير المباشر.
- «تقييم التجربة» بيفتح فورم تقييم (`Rating`) ثم قرار (تثبيت / تمديد / إنهاء) بـ `ApprovalRequest`.
- نفس التنبيهات بتظهر كـ KPI في لوحة الـ HR، والتوظيف نفسه في `KanbanBoard`.
''')

# ================================================================ General
cal = calendar.Calendar(firstweekday=5)
weeks = cal.monthdayscalendar(2026, 12)
EV = {3: [('pr', 'اجتماع أولياء الأمور')], 10: [('gd', 'بطولة U14')], 14: [('wr', 'إجازة م. سامح')], 15: [('wr', 'إجازة م. سامح')], 16: [('wr', 'إجازة م. سامح')],
      20: [('fl', 'امتحان رياضيات')], 21: [('fl', 'امتحان علوم'), ('pr', 'رحلة')], 25: [('ok', 'إجازة رسمية')], 31: [('ok', 'آخر يوم ترم')]}
cells = ''
for wk in weeks:
    for k, d in enumerate(wk):
        if d == 0:
            cells += '<div class="d o"></div>'; continue
        evs = ''.join(f'<span class="e {t}">{n}</span>' for t, n in EV.get(d, []))
        cells += f'<div class="d{" we" if k in (0, 6) else ""}{" td" if d == 3 else ""}"><span class="n">{d}</span>{evs}</div>'
w('Calendar', page(GN, 560, 'تقويم شهري وأسبوعي: إجازات، امتحانات، أحداث', '''
.c{border-radius:var(--radius-xl);padding:14px 16px}
.tl{display:flex;align-items:center;gap:8px;margin-bottom:10px}.tl b{font:700 16px var(--font-sans)}
.seg{display:flex;padding:3px;border-radius:12px;background:color-mix(in oklab,var(--ink) 5%,transparent);margin-inline-start:auto}.seg button{height:30px;padding:0 12px;border:0;border-radius:9px;background:transparent;font:500 12px var(--font-sans);color:var(--ink-muted)}.seg .on{background:var(--surface-card);color:var(--ink);box-shadow:var(--shadow-card)}
.dw,.gr{display:grid;grid-template-columns:repeat(7,1fr)}.dw span{font-size:11px;color:var(--ink-muted);padding:4px 6px}
.gr{gap:4px}
.d{min-height:66px;border-radius:12px;padding:4px 5px;display:flex;flex-direction:column;gap:2px;background:color-mix(in oklab,var(--surface-card) 55%,transparent);border:1px solid var(--glass-border)}
.d.o{background:transparent;border-color:transparent}.d.we{background:color-mix(in oklab,var(--ink) 3%,transparent)}.d.we .n{color:var(--ink-muted)}
.d .n{font:500 12px var(--font-sans);font-variant-numeric:tabular-nums}
.d.td .n{width:22px;height:22px;border-radius:50%;background:var(--action);color:var(--on-action);display:grid;place-items:center}
.e{font:500 10px/15px var(--font-sans);padding:0 5px;border-radius:5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;border-inline-start:2px solid currentColor}
.e.pr{background:var(--primary-tint);color:var(--primary)}.e.gd{background:var(--gold-tint);color:var(--gold-ink)}.e.wr{background:var(--warning-tint);color:var(--warning)}.e.fl{background:var(--flame-tint);color:var(--flame-ink)}.e.ok{background:var(--success-tint);color:var(--success)}
.lg{display:flex;gap:12px;flex-wrap:wrap;font-size:11px;color:var(--ink-muted);margin-top:10px}.lg i{display:inline-block;width:8px;height:8px;border-radius:2px;margin-inline-end:4px}
''', '<div class="stage"><div class="c glass"><div class="tl">'
 f'<button class="b g sm ic" aria-label="الشهر اللي فات">{ic("chev-start")}</button><b>ديسمبر 2026</b><button class="b g sm ic" aria-label="الشهر الجاي">{ic("chev-end")}</button><button class="b s sm">النهارده</button>'
 '<div class="seg" role="tablist"><button role="tab">يوم</button><button role="tab">أسبوع</button><button class="on" role="tab" aria-selected="true">شهر</button><button role="tab">قايمة</button></div></div>'
 '<div class="dw">' + ''.join(f'<span>{d}</span>' for d in ['السبت', 'الأحد', 'الاتنين', 'التلات', 'الأربع', 'الخميس', 'الجمعة']) + f'</div><div class="gr">{cells}</div>'
 '<div class="lg">' + ''.join(f'<span><i style="background:var(--{c})"></i>{t}</span>' for c, t in [('flame', 'امتحانات'), ('success', 'إجازات رسمية'), ('warning', 'إجازات الموظفين'), ('gold', 'رياضة'), ('primary', 'أحداث')]) + '</div></div></div>'),
'''
# Calendar
تقويم المدرسة: شهري (الافتراضي)، أسبوعي، يوم، وقايمة. بيجمع الإجازات والامتحانات والأحداث والرحلات والبطولات حسب دور المستخدم.

- **الشبكة:** الأسبوع بيبدأ حسب المدرسة (السبت)، والويك إند خلفية أخف ورقم `ink-muted`. النهارده دايرة `action`.
- **الحدث:** شريط صغير بخلفية `-tint` وخط في البداية بلون النوع: امتحانات `flame`، إجازات رسمية `success`، إجازات الموظفين `warning`، رياضة `gold`، أحداث وأخرى `primary`. الاسم مكتوب، والمفتاح تحت.
- أكتر من حدثين في اليوم: «+3» بيفتح `Popover` باليوم كامل. الحدث الممتد أيام بيتكرر في كل يوم (أو شريط واحد في العرض الأسبوعي).
- **الأسبوعي:** أعمدة أيام وصفوف حصص أو ساعات، للمعلم (حصصه + أحداثه) وللمرافق.
- الضغط على حدث بيفتح تفاصيله، واللي عنده صلاحية يضيف حدث من «+» أو بالضغط على يوم فاضي.
- **ولي الأمر:** عرض «قايمة» على الموبايل بالأحداث الجاية لأبنائه، وتصدير للتقويم الشخصي (iCal).
''')

w('IdCard', page(GN, 380, 'كارت الطالب CR80 للطباعة، والنسخة الرقمية', '''
.g{display:grid;grid-template-columns:1fr 1fr;gap:20px;align-items:center}
.cr{aspect-ratio:85.6/54;border-radius:12px;overflow:hidden;position:relative;background:var(--surface-card);box-shadow:var(--shadow-float);display:grid;grid-template-columns:1fr 92px;color:var(--ink)}
.cr .bn{position:absolute;inset-inline:0;top:0;height:34px;background:var(--surface-sidebar);color:var(--ink-sidebar);display:flex;align-items:center;gap:8px;padding:0 10px;font:700 11px var(--font-sans)}
.cr .bn img{width:24px;height:24px;object-fit:contain;background:var(--surface-card);border-radius:6px;padding:1px}
.cr .bn span{margin-inline-start:auto;font:500 9px var(--font-sans);color:var(--gold)}
.cr .inf{padding:42px 12px 10px;font-size:10px;line-height:15px}.cr .inf b{display:block;font:700 13px/18px var(--font-sans)}.cr .inf .k{color:var(--ink-muted)}
.cr .ph2{margin:42px 10px 0 0;margin-inline:0 10px;width:82px;height:96px;border-radius:10px;background:var(--gold-tint);color:var(--gold-ink);display:grid;place-items:center;font:700 26px var(--font-sans)}
.cr .qrw{position:absolute;bottom:8px;inset-inline-end:10px;color:var(--ink)}
.cr .ln{position:absolute;bottom:0;inset-inline:0;height:5px;background:var(--gold)}
.ph{border-radius:30px;border:1px solid var(--glass-border);padding:16px;background:var(--surface-page);text-align:center}
.dc{border-radius:22px;padding:16px;background:var(--surface-sidebar);color:var(--ink-sidebar);position:relative;overflow:hidden}
.dc::after{content:"";position:absolute;width:160px;height:160px;border-radius:50%;background:var(--gold);opacity:.15;top:-60px;inset-inline-end:-50px}
.dc .av{width:64px;height:64px;font-size:22px;margin:0 auto 8px;background:var(--gold);color:var(--on-gold)}
.dc b{display:block;font:700 17px var(--font-sans)}.dc small{color:var(--ink-sidebar-muted);font-size:12px}
.dc .qb{background:var(--surface-card);color:var(--ink);border-radius:16px;padding:10px;margin:12px auto 6px;width:150px}
.dc .ex{font-size:11px;color:var(--ink-sidebar-muted)}
''', '<div class="stage"><div class="g"><div><div class="cr" role="img" aria-label="كارت الطالب للطباعة">'
 f'<div class="bn"><img src="{CREST}" alt="">مدارس أوليمبيك الدولية<span>2026/2027</span></div>'
 '<div class="inf"><b>يوسف أحمد محمد</b><span class="k">الصف:</span> العاشر — 10/أ<br><span class="k">الكود:</span> <span dir="ltr">2026-0412</span><br><span class="k">فصيلة الدم:</span> O+<br><span class="k">طوارئ:</span> <span dir="ltr">0100 111 2233</span></div>'
 f'<div class="ph2">ي</div><span class="qrw">{qr(41, size=40)}</span><span class="ln"></span></div>'
 '<p class="mu" style="font-size:12px;text-align:center;margin:10px 0 0">CR80 · 85.6 × 54 مم · الوش</p></div>'
 f'<div class="ph"><div class="dc"><span class="av">ي</span><b>يوسف أحمد محمد</b><small>10/أ · <span dir="ltr">2026-0412</span></small><div class="qb">{qr(43, size=130)}</div><div class="ex">الكود بيتغير كل 30 ثانية · صالح 2026/2027</div></div>'
 f'<button class="b s" style="margin-top:12px;width:100%">{ic("sun")}رفع إضاءة الشاشة</button></div></div></div>'),
'''
# IdCard
كارت الطالب (والموظف): المطبوع بمقاس CR80 والنسخة الرقمية في التطبيق. بيستخدم للحضور (`QrScan`)، والمكتبة، والباص، والبوابة.

- **المطبوع (85.6 × 54 مم):** شريط كحلي فوق فيه الشعار واسم المدرسة والسنة بـ `gold`، الاسم bold، الصف والكود، فصيلة الدم ورقم الطوارئ (حسب إعداد المدرسة)، الصورة في مربع، QR في الركن، وخط `gold` تحت. الضهر: تعليمات «لو لقيت الكارت» وتليفون المدرسة.
- بيتطبع بقيم الوضع الفاتح على `PdfTemplate` (صفحة A4 فيها 10 كروت أو طابعة كروت)، بهوامش أمان 3 مم.
- **الرقمي:** كارت كحلي في التطبيق بالصورة والاسم وQR كبير على خلفية بيضا (عشان يتقري في الوضع الغامق)، والكود بيتغير كل 30 ثانية عشان مايتصوّرش ويتستخدم. زرار رفع الإضاءة.
- مفيش رقم قومي ولا عنوان على الكارت.
- الكارت المفقود بيتلغي من النظام والـ QR القديم بيترفض.
''')

albums = [('يوم الرياضة', 'chart-1', 48, ''), ('رحلة الأقصر', 'chart-2', 120, ''), ('حفل التخرج', 'chart-3', 86, 'warn')]
w('PhotoAlbum', page(GN, 430, 'ألبوم صور مع تحذير موافقة النشر', '''
.g{display:grid;grid-template-columns:1.4fr 1fr;gap:14px;align-items:start}
.c{border-radius:var(--radius-xl);padding:14px}
.gr{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}
.p{aspect-ratio:1;border-radius:12px;position:relative;overflow:hidden}
.p::after{content:"";position:absolute;inset:0;background:radial-gradient(circle at 30% 35%,color-mix(in oklab,var(--surface-card) 40%,transparent) 0 14%,transparent 15%),radial-gradient(circle at 65% 45%,color-mix(in oklab,var(--surface-card) 35%,transparent) 0 12%,transparent 13%)}
.p.bl{filter:blur(0)}.p.bl::before{content:"";position:absolute;inset:0;z-index:1;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
.p .w{position:absolute;z-index:2;inset-block-start:6px;inset-inline-start:6px;width:24px;height:24px;border-radius:50%;background:var(--flame);color:var(--on-flame);display:grid;place-items:center}.p .w svg{width:14px;height:14px}
.wb{display:flex;gap:10px;align-items:flex-start;padding:10px 12px;border-radius:14px;background:var(--warning-tint);font-size:13px;margin-bottom:10px;line-height:20px}.wb svg{color:var(--warning);flex:none;margin-top:2px}.wb b{font-weight:700}
.al{display:flex;gap:10px;align-items:center;padding:8px;border-radius:16px;margin-bottom:8px}
.al .th{width:56px;height:56px;border-radius:12px;flex:none}
.al b{display:block;font:500 14px var(--font-sans)}.al small{color:var(--ink-muted);font-size:12px}
.al .bd{margin-inline-start:auto}
''', '<div class="stage"><div class="g"><div class="c glass"><div class="hd"><b>حفل التخرج 2026</b><small>86 صورة</small><span class="end row"><button class="b s sm">' + ic('upload') + 'رفع صور</button><button class="b p sm" disabled>نشر</button></span></div>'
 f'<div class="wb" role="alert">{ic("warn")}<span><b>3 صور فيها طلاب من غير موافقة نشر.</b> اتعلّمت ومتغبّشة؛ شيلها أو غبّش الوش قبل النشر.</span></div>'
 '<div class="gr">' + ''.join(
     f'<div class="p{" bl" if k in (2, 5, 9) else ""}" style="background:linear-gradient(135deg,var(--{["chart-1", "chart-3", "chart-2", "chart-other"][k % 4]}),color-mix(in oklab,var(--{["chart-1", "chart-3", "chart-2", "chart-other"][k % 4]}) 40%,var(--surface-card)))">'
     + (f'<span class="w" aria-label="طالب من غير موافقة نشر">{ic("eye-off")}</span>' if k in (2, 5, 9) else '') + '</div>' for k in range(12)) + '</div></div>'
 '<div class="c glass"><div class="hd"><b>الألبومات</b></div>'
 + ''.join(f'<div class="al"><span class="th" style="background:linear-gradient(135deg,var(--{c}),color-mix(in oklab,var(--{c}) 40%,var(--surface-card)))"></span><div><b>{n}</b><small>{cnt} صورة</small></div>'
           + ('<span class="bd wr">محتاج مراجعة</span>' if f else '<span class="bd ok">منشور</span>') + '</div>' for n, c, cnt, f in albums)
 + '</div></div></div>'),
'''
# PhotoAlbum
ألبومات صور الأنشطة والرحلات والحفلات، للنشر في البوابات (والموقع العام لاحقًا).

- **الشبكة:** مربعات بحواف 12px، والضغط بيفتح العارض (شاشة كاملة، أسهم بتتقلب مع الاتجاه، Esc).
- **موافقة النشر:** أي صورة فيها طالب ولي أمره ماوافقش على النشر (`ConsentForm`) بتتعلّم بنقطة `flame` وبتتغبّش تلقائي، وشريط `warning` فوق بالعدد والحل. «نشر» معطل لحد ما تتشال أو الوش يتغبّش.
- التعرف على الطلاب في الصور بيتعمل بالتاجات اليدوي (أو تلقائي لو المدرسة فعّلته وفيه موافقة).
- **الجمهور:** أولياء أمور الفصل أو الصف أو المدرسة كلها (زي `AnnouncementComposer`). الموقع العام محتاج موافقة نشر صريحة للعام.
- ولي الأمر بيقدر يحمّل صور ابنه بس.
- حالات الألبوم: مسودة، محتاج مراجعة `wr`، منشور `ok`.
''')

w('Avatar', page(GN, 260, 'صورة المستخدم، الحروف الأولى، الحالة، ومجموعة', '''
.g{display:flex;flex-wrap:wrap;gap:24px;align-items:flex-end}
.s{display:flex;flex-direction:column;align-items:center;gap:8px;font-size:11px;color:var(--ink-muted)}
.a{position:relative;border-radius:50%;display:grid;place-items:center;font-weight:700;background:var(--primary-tint);color:var(--primary);flex:none}
.a.x1{width:24px;height:24px;font-size:10px}.a.x2{width:32px;height:32px;font-size:12px}.a.x3{width:40px;height:40px;font-size:14px}.a.x4{width:56px;height:56px;font-size:19px}.a.x5{width:80px;height:80px;font-size:26px}
.a.gd3{background:var(--gold);color:var(--on-gold)}
.a.img{background:linear-gradient(135deg,var(--chart-3),var(--chart-1));color:var(--surface-card)}
.a.ring{box-shadow:0 0 0 3px var(--surface-card),0 0 0 5px var(--gold)}
.a .st{position:absolute;bottom:0;inset-inline-end:0;width:28%;height:28%;min-width:8px;min-height:8px;border-radius:50%;box-shadow:0 0 0 2px var(--surface-card)}
.on{background:var(--success)}.aw{background:var(--warning)}.of{background:var(--border-strong)}
.grp{display:flex}.grp .a{box-shadow:0 0 0 2px var(--surface-card)}.grp .a+.a{margin-inline-start:-10px}
.grp .more{background:color-mix(in oklab,var(--ink) 8%,var(--surface-card));color:var(--ink);font-size:11px}
.sq{border-radius:12px}
''', '<div class="stage"><div class="g">'
 + ''.join(f'<div class="s"><span class="a {c}">ي</span>{l}</div>' for c, l in [('x1', '24'), ('x2', '32'), ('x3', '40'), ('x4', '56'), ('x5 gd3', '80')])
 + '<div class="s"><span class="a x4 img" role="img" aria-label="صورة يوسف">ي</span>صورة</div>'
 + '<div class="s"><span class="a x4 gd3 ring">م ع</span>المستخدم الحالي</div>'
 + '<div class="s"><span class="a x4">هـ<span class="st on" aria-label="متاحة"></span></span>متاح</div>'
 + '<div class="s"><span class="a x4">س<span class="st aw" aria-label="مشغول"></span></span>مشغول</div>'
 + '<div class="s"><span class="a x4 sq gd3">ن</span>فريق/مدرسة</div>'
 + '<div class="s"><span class="grp" aria-label="يوسف، مريم، عمر، و5 كمان"><span class="a x3 gd3">ي</span><span class="a x3">م</span><span class="a x3 img">ع</span><span class="a x3 more">+5</span></span>مجموعة</div>'
 + '</div></div>'),
'''
# Avatar
صورة الشخص في كل مكان: القوايم، الجداول، المحادثات، الكروت، والتعليقات.

- **المقاسات:** 24 (جوه الشارات)، 32 (الجداول والقوايم)، 40 (`TopBar` والمحادثات)، 56 (الكروت)، 80 (الملف).
- **من غير صورة:** الحرف الأول (أو حرفين للمستخدم الحالي) على `primary-tint` بكلام `primary`. الطالب المميز أو المستخدم الحالي `gold` + `on-gold`. اللون ثابت للشخص (مش عشوائي كل مرة).
- **الصورة:** دايرة `object-fit: cover`، ولو فشلت ترجع للحروف. صور الطلاب بتظهر حسب الصلاحية وموافقة النشر.
- **حلقة ذهبي** للمستخدم الحالي في `TopBar`. **الحالة** (متاح `success`، مشغول `warning`، مش موجود رمادي) نقطة في ركن النهاية مع `aria-label`.
- **مربع بحواف 12px** للفرق والمدارس والكيانات (مش أشخاص).
- **المجموعة:** متداخلة -10px بإطار بلون السطح، وأقصى 4 + «+N». `aria-label` بالأسماء.
''')

w('DescriptionList', page(GN, 330, 'قايمة بيانات البروفايل: اسم وقيمة، وتعديل في مكانها', '''
.g{display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:start}
.c{border-radius:var(--radius-xl);padding:16px}
dl{margin:0}
.r{display:grid;grid-template-columns:130px minmax(0,1fr) auto;gap:12px;padding:10px 0;border-bottom:1px solid var(--divider);font-size:14px;align-items:center}.r:last-child{border:0}
dt{color:var(--ink-muted);font-size:13px}dd{margin:0}
.r>.b.ic{opacity:0}.r:hover>.b,.r:focus-within>.b{opacity:1}
.mt{color:var(--ink-muted);font-style:italic}
.r.ed{background:color-mix(in oklab,var(--primary-tint) 35%,transparent);border-radius:12px;padding-inline:8px}
.r.ed{grid-template-columns:130px minmax(0,1fr)}.r.ed .i{height:36px;display:block}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:4px 16px}
.cols div{padding:8px 0;border-bottom:1px solid var(--divider)}.cols dt{font-size:12px}.cols dd{font-size:14px;margin-top:2px}
.cp{display:inline-flex;align-items:center;gap:4px}.cp svg{width:14px;height:14px;color:var(--ink-muted)}
''', '<div class="stage"><div class="g"><div class="c glass"><div class="hd"><b>البيانات الشخصية</b></div><dl>'
 f'<div class="r"><dt>الاسم بالعربي</dt><dd>يوسف أحمد محمد</dd><button class="b g sm ic" aria-label="تعديل الاسم">{ic("edit")}</button></div>'
 f'<div class="r"><dt>الاسم بالإنجليزي</dt><dd dir="ltr" style="text-align:start">Youssef Ahmed</dd><button class="b g sm ic" aria-label="تعديل">{ic("edit")}</button></div>'
 '<div class="r ed"><dt>موبايل ولي الأمر</dt><dd><input class="i f" dir="ltr" value="0101 987 6543" aria-label="موبايل ولي الأمر"><span class="row" style="gap:4px;margin-top:8px;justify-content:flex-end"><button class="b g sm">إلغاء</button><button class="b p sm">حفظ</button></span></dd></div>'
 f'<div class="r"><dt>تاريخ الميلاد</dt><dd>15 مارس 2011 <span class="mu">(15 سنة)</span></dd><span></span></div>'
 f'<div class="r"><dt>الرقم القومي</dt><dd class="cp" dir="ltr">3110315••••••• {ic("lock")}</dd><span></span></div>'
 '<div class="r"><dt>العنوان</dt><dd class="mt">مش متسجل</dd><button class="b s sm">إضافة</button></div></dl></div>'
 '<div class="c glass"><div class="hd"><b>ملخص (عمودين)</b></div><dl class="cols">'
 + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in [('الصف', 'العاشر — 10/أ'), ('الكود', '<span dir="ltr">2026-0412</span>'), ('الباص', 'خط 4 — النرجس 2'), ('التحق', 'سبتمبر 2019'), ('الرائد', 'أ. هالة محمود'), ('الحالة', '<span class="bd ok">منتظم</span>')])
 + '</dl></div></div></div>'),
'''
# DescriptionList
قايمة «اسم ← قيمة» لعرض بيانات البروفايل والتفاصيل (طالب، موظف، طلب، إيصال). أسرع من فورم كامل لما أغلب الوقت قراية.

- **صف:** الاسم `ink-muted` 13px في عمود ثابت (130px)، والقيمة `ink`، وبينهم `divider`. `<dl>`/`<dt>`/`<dd>`.
- **تعديل في مكانه:** زرار القلم بيظهر مع hover أو التركيز (ودايمًا ظاهر على الموبايل). الضغط بيحوّل الصف لحقل بخلفية `primary-tint` خفيفة + حفظ/إلغاء. Enter يحفظ وEsc يلغي.
- **فاضي:** «مش متسجل» مايل `ink-muted` + «إضافة» ثانوي.
- **حساس:** جزء مخفي (`•••`) وقفل؛ الإظهار حسب الصلاحية وبيتسجل. المحمي من التعديل (الرقم القومي بعد التحقق) من غير زرار تعديل.
- القيم الإنجليزي أو الأرقام `dir="ltr"`، والتواريخ بـ `Intl` + العمر أو المدة بين قوسين.
- **عمودين** للملخصات في الكروت (الاسم فوق القيمة)، وعمود واحد على الموبايل.
- التعديلات المهمة (الاسم) بتعمل `ApprovalRequest` بدل الحفظ المباشر، وكل تعديل في `StatusTimeline`.
''')

acc = [('المستندات المطلوبة للتقديم', True, 'شهادة الميلاد، آخر شهادة دراسية، الكارت الصحي، صورتين شخصيتين، وصورة بطاقة ولي الأمر. كل الملفات PDF أو صور، 10 ميجا بالكتير.'),
       ('مواعيد الاختبارات والمقابلات', False, ''), ('المصروفات وخطط السداد', False, ''), ('الإعفاءات والخصومات', False, '')]
w('Accordion', page(GN, 330, 'أقسام بتتفتح وتتقفل: أسئلة شائعة وإعدادات', '''
.c{border-radius:var(--radius-xl);padding:6px;max-width:620px}
.it{border-radius:16px}.it+.it{border-top:1px solid var(--divider)}
.it.op{background:color-mix(in oklab,var(--primary-tint) 35%,transparent)}
.it button.h{width:100%;display:flex;align-items:center;gap:10px;min-height:52px;padding:0 14px;border:0;background:transparent;font:500 15px var(--font-sans);color:var(--ink);text-align:start;cursor:pointer;border-radius:16px}
.it button.h .ico{margin-inline-start:auto;color:var(--ink-muted);transition:transform .2s}
.it.op button.h .ico{transform:rotate(180deg);color:var(--primary)}
.it .p{padding:0 14px 14px;font-size:14px;line-height:24px;color:var(--ink-muted)}
.it .n{font:700 12px var(--font-sans);color:var(--primary);width:26px;height:26px;border-radius:8px;display:grid;place-items:center;background:var(--primary-tint)}
''', '<div class="stage"><div class="c glass">'
 + ''.join(f'<div class="it{" op" if o else ""}"><h3 style="margin:0"><button class="h" aria-expanded="{"true" if o else "false"}" aria-controls="p{j}"><span class="n">{j+1}</span>{t}{ic("chev-down")}</button></h3>'
           + (f'<div class="p" id="p{j}" role="region">{b}</div>' if o else f'<div class="p" id="p{j}" role="region" hidden></div>') + '</div>' for j, (t, o, b) in enumerate(acc))
 + '</div></div>',
 """document.querySelectorAll('.it button.h').forEach(b=>b.addEventListener('click',()=>{const it=b.closest('.it'),p=it.querySelector('.p'),o=b.getAttribute('aria-expanded')!=='true';b.setAttribute('aria-expanded',o);it.classList.toggle('op',o);p.hidden=!o;if(o&&!p.textContent)p.textContent='…'}))"""),
'''
# Accordion
أقسام عناوينها ظاهرة ومحتواها بيتفتح بالضغط: الأسئلة الشائعة، إعدادات طويلة، تفاصيل اختيارية في فورم، أقسام التقرير على الموبايل.

- **العنوان:** صف 52px (مساحة لمس كاملة)، رقم أو أيقونة اختياري، الكلام 15px، وسهم `chev-down` في النهاية بيلف 180° لما يتفتح.
- **المفتوح:** خلفية `primary-tint` خفيفة والسهم `primary`، والمحتوى `ink-muted` تحته.
- الأقسام بينها `divider` جوه كارت زجاج واحد.
- **واحد بس مفتوح** في الأسئلة الشائعة، وأكتر من واحد في الإعدادات. الحالة بتتفتكر في الرابط (`#section`) عشان ينفع يتبعت.
- `<button aria-expanded aria-controls>` جوه heading، والمحتوى `role="region"`. Enter/Space يفتح ويقفل.
- الحركة 200ms (height + opacity)، ومن غير حركة مع «تقليل الحركة».
- مش للمحتوى المهم اللي لازم يتشاف؛ ده مكانه ظاهر.
''')

print('m5 ok')
