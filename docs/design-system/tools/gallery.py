import json,re
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
tok=json.load(open(P+'tokens.json'))
names=set()
def walk(o):
    if isinstance(o,dict):
        if 'name' in o and 'value' in o: names.add(o['name'])
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
walk(tok)
for f in ['WaveAreaChart','BarChart']+'RingsChart GaugeChart TargetBars AttendanceHeatmap FunnelBars DonutChart SparkKpi StreamChart'.split():
    for m in re.findall(r'var\((--[a-z0-9-]+)',open(P+f'components/{f}/preview.html').read()): names.add(m[2:])
C=[
("WaveAreaChart","منحنى متموج","اتجاه رقم واحد عبر الوقت",["سلسلة `chart-1`/`primary` بمساحة 12% تحتها، وخط الحد متقطع بالأحمر.","آخر نقطة بالأحمر بس لو تحت الحد، ورقمها مكتوب.","سلسلتين بالكتير (الحالية والسنة اللي فاتت متقطعة)، ومحور واحد."]),
("BarChart","أعمدة","مقارنة قيم قليلة (أيام، فصول)",["أعمدة رفيعة وأطرافها مدورة 4px من فوق بس.","رقم واحد مكتوب على العمود المهم، والباقي في التلميح.","ابدأ المحور من صفر دايمًا."]),
("TargetBars","أعمدة بمستهدف","رقم بيتراكم شهريًا قدام مستهدف",["الشهر الحالي `chart-1` كامل، والباقي مخفف 38%، والجاي مسار فاضي.","المستهدف خط `gold-ink` متقطع واسمه عليه.","الإجمالي فوق الرسم ومعاه المقارنة بالسنة اللي فاتت."]),
("StreamChart","مرآة (فوق/تحت)","حاجتين عكس بعض على مدار اليوم",["فوق `chart-1` وتحت `chart-2`، وطبقتين بالكتير في كل ناحية (85% و25%).","نفس المقياس فوق وتحت، والذروة بس مكتوبة.","الـ legend فوق الرسم دايمًا."]),
("RingsChart","حلقات متداخلة","2–3 نسب بتتقارن + الإجمالي",["`chart-1` ثم `chart-2` ثم `chart-3`، والمسار `chart-other` 22%.","الاسم والنسبة والعدد جنب الرسم، مش بلون الحلقة.","بتبدأ من فوق وبتلف مع اتجاه الصفحة."]),
("GaugeChart","نص دايرة (عداد)","نسبة واحدة ليها مستهدف",["قيمة واحدة `chart-1`، وعلامة المستهدف `gold-ink`.","المبالغ الفعلية تحت الرسم، و«متأخر» بس بالأحمر.","لو مفيش مستهدف استخدم KpiCard."]),
("DonutChart","دونات بفواصل","توزيع على 2–4 أجزاء",["3 ألوان بالترتيب، والرابع دايمًا «أخرى» `chart-other`.","فاصل 1.2% بين الأجزاء، وقايمة بالقيم جنبه.","أكتر من 4 أجزاء؟ استخدم أعمدة أفقية."]),
("FunnelBars","قمع مراحل","مراحل workflow (القبول، المواهب)",["لون واحد بيغمق مع التقدّم (38% → 100%).","العدد والنسبة من الإجمالي في الآخر، ونسبة الخروج بين كل مرحلتين.","أكبر تسرّب بس بالأحمر."]),
("AttendanceHeatmap","خريطة أيام","أنماط يومية على أسابيع",["لون واحد بـ 5 درجات ثابتة، الأغمق = أعلى.","الأيام تحت الحد عليها نقطة حمرا + شرح تحت.","في بروفايل الطالب: حاضر/متأخر/غايب بدل الدرجات."]),
("SparkKpi","KPI بأعمدة كبسولة","رقم كبير + اتجاهه آخر 12 أسبوع",["الأعمدة `chart-1` مخففة، والأسبوع الحالي `chart-2`.","مفيش محور: للاتجاه بس، والرقم في التلميح.","التغيير أخضر لو كويس، أحمر لو وحش، رمادي لو محايد."]),
]
data=[]
for f,t,u,n in C:
    h=open(P+f'components/{f}/preview.html').read().split('\n',1)[1]
    data.append({"id":f,"t":t,"u":u,"n":n,"h":h})
