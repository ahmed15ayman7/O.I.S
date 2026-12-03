"""Phase 6: public website, developer panel, and the Flutter mobile app."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import page, w, ic, qr, CREST

WEB, DEV, APP = 'الموقع العام', 'لوحة المطوّرين', 'تطبيق الموبايل'

# Photo placeholder: token gradient + icon (real photos come from the CMS / album).
PH = '''.ph{position:relative;overflow:hidden;display:grid;place-items:center;color:color-mix(in oklab,var(--ink) 35%,transparent);
background:linear-gradient(135deg,color-mix(in oklab,var(--chart-1) 32%,var(--surface-card)),color-mix(in oklab,var(--chart-3) 26%,var(--surface-card)))}
.ph.tw{background:linear-gradient(135deg,color-mix(in oklab,var(--gold) 34%,var(--surface-card)),color-mix(in oklab,var(--chart-2) 24%,var(--surface-card)))}
.ph.c{background:linear-gradient(135deg,color-mix(in oklab,var(--chart-2) 30%,var(--surface-card)),color-mix(in oklab,var(--primary) 26%,var(--surface-card)))}
.ph svg{width:30px;height:30px}'''

# Public site header + footer, shared by the four public pages.
NAV = ['الرئيسية', 'عن المدرسة', 'الأخبار', 'المعرض', 'النتائج', 'تواصل معنا']
WEBCSS = PH + '''
.site{border-radius:var(--radius-xl);overflow:hidden;border:1px solid var(--glass-border);background:var(--surface-page)}
.top{display:flex;align-items:center;gap:14px;padding:10px 18px;background:var(--glass-nav);-webkit-backdrop-filter:blur(var(--blur-md)) saturate(1.5);backdrop-filter:blur(var(--blur-md)) saturate(1.5);border-bottom:1px solid var(--glass-border)}
.brand{display:flex;align-items:center;gap:8px;font:700 14px/18px var(--font-sans);white-space:nowrap;color:var(--ink-sidebar)}.brand img{width:38px;height:34px;object-fit:contain}
.brand small{display:block;font:500 10px var(--font-sans);color:var(--ink-sidebar-muted)}
.nav{display:flex;gap:2px;margin-inline-start:auto}.nav a{font:500 13px var(--font-sans);color:var(--ink-sidebar-muted);text-decoration:none;padding:7px 9px;border-radius:9px;white-space:nowrap}
.nav a[aria-current]{color:var(--ink-sidebar);background:var(--sidebar-active);box-shadow:inset 0 -2px var(--gold)}
.lang{font:500 12px var(--font-sans);color:var(--gold)}
.foot{display:flex;gap:16px;align-items:center;padding:12px 18px;background:var(--surface-sidebar);color:var(--ink-sidebar-muted);font-size:12px}
.foot b{color:var(--ink-sidebar)}.foot .end{margin-inline-start:auto;display:flex;gap:12px}
.sec2{padding:18px}.sec2>h2{font:700 20px/28px var(--font-sans);margin:0 0 4px}.sec2>p.mu{margin:0 0 14px;font-size:13px}
'''
def top(cur):
    links = ''.join(f'<a href="#"{" aria-current=\"page\"" if n == cur else ""}>{n}</a>' for n in NAV)
    return (f'<header class="top"><div class="brand"><img src="{CREST}" alt="شعار مدارس أوليمبيك الدولية"><span>مدارس أوليمبيك الدولية<small>Olympic International Schools</small></span></div>'
            f'<nav class="nav" aria-label="القائمة الرئيسية">{links}</nav><a class="lang" href="#" lang="en">EN</a></header>')
FOOT = (f'<footer class="foot"><b>مدارس أوليمبيك الدولية</b><span>{ic("map-pin")} القاهرة</span><span class="ltr">{ic("phone")} 0100 000 0000</span>'
        '<span class="end"><a href="#" style="color:inherit">سياسة الخصوصية</a><a href="#" style="color:inherit">بوابة أولياء الأمور</a></span></footer>')

# ================================================================ Public website
w('PublicHome', page(WEB, 760, 'الصفحة الرئيسية للموقع العام: الهيرو، الأرقام، الأخبار، التقديم', WEBCSS + '''
.hero{position:relative;display:grid;grid-template-columns:1.15fr .85fr;gap:10px;align-items:center;padding:28px 26px 30px;
background:radial-gradient(120% 90% at 0% 0%,color-mix(in oklab,var(--gold) 22%,transparent),transparent 60%),linear-gradient(160deg,var(--surface-sidebar),color-mix(in oklab,var(--surface-sidebar) 70%,var(--primary)));color:var(--ink-sidebar)}
.hero h1{font:700 30px/40px var(--font-sans);margin:6px 0 8px}.hero p{margin:0 0 18px;color:var(--ink-sidebar-muted);font-size:15px;line-height:24px;max-width:42ch}
.kick{display:inline-flex;gap:6px;align-items:center;font:500 12px var(--font-sans);padding:3px 10px;border-radius:999px;background:color-mix(in oklab,var(--gold) 22%,transparent);color:var(--gold)}
.hero .b.o{background:transparent;color:var(--ink-sidebar);border-color:color-mix(in oklab,var(--ink-sidebar) 35%,transparent)}
.hero .b.p{background:var(--gold);color:var(--on-gold);box-shadow:none}
.crest{justify-self:center;width:230px;filter:drop-shadow(0 20px 30px rgba(0,0,0,.35))}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:-22px 18px 0;position:relative}
.st{border-radius:16px;padding:12px 14px}.st b{display:block;font:700 24px/30px var(--font-sans);color:var(--primary);font-variant-numeric:tabular-nums}.st span{font-size:12px;color:var(--ink-muted)}
.news{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.nc{border-radius:16px;overflow:hidden;background:var(--surface-card);border:1px solid var(--border)}.nc .ph{height:92px}
.nc div.t{padding:10px 12px}.nc small{font-size:11px;color:var(--ink-muted)}.nc h3{font:700 14px/21px var(--font-sans);margin:2px 0 0}
.cta{display:flex;align-items:center;gap:14px;margin:0 18px 18px;padding:16px 18px;border-radius:16px;background:var(--gold-tint);color:var(--gold-ink)}
.cta b{font:700 16px var(--font-sans);display:block;color:var(--ink)}.cta span{font-size:13px}.cta .b{margin-inline-start:auto}
.hd2{display:flex;align-items:end}.hd2 a{margin-inline-start:auto;font-size:13px;color:var(--primary);display:flex;gap:4px;align-items:center}
''', '<div class="stage"><div class="site">' + top('الرئيسية')
 + '<section class="hero"><div><span class="kick">' + ic('star') + 'التقديم مفتوح للعام 2027/2026</span><h1>نعلّم بثقة، ونصنع أبطالًا</h1>'
   '<p>مدرسة دولية بمنهج أمريكي، فيها رياضة حقيقية واكتشاف للمواهب من KG لحد Grade 12.</p>'
   '<div class="row"><a class="b p" href="#">' + ic('file-text') + 'قدّم الآن</a><a class="b o" href="#">احجز زيارة</a></div></div>'
   f'<img class="crest" src="{CREST}" alt=""></section>'
 + '<div class="stats">' + ''.join(f'<div class="st glass"><b>{n}</b><span>{t}</span></div>' for n, t in [('1,240', 'طالب وطالبة'), ('96%', 'نسبة النجاح'), ('38', 'بطولة في 2026'), ('14', 'فريق رياضي')]) + '</div>'
 + '<section class="sec2"><div class="hd2"><div><h2>آخر الأخبار</h2><p class="mu">من الأنشطة والبطولات والفعاليات</p></div><a href="#">كل الأخبار' + ic('chev-end') + '</a></div><div class="news">'
 + ''.join(f'<article class="nc"><div class="ph {c}">{ic("image")}</div><div class="t"><small>{d}</small><h3>{t}</h3></div></article>'
           for c, d, t in [('', '28 نوفمبر', 'فريق U14 يفوز بكأس المدارس'), ('tw', '20 نوفمبر', 'يوم العلوم المفتوح لطلاب المرحلة المتوسطة'), ('c', '12 نوفمبر', 'تكريم أوائل الترم الأول')]) + '</div></section>'
 + '<div class="cta"><div>' + '<b>عايز تقدّم لابنك؟</b><span>قدّم أونلاين في 10 دقايق، وتابع الطلب برقم التقديم من غير حساب.</span></div><a class="b p" href="#">ابدأ التقديم</a></div>'
 + FOOT + '</div></div>'),
'''
# PublicHome
الصفحة الرئيسية لموقع المدرسة العام (Next.js SSR، على دومين المدرسة نفسها). كل مدرسة ليها موقعها، والمحتوى من لوحة إدارة المحتوى (CMS) جوه نفس المنصة.

- **الهيدر:** زجاج كحلي `glass-nav` ثابت فوق في الوضعين، والصفحة المفتوحة `sidebar-active` بخط ذهبي تحت، الشعار واسم المدرسة عربي + إنجليزي، روابط الصفحات، وزرار اللغة. على الموبايل القايمة بتتقفل في `Drawer`.
- **الهيرو:** خلفية navy (`surface-sidebar`) بنفس شكل الـ sidebar في الوضعين، وجملة قصيرة، وزرار أساسي واحد «قدّم الآن» (ذهبي على الكحلي) + زرار ثانوي. الشعار على اليسار (في العربي). مسموح هنا 3D خفيف للشعار (react-three-fiber) يتحمّل متأخر، وبديله صورة ثابتة، ويتقفل مع «تقليل الحركة».
- **الأرقام:** 4 كروت زجاج فوق الهيرو. الأرقام من الإعدادات أو محسوبة كل ليلة، مش مكتوبة في الكود.
- **الأخبار:** آخر 3 أخبار منشورة (`NewsPage`).
- **شريط التقديم:** `gold-tint` بيودّي لاستمارة التقديم (`Stepper`) ومتابعة الطلب (`ApplicationTracker`).
- **الفوتر:** navy، العنوان والتليفون والروابط، ورابط بوابة أولياء الأمور.
- SEO: عنوان ووصف وصورة مشاركة لكل صفحة، `hreflang` للغتين، و sitemap.
- الألوان والشعار والاسم من الهوية (white-label)، ومفيش ولا لون مكتوب.
''')

w('NewsPage', page(WEB, 640, 'الأخبار: قايمة بفلاتر + صفحة الخبر', WEBCSS + '''
.lay{display:grid;grid-template-columns:1fr 1.25fr;gap:16px;padding:18px}
.flt{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:10px}.chip{font:500 12px var(--font-sans);padding:5px 11px;border-radius:999px;border:1px solid var(--border);color:var(--ink-muted);background:var(--surface-card)}
.chip[aria-pressed=true]{background:var(--primary);color:var(--surface-card);border-color:var(--primary)}
.li{display:flex;gap:10px;padding:10px;border-radius:14px;align-items:center}.li+.li{margin-top:6px}.li .ph{width:74px;height:58px;border-radius:10px;flex:none}.li .ph svg{width:20px;height:20px}
.li.on{background:var(--surface-card);box-shadow:var(--shadow-card);border:1px solid var(--border)}
.li h3{font:700 13px/19px var(--font-sans);margin:0}.li small{font-size:11px;color:var(--ink-muted)}
.art{border-radius:18px;background:var(--surface-card);border:1px solid var(--border);overflow:hidden}.art .ph{height:150px}
.art .bd2{padding:14px 16px}.art h1{font:700 20px/29px var(--font-sans);margin:6px 0}.art p{font-size:14px;line-height:24px;margin:0 0 10px;color:var(--ink)}
.meta{display:flex;gap:10px;align-items:center;font-size:12px;color:var(--ink-muted)}
.share{display:flex;gap:6px;border-top:1px solid var(--divider);padding-top:10px}
''', '<div class="stage"><div class="site">' + top('الأخبار') + '<div class="lay"><div>'
 + '<div class="flt" role="group" aria-label="تصنيف الأخبار">' + ''.join(f'<button class="chip" aria-pressed="{"true" if i == 0 else "false"}">{t}</button>' for i, t in enumerate(['الكل', 'رياضة', 'أكاديمي', 'فعاليات', 'إعلانات'])) + '</div>'
 + ''.join(f'<a class="li{" on" if i == 0 else ""}" href="#" style="color:inherit;text-decoration:none"><div class="ph {c}">{ic("image")}</div><div><small>{d} · {k}</small><h3>{t}</h3></div></a>'
           for i, (c, d, k, t) in enumerate([('', '28 نوفمبر', 'رياضة', 'فريق U14 يفوز بكأس المدارس'), ('tw', '20 نوفمبر', 'فعاليات', 'يوم العلوم المفتوح'), ('c', '12 نوفمبر', 'أكاديمي', 'تكريم أوائل الترم الأول'), ('', '3 نوفمبر', 'إعلانات', 'مواعيد امتحانات نص الترم')]))
 + '<div class="row" style="margin-top:10px;justify-content:center"><button class="b o sm">عرض أخبار أقدم</button></div></div>'
 + '<article class="art"><div class="ph">' + ic('image') + '</div><div class="bd2"><div class="meta"><span class="bd pr">رياضة</span><span>28 نوفمبر 2026</span><span>· 3 دقايق قراية</span></div>'
   '<h1>فريق U14 لكرة القدم يفوز بكأس المدارس</h1><p>فاز فريق المدرسة تحت 14 سنة بلقب كأس المدارس بعد الفوز في النهائي 2-1، ودي تالت بطولة للفريق السنة دي.</p>'
   '<p class="mu" style="font-size:13px">الصور المنشورة لطلاب وافق أولياء أمورهم على النشر بس.</p>'
   '<div class="share"><button class="b s sm">' + ic('copy') + 'نسخ الرابط</button><button class="b g sm">' + ic('send') + 'مشاركة</button></div></div></article>'
 + '</div>' + FOOT + '</div></div>'),
'''
# NewsPage
قايمة الأخبار وصفحة الخبر في الموقع العام. على الديسكتوب الاتنين جنب بعض، وعلى الموبايل القايمة ثم صفحة الخبر.

- **الفلاتر:** شرايح (chips) بالتصنيف `aria-pressed`، والتصنيف بيتحفظ في الرابط (`?type=sports`).
- **عنصر القايمة:** صورة مصغرة + التاريخ والتصنيف + العنوان. المفتوح كارت أبيض بظل.
- **صفحة الخبر:** صورة الغلاف، شارة التصنيف `primary-tint`، التاريخ ووقت القراية، العنوان h1 20/28، والنص body-lg على الموبايل. أزرار نسخ الرابط والمشاركة ثانوية.
- **موافقة النشر:** أي صورة فيها طلاب لازم كلهم يكون عندهم موافقة نشر (`ConsentForm`)؛ النظام بيمنع النشر غير كده، زي `PhotoAlbum`.
- الأخبار بتتكتب من لوحة المحتوى بالعربي والإنجليزي، ومسودة ← مراجعة ← نشر (`ApprovalRequest`). الخبر بلغة واحدة بيظهر بس في اللغة دي.
- «عرض أخبار أقدم» زرار مش scroll لا نهائي (أحسن للـ SEO والكيبورد).
''')

GAL = [('', 'يوم الرياضة 2026', 48), ('tw', 'حفل التخرج', 120), ('c', 'رحلة الأقصر', 36), ('', 'معرض العلوم', 64), ('tw', 'بطولة السباحة', 52), ('c', 'اليوم الوطني', 40)]
w('PublicGallery', page(WEB, 600, 'معرض الصور العام: ألبومات + عارض الصور', WEBCSS + '''
.gal{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.al{position:relative;border-radius:16px;overflow:hidden;aspect-ratio:4/3;display:block;color:inherit}.al .ph{position:absolute;inset:0}
.al .cap{position:absolute;inset-inline:0;bottom:0;padding:22px 12px 10px;background:linear-gradient(transparent,color-mix(in oklab,var(--surface-sidebar) 88%,transparent));color:var(--ink-sidebar)}
.al .cap b{display:block;font:700 14px var(--font-sans)}.al .cap span{font-size:11px;opacity:.85}
.view{margin-top:14px;display:grid;grid-template-columns:1fr 150px;gap:10px;align-items:stretch;padding:10px;border-radius:18px;background:var(--surface-sidebar)}
.view .ph{border-radius:12px;min-height:150px}.thumbs{display:grid;grid-template-columns:1fr 1fr;gap:6px}.thumbs .ph{min-height:0;aspect-ratio:1;border-radius:8px}.thumbs .ph svg{width:16px;height:16px}
.thumbs .on{outline:2px solid var(--gold);outline-offset:1px}
.vc{display:flex;gap:6px;align-items:center;color:var(--ink-sidebar-muted);font-size:12px;grid-column:1/-1}.vc .b{color:var(--ink-sidebar)}
''', '<div class="stage"><div class="site">' + top('المعرض') + '<section class="sec2"><h2>المعرض</h2><p class="mu">صور الأنشطة والبطولات والفعاليات</p><div class="gal">'
 + ''.join(f'<a class="al" href="#"><div class="ph {c}">{ic("image")}</div><div class="cap"><b>{t}</b><span class="num">{n} صورة</span></div></a>' for c, t, n in GAL)
 + '</div><div class="view" role="dialog" aria-label="عارض الصور"><div class="ph tw">' + ic('image') + '</div><div class="thumbs">'
 + ''.join(f'<div class="ph {c}{" on" if i == 0 else ""}">{ic("image")}</div>' for i, c in enumerate(['tw', '', 'c', 'tw', 'c', '']))
 + '</div><div class="vc"><button class="b g sm ic" aria-label="السابقة">' + ic('chev-start') + '</button><span class="num">1 / 48 · يوم الرياضة 2026</span><button class="b g sm ic" aria-label="التالية">' + ic('chev-end') + '</button><button class="b g sm ic" aria-label="إغلاق" style="margin-inline-start:auto">' + ic('x') + '</button></div></div>'
 + '</section>' + FOOT + '</div></div>'),
'''
# PublicGallery
معرض الصور على الموقع العام: شبكة ألبومات، وعارض صور بيفتح فوق الصفحة.

- **الألبوم:** صورة الغلاف 4:3 بزوايا 16px، وتحتها تدرّج غامق عليه الاسم وعدد الصور (`ink-sidebar` على تدرّج `surface-sidebar` في الوضعين).
- **العارض:** `Dialog` بخلفية navy، الصورة الكبيرة + صور مصغّرة (المختارة بإطار ذهبي)، وأسهم السابق/التالي بتتقلب مع اللغة، و Esc يقفل، والأسهم في الكيبورد بتقلّب.
- **بيظهر بس:** الألبومات اللي اتعلّمت «عامة» في `PhotoAlbum`، والصور اللي كل الطلاب اللي فيها عندهم موافقة نشر. سحب الموافقة بيشيل الصورة من الموقع تلقائي.
- الصور بتتحمّل بأحجام مناسبة (`next/image`) و lazy، ومن غير بيانات الموقع (EXIF).
- كل صورة ليها نص بديل (alt) من اسم الألبوم لو مفيش وصف.
''')

w('PublicResults', page(WEB, 640, 'النتائج: إنجازات الرياضة والأوائل + الاستعلام عن النتيجة', WEBCSS + '''
.tabs{display:flex;gap:4px;border-bottom:1px solid var(--divider);margin-bottom:14px}.tabs button{border:0;background:none;font:500 13px var(--font-sans);color:var(--ink-muted);padding:8px 12px;border-bottom:2px solid transparent}
.tabs [aria-selected=true]{color:var(--primary);border-color:var(--gold)}
.g2{display:grid;grid-template-columns:1.2fr 1fr;gap:14px}
.res{border-radius:16px;background:var(--surface-card);border:1px solid var(--border)}
.rr{display:flex;align-items:center;gap:10px;padding:10px 14px;font-size:13px}.rr+.rr{border-top:1px solid var(--divider)}
.rr .tr{width:34px;height:34px;border-radius:10px;display:grid;place-items:center;background:var(--gold-tint);color:var(--gold-ink)}
.rr b{display:block;font-size:13px}.rr small{color:var(--ink-muted);font-size:11px}.rr .sc{margin-inline-start:auto;font:700 15px var(--font-sans);font-variant-numeric:tabular-nums}
.look{border-radius:16px;padding:16px}.look h3{font:700 15px var(--font-sans);margin:0 0 4px}.look p{font-size:12px;color:var(--ink-muted);margin:0 0 12px}
.look .fld{margin-bottom:10px}
.tops{display:flex;gap:8px;margin-top:14px}.tp{flex:1;text-align:center;border-radius:14px;padding:10px 6px;background:var(--surface-card);border:1px solid var(--border)}
.tp .av{margin:0 auto 6px;width:40px;height:40px}.tp b{display:block;font-size:12px}.tp span{font:700 13px var(--font-sans);color:var(--gold-ink)}
''', '<div class="stage"><div class="site">' + top('النتائج') + '<section class="sec2"><h2>النتائج والإنجازات</h2><p class="mu">نتايج البطولات وأوائل الترم المنشورة بموافقة أولياء الأمور</p>'
 + '<div class="tabs" role="tablist"><button role="tab" aria-selected="true">الرياضة</button><button role="tab" aria-selected="false">الأوائل</button><button role="tab" aria-selected="false">المسابقات</button></div>'
 + '<div class="g2"><div><div class="res">'
 + ''.join(f'<div class="rr"><span class="tr">{ic(i)}</span><div><b>{t}</b><small>{s}</small></div><span class="sc">{r}</span></div>'
           for i, t, s, r in [('trophy', 'كأس المدارس — كرة القدم U14', 'النهائي · 28 نوفمبر', '2 - 1'), ('trophy', 'بطولة السباحة — 50م حرة', 'المركز الأول · 15 نوفمبر', '28.4 ث'),
                              ('ball', 'دوري السلة U16', 'الأسبوع السادس · 10 نوفمبر', '64 - 58'), ('star', 'أولمبياد الرياضيات', 'المرحلة الإقليمية', 'فضية')])
 + '</div><div class="tops">' + ''.join(f'<div class="tp"><div class="av{" g" if k == 0 else ""}">{a}</div><b>{n}</b><span class="num">{g}</span></div>' for k, (a, n, g) in enumerate([('م', 'مريم س.', '99.2%'), ('ي', 'يوسف أ.', '98.7%'), ('ل', 'ليلى ح.', '98.5%')])) + '</div></div>'
 + '<form class="look glass" onsubmit="return false"><h3>استعلام عن نتيجة طالب</h3><p>للنتيجة الكاملة لازم كود الطالب + رمز يوصل لموبايل ولي الأمر.</p>'
   '<div class="fld"><label class="l" for="sc">كود الطالب</label><input class="i ltr" id="sc" placeholder="2026-0412"></div>'
   '<div class="fld"><label class="l" for="ph2">آخر 4 أرقام من موبايل ولي الأمر</label><input class="i ltr" id="ph2" inputmode="numeric" placeholder="2233"></div>'
   '<button class="b p" style="width:100%">' + ic('send') + 'ابعت رمز التحقق</button><div class="hint">' + ic('lock') + 'الدرجات مش بتتعرض من غير الرمز (`OtpInput`).</div></form></div>'
 + '</section>' + FOOT + '</div></div>'),
'''
# PublicResults
صفحة «النتائج» في الموقع العام: إنجازات البطولات، وأوائل الترم، والمسابقات، واستعلام آمن عن نتيجة طالب.

- **التابات:** الرياضة، الأوائل، المسابقات (`Tabs`)، الخط تحت المختار ذهبي.
- **صف النتيجة:** أيقونة في مربع `gold-tint`، اسم البطولة، الدور والتاريخ، والنتيجة أرقام tabular. الماتشات بتيجي من `Bracket` و `MatchCard` لما المدرب يعتمد النتيجة.
- **الأوائل:** الاسم الأول + أول حرف من اسم الأب بس، والنسبة. الأول بـ Avatar ذهبي. بيظهر بس اللي ولي أمره وافق على النشر.
- **الاستعلام:** كود الطالب + آخر 4 أرقام من موبايل ولي الأمر ← رمز OTP ← النتيجة. مفيش أي درجة بتتعرض من غير الرمز، وفي حد للمحاولات (rate limit)، وكل استعلام في سجل التدقيق.
- مفيش ترتيب كامل للفصل ولا أسماء الراسبين على الموقع العام أبدًا.
''')

# ================================================================ Developer panel
DEVCSS = '''
.dv{display:grid;grid-template-columns:150px minmax(0,1fr);border-radius:var(--radius-xl);overflow:hidden;border:1px solid var(--glass-border);min-height:420px}
.sb{background:var(--surface-sidebar);color:var(--ink-sidebar-muted);padding:14px 10px;font-size:13px}
.sb .bn{display:flex;align-items:center;gap:8px;color:var(--ink-sidebar);font:700 13px var(--font-sans);padding:0 6px 14px}
.sb .bn span{width:28px;height:28px;border-radius:8px;display:grid;place-items:center;background:var(--gold);color:var(--on-gold)}
.sb a{display:flex;gap:8px;align-items:center;padding:8px;border-radius:10px;color:inherit;text-decoration:none;position:relative}
.sb a[aria-current]{background:var(--sidebar-active);color:var(--ink-sidebar)}.sb a[aria-current]::before{content:"";position:absolute;inset-inline-start:-10px;top:8px;bottom:8px;width:3px;border-radius:3px;background:var(--gold)}
.mn{background:var(--surface-page);padding:16px;min-width:0}
.ttl{display:flex;align-items:center;gap:10px;margin-bottom:12px;flex-wrap:wrap}.ttl h1{font:700 20px/28px var(--font-sans);margin:0}.ttl small{display:block;font-size:12px;color:var(--ink-muted)}.ttl .end{margin-inline-start:auto;display:flex;gap:8px}
.tbl{width:100%;border-collapse:collapse;font-size:12px;background:var(--surface-card);border-radius:14px;overflow:hidden;border:1px solid var(--border)}
.tbl th{font:500 12px var(--font-sans);color:var(--ink-muted);text-align:start;padding:9px 12px;background:color-mix(in oklab,var(--ink) 3%,var(--surface-card))}
.tbl td{padding:9px 10px;border-top:1px solid var(--divider);vertical-align:middle}
.dot{display:inline-block;width:8px;height:8px;border-radius:50%;margin-inline-end:6px}.dot.ok{background:var(--success)}.dot.wr{background:var(--warning)}.dot.fl{background:var(--flame)}
code{font:500 11px ui-monospace,monospace;direction:ltr;unicode-bidi:isolate;white-space:nowrap}
.env{align-self:center;font:700 10px var(--font-sans);padding:2px 8px;border-radius:999px;background:var(--gold);color:var(--on-gold);letter-spacing:.04em}
'''
DEVNAV = [('school', 'المدارس'), ('grid', 'الأقسام'), ('settings', 'القالب الافتراضي'), ('refresh', 'الإصدارات'), ('message', 'التذاكر'), ('wallet', 'الاشتراكات'), ('history', 'سجل الوصول')]
def devside(cur):
    return ('<nav class="sb" aria-label="لوحة المطورين"><div class="bn"><span>' + ic('command') + '</span>لوحة المطوّرين</div>'
            + ''.join(f'<a href="#"{" aria-current=\"page\"" if t == cur else ""}>{ic(i)}{t}</a>' for i, t in DEVNAV) + '</nav>')

SCH = [('مدارس أوليمبيك الدولية', 'ois.edu.eg', 'ok', '2.4.1', 'pr', 'تجريبية (pilot)', 'ok', 'سنوي · لحد 8/2027', '1,240'),
       ('مدرسة النيل الحديثة', 'nile-school.edu.eg', 'ok', '2.4.0', 'mu', 'عامة', 'ok', 'سنوي · لحد 3/2027', '860'),
       ('أكاديمية المستقبل', 'future-academy.com', 'wr', '2.3.2', 'mu', 'عامة', 'wr', 'بينتهي بعد 12 يوم', '540'),
       ('مدرسة الرواد', 'alrowad.edu.eg', 'fl', '2.4.0', 'mu', 'عامة', 'fl', 'منتهي من 3 أيام', '410')]
SUBK = {'ok': 'ok', 'wr': 'wr', 'fl': 'fl'}
HEALTH = {'ok': 'شغّال', 'wr': 'بطيء', 'fl': 'واقع'}
w('DevSchools', page(DEV, 520, 'قايمة المدارس: الدومين، صحة السيرفر، الإصدار، الاشتراك', DEVCSS + '''
.sum{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin-bottom:12px}.sm2{border-radius:14px;padding:10px 12px}.sm2 b{display:block;font:700 22px var(--font-sans);font-variant-numeric:tabular-nums}.sm2 span{font-size:12px;color:var(--ink-muted)}
.sm2.fl b{color:var(--flame)}
.nm b{display:block;white-space:nowrap}.nm code{color:var(--ink-muted)}
''', '<div class="stage"><div class="dv">' + devside('المدارس') + '<main class="mn"><div class="ttl"><div><h1>المدارس</h1><small>كل مدرسة: دومين وداتابيز وسيرفر لوحدها</small></div><div class="end"><span class="env">PLATFORM</span><button class="b p sm">' + ic('plus') + 'مدرسة جديدة</button></div></div>'
 + '<div class="sum">' + ''.join(f'<div class="sm2 glass{" fl" if c else ""}"><b>{n}</b><span>{t}</span></div>' for n, t, c in [('4', 'مدارس', 0), ('3,050', 'طالب', 0), ('2.4.1', 'آخر إصدار', 0), ('1', 'سيرفر واقع', 1)]) + '</div>'
 + '<table class="tbl"><thead><tr><th>المدرسة</th><th>السيرفر</th><th>الإصدار</th><th>الاشتراك</th><th class="num">الطلاب</th><th></th></tr></thead><tbody>'
 + ''.join(f'<tr><td class="nm"><b>{n}</b><code>{d}</code></td><td><span class="dot {h}"></span>{HEALTH[h]}</td><td><code>{v}</code> <span class="bd {rk}">{rt}</span></td>'
           f'<td><span class="bd {SUBK[s]}">{st}</span></td><td class="num">{k}</td><td><button class="b g sm ic" aria-label="إجراءات {n}">{ic("dots")}</button></td></tr>'
           for n, d, h, v, rk, rt, s, st, k in SCH) + '</tbody></table></main></div></div>'),
'''
# DevSchools
الصفحة الأولى في لوحة المطوّرين (فريق المنصة بس، مش أي حد في المدرسة). بتعرض كل المدارس اللي شغالة على المنصة، كل واحدة في deployment لوحدها.

- **الـ sidebar:** نفس الـ navy بتاع البوابات بس العلامة `command` بدل الشعار، وشارة `PLATFORM` ذهبية فوق عشان محدش يتلخبط بينها وبين بوابة مدرسة.
- **الملخص:** عدد المدارس، الطلاب، آخر إصدار، والسيرفرات الواقعة (الرقم ده بس `flame` لو أكبر من صفر).
- **الجدول:** المدرسة + الدومين، صحة السيرفر (نقطة + كلمة: شغّال/بطيء/واقع، من الـ health endpoint و Grafana)، الإصدار المنشور وهل المدرسة تجريبية (pilot)، حالة الاشتراك (تسجيل يدوي: الخطة والبداية والنهاية)، وعدد الطلاب.
- الضغط على الصف بيفتح صفحة المدرسة: الهوية (`BrandingEditor`)، الأقسام (`ModuleFlags`)، الإصدار (`ReleaseRollout`)، التذاكر (`SupportAccess`).
- **الاشتراك المنتهي:** فريق المنصة بيقرر لكل مدرسة (مفيش قفل أوتوماتيك).
- اللوحة مبتشوفش بيانات الطلاب خالص، أرقام مجمّعة بس. الدخول على بيانات مدرسة من `SupportAccess` بس.
- 2FA إجباري على كل حسابات فريق المنصة.
''')

MODS = [('users', 'شؤون الطلاب', 'أساسي', True, True), ('calendar-check', 'الحضور', 'أساسي', True, True), ('book', 'الأكاديمي والدرجات', 'أساسي', True, True),
        ('wallet', 'المالية', '', True, False), ('trophy', 'الرياضة والمواهب', '', True, False), ('stethoscope', 'العيادة', '', True, False),
        ('bus', 'الباص', '', False, False), ('home', 'السكن الداخلي', '', False, False), ('book', 'المكتبة', '', True, False)]
w('ModuleFlags', page(DEV, 560, 'تشغيل وقفل الأقسام لكل مدرسة من غير نشر جديد', DEVCSS + '''
.sch{display:flex;align-items:center;gap:8px;padding:8px 10px;border-radius:12px;background:var(--surface-card);border:1px solid var(--border);margin-bottom:12px;font-size:13px}
.sch code{color:var(--ink-muted)}.sch .b{margin-inline-start:auto}
.mods{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.md{display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:14px;background:var(--surface-card);border:1px solid var(--border)}
.md .mi{width:32px;height:32px;border-radius:10px;display:grid;place-items:center;background:var(--primary-tint);color:var(--primary)}.md.off .mi{background:color-mix(in oklab,var(--ink) 6%,transparent);color:var(--ink-muted)}
.md b{display:block;font-size:13px;line-height:18px}.md small{font-size:11px;color:var(--ink-muted)}
.sw{margin-inline-start:auto;width:40px;height:24px;border-radius:999px;border:0;padding:3px;background:var(--border-strong);display:flex;cursor:pointer}.sw i{width:18px;height:18px;border-radius:50%;background:var(--surface-card);box-shadow:0 1px 2px rgba(0,0,0,.25)}
.sw[aria-checked=true]{background:var(--success)}.sw[aria-checked=true] i{margin-inline-start:auto}.sw:disabled{opacity:.5;cursor:not-allowed}
.cf{margin-top:12px;display:flex;gap:12px;align-items:flex-start;padding:12px 14px;border-radius:16px}
.cf .ix{width:34px;height:34px;border-radius:10px;display:grid;place-items:center;background:var(--warning-tint);color:var(--warning);flex:none}
.cf b{font-size:14px}.cf p{margin:2px 0 8px;font-size:12px;color:var(--ink-muted);line-height:19px}
''', '<div class="stage"><div class="dv">' + devside('الأقسام') + '<main class="mn"><div class="ttl"><div><h1>الأقسام</h1><small>التغيير بيتطبّق فورًا، والقسم المقفول بيختفي من القوايم ويرجّع 404</small></div></div>'
 + '<div class="sch">' + ic('school') + '<b>أكاديمية المستقبل</b><code>future-academy.com</code><button class="b o sm">' + ic('switch') + 'تغيير المدرسة</button></div><div class="mods">'
 + ''.join(f'<div class="md{"" if on else " off"}"><span class="mi">{ic(i)}</span><div><b>{n}</b><small>{"أساسي · مينفعش يتقفل" if core else ("شغّال" if on else "مقفول")}</small></div>'
           f'<button class="sw" role="switch" aria-checked="{"true" if on else "false"}" aria-label="{n}"{" disabled" if core else ""}><i></i></button></div>' for i, n, t, on, core in MODS)
 + '</div><div class="cf pop" role="alertdialog" aria-labelledby="cft"><span class="ix">' + ic('warn') + '</span><div><b id="cft">قفل قسم «المكتبة» في أكاديمية المستقبل؟</b>'
   '<p>القسم هيختفي من كل البوابات فورًا، والبيانات مش هتتمسح وهترجع لو اتفتح تاني. فيه <b class="num">23</b> كتاب مستعار دلوقتي.</p>'
   '<div class="row"><button class="b p sm">قفل القسم</button><button class="b g sm">إلغاء</button></div></div></div>'
 + '</main></div></div>',
 """document.querySelectorAll('.sw:not(:disabled)').forEach(s=>s.addEventListener('click',()=>{const o=s.getAttribute('aria-checked')!=='true';s.setAttribute('aria-checked',o);s.closest('.md').classList.toggle('off',!o);s.closest('.md').querySelector('small').textContent=o?'شغّال':'مقفول'}))"""),
'''
# ModuleFlags
تشغيل وقفل أقسام المنصة لكل مدرسة (feature flags) من لوحة المطوّرين، من غير ما ننشر نسخة جديدة.

- **المدرسة:** شريط فوق فيه المدرسة اللي بتعدّل عليها والدومين، وزرار تغييرها. ممنوع تعدّل على أكتر من مدرسة في نفس المرة.
- **كارت القسم:** أيقونة + الاسم + الحالة + `Switch`. المقفول أيقونته رمادي. الأقسام الأساسية (الطلاب، الحضور، الأكاديمي) مينفعش تتقفل وزرارها disabled ومكتوب السبب.
- **التأكيد:** القفل بيطلب تأكيد بيقول هيحصل إيه بالأرقام (مثلًا كتب مستعارة، أو فواتير مفتوحة). البيانات مش بتتمسح أبدًا.
- **السلوك:** القسم المقفول بيختفي من القوايم والـ Ctrl K والإشعارات، والـ API بتاعه بيرجّع 404. التغيير بيتحفظ في إعدادات المدرسة نفسها (Microsoft.FeatureManagement) وبيتسجل في سجل التدقيق بتاعها.
- السكن الداخلي بيبدأ مقفول في أي مدرسة جديدة (من القالب الافتراضي).
''')

STEPS = ['السيرفر', 'الدومين', 'الهوية', 'الأقسام', 'استيراد البيانات', 'حساب المدير']
w('ProvisionWizard', page(DEV, 560, 'إضافة مدرسة جديدة خطوة بخطوة', DEVCSS + '''
.stp{display:flex;gap:4px;margin-bottom:14px}.sp{flex:1;font:500 11px var(--font-sans);color:var(--ink-muted);text-align:center}
.sp i{display:block;height:4px;border-radius:4px;background:var(--border);margin-bottom:6px}.sp.dn i{background:var(--success)}.sp.on i{background:var(--gold)}.sp.on{color:var(--ink);font-weight:700}
.card2{border-radius:16px;padding:16px}.card2 h2{font:700 16px var(--font-sans);margin:0 0 2px}.card2>p{margin:0 0 12px;font-size:12px;color:var(--ink-muted)}
.chk{display:flex;flex-direction:column;gap:2px;font-size:13px}.ck{display:flex;align-items:center;gap:10px;padding:8px 10px;border-radius:10px}
.ck .s{width:22px;height:22px;border-radius:50%;display:grid;place-items:center;flex:none}.ck.dn .s{background:var(--success-tint);color:var(--success)}.ck.go .s{border:2px solid var(--primary);border-top-color:transparent;animation:sp 1s linear infinite}
.ck.wt{color:var(--ink-muted)}.ck.wt .s{border:1.5px dashed var(--border-strong)}.ck.go{background:var(--primary-tint);color:var(--primary);font-weight:500}
.ck code{margin-inline-start:auto;color:var(--ink-muted)}.ck .s svg{width:14px;height:14px}
@keyframes sp{to{transform:rotate(360deg)}}
.ft{display:flex;gap:8px;margin-top:14px;border-top:1px solid var(--divider);padding-top:12px}.ft .end{margin-inline-start:auto}
''', '<div class="stage"><div class="dv">' + devside('المدارس') + '<main class="mn"><div class="ttl"><div><h1>مدرسة جديدة</h1><small>مدرسة الأمل الدولية · <code>alamal.edu.eg</code></small></div></div>'
 + '<div class="stp">' + ''.join(f'<div class="sp {"dn" if i < 2 else ("on" if i == 2 else "")}"><i></i>{i+1}. {s}</div>' for i, s in enumerate(STEPS)) + '</div>'
 + '<section class="card2 glass"><h2>تجهيز السيرفر والدومين</h2><p>بيشتغل تلقائي على Coolify. ممكن تسيب الصفحة وترجع.</p><div class="chk" aria-live="polite">'
 + ''.join(f'<div class="ck {k}"><span class="s">{ic("tick") if k == "dn" else ""}</span>{t}<code>{c}</code></div>' for k, t, c in [
     ('dn', 'إنشاء السيرفر وتسطيب Coolify', '41s'), ('dn', 'Postgres و Redis و MinIO', '1m 12s'), ('dn', 'ربط الدومين بـ Cloudflare وشهادة SSL', '38s'),
     ('go', 'تطبيق الـ migrations وتحميل الإعدادات الافتراضية', 'v2.4.1'), ('wt', 'إعداد الإيميل والواتساب والـ SMS بتاعة المدرسة', ''), ('wt', 'أول نسخة احتياطية مشفّرة', '')])
 + '</div><div class="ft"><button class="b g sm">' + ic('arrow-start') + 'السابق</button><span class="end"></span><button class="b p sm" disabled>التالي: الهوية' + ic('arrow-end') + '</button></div></section>'
 + '</main></div></div>'),
'''
# ProvisionWizard
معالج إضافة مدرسة جديدة في لوحة المطوّرين. أول مدرسة (أوليمبيك) اتعملت بنفس الخطوات بالظبط.

- **الخطوات (`Stepper`):** السيرفر ← الدومين ← الهوية (`BrandingEditor`) ← الأقسام (`ModuleFlags`) ← استيراد البيانات (قوالب Excel الموحدة، `FileUpload`) ← حساب المدير الأول.
- **قايمة التنفيذ:** كل مهمة صف: خلص (علامة `success`)، شغّال (دايرة بتلف + `primary-tint`)، لسه (دايرة متقطعة). جنب كل واحدة الوقت أو الإصدار. `aria-live` بيعلن التقدّم.
- الشغل بيكمل في الخلفية (Hangfire)، وتقدر تسيب الصفحة وترجع، ولو مهمة فشلت بتظهر بالأحمر مع «إعادة المحاولة» والـ log.
- «التالي» disabled لحد ما الخطوة تخلص.
- الأسرار (باسوردات الداتابيز، مفاتيح الواتساب) بتتكتب في متغيرات البيئة على السيرفر، ومش بتتعرض ولا بتتحفظ في الإعدادات.
- آخر خطوة: حساب المدير بيتعمل بـ 2FA إجباري، ويوصله لينك تفعيل.
''')

w('BrandingEditor', page(DEV, 600, 'هوية المدرسة: الشعار والألوان والاسم مع فحص التباين والمعاينة', DEVCSS + '''
.g2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px}
.pnl{border-radius:16px;padding:14px}.pnl h2{font:700 14px var(--font-sans);margin:0 0 10px}
.lg{display:flex;gap:10px;align-items:center;padding:10px;border-radius:12px;border:1.5px dashed var(--border-strong);margin-bottom:10px}.lg img{width:56px;height:50px;object-fit:contain}
.lg b{font-size:13px;display:block}.lg small{font-size:11px;color:var(--ink-muted)}.lg .b{margin-inline-start:auto}
.cl{display:flex;align-items:center;gap:8px;padding:7px 0;font-size:13px}.cl+.cl{border-top:1px solid var(--divider)}
.sw2{width:26px;height:26px;border-radius:8px;border:1px solid var(--border);flex:none}.cl code{color:var(--ink-muted)}.cl .bd{margin-inline-start:auto}
.pv{border-radius:14px;overflow:hidden;border:1px solid var(--border);display:grid;grid-template-columns:64px 1fr;min-height:180px}
.pv .s{background:var(--surface-sidebar);display:flex;flex-direction:column;gap:8px;align-items:center;padding:10px 0}.pv .s img{width:34px;height:30px;object-fit:contain}.pv .s i{width:34px;height:8px;border-radius:4px;background:var(--sidebar-active)}.pv .s i.a{box-shadow:inset 3px 0 var(--gold)}
.pv .c{padding:10px;background:var(--surface-page)}.pv .k{border-radius:10px;background:var(--surface-card);border:1px solid var(--border);padding:8px;margin-bottom:8px;font-size:11px;color:var(--ink-muted)}.pv .k b{display:block;font:700 18px var(--font-sans);color:var(--primary)}
.md2{display:flex;gap:4px;margin-bottom:8px}.md2 button{border:1px solid var(--border);background:var(--surface-card);border-radius:8px;font:500 11px var(--font-sans);padding:3px 9px;color:var(--ink-muted)}.md2 [aria-pressed=true]{border-color:var(--primary);color:var(--primary)}
''', '<div class="stage"><div class="dv">' + devside('المدارس') + '<main class="mn"><div class="ttl"><div><h1>الهوية</h1><small>مدرسة الأمل الدولية · بتتطبّق على البوابات والإيميلات والتقارير والشهادات وكارت الطالب</small></div><div class="end"><button class="b p sm">حفظ الهوية</button></div></div>'
 + '<div class="g2"><div class="pnl glass"><h2>الشعار والاسم</h2><div class="lg"><img src="' + CREST + '" alt=""><div><b>شعار بخلفية شفافة</b><small>SVG أو PNG ‏≥ 512px · فاتح وغامق</small></div><button class="b o sm">' + ic('upload') + 'تغيير</button></div>'
   '<label class="l" for="an">الاسم بالعربي</label><input class="i" id="an" value="مدرسة الأمل الدولية" style="margin-bottom:8px"><label class="l" for="en">الاسم بالإنجليزي</label><input class="i ltr" id="en" value="Al Amal International School">'
   '<h2 style="margin-top:14px">الألوان</h2>'
 + ''.join(f'<div class="cl"><span class="sw2" style="background:var(--{v})"></span>{n}<code>{c}</code><span class="bd {k}">{t}</span></div>' for v, n, c, k, t in [
     ('primary', 'الأساسي', 'primary', 'ok', 'تباين 9.8:1'), ('gold', 'الثانوي', 'gold', 'ok', 'تباين 5.1:1'), ('action', 'زرار الإجراء', 'action', 'wr', 'الغامق 3.9:1')])
 + '</div><div class="pnl glass"><h2>المعاينة</h2><div class="md2" role="group" aria-label="وضع المعاينة"><button aria-pressed="true">فاتح</button><button aria-pressed="false">غامق</button><button aria-pressed="false">EN</button></div>'
   '<div class="pv"><div class="s"><img src="' + CREST + '" alt=""><i class="a"></i><i></i><i></i><i></i></div><div class="c"><div class="k">حاضر النهارده<b>1,184</b></div><div class="k">غايب<b style="color:var(--flame)">22</b></div><button class="b p sm">تسجيل الحضور</button></div></div>'
   '<div class="hint">' + ic('info') + 'باقي الدرجات (tint, ink, hover) بتتولّد من اللونين وبتتفحص في الوضعين.</div></div></div>'
 + '</main></div></div>'),
'''
# BrandingEditor
تعديل هوية المدرسة (white-label): الشعار، الاسم عربي وإنجليزي، اللون الأساسي والثانوي. من لوحة المطوّرين وقت التجهيز، وبعدها مدير المدرسة يقدر يطلب تعديل.

- **الشعار:** SVG أو PNG شفاف ≥ 512px، والنظام بيعمل منه الـ favicon وأحجام التطبيق. لازم يتشاف على الفاتح والغامق.
- **الألوان:** المدخل لونين بس (أساسي + ثانوي). باقي التوكنز (tint, ink, hover, dark) بتتولّد منهم، وكل لون جنبه شارة التباين: `success` لو ≥ 4.5:1 في الوضعين، `warning` لو وضع منهم ناقص، والحفظ بيتمنع لو النص مش مقروء.
- **المعاينة:** sidebar + KPI + زرار أساسي، بفاتح/غامق/إنجليزي، بنفس التوكنز اللي هتتنشر.
- الهوية بتتحفظ في إعدادات المدرسة وبتتطبّق على: البوابات، الموقع العام، الإيميلات، قالب الـ PDF، كارت الطالب، وتطبيق الموبايل (من غير نشر جديد للويب؛ التطبيق بياخدها من الـ API).
- أحمر الشعلة والنجاح والتحذير ثابتين في المنصة ومش جزء من الهوية، عشان معناهم ميتغيرش.
''')

TK = [('fl', 'عالية', 'SUP-0192', 'تقارير الغياب مش بتطلع PDF', 'أكاديمية المستقبل', 'باقي 1:40 س', True),
      ('wr', 'متوسطة', 'SUP-0189', 'طلب إضافة مرحلة دراسية', 'مدرسة النيل الحديثة', 'باقي 18 س', False),
      ('mu', 'منخفضة', 'SUP-0185', 'تعديل نص إيميل الترحيب', 'مدارس أوليمبيك', 'باقي 3 أيام', False)]
w('SupportAccess', page(DEV, 620, 'تذاكر الدعم + الوصول المؤقت لبيانات مدرسة بإذن المدير', DEVCSS + '''
.g2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:12px}
.tk{display:block;padding:10px 12px;border-radius:14px;background:var(--surface-card);border:1px solid var(--border);color:inherit;text-decoration:none}.tk+.tk{margin-top:8px}
.tk.on{border-color:var(--primary);box-shadow:0 0 0 3px color-mix(in oklab,var(--primary) 15%,transparent)}
.tk .r1{display:flex;gap:6px;align-items:center;font-size:11px;color:var(--ink-muted)}.tk .r1 .t{margin-inline-start:auto}.tk .r1 .t.fl{color:var(--flame-ink);font-weight:700}
.tk b{display:block;font-size:13px;margin:4px 0 2px}.tk small{font-size:11px;color:var(--ink-muted)}
.acc{border-radius:16px;padding:14px}.acc h2{font:700 15px var(--font-sans);margin:0 0 2px}.acc>p{margin:0 0 12px;font-size:12px;color:var(--ink-muted)}
.f2{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:8px;margin-bottom:10px}
.seg{display:flex;padding:3px;border-radius:12px;background:color-mix(in oklab,var(--ink) 5%,transparent)}.seg button{flex:1;height:32px;white-space:nowrap;padding:0 6px;border:0;border-radius:9px;background:transparent;font:500 12px var(--font-sans);color:var(--ink-muted)}.seg .on{background:var(--surface-card);color:var(--ink);box-shadow:var(--shadow-card)}
.ap{display:flex;gap:10px;align-items:center;padding:10px;border-radius:12px;background:var(--warning-tint);color:var(--warning);font-size:12px;margin-bottom:10px}.ap b{color:var(--ink);display:block;font-size:13px}
.live{display:flex;gap:8px;align-items:center;padding:8px 10px;border-radius:12px;border:1px solid var(--border);font-size:12px;margin-top:10px}.live .end{margin-inline-start:auto}
''', '<div class="stage"><div class="dv">' + devside('التذاكر') + '<main class="mn"><div class="ttl"><div><h1>التذاكر</h1><small>من زرار «دعم المنصة» عند مدير كل مدرسة</small></div></div><div class="g2"><div>'
 + ''.join(f'<a class="tk{" on" if on else ""}" href="#"><div class="r1"><span class="bd {k}">{p}</span><code>{c}</code><span class="t{" fl" if k == "fl" else ""}">{ic("clock", style="width:13px;height:13px;vertical-align:-2px")} {s}</span></div><b>{t}</b><small>{sc}</small></a>' for k, p, c, t, sc, s, on in TK)
 + '</div><section class="acc glass"><h2>طلب وصول لبيانات المدرسة</h2><p>SUP-0192 · أكاديمية المستقبل. مفيش وصول من غير موافقة المدير.</p>'
   '<div class="f2"><div><span class="l">نوع الوصول</span><div class="seg"><button class="on">عرض بس</button><button>انتحال</button></div></div>'
   '<div><label class="l" for="du">المدة</label><select class="i" id="du"><option>ساعتين</option><option>24 ساعة</option></select></div></div>'
   '<label class="l" for="rs">السبب</label><input class="i" id="rs" value="مراجعة إعدادات تقرير الغياب للصف العاشر" style="margin-bottom:10px">'
   '<div class="ap">' + ic('hourglass') + '<div><b>مستني موافقة مدير المدرسة</b>اتبعت إشعار وإيميل لـ أ. هالة منصور من 12 دقيقة</div></div>'
   '<div class="row"><button class="b s sm" disabled>' + ic('lock') + 'الدخول (بعد الموافقة)</button><button class="b g sm">إلغاء الطلب</button></div>'
   '<div class="live">' + ic('history') + '<span>كل خطوة بتتسجّل في سجل التدقيق بتاع المدرسة نفسها</span><a class="end" href="#" style="color:var(--primary)">السجل</a></div></section></div>'
 + '</main></div></div>'),
'''
# SupportAccess
تذاكر الدعم الجاية من المدارس، وطلب الوصول المؤقت لبيانات مدرسة. المطوّرين تبع المنصة مش تبع أي مدرسة، فمفيش دخول على بيانات مدرسة غير من هنا.

- **التذكرة:** الأولوية (عالية `flame` / متوسطة `warning` / منخفضة)، الرقم، والوقت الباقي على الـ SLA. الوقت بيبقى `flame-ink` لما يقرب يخلص.
- **طلب الوصول:** النوع (عرض بس، أو انتحال مستخدم معيّن للدعم، وده بس للي مدير المطوّرين سمحله وللأدوار المسموحة)، المدة (ساعتين أو 24 ساعة)، والسبب، ومربوط بتذكرة.
- **موافقة المدير:** الطلب بيروح لمدير المدرسة (إشعار + إيميل) كـ `ApprovalRequest`. زرار الدخول disabled لحد الموافقة، والوصول بيتقفل لوحده لما المدة تخلص.
- **أثناء الوصول:** شريط ثابت فوق في بوابة المدرسة «جلسة دعم من فريق المنصة · عرض بس · باقي 1:32» (`EmergencyBanner` بلون `warning`)، وأي إجراء بيتسجل «فلان نيابة عن…» (`StatusTimeline`).
- كل خطوة (طلب، موافقة، دخول، خروج) بتتسجل في سجل التدقيق بتاع المدرسة نفسها، والمدير يقدر يشوفها ويقفل الجلسة في أي وقت.
''')

RL = [('Staging', 'ok', 'اتنشر واتجرّب', '2.4.1', '100%'), ('تجريبية: أوليمبيك', 'ok', 'شغّال من يومين · 0 أخطاء جديدة', '2.4.1', '100%'), ('باقي المدارس', 'go', 'جاري النشر · 1 من 3', '2.4.1', '33%')]
w('ReleaseRollout', page(DEV, 560, 'نشر الإصدارات: Staging ← مدرسة تجريبية ← الباقي، مع الرجوع', DEVCSS + '''
.rel{border-radius:16px;padding:14px;margin-bottom:12px}.rel .hd b{font-size:15px}
.pipe{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.stg{position:relative;padding:12px;border-radius:14px;background:var(--surface-card);border:1px solid var(--border)}
.stg::after{content:"";position:absolute;top:50%;inset-inline-end:-11px;width:10px;height:2px;background:var(--border-strong)}.stg:last-child::after{display:none}
.stg b{display:block;font-size:13px}.stg small{display:block;font-size:11px;color:var(--ink-muted);margin:2px 0 8px}
.bar{height:6px;border-radius:6px;background:var(--border);overflow:hidden}.bar i{display:block;height:100%;background:var(--success)}.stg.go .bar i{background:var(--primary)}
.stg .ic2{position:absolute;top:10px;inset-inline-end:10px;width:22px;height:22px;border-radius:50%;display:grid;place-items:center;background:var(--success-tint);color:var(--success)}.stg.go .ic2{background:var(--primary-tint);color:var(--primary)}.ic2 svg{width:14px;height:14px}
.chg{font-size:13px;margin:0;padding-inline-start:18px;line-height:24px}
''', '<div class="stage"><div class="dv">' + devside('الإصدارات') + '<main class="mn"><div class="ttl"><div><h1>الإصدارات</h1><small>صورة Docker واحدة من GitHub Actions، والنشر من Coolify</small></div><div class="end"><button class="b o sm">' + ic('history') + 'رجوع لـ 2.4.0</button><button class="b p sm">' + ic('arrow-end') + 'كمّل النشر</button></div></div>'
 + '<section class="rel glass"><div class="hd"><b>الإصدار <code>2.4.1</code></b><span class="bd pr">جاري النشر</span><small class="end">3 ديسمبر 2026</small></div><div class="pipe">'
 + ''.join(f'<div class="stg {k}"><span class="ic2">{ic("tick" if k == "ok" else "refresh")}</span><b>{n}</b><small>{s}</small><div class="bar"><i style="width:{p}"></i></div></div>' for n, k, s, v, p in RL)
 + '</div></section><section class="rel glass"><div class="hd"><b>إيه الجديد</b><small class="end">بيظهر للمديرين بعد التحديث</small></div><ul class="chg">'
   '<li>تصدير تقرير الغياب الشهري PDF بالقالب الرسمي.</li><li>تنبيه انتهاء تصريح الرياضة قبلها بأسبوعين.</li><li>إصلاح ترتيب الأسماء العربي في كشف الدرجات.</li></ul>'
   '<div class="hint">' + ic('shield-check') + 'الـ migrations متوافقة مع إصدار واحد قديم (expand → migrate → contract)، فالمدارس اللي لسه على 2.4.0 مش هتتأثر.</div></section>'
 + '</main></div></div>'),
'''
# ReleaseRollout
نشر إصدار جديد على المدارس بالترتيب: Staging ← المدرسة التجريبية ← باقي المدارس، مع إمكانية الرجوع.

- **المراحل:** 3 كروت جنب بعض بسهم بينهم. كل كارت: الاسم، الحالة بالكلام، شريط تقدّم (`success` خلص، `primary` شغّال)، وعلامة.
- «كمّل النشر» هو الزرار الأساسي الوحيد، و«رجوع لـ 2.4.0» ثانوي ومحتاج تأكيد. الرجوع بيبقى لمدرسة واحدة أو للكل.
- المدرسة التجريبية لازم تفضل شغالة مدة محددة (من الإعدادات) من غير أخطاء جديدة في Sentry قبل ما «كمّل» يتفتح.
- **إيه الجديد:** نقط قصيرة بالعربي والإنجليزي، بتظهر لمديرين المدارس بعد التحديث.
- كل مدرسة بتعرض رقم إصدارها (version endpoint)، وفي `DevSchools`.
- الـ migrations لازم تشتغل مع إصدار واحد قديم، لأن المدارس بتتحدّث في أوقات مختلفة.
''')

# ================================================================ Flutter mobile app
APPCSS = '''
.phones{display:flex;gap:18px;justify-content:center;flex-wrap:wrap}
.ph2{width:300px;height:620px;border-radius:44px;padding:10px;background:var(--surface-sidebar);box-shadow:var(--shadow-float);flex:none}
.scr{position:relative;width:100%;height:100%;border-radius:36px;overflow:hidden;background:var(--surface-page);display:flex;flex-direction:column;font-size:15px}
.sbar{display:flex;justify-content:space-between;align-items:center;padding:10px 22px 4px;font:700 12px var(--font-sans);direction:ltr}
.sbar i{width:80px;height:22px;border-radius:12px;background:var(--surface-sidebar)}
.abar{display:flex;align-items:center;gap:10px;padding:6px 16px 10px}.abar h1{font:700 20px/26px var(--font-sans);margin:0}.abar small{display:block;font-size:12px;color:var(--ink-muted)}
.abar .end{margin-inline-start:auto;display:flex;gap:4px}
.ib{width:40px;height:40px;border-radius:50%;border:0;background:transparent;color:var(--ink);display:grid;place-items:center;position:relative}.ib .dt{position:absolute;top:8px;inset-inline-end:9px;width:8px;height:8px;border-radius:50%;background:var(--flame);box-shadow:0 0 0 2px var(--surface-page)}
.body{flex:1;overflow:hidden;padding:0 14px}
.nb{display:flex;justify-content:space-around;padding:8px 6px 18px;background:var(--glass);-webkit-backdrop-filter:blur(var(--blur-md)) saturate(1.5);backdrop-filter:blur(var(--blur-md)) saturate(1.5);border-top:1px solid var(--glass-border)}
.nb a{display:flex;flex-direction:column;align-items:center;gap:2px;font:500 11px var(--font-sans);color:var(--ink-muted);text-decoration:none;min-width:56px}
.nb a span{width:56px;height:30px;border-radius:15px;display:grid;place-items:center}.nb a[aria-current]{color:var(--ink)}.nb a[aria-current] span{background:var(--gold-tint);color:var(--gold-ink)}
.tl{border-radius:20px;padding:14px;margin-bottom:10px}
'''
def nb(cur):
    return '<nav class="nb">' + ''.join(f'<a href="#"{" aria-current=\"page\"" if t == cur else ""}><span>{ic(i)}</span>{t}</a>' for i, t in [('home', 'الرئيسية'), ('calendar', 'الجدول'), ('wallet', 'المصروفات'), ('message', 'الرسائل')]) + '</nav>'
SB = '<div class="sbar"><span>9:41</span><i></i><span>100%</span></div>'

# The Flutter app previews below are retired: the mobile app is a PWA now (see PwaHome / PwaPatterns in gen_m9.py).
_retired = lambda *a: None

_retired('AppGuardianHome', page(APP, 680, 'تطبيق Flutter: الرئيسية لولي الأمر والطالب', APPCSS + '''
.kid{display:flex;gap:8px;margin-bottom:12px;overflow:hidden}.kc{display:flex;gap:8px;align-items:center;padding:6px 12px 6px 6px;border-radius:999px;background:var(--surface-card);border:1px solid var(--border);font:500 13px var(--font-sans);white-space:nowrap}
.kc.on{background:var(--primary);color:var(--surface-card);border-color:var(--primary)}.kc .av{width:28px;height:28px;font-size:12px}
.today{display:flex;align-items:center;gap:12px}.today .ring{width:56px;height:56px;border-radius:50%;display:grid;place-items:center;background:conic-gradient(var(--success) 0 96%,var(--border) 0);flex:none}
.today .ring b{width:44px;height:44px;border-radius:50%;background:var(--surface-card);display:grid;place-items:center;font:700 13px var(--font-sans)}
.today b.t{display:block;font-size:16px}.today span{font-size:13px;color:var(--ink-muted)}
.qa{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-bottom:10px}.qa a{display:flex;flex-direction:column;align-items:center;gap:6px;font:500 11px var(--font-sans);color:var(--ink);text-decoration:none}
.qa span{width:52px;height:52px;border-radius:16px;display:grid;place-items:center;background:var(--primary-tint);color:var(--primary)}
.it{display:flex;gap:10px;align-items:center;padding:10px 0;font-size:14px}.it+.it{border-top:1px solid var(--divider)}.it .x{width:36px;height:36px;border-radius:12px;display:grid;place-items:center;flex:none}
.it small{display:block;font-size:12px;color:var(--ink-muted)}.it .bd{margin-inline-start:auto}
.x.p{background:var(--primary-tint);color:var(--primary)}.x.g{background:var(--gold-tint);color:var(--gold-ink)}.x.f{background:var(--flame-tint);color:var(--flame-ink)}
.std{display:flex;flex-direction:column;gap:8px}.cls{display:flex;gap:10px;align-items:center;padding:10px 12px;border-radius:16px;background:var(--surface-card);border:1px solid var(--border);font-size:14px}
.cls.now{border-color:var(--gold);box-shadow:0 0 0 3px color-mix(in oklab,var(--gold) 25%,transparent)}.cls code{color:var(--ink-muted);width:44px}.cls small{display:block;font-size:12px;color:var(--ink-muted)}.cls .bd{margin-inline-start:auto}
.qr2{display:flex;align-items:center;gap:12px}.qr2 .q{background:var(--surface-card);color:var(--ink);padding:6px;border-radius:12px;border:1px solid var(--border)}
''', '<div class="stage"><div class="phones">'
 + '<div class="ph2"><div class="scr">' + SB + '<div class="abar"><div><small>صباح الخير</small><h1>أ. سامح</h1></div><div class="end"><button class="ib" aria-label="الإشعارات، 2 جديدة">' + ic('bell') + '<span class="dt"></span></button></div></div><div class="body">'
   '<div class="kid">' + ''.join(f'<span class="kc{" on" if i == 0 else ""}"><span class="av{" g" if i == 0 else ""}">{a}</span>{n}</span>' for i, (a, n) in enumerate([('م', 'مريم · 10/أ'), ('ع', 'عمر · 6/ب')])) + '</div>'
   '<div class="tl glass today"><span class="ring"><b class="num">96%</b></span><div><b class="t">مريم حاضرة النهارده</b><span>دخلت 7:42 · حضور الترم 96%</span></div></div>'
   '<div class="qa">' + ''.join(f'<a href="#"><span>{ic(i)}</span>{t}</a>' for i, t in [('book', 'الدرجات'), ('clipboard-check', 'الواجبات'), ('bus', 'الباص'), ('file-text', 'إذن غياب')]) + '</div>'
   '<div class="tl glass">' + ''.join(f'<div class="it"><span class="x {k}">{ic(i)}</span><div>{t}<small>{s}</small></div>{b}</div>' for k, i, t, s, b in [
       ('f', 'wallet', 'القسط التاني', 'آخر ميعاد 15 ديسمبر', '<span class="bd fl">مستحق</span>'), ('g', 'star', 'درجة الرياضيات', 'اختبار قصير · 18/20', ''), ('p', 'megaphone', 'رحلة الأقصر', 'محتاجة موافقتك', '<span class="bd pr">وافق</span>')]) + '</div>'
   '</div>' + nb('الرئيسية') + '</div></div>'
 + '<div class="ph2"><div class="scr">' + SB + '<div class="abar"><div><small>يوسف · 10/أ</small><h1>جدول النهارده</h1></div><div class="end"><button class="ib" aria-label="الإشعارات">' + ic('bell') + '</button></div></div><div class="body"><div class="std">'
   + ''.join(f'<div class="cls{" now" if n else ""}"><code class="num">{t}</code><div>{s}<small>{r}</small></div>{"<span class=\"bd gd\">دلوقتي</span>" if n else ""}</div>' for t, s, r, n in [
       ('8:00', 'رياضيات', 'أ. منى · فصل 204', False), ('8:50', 'إنجليزي', 'Ms. Sara · 204', True), ('9:40', 'علوم', 'معمل 2', False), ('10:30', 'تدريب كرة قدم', 'الملعب · المدرب كريم', False)])
   + '<div class="tl glass qr2"><span class="q">' + qr(11, size=74) + '</span><div><b>كارت الحضور</b><div class="mu" style="font-size:12px">اعرضه على البوابة · بيتغيّر كل 30 ثانية</div></div></div>'
   '</div></div>' + nb('الجدول') + '</div></div>'
 + '</div></div>'),
'''
# AppGuardianHome
الشاشة الرئيسية في تطبيق الموبايل (Flutter، المرحلة التانية بعد الـ PWA): لولي الأمر وللطالب. نفس الـ API ونفس التوكنز.

- **الإطار:** App bar كبير (التحية + الاسم 20/26) وجرس فيه نقطة `flame` للجديد، والـ bottom navigation زجاج بـ 4 أقسام. المختار عليه حبة (pill) `gold-tint`، زي `BottomNav` في الويب.
- **ولي الأمر:** شرايح الأولاد فوق (المختار `primary`)، كارت «النهارده» بدايرة الحضور، اختصارات (الدرجات، الواجبات، الباص، إذن غياب)، وقايمة «محتاج منك»: قسط مستحق `flame`، درجة جديدة `gold`، موافقة رحلة `primary`.
- **الطالب:** جدول النهارده والحصة الحالية بإطار ذهبي، وكارت الحضور QR بيتغيّر كل 30 ثانية (`IdCard`). الـ QR بلون `ink` على `surface-card` زي `IdCard`، والشاشة بتعلّي الإضاءة وهو مفتوح.
- body-lg (15–16px) للنصوص، ومساحة لمس ≥ 48dp، ودعم تكبير الخط من إعدادات الموبايل.
- العربي RTL افتراضي لأولياء الأمور، و `Directionality` بيقلب كل حاجة. الأرقام والتواريخ بـ `intl` حسب لغة المدرسة.
- الهوية (الشعار والألوان والاسم) جاية من الـ API، فتطبيق واحد في المتجر بيشتغل لكل مدرسة بعد ما يختار المدرسة أو يفتح من لينك الدعوة.
''')

_retired('AppPatterns', page(APP, 680, 'أنماط الموبايل: Bottom sheet، Snackbar، دخول بالبصمة، إذن الإشعارات، بدون نت', APPCSS + '''
.scrim{position:absolute;inset:0;background:var(--scrim)}
.sheet{position:absolute;inset-inline:0;bottom:0;border-radius:28px 28px 0 0;background:var(--surface-card);padding:8px 18px 22px;box-shadow:var(--shadow-float)}
.grab{width:36px;height:4px;border-radius:4px;background:var(--border-strong);margin:4px auto 12px}
.sheet h2{font:700 17px var(--font-sans);margin:0 0 4px}.sheet p{margin:0 0 12px;font-size:13px;color:var(--ink-muted)}
.opt{display:flex;gap:10px;align-items:center;padding:12px;border-radius:14px;border:1px solid var(--border);margin-bottom:8px;font-size:14px}.opt.on{border-color:var(--primary);background:var(--primary-tint)}
.opt .rd{margin-inline-start:auto;width:20px;height:20px;border-radius:50%;border:2px solid var(--border-strong)}.opt.on .rd{border:6px solid var(--primary)}
.sheet .b{width:100%;height:48px}
.snack{position:absolute;inset-inline:14px;bottom:86px;display:flex;align-items:center;gap:10px;padding:12px 14px;border-radius:14px;background:var(--ink);color:var(--surface-page);font-size:13px}
.snack a{margin-inline-start:auto;color:var(--gold);font-weight:700;text-decoration:none}
.bio{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:24px}
.bio img{width:96px;margin-bottom:12px}.bio h1{font:700 20px var(--font-sans);margin:0 0 4px}.bio p{font-size:13px;color:var(--ink-muted);margin:0 0 22px}
.fp{width:84px;height:84px;border-radius:50%;display:grid;place-items:center;background:var(--primary-tint);color:var(--primary);margin-bottom:12px;box-shadow:0 0 0 10px color-mix(in oklab,var(--primary) 8%,transparent)}.fp svg{width:40px;height:40px}
.bio .b{width:100%;height:48px;margin-top:6px}
.off{display:flex;gap:8px;align-items:center;padding:8px 14px;font-size:12px;background:var(--warning-tint);color:var(--warning)}.off b{color:var(--ink)}
.perm{border-radius:20px;padding:16px;margin:12px 0;text-align:center}.perm .x{width:52px;height:52px;border-radius:16px;margin:0 auto 10px;display:grid;place-items:center;background:var(--gold-tint);color:var(--gold-ink)}
.perm b{font-size:15px}.perm p{font-size:13px;color:var(--ink-muted);margin:4px 0 12px}.perm .b{width:100%}
.ptr{display:flex;justify-content:center;padding:6px}.ptr span{width:32px;height:32px;border-radius:50%;background:var(--surface-card);box-shadow:var(--shadow-card);display:grid;place-items:center;color:var(--primary)}
''', '<div class="stage"><div class="phones">'
 + '<div class="ph2"><div class="scr">' + SB + '<div class="abar"><div><small>مريم · 10/أ</small><h1>الحضور</h1></div></div><div class="body"></div>' + nb('الرئيسية')
   + '<div class="scrim"></div><div class="sheet" role="dialog" aria-labelledby="st"><div class="grab"></div><h2 id="st">طلب إذن غياب</h2><p>الخميس 5 ديسمبر · هيوصل لشؤون الطلاب</p>'
   + ''.join(f'<div class="opt{" on" if i == 0 else ""}" role="radio" aria-checked="{"true" if i == 0 else "false"}">{ic(c)}{t}<span class="rd"></span></div>' for i, (c, t) in enumerate([('stethoscope', 'ظرف صحي'), ('users', 'ظرف عائلي'), ('flag', 'سبب تاني')]))
   + '<button class="b p">' + ic('send') + 'ابعت الطلب</button></div></div></div>'
 + '<div class="ph2"><div class="scr">' + SB + '<div class="bio"><img src="' + CREST + '" alt="شعار المدرسة"><h1>أهلًا تاني، أ. سامح</h1><p>افتح بالبصمة أو بالوش</p>'
   '<span class="fp">' + '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 11v4M8.5 8.5A5 5 0 0 1 17 12v2M7 12a5 5 0 0 1 .3-1.7M9 17c.6-1 1-2.3 1-3.5V12a2 2 0 0 1 4 0v1.5c0 2-.5 3.8-1.5 5.5M5 9a8 8 0 0 1 14 3v1M15.5 18.5c.3-.8.5-1.6.5-2.5"/></svg>'
   + '</span><button class="b p">' + ic('lock') + 'افتح التطبيق</button><button class="b g">الدخول بكلمة السر</button></div></div></div>'
 + '<div class="ph2"><div class="scr">' + SB + '<div class="off" role="status">' + ic('wifi-off') + '<span><b>مفيش إنترنت.</b> بتشوف آخر بيانات من 10:12</span></div>'
   '<div class="abar"><div><h1>الإشعارات</h1></div></div><div class="body"><div class="ptr"><span>' + ic('refresh') + '</span></div>'
   '<div class="perm glass"><div class="x">' + ic('bell') + '</div><b>فعّل الإشعارات</b><p>عشان يوصلك الغياب والدرجات وأي طوارئ أول بأول.</p><button class="b p">' + ic('bell') + 'تفعيل</button><button class="b g" style="margin-top:4px">مش دلوقتي</button></div></div>'
   + nb('الرسائل') + '<div class="snack" role="status">' + ic('tick') + 'اتبعت طلب الإذن<a href="#">تراجع</a></div></div></div>'
 + '</div></div>'),
'''
# AppPatterns
الأنماط الخاصة بتطبيق Flutter اللي مالهاش مقابل مباشر في الويب.

- **Bottom sheet:** بدل الـ `Dialog` و `Drawer` على الموبايل. زوايا 28 فوق، مقبض للسحب، عنوان + سطر توضيح، اختيارات بمساحة لمس كاملة، وزرار أساسي واحد بعرض الشاشة 48dp. الخلفية `scrim`، والسحب لتحت يقفل.
- **Snackbar:** تأكيد بعد إجراء (بدل `Toast`)، فوق الـ bottom nav، لون `ink` معكوس، ومعاه «تراجع» ذهبي لو الإجراء يترجع. 4 ثواني، و `Semantics(liveRegion)`.
- **الدخول بالبصمة / الوش:** بعد أول دخول بكلمة السر + 2FA، المستخدم يقدر يفعّل `local_auth`. الشعار واسم المستخدم، دايرة البصمة `primary-tint`، وبديل «بكلمة السر» دايمًا موجود. الـ tokens في `flutter_secure_storage` بس.
- **إذن الإشعارات:** كارت بيشرح الفايدة قبل ما يطلع طلب النظام، و«مش دلوقتي» من غير ما نسأل تاني لمدة أسبوع. الإشعارات من FCM، والطوارئ بصوت مختلف.
- **من غير إنترنت:** شريط `warning-tint` فوق «بتشوف آخر بيانات من…». القراية من الكاش المحلي، والكتابة (زي إدخال النتايج للمدرب، `QuickEntry`) بتتحفظ وتتبعت لما النت يرجع، زي `OfflineState`.
- **السحب للتحديث:** `RefreshIndicator` بلون `primary` على كارت.

## ربط التوكنز بـ Flutter

- `ThemeData(useMaterial3: true)` بـ `ColorScheme` لكل وضع: `primary` ← primary، `secondary` ← gold، `error` ← flame، `surface` ← surface-card، `onSurface` ← ink، `outline` ← border.
- الألوان اللي مش في Material (success, warning, gold-ink, glass, sidebar, chart-*) في `ThemeExtension<OisColors>` واحد، وكلها جاية من نفس `tokens.json` بسكريبت توليد، ومن غير ألوان مكتوبة في الـ widgets.
- الخط Tajawal (`google_fonts` أو مضمّن)، وأحجام `TextTheme` من نفس سلم الخطوط، والمسافات من `space-*` في `OisSpacing`.
- الزجاج: `BackdropFilter` على الـ bottom nav والـ app bar بس، مع بديل لون ثابت لو الجهاز ضعيف أو «تقليل الحركة/الشفافية» مفعّل.
''')

print('m6 ok')
