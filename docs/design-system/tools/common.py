HEAD='''<!doctype html><html><head><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700&display=swap"><style>body{margin:0;font-family:var(--font-sans);background:var(--surface-page);color:var(--ink)}*{box-sizing:border-box}
.c{margin:var(--space-4);background:var(--glass);-webkit-backdrop-filter:blur(var(--blur-md)) saturate(1.5);backdrop-filter:blur(var(--blur-md)) saturate(1.5);border:1px solid var(--glass-border);border-radius:var(--radius-xl);padding:18px;direction:rtl;position:relative;max-width:MAXW;box-shadow:var(--shadow-card),inset 0 1px 0 var(--glass-highlight)}
.h{display:flex;justify-content:space-between;align-items:baseline;gap:8px;padding-bottom:12px;margin-block-end:14px;border-bottom:1px solid var(--divider)}.h b{font:700 16px/24px var(--font-sans)}.h span{font-size:12px;color:var(--ink-muted)}
svg{display:block;overflow:visible}
.lbl{fill:var(--ink-muted);font:400 11px var(--font-sans)}
.num{font-variant-numeric:tabular-nums}
.tip{position:absolute;z-index:5;pointer-events:none;background:var(--glass);-webkit-backdrop-filter:blur(var(--blur-md)) saturate(1.5);backdrop-filter:blur(var(--blur-md)) saturate(1.5);border:1px solid var(--glass-border);box-shadow:var(--shadow-popover),inset 0 1px 0 var(--glass-highlight);border-radius:12px;padding:8px 12px;font-size:12px;white-space:nowrap;opacity:0;transition:opacity .15s;color:var(--ink)}
.tip b{display:block;font-size:14px;font-variant-numeric:tabular-nums}
.lg{display:flex;flex-wrap:wrap;gap:12px;font-size:12px;color:var(--ink-muted)}.lg i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-inline-end:6px;vertical-align:-1px}
.lg b{color:var(--ink);font-weight:500;font-variant-numeric:tabular-nums;margin-inline-start:4px}
</style><style>'''
MID='</style></head><body><div class="c" id="c">'
JS='''<div class="tip" id="t" role="status"></div></div><script>
const T=document.getElementById('t'),C=document.getElementById('c'),rtl=getComputedStyle(C).direction==='rtl',RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const fmt=n=>new Intl.NumberFormat(rtl?'ar-EG':'en-US').format(n);
function tip(h,x,y){T.innerHTML=h;T.style.opacity=1;const r=C.getBoundingClientRect(),w=T.offsetWidth;T.style.left=Math.min(Math.max(x-r.left-w/2,8),r.width-w-8)+'px';T.style.top=(y-r.top-T.offsetHeight-12)+'px'}
function tipE(h,e){tip(h,e.clientX,e.clientY)}
function hide(){T.style.opacity=0}
function count(el,to,dec=0,suf=''){if(RM){el.textContent=fmt(+to.toFixed(dec))+suf;return}const t0=performance.now();(function f(t){const k=Math.min((t-t0)/800,1),v=to*(1-Math.pow(1-k,3));el.textContent=fmt(+v.toFixed(dec))+suf;if(k<1)requestAnimationFrame(f)})(t0)}
function curve(p){let s='M'+p[0];for(let i=0;i<p.length-1;i++){const a=p[i-1]||p[i],b=p[i],c=p[i+1],e=p[i+2]||c;s+='C'+[b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6]+' '+[c[0]-(e[0]-b[0])/6,c[1]-(e[1]-b[1])/6]+' '+c}return s}
'''
END='</script></body></html>'
def page(card,maxw,css,body,script):
    return f'<!-- @dsCard group="البيانات" height={card[0]} subtitle="{card[1]}" -->\n'+HEAD.replace('MAXW',maxw)+css+MID+body+JS+script+END