js=json.dumps(data,ensure_ascii=False).replace('</','<\\/')
html='''<!-- @dsCard group="البيانات" height=2700 subtitle="كل أنواع الرسوم في مكان واحد، وتحت كل نوع ملاحظاته" -->
<!doctype html><html><head><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700&display=swap"><style>
body{margin:0;font-family:var(--font-sans);background:var(--surface-page);color:var(--ink)}*{box-sizing:border-box}
.pg{padding:var(--space-4);direction:rtl}
.hd{display:flex;justify-content:space-between;align-items:end;flex-wrap:wrap;gap:12px;margin-block-end:var(--space-4)}
.hd h1{font:700 24px/32px var(--font-sans);margin:0}.hd p{margin:4px 0 0;font-size:13px;color:var(--ink-muted)}
.pal{display:flex;gap:6px;align-items:center;font-size:12px;color:var(--ink-muted)}.pal i{width:18px;height:18px;border-radius:5px;display:inline-block}
.rules{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:8px;margin-block-end:var(--space-4)}
.rules div{background:var(--surface-card);border:1px solid var(--border);border-radius:var(--radius-md);padding:10px 12px;font-size:12px;line-height:18px;color:var(--ink-muted)}
.rules b{display:block;color:var(--ink);font-size:13px;margin-block-end:2px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(440px,1fr));gap:var(--space-4)}
.tile{background:var(--surface-card);border:1px solid var(--border);border-radius:var(--radius-lg);overflow:hidden;display:flex;flex-direction:column}
.th{display:flex;justify-content:space-between;align-items:baseline;gap:8px;padding:12px 16px;border-bottom:1px solid var(--border)}
.th b{font:700 15px var(--font-sans)}.th code{font-size:11px;color:var(--primary);background:var(--primary-tint);padding:2px 8px;border-radius:var(--radius-pill);direction:ltr}
.use{font-size:12px;color:var(--ink-muted);padding:8px 16px 0}
iframe{border:0;width:100%;display:block;background:transparent}
ul{margin:0;padding:10px 16px 14px;padding-inline-start:30px;font-size:12.5px;line-height:20px;border-top:1px dashed var(--border);margin-top:auto}
ul code{font-size:11px;background:var(--surface-page);padding:0 4px;border-radius:4px;direction:ltr;display:inline-block}
</style></head><body><div class="pg">
<div class="hd"><div><h1>الرسوم البيانية</h1><p>10 أنواع بهوية O.I.S. — كل نوع موجود كمكوّن لوحده بنفس الاسم.</p></div>
<div class="pal">ترتيب الألوان<i style="background:var(--chart-1)"></i><i style="background:var(--chart-2)"></i><i style="background:var(--chart-3)"></i><i style="background:var(--chart-other)"></i>«أخرى»</div></div>
<div class="rules">
<div><b>الألوان بترتيب ثابت</b>chart-1 ثم 2 ثم 3، وأكتر من 3 سلاسل تتجمع في «أخرى». اللون بيتبع الحاجة مش ترتيبها.</div>
<div><b>الأحمر للتصرف بس</b>أحمر الشعلة مش لون سلسلة: للقيمة اللي تحت الحد أو المتأخرة، ومعاه كلمة أو أيقونة.</div>
<div><b>محور واحد</b>ممنوع رسم بمحورين. مقياسين مختلفين = رسمين.</div>
<div><b>الكلام بلون الكلام</b>الأرقام والأسماء بـ ink و ink-muted، مش بلون السلسلة.</div>
<div><b>تفاعل وإتاحة</b>تلميح عند الوقوف، الكيبورد بيوصل، aria-label بالقيم، وزرار «عرض كجدول».</div>
<div><b>حركة مرة واحدة</b>الرسم بيظهر بحركة أقل من ثانية، ومن غير حركة مع «تقليل الحركة».</div>
</div>
<div class="grid" id="g"></div></div>
<script>
const D=__DATA__,N=__NAMES__;
const md=s=>s.replace(/`([^`]+)`/g,'<code>$1</code>');
const g=document.getElementById('g'),frames=[];
D.forEach(d=>{const t=document.createElement('section');t.className='tile';
t.innerHTML=`<div class="th"><b>${d.t}</b><code>${d.id}</code></div><div class="use">إمتى: ${d.u}</div><iframe title="${d.t}" loading="lazy"></iframe><ul>${d.n.map(x=>'<li>'+md(x)+'</li>').join('')}</ul>`;
g.appendChild(t);const f=t.querySelector('iframe');frames.push(f);
f.addEventListener('load',()=>{sync(f);fit(f)});f.srcdoc=d.h});
function sync(f){const doc=f.contentDocument;if(!doc)return;const cs=getComputedStyle(document.documentElement),r=doc.documentElement;
N.forEach(n=>{const v=cs.getPropertyValue('--'+n);if(v)r.style.setProperty('--'+n,v.trim())});
r.style.colorScheme=cs.colorScheme;doc.body&&(doc.body.style.background='transparent');}
function fit(f){const doc=f.contentDocument;if(!doc||!doc.body)return;const h=()=>{f.style.height=doc.documentElement.scrollHeight+'px'};h();
try{new ResizeObserver(h).observe(doc.body)}catch(e){}}
const resync=()=>frames.forEach(sync);
new MutationObserver(resync).observe(document.documentElement,{attributes:true});
document.body&&new MutationObserver(resync).observe(document.body,{attributes:true});
matchMedia('(prefers-color-scheme: dark)').addEventListener('change',resync);
</script></body></html>'''
html=html.replace('__DATA__',js).replace('__NAMES__',json.dumps(sorted(names)))
import os;os.makedirs(P+'components/Charts',exist_ok=True)
open(P+'components/Charts/preview.html','w').write(html)
open(P+'components/Charts/README.md','w').write('''# Charts
صفحة واحدة بتجمع كل أنواع الرسوم في نظام التصميم (10 أنواع)، وتحت كل نوع: إمتى يتستخدم، وألوانه، وقاعدته الأساسية. ده المرجع اللي تختار منه قبل ما تبني أي رسم أو dashboard.

| النوع | المكوّن | إمتى |
|---|---|---|
'''+''.join(f'| {t} | {f} | {u} |\n' for f,t,u,n in C)+'''
**القواعد المشتركة:**
- ألوان الرسوم بترتيب ثابت: `chart-1` ثم `chart-2` ثم `chart-3`، و`chart-other` لـ «أخرى» والمسارات. اتراجعوا بمدقق الألوان في الوضعين.
- أحمر الشعلة مش لون سلسلة: للقيمة اللي محتاجة تصرف بس، ومعاه كلمة أو نقطة.
- محور واحد في الرسم، والأرقام والأسماء بلون الكلام (`ink`/`ink-muted`).
- كل رسم: تلميح، كيبورد، `aria-label` بالقيم، «عرض كجدول»، وحركة مرة واحدة تتشال مع «تقليل الحركة».
- مفيش 3D في الرسوم ولا في لوحات التحكم.

كل نوع موجود كمكوّن لوحده بملف شرح كامل. المعاينة هنا بتعرض نفس المكوّنات جوه iframe وبتنقل لها ألوان الوضع الحالي.
''')
print(len(html))
