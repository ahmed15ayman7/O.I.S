import os
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from common import page
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','components')+'/'
def w(name,html,readme):
    os.makedirs(P+name,exist_ok=True);open(P+name+'/preview.html','w').write(html);open(P+name+'/README.md','w').write(readme)

# 1 RingsChart
w('RingsChart',page((300,'حلقات متداخلة: نسبة لكل مرحلة + الإجمالي في النص'),'440px','''
.wrap{display:flex;align-items:center;gap:var(--space-6)}
.trk{fill:none;stroke:var(--chart-other);stroke-opacity:.22}
.arc{fill:none;stroke-linecap:round;cursor:pointer;transition:stroke-width .15s}
.arc:hover,.arc:focus{stroke-width:16;outline:none}
@media (prefers-reduced-motion:no-preference){.arc{animation:g 1s cubic-bezier(.2,.7,.2,1) both}.arc:nth-of-type(2n){animation-delay:.1s}@keyframes g{from{stroke-dashoffset:var(--len)}}}
.ctr{font:700 22px/1 var(--font-sans);fill:var(--ink)}.ctl{font:400 12px var(--font-sans);fill:var(--ink-muted)}
ul{list-style:none;margin:0;padding:0;display:grid;gap:var(--space-3);flex:1}
li{display:grid;grid-template-columns:12px 1fr auto;gap:8px;align-items:center;font-size:13px}
li i{width:12px;height:12px;border-radius:4px}li b{font:700 16px var(--font-sans);font-variant-numeric:tabular-nums}
li small{grid-column:2/4;color:var(--ink-muted);font-size:12px;margin-top:-6px}
''','''<div class="h"><b>الحضور النهارده حسب المرحلة</b><span>07:45 ص</span></div>
<div class="wrap"><svg id="s" width="180" height="180" viewBox="0 0 200 200" role="img"></svg><ul id="l"></ul></div>''','''
const d=[["ابتدائي",518,540,'--chart-1'],["إعدادي",353,380,'--chart-2'],["ثانوي",276,310,'--chart-3']],R=[88,70,52],SW=12;
let g='',li='',tot=0,all=0;
d.forEach((v,i)=>{const r=R[i],Cc=2*Math.PI*r,p=v[1]/v[2],L=Cc*p;tot+=v[1];all+=v[2];
g+=`<circle class="trk" cx="100" cy="100" r="${r}" stroke-width="${SW}"/>`;
g+=`<circle class="arc" tabindex="0" data-i="${i}" cx="100" cy="100" r="${r}" stroke-width="${SW}" stroke="var(${v[3]})" stroke-dasharray="${L} ${Cc}" style="--len:${L}" transform="${rtl?'translate(200 0) scale(-1 1) ':''}rotate(-90 100 100)" aria-label="${v[0]} ${(p*100).toFixed(1)}%"/>`;
li+=`<li><i style="background:var(${v[3]})"></i><span>${v[0]}</span><b>${fmt(+(p*100).toFixed(1))}%</b><small>${fmt(v[1])} من ${fmt(v[2])} طالب</small></li>`});
const pc=tot/all*100;
g+=`<text class="ctr" id="n" x="100" y="102" text-anchor="middle">0%</text><text class="ctl" x="100" y="120" text-anchor="middle">المدرسة كلها</text>`;
const s=document.getElementById('s');s.innerHTML=g;s.setAttribute('aria-label','نسبة الحضور: '+d.map(v=>v[0]+' '+(v[1]/v[2]*100).toFixed(1)+'%').join('، ')+'، والإجمالي '+pc.toFixed(1)+'%');
document.getElementById('l').innerHTML=li;count(document.getElementById('n'),pc,1,'%');
s.querySelectorAll('.arc').forEach(a=>{const v=d[a.dataset.i],h=()=>v[0]+'<b>'+fmt(+(v[1]/v[2]*100).toFixed(1))+'%</b>'+fmt(v[1])+' حاضر · '+fmt(v[2]-v[1])+' غايب';
a.addEventListener('pointermove',e=>tipE(h(),e));a.addEventListener('pointerleave',hide);
a.addEventListener('focus',()=>{const r=a.getBoundingClientRect();tip(h(),r.left+r.width/2,r.top)});a.addEventListener('blur',hide)});
'''),'''# RingsChart
حلقات متداخلة، كل حلقة نسبة من 100%، والإجمالي في النص. مناسبة لـ 2–3 نسب بتتقارن ببعض: الحضور حسب المرحلة، تسليم الواجبات حسب الصف، تقدّم المنهج.

- **الألوان:** `chart-1` ثم `chart-2` ثم `chart-3` بالترتيب ده دايمًا، ومفيش أكتر من 3 حلقات. المسار تحت كل حلقة `chart-other` شفافية 22%.
- **الأرقام جنب الرسم** (اسم + نسبة + العدد) فاللون مش هو الوسيلة الوحيدة للتمييز. الأرقام بلون `ink` مش بلون الحلقة.
- **الحلقة بتبدأ من فوق** وبتلف مع اتجاه الصفحة (عكس عقارب الساعة في العربي).
- **التفاعل:** hover أو Tab على الحلقة يتخنها ويطلع تلميح بالحاضر والغايب.
- **الحركة:** الحلقات بتترسم مرة واحدة والرقم اللي في النص بيعد لحد قيمته، ومن غير حركة مع «تقليل الحركة».
- **Recharts:** `RadialBarChart` بـ `innerRadius`/`outerRadius` و `background`.
''')

