import os
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from common import page
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','components')+'/'
def w(name,html,readme):
    os.makedirs(P+name,exist_ok=True);open(P+name+'/preview.html','w').write(html);open(P+name+'/README.md','w').write(readme)

# 7 SparkKpi
w('SparkKpi',page((260,'رقم كبير + أعمدة كبسولة صغيرة لآخر 12 أسبوع'),'640px','''
.c{background:transparent;border:0;padding:0;max-width:640px}
.row{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:var(--space-4)}
.k{background:var(--glass);-webkit-backdrop-filter:blur(var(--blur-md)) saturate(1.5);backdrop-filter:blur(var(--blur-md)) saturate(1.5);border:1px solid var(--glass-border);border-radius:var(--radius-xl);padding:18px;box-shadow:var(--shadow-card),inset 0 1px 0 var(--glass-highlight)}
.k .t{font-size:13px;color:var(--ink-muted);padding-bottom:10px;border-bottom:1px solid var(--divider);margin-bottom:6px}.k .n{font:700 32px/1.1 var(--font-sans);font-variant-numeric:tabular-nums;margin:6px 0 4px}
.d{font-size:12px;color:var(--ink-muted)}.d b{font-weight:500}.d .up{color:var(--success)}.d .bad{color:var(--flame-ink)}
.pl{display:flex;align-items:flex-end;gap:6px;height:64px;margin-top:var(--space-3)}
.pl i{flex:1;max-width:12px;border-radius:var(--radius-pill);background:color-mix(in oklab,var(--chart-1) 45%,var(--surface-card));cursor:pointer;transition:background .15s}
.pl i:hover,.pl i:focus{background:var(--chart-1);outline:none}.pl i.cur{background:var(--chart-2)}
.cap{display:flex;justify-content:space-between;font-size:11px;color:var(--ink-muted);margin-top:6px}
@media (prefers-reduced-motion:no-preference){.pl i{transform-origin:bottom;animation:g .6s cubic-bezier(.2,.7,.2,1) both}@keyframes g{from{transform:scaleY(.05)}}}
''','''<div class="row" id="r"></div>''','''
const K=[{t:"زيارات العيادة",u:"زيارة",d:[14,18,22,17,25,31,19,16,21,24,20,26],delta:"+12%",good:null},
{t:"حصص اتدرّست في معادها",u:"%",d:[91,93,92,95,94,96,95,93,97,96,95,98],delta:"+2.4%",good:true}];
const r=document.getElementById('r');
r.innerHTML=K.map((k,j)=>{const mx=Math.max(...k.d),mn=Math.min(...k.d)*0.85;const last=k.d[k.d.length-1];
return `<div class="k"><div class="t">${k.t}</div><div class="n" data-v="${k.u=='%'?last:k.d.reduce((a,b)=>a+b,0)}" data-s="${k.u=='%'?'%':''}">0</div>
<div class="d"><b class="${k.good===true?'up':''}">${k.delta}</b> عن الشهر اللي فات</div>
<div class="pl" role="img" aria-label="${k.t} آخر 12 أسبوع: ${k.d.join('، ')}">${k.d.map((v,i)=>`<i tabindex="0" data-j="${j}" data-i="${i}" class="${i==k.d.length-1?'cur':''}" style="height:${12+(v-mn)/(mx-mn)*88}%;animation-delay:${i*40}ms"></i>`).join('')}</div>
<div class="cap"><span>من 12 أسبوع</span><span>الأسبوع ده</span></div></div>`}).join('');
r.querySelectorAll('.n').forEach(n=>count(n,+n.dataset.v,0,n.dataset.s));
r.querySelectorAll('.pl i').forEach(b=>{const k=K[b.dataset.j],i=+b.dataset.i,h=()=>(i==11?'الأسبوع ده':'من '+fmt(11-i)+' أسبوع')+'<b>'+fmt(k.d[i])+(k.u=='%'?'%':' '+k.u)+'</b>';
b.addEventListener('pointermove',e=>tipE(h(),e));b.addEventListener('pointerleave',hide);b.addEventListener('focus',()=>{const q=b.getBoundingClientRect();tip(h(),q.left+q.width/2,q.top)});b.addEventListener('blur',hide)});
'''),'''# SparkKpi
كارت KPI فيه رقم كبير وتحته أعمدة كبسولة صغيرة لآخر 12 أسبوع. نسخة أغنى من KpiCard لما الاتجاه مهم زي الرقم: زيارات العيادة، الحصص في معادها، المخالفات.

- **الأعمدة كبسولة** (`radius-pill`) عرضها لحد 12px، بلون `chart-1` مخفف 45%، و**الأسبوع الحالي** بـ `chart-2` الكامل. مفيش محور ولا أرقام على الأعمدة.
- **ارتفاع الأعمدة** بيبدأ من 85% من أقل قيمة، علشان الفرق يبان؛ فده لـ «الاتجاه» بس، والرقم الحقيقي في التلميح.
- **التغيير عن الشهر اللي فات:** أخضر (`success`) لو الزيادة كويسة، أحمر الشعلة (`flame-ink`) لو وحشة، و`ink-muted` لو محايدة (زي زيارات العيادة).
- **الرقم الكبير** بيعد لحد قيمته مرة واحدة، و`tabular-nums`.
- **التلميح:** الأسبوع والقيمة. كل عمود بيتوصل بالـ Tab.
- **التنفيذ:** flex + div (أخف من Recharts في كروت كتير على نفس الصفحة).
''')

