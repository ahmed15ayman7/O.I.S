import os
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from common import page
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','components')+'/'
def w(name,html,readme):
    os.makedirs(P+name,exist_ok=True);open(P+name+'/preview.html','w').write(html);open(P+name+'/README.md','w').write(readme)

# 5 FunnelBars
w('FunnelBars',page((360,'قمع مراحل: القبول من الطلب للتسجيل'),'560px','''
.row{display:grid;grid-template-columns:110px 1fr 92px;gap:10px;align-items:center;cursor:pointer}
.nm{font-size:13px}.bx{height:30px;position:relative}
.bar{height:100%;border-radius:6px;transition:filter .15s}
.row:hover .bar,.row:focus .bar{filter:brightness(1.08)}.row:focus{outline:2px solid var(--focus);outline-offset:2px;border-radius:6px}
.vv{font:700 14px var(--font-sans);font-variant-numeric:tabular-nums;text-align:end}.vv small{display:block;font:400 11px var(--font-sans);color:var(--ink-muted)}
.drop{display:grid;grid-template-columns:110px 1fr 92px;gap:10px;font-size:11px;color:var(--ink-muted);height:18px;align-items:center}
.drop span{grid-column:2}.drop.worst span{color:var(--flame-ink);font-weight:700}
.drop.worst span::before{content:"";display:inline-block;width:6px;height:6px;border-radius:50%;background:var(--flame);margin-inline-end:6px;vertical-align:1px}
@media (prefers-reduced-motion:no-preference){.bar{transform-origin:var(--o);animation:g .7s cubic-bezier(.2,.7,.2,1) both}@keyframes g{from{transform:scaleX(0)}}}
''','''<div class="h"><b>مسار القبول 2027/2028</b><span>من أول سبتمبر</span></div><div id="f" role="list"></div>''','''
const d=[["طلبات جديدة",420],["مستندات كاملة",361],["اختبار القبول",298],["المقابلة",241],["اتقبل",184],["اتسجّل ودفع",163]],mx=d[0][1];
const S=[38,50,62,74,87,100];let worst=1,wd=0;for(let i=1;i<d.length;i++){const r=1-d[i][1]/d[i-1][1];if(r>wd){wd=r;worst=i}}
let h='';d.forEach((v,i)=>{if(i){const r=Math.round((1-v[1]/d[i-1][1])*100);h+=`<div class="drop${i==worst?' worst':''}"><span>↓ خرج ${fmt(r)}%${i==worst?' · أكبر تسرّب':''}</span></div>`}
h+=`<div class="row" role="listitem" tabindex="0" data-i="${i}" aria-label="${v[0]} ${v[1]}، ${Math.round(v[1]/mx*100)}% من الطلبات"><span class="nm">${v[0]}</span><div class="bx"><div class="bar" style="width:${v[1]/mx*100}%;background:color-mix(in oklab,var(--chart-1) ${S[i]}%,var(--surface-card));--o:${rtl?'right':'left'};animation-delay:${i*70}ms"></div></div><span class="vv">${fmt(v[1])}<small>${fmt(Math.round(v[1]/mx*100))}%</small></span></div>`});
const f=document.getElementById('f');f.innerHTML=h;
f.querySelectorAll('.row').forEach(r=>{const i=+r.dataset.i,v=d[i],t=()=>v[0]+'<b>'+fmt(v[1])+' طالب</b>'+(i?fmt(Math.round(v[1]/d[i-1][1]*100))+'% من المرحلة اللي قبلها':'كل الطلبات');
r.addEventListener('pointermove',e=>tipE(t(),e));r.addEventListener('pointerleave',hide);r.addEventListener('focus',()=>{const b=r.getBoundingClientRect();tip(t(),b.left+b.width/2,b.top)});r.addEventListener('blur',hide)});
'''),'''# FunnelBars
قمع مراحل أفقي: كل مرحلة عمود أقصر من اللي قبلها، والنسبة اللي خرجت بين كل مرحلتين مكتوبة. لمسار القبول، ومسار اكتشاف المواهب (اختبار → لجنة → منتخب)، وأي workflow بمراحل.

- **لون واحد بيغمق مع التقدّم** (`chart-1` من 38% لـ 100%): المرحلة الأخيرة هي الأغمق لأنها النتيجة.
- **الاسم في البداية والعدد والنسبة من الإجمالي في النهاية** بلون `ink`، فمفيش حاجة مكتوبة جوه العمود.
- **أكبر تسرّب بس** مكتوب بـ `flame-ink` + نقطة `flame` و«أكبر تسرّب»؛ باقي النسب `ink-muted`.
- **العمود بيكبر من بداية الصفحة** (اليمين في العربي).
- **التلميح:** العدد ونسبته من المرحلة اللي قبلها. الضغط على مرحلة يفتح قايمة الطلاب فيها.
- **التنفيذ:** HTML عادي (grid + div) أسهل من Recharts هنا، والعرض نسبة مئوية.
''')

