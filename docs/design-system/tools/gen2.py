import os
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from common import page
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','components')+'/'
def w(name,html,readme):
    os.makedirs(P+name,exist_ok=True);open(P+name+'/preview.html','w').write(html);open(P+name+'/README.md','w').write(readme)

# 3 TargetBars
w('TargetBars',page((330,'أعمدة بمسار + الشهر الحالي مميز + خط المستهدف'),'580px','''
.top{display:flex;align-items:baseline;gap:10px;margin-block-end:var(--space-2)}
.top b{font:700 28px/1 var(--font-sans);font-variant-numeric:tabular-nums}.top span{font-size:12px;color:var(--ink-muted)}
.chip{font-size:12px;padding:2px 8px;border-radius:var(--radius-pill);background:var(--success-tint);color:var(--success)}
.trk{fill:var(--chart-other);fill-opacity:.16}
.bar{fill:color-mix(in oklab,var(--chart-1) 38%,var(--surface-card));transition:fill .15s}
.bar.cur{fill:var(--chart-1)}
.col:hover .bar{fill:var(--chart-1)}
.tg{stroke:var(--gold-ink);stroke-width:1.5;stroke-dasharray:5 4}.tgl{fill:var(--gold-ink);font:500 11px var(--font-sans)}
.vl{fill:var(--ink);font:700 12px var(--font-sans);paint-order:stroke;stroke:var(--surface-card);stroke-width:4px;stroke-linejoin:round}
@media (prefers-reduced-motion:no-preference){.bar{transform-box:fill-box;transform-origin:bottom;animation:g .7s cubic-bezier(.2,.7,.2,1) both}@keyframes g{from{transform:scaleY(0)}}}
''','''<div class="h"><b>تحصيل الرسوم الشهري</b><span>بالألف جنيه · 2026/2027</span></div>
<div class="top"><b id="tot">0</b><span>ألف ج.م لحد دلوقتي</span><span class="chip">↑ 4% عن السنة اللي فاتت</span></div>
<svg id="s" width="100%" viewBox="0 0 540 210" role="img"></svg>''','''
const d=[["سبتمبر",410],["أكتوبر",372],["نوفمبر",338],["ديسمبر",296],["يناير",0],["فبراير",0],["مارس",0],["أبريل",0],["مايو",0],["يونيو",0]],cur=3,tgt=350,max=450;
const W=540,H=210,pb=26,pt=22,bw=22,step=(W-20)/d.length,X=i=>{const x=10+step*i+step/2;return rtl?W-x:x},Y=v=>H-pb-(v/max)*(H-pb-pt);
let g='';
g+=`<line class="tg" x1="0" x2="${W}" y1="${Y(tgt)}" y2="${Y(tgt)}"/><text class="tgl" x="${rtl?0:W}" y="${Y(tgt)-6}" text-anchor="end">المستهدف ${fmt(tgt)}</text>`;
d.forEach((v,i)=>{const x=X(i)-bw/2,h=H-pb-Y(v[1]);
g+=`<g class="col" data-i="${i}"><rect x="${X(i)-step/2}" y="0" width="${step}" height="${H}" fill="transparent"/><rect class="trk" x="${x}" y="${pt}" width="${bw}" height="${H-pb-pt}" rx="6"/>`;
if(v[1])g+=`<rect class="bar${i==cur?' cur':''}" x="${x}" y="${Y(v[1])}" width="${bw}" height="${h}" rx="6" style="animation-delay:${i*50}ms"/>`;
if(i==cur)g+=`<text class="vl" x="${X(i)}" y="${Y(v[1])-8}" text-anchor="middle">${fmt(v[1])}</text>`;
g+=`<text class="lbl" x="${X(i)}" y="${H-6}" text-anchor="middle"${i==cur?' style="fill:var(--ink);font-weight:700"':''}>${v[0]}</text></g>`});
const s=document.getElementById('s');s.innerHTML=g;
s.setAttribute('aria-label','تحصيل الرسوم بالألف: '+d.filter(v=>v[1]).map(v=>v[0]+' '+v[1]).join('، ')+'، والمستهدف '+tgt);
count(document.getElementById('tot'),d.reduce((a,v)=>a+v[1],0));
s.querySelectorAll('.col').forEach(c=>{const v=d[c.dataset.i];c.addEventListener('pointermove',e=>tipE(v[0]+(v[1]?'<b>'+fmt(v[1])+' ألف</b>'+(v[1]>=tgt?'فوق المستهدف':'<span style="color:var(--flame-ink)">تحت المستهدف بـ '+fmt(tgt-v[1])+'</span>'):'<b>—</b>لسه'),e));c.addEventListener('pointerleave',hide)});
'''),'''# TargetBars
أعمدة شهرية بمسار رمادي خلف كل عمود، والشهر الحالي هو اللي باللون الكامل، وخط المستهدف متقطع. للأرقام اللي بتتراكم على السنة: التحصيل، الطلبات الجديدة، ساعات التدريب.

- **عمود واحد مميز** (الشهر الحالي أو المختار) بـ `chart-1`، والباقي نفس اللون مخفف 38% مع الكارت. الشهور اللي لسه مجتش مسار فاضي.
- **المستهدف** خط متقطع `gold-ink` واسمه مكتوب عليه. مش أحمر: أحمر الشعلة في التلميح بس لو الشهر تحت المستهدف.
- **رقم واحد مكتوب فوق العمود المميز**، والباقي في التلميح. اسم الشهر المميز Bold.
- **الإجمالي فوق الرسم** بيعد لحد قيمته، وجنبه شارة المقارنة بالسنة اللي فاتت.
- **أعمدة رفيعة** (22px) وأطراف 6px، والشهور بتمشي مع اتجاه الصفحة.
- **Recharts:** `BarChart` + `Bar background={{fill}}` + `Cell` للعمود المميز + `ReferenceLine` للمستهدف.
''')