# 8 StreamChart
w('StreamChart',page((330,'مرآة: الدخول فوق والخروج تحت على مدار اليوم'),'600px','''
.in{fill:var(--chart-1);fill-opacity:.85}.out{fill:var(--chart-2);fill-opacity:.85}
.in2{fill:var(--chart-1);fill-opacity:.25}.out2{fill:var(--chart-2);fill-opacity:.25}
.ax{stroke:var(--surface-card);stroke-width:2}
.cross{stroke:var(--ink-muted);stroke-width:1;stroke-dasharray:3 3}
.pk,.pks{paint-order:stroke;stroke:var(--surface-card);stroke-width:4px;stroke-linejoin:round}.pk{fill:var(--ink);font:700 12px var(--font-sans)}.pks{fill:var(--ink-muted);font:400 11px var(--font-sans)}
@media (prefers-reduced-motion:no-preference){.ar{transform-box:view-box;transform-origin:50% 50%;animation:g .9s cubic-bezier(.2,.7,.2,1) both}@keyframes g{from{transform:scaleY(0)}}}
''','''<div class="h"><b>حركة البوابة النهارده</b><span>الخميس 3 ديسمبر</span></div>
<div class="lg" style="margin-block-end:8px"><span><i style="background:var(--chart-1)"></i>دخول طلاب</span><span><i style="background:var(--chart-1);opacity:.35"></i>دخول زوار وموظفين</span><span><i style="background:var(--chart-2)"></i>خروج طلاب</span><span><i style="background:var(--chart-2);opacity:.35"></i>خروج زوار وموظفين</span></div>
<svg id="s" width="100%" viewBox="0 0 560 240" role="img"></svg>''','''
const t=[];for(let m=390;m<=960;m+=30)t.push(String(Math.floor(m/60)).padStart(2,'0')+':'+String(m%60).padStart(2,'0'));
const inS=[30,290,170,22,10,6,8,4,6,8,4,6,8,10,6,4,2,2,1,0],inO=[25,60,35,20,18,22,15,12,14,10,9,8,10,8,6,5,4,3,2,1];
const ouS=[0,0,2,4,3,6,8,5,4,6,8,12,20,170,280,110,50,22,10,4],ouO=[0,1,2,3,5,4,6,8,6,7,9,12,14,30,40,35,45,38,20,10];
const W=560,H=240,mid=110,pb=26,mx=380,k=(mid-14)/mx,X=i=>{const x=10+i*(W-20)/(t.length-1);return rtl?W-x:x};
const tp=(a,b)=>a.map((v,i)=>[X(i),mid-(v+(b?b[i]:0))*k]),bot=(a,b)=>a.map((v,i)=>[X(i),mid+(v+(b?b[i]:0))*k]);
const area=(p,y)=>curve(p)+` L${p[p.length-1][0]},${y} L${p[0][0]},${y}Z`;
let g=`<g class="ar"><path class="in2" d="${area(tp(inS,inO),mid)}"/><path class="in" d="${area(tp(inS),mid)}"/><path class="out2" d="${area(bot(ouS,ouO),mid)}"/><path class="out" d="${area(bot(ouS),mid)}"/></g>`;
g+=`<line class="ax" x1="0" x2="${W}" y1="${mid}" y2="${mid}"/>`;
const pi=inS.indexOf(Math.max(...inS)),po=ouS.indexOf(Math.max(...ouS));
g+=`<text class="pk" x="${X(pi)+(rtl?-10:10)}" y="${mid-inS[pi]*k+4}" text-anchor="start">${fmt(inS[pi])} طالب</text><text class="pks" x="${X(pi)+(rtl?-10:10)}" y="${mid-inS[pi]*k+18}" text-anchor="start">ذروة الدخول ${t[pi]}</text>`;
g+=`<text class="pk" x="${X(po)+(rtl?-14:14)}" y="${mid+ouS[po]*k-14}" text-anchor="start">${fmt(ouS[po])} طالب</text><text class="pks" x="${X(po)+(rtl?-14:14)}" y="${mid+ouS[po]*k}" text-anchor="start">ذروة الخروج ${t[po]}</text>`;
t.forEach((v,i)=>{if(i%3==0)g+=`<text class="lbl" x="${X(i)}" y="${H-6}" text-anchor="middle">${v}</text>`});
g+=`<line class="cross" id="x" y1="6" y2="${H-pb}" style="opacity:0"/><rect id="hit" width="${W}" height="${H}" fill="transparent"/>`;
const s=document.getElementById('s');s.innerHTML=g;
s.setAttribute('aria-label',`حركة البوابة: ذروة دخول الطلاب ${t[pi]} (${inS[pi]})، وذروة الخروج ${t[po]} (${ouS[po]})`);
const cx=document.getElementById('x');
s.addEventListener('pointermove',e=>{const r=s.getBoundingClientRect(),mx_=(e.clientX-r.left)*W/r.width;let i=0,bd=1e9;t.forEach((_,j)=>{const q=Math.abs(X(j)-mx_);if(q<bd){bd=q;i=j}});
cx.setAttribute('x1',X(i));cx.setAttribute('x2',X(i));cx.style.opacity=1;
tip(t[i]+`<b>↑ ${fmt(inS[i]+inO[i])} · ↓ ${fmt(ouS[i]+ouO[i])}</b>طلاب: دخول ${fmt(inS[i])}، خروج ${fmt(ouS[i])}`,r.left+X(i)*r.width/W,r.top+20)});
s.addEventListener('pointerleave',()=>{hide();cx.style.opacity=0});
'''),'''# StreamChart
رسم مرآة: سلسلة فوق الخط وسلسلة تحته على نفس محور الوقت، وكل واحدة بطبقتين. لحاجتين عكس بعض على مدار اليوم: دخول وخروج البوابة، طلبات اتفتحت واتقفلت، ركوب ونزول الباص.

- **فوق `chart-1` وتحت `chart-2`**، والطبقة الأساسية (الطلاب) شفافية 85%، والطبقة التانية (زوار وموظفين) نفس اللون 25% فوقها. مفيش أكتر من طبقتين في كل ناحية.
- **محور واحد:** نفس المقياس فوق وتحت، والخط اللي في النص بلون الكارت يفصل بينهم.
- **الذروة بس مكتوبة** على كل ناحية (العدد والساعة) بلون `ink`؛ الباقي في التلميح.
- **التفاعل:** خط عمودي متقطع + تلميح فيه الساعة والدخول والخروج (الإجمالي والطلاب).
- **الوقت بيمشي مع اتجاه الصفحة**، والـ legend فوق الرسم دايمًا لأن فيه 4 طبقات.
- **Recharts:** `AreaChart` بـ `stackOffset="sign"` والخروج بقيم سالبة، و`type="monotone"`، و`tickFormatter` يشيل علامة السالب.
''')