# 6 DonutChart
w('DonutChart',page((300,'دونات بفواصل: توزيع + الإجمالي في النص'),'460px','''
.wrap{display:flex;align-items:center;gap:var(--space-6)}
.seg{fill:none;stroke-width:26;cursor:pointer;transition:stroke-width .15s,opacity .15s}
.wrap.hov .seg{opacity:.45}.wrap.hov .seg.on{opacity:1;stroke-width:32}
@media (prefers-reduced-motion:no-preference){.seg{animation:g .9s cubic-bezier(.2,.7,.2,1) both}@keyframes g{from{stroke-dasharray:0 100}}}
.ctr{font:700 24px/1 var(--font-sans);fill:var(--ink)}.ctl{font:400 12px var(--font-sans);fill:var(--ink-muted)}
ul{list-style:none;margin:0;padding:0;display:grid;gap:10px;flex:1}
li{display:grid;grid-template-columns:12px 1fr auto auto;gap:8px;align-items:center;font-size:13px;cursor:pointer;padding:4px 6px;border-radius:var(--radius-md)}
li:hover,li.on{background:var(--primary-tint)}li i{width:12px;height:12px;border-radius:4px}
li b{font-variant-numeric:tabular-nums}li span.p{color:var(--ink-muted);font-size:12px;font-variant-numeric:tabular-nums;min-width:34px;text-align:end}
''','''<div class="h"><b>مصادر الإيرادات</b><span>الترم الأول</span></div>
<div class="wrap" id="w"><svg id="s" width="190" height="190" viewBox="0 0 200 200" role="img"></svg><ul id="l"></ul></div>''','''
const d=[["المصروفات الدراسية",2856000,'--chart-1'],["الباص",588000,'--chart-2'],["الأنشطة والرحلات",420000,'--chart-3'],["أخرى",336000,'--chart-other']];
const tot=d.reduce((a,v)=>a+v[1],0),gap=1.2,s=document.getElementById('s'),W=document.getElementById('w');let g='',li='',acc=0;
d.forEach((v,i)=>{const p=v[1]/tot*100;g+=`<circle class="seg" data-i="${i}" cx="100" cy="100" r="74" pathLength="100" stroke="var(${v[2]})" stroke-dasharray="${p-gap} ${100-p+gap}" stroke-dashoffset="${-acc}" transform="${rtl?'translate(200 0) scale(-1 1) ':''}rotate(-90 100 100)"/>`;acc+=p;
li+=`<li data-i="${i}" tabindex="0"><i style="background:var(${v[2]})"></i><span>${v[0]}</span><b>${fmt(v[1]/1000)}k</b><span class="p">${fmt(Math.round(p))}%</span></li>`});
g+=`<text class="ctr" id="n" x="100" y="102" text-anchor="middle"></text><text class="ctl" id="nl" x="100" y="124" text-anchor="middle"></text>`;
s.innerHTML=g;document.getElementById('l').innerHTML=li;
s.setAttribute('aria-label','الإيرادات '+fmt(tot)+' جنيه: '+d.map(v=>v[0]+' '+Math.round(v[1]/tot*100)+'%').join('، '));
const n=document.getElementById('n'),nl=document.getElementById('nl');
const reset=()=>{W.classList.remove('hov');W.querySelectorAll('.on').forEach(e=>e.classList.remove('on'));n.textContent=fmt(+(tot/1e6).toFixed(1))+' مليون';nl.textContent='إجمالي ج.م'};
const on=i=>{W.classList.add('hov');W.querySelectorAll('[data-i]').forEach(e=>e.classList.toggle('on',e.dataset.i==i));n.textContent=fmt(Math.round(d[i][1]/tot*100))+'%';nl.textContent=d[i][0]};
reset();W.querySelectorAll('[data-i]').forEach(e=>{e.addEventListener('pointerenter',()=>on(e.dataset.i));e.addEventListener('pointerleave',reset);e.addEventListener('focus',()=>on(e.dataset.i));e.addEventListener('blur',reset)});
'''),'''# DonutChart
دونات بفواصل صغيرة بين الأجزاء، والإجمالي في النص. للتوزيع لما الأجزاء 2–4 بس: مصادر الإيرادات، الطلاب حسب المرحلة، طرق الدفع.

- **أقصى 4 أجزاء:** `chart-1` و `chart-2` و `chart-3` بالترتيب ده، والرابع دايمًا «أخرى» بـ `chart-other`. أكتر من كده؟ استخدم أعمدة أفقية.
- **فاصل 1.2% بين الأجزاء** بلون الكارت، فالأجزاء بتبان حتى لو الألوان قريبة.
- **القايمة جنب الرسم** فيها الاسم والقيمة والنسبة بلون `ink`، وهي جزء من الرسم مش زيادة.
- **التفاعل:** hover أو Tab على جزء أو على سطره في القايمة يبرزه ويخفف الباقي، والنص اللي في النص يتغير لنسبته واسمه.
- **الأجزاء بتبدأ من فوق** وبتلف مع اتجاه الصفحة. الترتيب من الأكبر للأصغر، و«أخرى» آخر حاجة.
- **Recharts:** `PieChart` + `Pie innerRadius paddingAngle={2} cornerRadius={0}` + `activeShape`.
''')