# 4 AttendanceHeatmap
w('AttendanceHeatmap',page((330,'خريطة أيام: نسبة الحضور لكل يوم دراسي'),'500px','''
.hm{display:grid;grid-template-columns:auto 1fr;gap:6px 8px;align-items:center}
.dl{font-size:11px;color:var(--ink-muted);line-height:22px}
.grid{display:grid;grid-auto-flow:column;grid-template-rows:repeat(5,22px);grid-auto-columns:22px;gap:4px}
.ml{display:grid;grid-auto-flow:column;grid-auto-columns:22px;gap:4px;font-size:11px;color:var(--ink-muted);height:16px}
.ml span{white-space:nowrap}
.cell{border-radius:5px;position:relative;cursor:pointer;outline-offset:1px}
.cell:hover,.cell:focus{outline:2px solid var(--focus)}
.cell.off{background:transparent;border:1px dashed var(--border-strong);cursor:default}
.cell.low::after{content:"";position:absolute;inset-block-start:3px;inset-inline-end:3px;width:6px;height:6px;border-radius:50%;background:var(--flame);box-shadow:0 0 0 1.5px var(--surface-card)}
.ft{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;margin-top:var(--space-3);font-size:12px;color:var(--ink-muted)}
.sc{display:flex;align-items:center;gap:4px}.sc i{width:14px;height:14px;border-radius:4px;display:inline-block}
.dot{display:inline-block;width:6px;height:6px;border-radius:50%;background:var(--flame);margin-inline-end:6px;vertical-align:2px}
@media (prefers-reduced-motion:no-preference){.cell{animation:f .4s ease-out both}@keyframes f{from{opacity:0;transform:scale(.6)}}}
''','''<div class="h"><b>الحضور اليومي</b><span>آخر 14 أسبوع · المدرسة كلها</span></div>
<div class="hm"><span></span><div class="ml" id="ml"></div><div id="dl"></div><div class="grid" id="g" role="img"></div></div>
<div class="ft"><span><span class="dot"></span>يوم تحت حد الإنذار (90%)</span><span class="sc">أقل<i style="background:color-mix(in oklab,var(--chart-1) 16%,var(--surface-card))"></i><i style="background:color-mix(in oklab,var(--chart-1) 36%,var(--surface-card))"></i><i style="background:color-mix(in oklab,var(--chart-1) 58%,var(--surface-card))"></i><i style="background:color-mix(in oklab,var(--chart-1) 80%,var(--surface-card))"></i><i style="background:var(--chart-1)"></i>أكتر</span></div>''','''
const L=rtl?'ar-EG':'en-US',start=new Date(2026,8,6);while(start.getDay()!==0)start.setDate(start.getDate()+1);
const off=new Set(['2026-10-06','2026-11-05','2026-11-26','2026-11-30']);let seed=7;const rnd=()=>(seed=seed*16807%2147483647)/2147483647;
const B=[[90,16],[93,36],[95,58],[97,80],[101,100]],g=document.getElementById('g'),ml=document.getElementById('ml');let h='',m='',lastM=-1,lows=0;
document.getElementById('dl').innerHTML=[0,1,2,3,4].map(i=>{const t=new Date(start);t.setDate(t.getDate()+i);return '<div class="dl">'+t.toLocaleDateString(L,{weekday:'short'})+'</div>'}).join('');
for(let w=0;w<14;w++){const ws=new Date(start);ws.setDate(ws.getDate()+w*7);m+='<span>'+(ws.getMonth()!==lastM?ws.toLocaleDateString(L,{month:'short'}):'')+'</span>';lastM=ws.getMonth();
for(let dd=0;dd<5;dd++){const t=new Date(ws);t.setDate(t.getDate()+dd);const k=t.getFullYear()+'-'+String(t.getMonth()+1).padStart(2,'0')+'-'+String(t.getDate()).padStart(2,'0'),lbl=t.toLocaleDateString(L,{weekday:'long',day:'numeric',month:'long'});
if(t>new Date(2026,11,3)){h+='<div></div>';continue}
if(off.has(k)){h+=`<div class="cell off" title="${lbl} · إجازة" aria-label="${lbl} إجازة"></div>`;continue}
let v=+(93.5+rnd()*5-(dd==4?2.2:0)-(w==9&&dd==3?6:0)).toFixed(1);const p=B.find(b=>v<b[0])[1];if(v<90)lows++;
h+=`<div class="cell${v<90?' low':''}" tabindex="0" data-t="${lbl}" data-v="${v}" style="background:color-mix(in oklab,var(--chart-1) ${p}%,var(--surface-card));animation-delay:${w*25}ms" aria-label="${lbl} ${v}%"></div>`}}
g.innerHTML=h;ml.innerHTML=m;g.setAttribute('aria-label','نسبة الحضور لكل يوم دراسي، '+lows+' يوم تحت 90%');
g.querySelectorAll('.cell[data-v]').forEach(c=>{const f=()=>c.dataset.t+'<b>'+fmt(+c.dataset.v)+'%</b>'+(c.dataset.v<90?'<span style="color:var(--flame-ink)">تحت حد الإنذار</span>':'');
c.addEventListener('pointermove',e=>tipE(f(),e));c.addEventListener('pointerleave',hide);c.addEventListener('focus',()=>{const r=c.getBoundingClientRect();tip(f(),r.left+r.width/2,r.top)});c.addEventListener('blur',hide)});
'''),'''# AttendanceHeatmap
خريطة أيام (أعمدة = أسابيع، صفوف = أيام الدراسة من الأحد للخميس)، ولون كل خانة على قد نسبة الحضور. بتبيّن الأنماط اللي الخط مش بيبيّنها: الخميس أضعف، يوم بعينه وقع.

- **لون واحد بدرجات** (`chart-1` ممزوج مع لون الكارت 16% → 100%)، الأغمق = حضور أعلى. 5 درجات ثابتة: أقل من 90، 90–93، 93–95، 95–97، 97+.
- **الأيام تحت حد الإنذار** عليها نقطة `flame` صغيرة في الركن + شرح تحت الرسم، فالمعنى مش معتمد على درجة اللون بس.
- **الإجازات** خانة فاضية بإطار متقطع، والأيام اللي لسه مجتش مش بتظهر.
- **التلميح:** اليوم بالتاريخ كامل والنسبة. كل خانة بتتوصل بالـ Tab.
- **في بروفايل الطالب:** نفس الشكل بس 3 حالات بدل الدرجات: حاضر (`chart-1`)، متأخر (`warning`)، غايب (`flame`) + اسم الحالة في التلميح.
- **التنفيذ:** CSS grid عادي (مش Recharts)، والأسماء والتواريخ من `Intl` بلغة المستخدم.
''')