# 2 GaugeChart
w('GaugeChart',page((300,'نص دايرة: نسبة متحصلة + علامة المستهدف'),'380px','''
.trk{fill:none;stroke:var(--chart-other);stroke-opacity:.22;stroke-width:18;stroke-linecap:round}
.val{fill:none;stroke:var(--chart-1);stroke-width:18;stroke-linecap:round}
@media (prefers-reduced-motion:no-preference){.val{animation:g 1.1s cubic-bezier(.2,.7,.2,1) both}@keyframes g{from{stroke-dasharray:0 100}}}
.tg{stroke:var(--gold-ink);stroke-width:2}.tgl{fill:var(--gold-ink);font:500 11px var(--font-sans)}
.big{font:700 34px/1 var(--font-sans);fill:var(--ink)}.sub{font:400 12px var(--font-sans);fill:var(--ink-muted)}
.st{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:var(--space-3);border-top:1px solid var(--border);padding-top:var(--space-3)}
.st div{font-size:12px;color:var(--ink-muted)}.st b{display:block;font:700 15px var(--font-sans);color:var(--ink);font-variant-numeric:tabular-nums}
.st .late b{color:var(--flame-ink)}.st .late span::before{content:"";display:inline-block;width:6px;height:6px;border-radius:50%;background:var(--flame);margin-inline-end:4px;vertical-align:2px}
''','''<div class="h"><b>تحصيل رسوم الترم التاني</b><span>حتى 3 ديسمبر</span></div>
<svg id="s" width="100%" viewBox="-40 -14 320 154" role="img"></svg>
<div class="st"><div>اتحصّل<b class="num">2,190,000</b></div><div>متبقي<b class="num">810,000</b></div><div class="late"><span>متأخر</span><b class="num">124,500</b></div></div>''','''
const v=73,tgt=80,cx=120,cy=124,r=96,s=document.getElementById('s');
const sx=x=>rtl?x:240-x; // RTL: يبدأ من اليمين
const pt=(f,rr)=>{const a=Math.PI*f;return [sx(cx+rr*Math.cos(a)),cy-rr*Math.sin(a)]};
const A=pt(0,r),B=pt(1,r),sw=rtl?0:1,arc=`M${A} A${r} ${r} 0 0 ${sw} ${B}`;
const t1=pt(tgt/100,r-16),t2=pt(tgt/100,r+14),tl=pt(tgt/100,r+18),lft=tl[0]<120,anc=lft?(rtl?'start':'end'):(rtl?'end':'start');
s.innerHTML=`<path class="trk" d="${arc}"/><path class="val" d="${arc}" pathLength="100" stroke-dasharray="${v} 100"/>
<line class="tg" x1="${t1[0]}" y1="${t1[1]}" x2="${t2[0]}" y2="${t2[1]}"/><text class="tgl" x="${tl[0]+(lft?-4:4)}" y="${tl[1]}" text-anchor="${anc}">المستهدف ${fmt(tgt)}%</text>
<text class="big" id="n" x="120" y="112" text-anchor="middle">0%</text><text class="sub" x="120" y="132" text-anchor="middle">من 3,000,000 ج.م</text>`;
s.setAttribute('aria-label',`اتحصّل ${v}% من رسوم الترم، والمستهدف ${tgt}%`);count(document.getElementById('n'),v,0,'%');
document.querySelectorAll('.st b').forEach(b=>b.textContent=fmt(+b.textContent.replace(/,/g,'')));
s.addEventListener('pointermove',e=>tipE('اتحصّل<b>'+fmt(v)+'%</b>'+(v<tgt?'ناقص '+fmt(tgt-v)+'% على المستهدف':'عدّى المستهدف'),e));s.addEventListener('pointerleave',hide);
'''),'''# GaugeChart
نص دايرة لنسبة واحدة ليها مستهدف: تحصيل الرسوم، تقدّم المنهج، نسبة النجاح. لو مفيش مستهدف استخدم KpiCard بدلها.

- **قيمة واحدة بس** بلون `chart-1`، والمسار `chart-other` شفافية 22%. سُمك 18 وأطراف مدورة.
- **المستهدف** شَرطة قصيرة على القوس بلون `gold-ink` ومكتوب جنبها «المستهدف 80%».
- **الامتلاء بيبدأ من بداية الصفحة** (اليمين في العربي).
- **الأرقام تحت الرسم** بالمبالغ الفعلية. «متأخر» هو الرقم الوحيد بأحمر الشعلة (`flame-ink` + نقطة `flame`) لأنه اللي محتاج تصرف.
- **الحركة:** القوس بيتملي والرقم بيعد مرة واحدة. مع «تقليل الحركة» بيظهر على طول.
- **Recharts:** `RadialBarChart` بـ `startAngle=0 endAngle=180` (وبالعكس في الإنجليزي)، والمستهدف `ReferenceDot` أو SVG مخصص.
''')
