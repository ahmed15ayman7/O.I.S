"""Shared screen-level building blocks for the module generators (gen_m7..gen_m9).

Everything here is built on kit.py (tokens only, logical properties, RTL first).
A preview is: scr(H(...) + panels/tables), or mob(...) for the mobile-first PWA screens.
Marker heights are fitted afterwards by tools/fit_heights.mjs.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import page, w, ic, qr, CREST

U = '''
.scr2{border-radius:var(--radius-xl);padding:16px}
.ttl{display:flex;align-items:center;gap:10px;margin-bottom:12px;flex-wrap:wrap}.ttl h1{font:700 20px/28px var(--font-sans);margin:0}.ttl small{display:block;font-size:12px;color:var(--ink-muted)}.ttl .end{margin-inline-start:auto;display:flex;gap:8px;flex-wrap:wrap}
.g2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px}.g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}.g4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
.g21{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:12px}.g12{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:12px}
.pnl{border-radius:16px;padding:14px;background:var(--surface-card);border:1px solid var(--border)}.pnl+.pnl{margin-top:12px}.g2>.pnl+.pnl,.g3>.pnl+.pnl,.g21>.pnl+.pnl,.g12>.pnl+.pnl,.g4>.pnl+.pnl{margin-top:0}
.pnl>.ph3{display:flex;align-items:center;gap:8px;margin:0 0 10px}.pnl>.ph3 h2{font:700 14px/20px var(--font-sans);margin:0}.pnl>.ph3 small{font-size:11px;color:var(--ink-muted)}.pnl>.ph3 .end{margin-inline-start:auto;display:flex;gap:6px;align-items:center}
.tbl{width:100%;border-collapse:collapse;font-size:12.5px}
.tbl th{font:500 11.5px var(--font-sans);color:var(--ink-muted);text-align:start;padding:8px 10px;background:color-mix(in oklab,var(--ink) 3%,var(--surface-card));white-space:nowrap}
.tbl td{padding:9px 10px;border-top:1px solid var(--divider);vertical-align:middle}.tbl tr.hl td{background:color-mix(in oklab,var(--primary) 6%,transparent)}
.tw{border-radius:14px;overflow:hidden;border:1px solid var(--border);background:var(--surface-card)}
.tbl td.n,.tbl th.n{text-align:end;font-variant-numeric:tabular-nums}
code{font:500 11px ui-monospace,monospace;direction:ltr;unicode-bidi:isolate;white-space:nowrap;color:var(--ink-muted)}
.kv{display:grid;grid-template-columns:auto 1fr;gap:6px 14px;font-size:13px;margin:0}.kv dt{color:var(--ink-muted)}.kv dd{margin:0;font-weight:500}.ltr{white-space:nowrap;unicode-bidi:isolate}.tbl td{white-space:normal}.tbl td .bd,.tbl td .b{white-space:nowrap}
.stp{display:flex;gap:4px;margin-bottom:12px}.sp{flex:1;font:500 11px var(--font-sans);color:var(--ink-muted);text-align:center}
.sp i{display:block;height:4px;border-radius:4px;background:var(--border);margin-bottom:6px}.sp.dn i{background:var(--success)}.sp.on i{background:var(--gold)}.sp.on{color:var(--ink);font-weight:700}
.seg{display:inline-flex;padding:3px;border-radius:12px;background:color-mix(in oklab,var(--ink) 5%,transparent)}.seg button{height:30px;padding:0 12px;border:0;border-radius:9px;background:transparent;font:500 12px var(--font-sans);color:var(--ink-muted);white-space:nowrap}.seg .on{background:var(--surface-card);color:var(--ink);box-shadow:var(--shadow-card)}
.chip{display:inline-flex;align-items:center;gap:6px;font:500 12px var(--font-sans);padding:4px 10px;border-radius:999px;border:1px solid var(--border);color:var(--ink-muted);background:var(--surface-card);white-space:nowrap}.chip.on{background:var(--primary);color:var(--surface-card);border-color:var(--primary)}
.chips{display:flex;gap:6px;flex-wrap:wrap}
.sw{width:40px;height:24px;border-radius:999px;border:0;padding:3px;background:var(--border-strong);display:inline-flex;cursor:pointer;flex:none}.sw i{width:18px;height:18px;border-radius:50%;background:var(--surface-card);box-shadow:0 1px 2px rgba(0,0,0,.25)}.sw[aria-checked=true]{background:var(--success)}.sw[aria-checked=true] i{margin-inline-start:auto}
.bar{height:6px;border-radius:6px;background:var(--border);overflow:hidden;min-width:60px}.bar i{display:block;height:100%;border-radius:6px;background:var(--primary)}.bar.ok i{background:var(--success)}.bar.wr i{background:var(--warning)}.bar.fl i{background:var(--flame)}.bar.gd i{background:var(--gold)}
.li{display:flex;align-items:center;gap:10px;padding:9px 0;font-size:13px}.li+.li{border-top:1px solid var(--divider)}.li small{display:block;font-size:11.5px;color:var(--ink-muted)}.li .end{margin-inline-start:auto;display:flex;gap:6px;align-items:center}
.ix{width:32px;height:32px;border-radius:10px;display:grid;place-items:center;flex:none;background:var(--primary-tint);color:var(--primary)}.ix.ok{background:var(--success-tint);color:var(--success)}.ix.wr{background:var(--warning-tint);color:var(--warning)}.ix.fl{background:var(--flame-tint);color:var(--flame-ink)}.ix.gd{background:var(--gold-tint);color:var(--gold-ink)}.ix.mu{background:color-mix(in oklab,var(--ink) 6%,transparent);color:var(--ink-muted)}
.fld{margin-bottom:10px}.i.ta{height:auto;min-height:64px;padding:10px 14px;align-items:flex-start;line-height:21px}
select.i{appearance:none}
.note{display:flex;gap:10px;align-items:flex-start;padding:10px 12px;border-radius:12px;font-size:12.5px;line-height:19px}.note b{color:var(--ink)}
.note.wr{background:var(--warning-tint);color:var(--warning)}.note.pr{background:var(--primary-tint);color:var(--primary)}.note.fl{background:var(--flame-tint);color:var(--flame-ink)}.note.ok{background:var(--success-tint);color:var(--success)}.note.gd{background:var(--gold-tint);color:var(--gold-ink)}
.stat{border-radius:14px;padding:10px 12px;background:var(--surface-card);border:1px solid var(--border)}.stat b{display:block;font:700 22px/28px var(--font-sans);font-variant-numeric:tabular-nums}.stat span{font-size:12px;color:var(--ink-muted)}.stat.fl b{color:var(--flame)}.stat.ok b{color:var(--success)}.stat.gd b{color:var(--gold-ink)}
.ft{display:flex;gap:8px;margin-top:12px;border-top:1px solid var(--divider);padding-top:12px;flex-wrap:wrap}.ft .end{margin-inline-start:auto;display:flex;gap:8px}
.ck{display:flex;align-items:center;gap:10px;padding:8px 0;font-size:13px}.ck+.ck{border-top:1px solid var(--divider)}.ck .s{width:22px;height:22px;border-radius:50%;display:grid;place-items:center;flex:none}.ck .s svg{width:14px;height:14px}
.ck.dn .s{background:var(--success-tint);color:var(--success)}.ck.wt .s{border:1.5px dashed var(--border-strong)}.ck.fl .s{background:var(--flame-tint);color:var(--flame-ink)}.ck.wr .s{background:var(--warning-tint);color:var(--warning)}.ck .end{margin-inline-start:auto;display:flex;gap:6px;align-items:center}.ck small{display:block;font-size:11.5px;color:var(--ink-muted)}
.cm{display:flex;gap:8px;padding:8px 10px;border-radius:12px;background:color-mix(in oklab,var(--gold) 10%,var(--surface-card));border:1px solid color-mix(in oklab,var(--gold) 35%,transparent);font-size:12.5px;line-height:19px}.cm b{display:block;font-size:12px}
.wm{position:relative;overflow:hidden}.wm::after{content:attr(data-wm);position:absolute;inset:0;display:grid;place-items:center;transform:rotate(-24deg);font:700 22px var(--font-sans);color:color-mix(in oklab,var(--ink) 9%,transparent);pointer-events:none;white-space:nowrap}
.sc{display:inline-grid;place-items:center;min-width:30px;height:26px;padding:0 6px;border-radius:8px;font:700 12px var(--font-sans);font-variant-numeric:tabular-nums;background:color-mix(in oklab,var(--ink) 5%,transparent)}.sc.ok{background:var(--success-tint);color:var(--success)}.sc.fl{background:var(--flame-tint);color:var(--flame-ink)}.sc.gd{background:var(--gold-tint);color:var(--gold-ink)}.sc.wr{background:var(--warning-tint);color:var(--warning)}
.tag{font:500 11px var(--font-sans);padding:1px 8px;border-radius:6px;background:color-mix(in oklab,var(--ink) 6%,transparent);color:var(--ink-muted);white-space:nowrap}
.lockbar{display:flex;align-items:center;gap:8px;font-size:12px;color:var(--ink-muted);padding:8px 12px;border-radius:12px;border:1px dashed var(--border-strong)}
/* mobile frame (PWA) */
.phones{display:flex;gap:16px;justify-content:center;flex-wrap:wrap}
.ph2{width:300px;height:620px;border-radius:44px;padding:10px;background:var(--surface-sidebar);box-shadow:var(--shadow-float);flex:none}
.mscr{position:relative;width:100%;height:100%;border-radius:36px;overflow:hidden;background:var(--surface-page);display:flex;flex-direction:column;font-size:15px}
.sbar{display:flex;justify-content:space-between;align-items:center;padding:10px 22px 4px;font:700 12px var(--font-sans);direction:ltr}.sbar i{width:80px;height:22px;border-radius:12px;background:var(--surface-sidebar)}
.abar{display:flex;align-items:center;gap:10px;padding:6px 16px 10px}.abar h1{font:700 19px/26px var(--font-sans);margin:0}.abar small{display:block;font-size:12px;color:var(--ink-muted)}.abar .end{margin-inline-start:auto;display:flex;gap:4px}
.mb{flex:1;overflow:hidden;padding:0 14px}
.ib{width:40px;height:40px;border-radius:50%;border:0;background:transparent;color:var(--ink);display:grid;place-items:center;position:relative}.ib .dt{position:absolute;top:8px;inset-inline-end:9px;width:8px;height:8px;border-radius:50%;background:var(--flame);box-shadow:0 0 0 2px var(--surface-page)}
.nb{display:flex;justify-content:space-around;padding:8px 6px 18px;background:var(--glass);-webkit-backdrop-filter:blur(var(--blur-md)) saturate(1.5);backdrop-filter:blur(var(--blur-md)) saturate(1.5);border-top:1px solid var(--glass-border)}
.nb a{display:flex;flex-direction:column;align-items:center;gap:2px;font:500 11px var(--font-sans);color:var(--ink-muted);text-decoration:none;min-width:56px}.nb a span{width:56px;height:30px;border-radius:15px;display:grid;place-items:center}.nb a[aria-current]{color:var(--ink)}.nb a[aria-current] span{background:var(--gold-tint);color:var(--gold-ink)}
.mcard{border-radius:20px;padding:14px;margin-bottom:10px;background:var(--surface-card);border:1px solid var(--border)}
.mb .b{height:48px}.wide{width:100%}
'''


def H(title, sub='', end=''):
    return f'<div class="ttl"><div><h1>{title}</h1>{f"<small>{sub}</small>" if sub else ""}</div>{f"<div class=end>{end}</div>" if end else ""}</div>'


def P(title, body, end='', sub='', cls=''):
    head = f'<div class="ph3"><h2>{title}</h2>{f"<small>{sub}</small>" if sub else ""}{f"<span class=end>{end}</span>" if end else ""}</div>' if title else ''
    return f'<section class="pnl {cls}">{head}{body}</section>'


def T(heads, rows, num=()):
    th = ''.join(f'<th{" class=n" if i in num else ""}>{h}</th>' for i, h in enumerate(heads))
    def tr(r):
        cls = ''
        if isinstance(r, dict):
            cls, r = r.get('cls', ''), r['r']
        return f'<tr{f" class={cls}" if cls else ""}>' + ''.join(f'<td{" class=n" if i in num else ""}>{c}</td>' for i, c in enumerate(r)) + '</tr>'
    return f'<div class="tw"><table class="tbl"><thead><tr>{th}</tr></thead><tbody>{"".join(tr(r) for r in rows)}</tbody></table></div>'


def B(k, t):
    return f'<span class="bd {k}">{t}</span>'


def btn(t, k='s', i=None, sm=True, dis=False, cls=''):
    return f'<button class="b {k}{" sm" if sm else ""} {cls}"{" disabled" if dis else ""}>{ic(i) if i else ""}{t}</button>'


def steps(names, cur):
    return '<div class="stp">' + ''.join(f'<div class="sp {"dn" if i < cur else ("on" if i == cur else "")}"><i></i>{i+1}. {s}</div>' for i, s in enumerate(names)) + '</div>'


def fld(label, ctl, hint=''):
    return f'<div class="fld"><span class="l">{label}</span>{ctl}{f"<div class=hint>{hint}</div>" if hint else ""}</div>'


def inp(v='', ph='', ltr=False):
    return f'<div class="i{" ltr" if ltr else ""}">{v if v else f"<span class=ph>{ph}</span>"}</div>'


def sel(v):
    return f'<div class="i" style="justify-content:space-between">{v}{ic("chev-down")}</div>'


def ta(v):
    return f'<div class="i ta">{v}</div>'


def kv(pairs):
    return '<dl class="kv">' + ''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a, b in pairs) + '</dl>'


def bar(p, k=''):
    return f'<div class="bar {k}"><i style="width:{p}%"></i></div>'


def sw(on=True, label=''):
    return f'<button class="sw" role="switch" aria-checked="{"true" if on else "false"}" aria-label="{label}"><i></i></button>'


def ck(state, text, end='', sub=''):
    icon = {'dn': ic('tick'), 'fl': ic('x'), 'wr': ic('warn')}.get(state, '')
    return f'<div class="ck {state}"><span class="s">{icon}</span><div>{text}{f"<small>{sub}</small>" if sub else ""}</div>{f"<span class=end>{end}</span>" if end else ""}</div>'


def li(icon, k, text, sub='', end=''):
    return f'<div class="li"><span class="ix {k}">{ic(icon)}</span><div>{text}{f"<small>{sub}</small>" if sub else ""}</div>{f"<span class=end>{end}</span>" if end else ""}</div>'


def note(k, icon, html):
    return f'<div class="note {k}">{ic(icon)}<div>{html}</div></div>'


def stat(n, t, k=''):
    return f'<div class="stat {k}"><b>{n}</b><span>{t}</span></div>'


def chips(items, on=0):
    return '<div class="chips">' + ''.join(f'<span class="chip{" on" if i == on else ""}">{t}</span>' for i, t in enumerate(items)) + '</div>'


def seg(items, on=0):
    return '<div class="seg" role="group">' + ''.join(f'<button class="{"on" if i == on else ""}">{t}</button>' for i, t in enumerate(items)) + '</div>'


def ft(left='', right=''):
    return f'<div class="ft">{left}<span class="end">{right}</span></div>'


def scr(inner, css='', group='', height=500, subtitle=''):
    return page(group, height, subtitle, U + SNCSS + css, f'<div class="stage"><div class="shl"><!--SNAV--><div class="scr2 glass">{inner}</div></div></div>')


def NB(cur, items=None):
    items = items or [('home', 'الرئيسية'), ('calendar', 'الجدول'), ('wallet', 'المصروفات'), ('message', 'الرسائل')]
    return '<nav class="nb">' + ''.join(f'<a href="#"{" aria-current=page" if t == cur else ""}><span>{ic(i)}</span>{t}</a>' for i, t in items) + '</nav>'


SB = '<div class="sbar"><span>9:41</span><i></i><span>100%</span></div>'


def phone(title, sub, body, nav='', end=''):
    return (f'<div class="ph2"><div class="mscr">{SB}<div class="abar"><div>{f"<small>{sub}</small>" if sub else ""}<h1>{title}</h1></div>'
            f'{f"<div class=end>{end}</div>" if end else ""}</div><div class="mb">{body}</div>{nav}</div></div>')


def mob(phones, css='', group='', height=680, subtitle=''):
    return page(group, height, subtitle, U + css, f'<div class="stage"><div class="phones">{"".join(phones)}</div></div>')


# ================================================================ SideNav for every desktop dashboard
# The same floating glass navy panel as components/SideNav: user on top, sections, active item with a gold bar,
# counts in flame, one gold action card at the bottom, and the collapse toggle (264px <-> 76px).
# Wide viewports (>= 1180px) open it; narrower ones start collapsed. The toggle switches either way.
SNCSS = '''
.shl{display:flex;gap:14px;align-items:stretch}.shl>.scr2{flex:1;min-width:0}
.snv{--w:264px;position:relative;flex:none;width:var(--w);display:flex;flex-direction:column;padding:14px 12px;border-radius:24px;color:var(--ink-sidebar-muted);
 background:color-mix(in oklab,var(--surface-sidebar) 80%,transparent);-webkit-backdrop-filter:blur(28px) saturate(1.5);backdrop-filter:blur(28px) saturate(1.5);
 border:1px solid color-mix(in oklab,var(--ink-sidebar) 12%,transparent);box-shadow:0 24px 60px -20px rgba(7,14,32,.55),inset 0 1px 0 color-mix(in oklab,var(--ink-sidebar) 10%,transparent);transition:width .25s cubic-bezier(.2,.7,.2,1)}
.snv.mini{--w:76px}
.snv svg{width:20px;height:20px;flex:none}
.sn-lbl{white-space:nowrap;overflow:hidden;transition:opacity .2s}
.snv.mini .sn-lbl{opacity:0;width:0;position:absolute;pointer-events:none}
.sn-me{display:flex;align-items:center;gap:12px;padding:4px 6px 14px;border-bottom:1px solid color-mix(in oklab,var(--ink-sidebar) 10%,transparent);margin-block-end:8px}
.snv.mini .sn-me{justify-content:center;padding-inline:0}
.sn-av{width:42px;height:42px;border-radius:50%;flex:none;display:grid;place-items:center;font:700 15px var(--font-sans);color:var(--on-gold);background:var(--gold);box-shadow:0 0 0 3px color-mix(in oklab,var(--ink-sidebar) 14%,transparent)}
.sn-me small{display:block;font-size:11px;color:var(--ink-sidebar-muted)}.sn-me b{display:block;font:700 14px/21px var(--font-sans);color:var(--ink-sidebar)}
.sn-tg{position:absolute;inset-inline-end:-14px;top:26px;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;cursor:pointer;color:var(--ink-sidebar);padding:0;z-index:2;
 background:color-mix(in oklab,var(--surface-sidebar) 85%,transparent);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);border:1px solid color-mix(in oklab,var(--ink-sidebar) 18%,transparent)}
.sn-tg svg{width:16px;height:16px;transition:transform .25s}.snv.mini .sn-tg svg{transform:scaleX(-1)}
.sn-sec{font-size:11px;letter-spacing:.04em;color:var(--ink-sidebar-muted);opacity:.75;padding:10px 12px 6px;white-space:nowrap}
.snv.mini .sn-sec{font-size:0;padding:6px 0;margin:4px 14px;border-top:1px solid color-mix(in oklab,var(--ink-sidebar) 12%,transparent)}
.sn-it{position:relative;display:flex;align-items:center;gap:12px;height:44px;padding:0 12px;border-radius:12px;color:var(--ink-sidebar-muted);text-decoration:none;font-size:14px;transition:background .15s,color .15s}
.snv.mini .sn-it{justify-content:center;padding:0}
.sn-it:hover{background:color-mix(in oklab,var(--ink-sidebar) 7%,transparent);color:var(--ink-sidebar)}
.sn-it.on{background:color-mix(in oklab,var(--sidebar-active) 90%,transparent);color:var(--ink-sidebar);font-weight:500;box-shadow:inset 0 1px 0 color-mix(in oklab,var(--ink-sidebar) 8%,transparent)}
.sn-it.on::before{content:"";position:absolute;inset-inline-start:0;top:10px;bottom:10px;width:3px;border-radius:3px;background:var(--gold)}
.sn-cnt{margin-inline-start:auto;min-width:20px;height:20px;padding:0 6px;border-radius:var(--radius-pill);background:var(--flame);color:var(--on-flame);font:700 11px/20px var(--font-sans);text-align:center}
.snv.mini .sn-cnt{position:absolute;top:7px;inset-inline-end:12px;min-width:8px;width:8px;height:8px;padding:0;font-size:0;box-shadow:0 0 0 2px var(--surface-sidebar)}
.snv a.sn-it:last-of-type{margin-block-end:20px}
.sn-cta{margin-top:auto;padding:14px;border-radius:18px;text-align:center;background:color-mix(in oklab,var(--ink-sidebar) 6%,transparent);border:1px solid color-mix(in oklab,var(--ink-sidebar) 10%,transparent)}
.sn-cta b{display:block;color:var(--ink-sidebar);font:700 14px var(--font-sans);margin-bottom:4px}.sn-cta p{margin:0 0 10px;font-size:12px;line-height:18px}
.sn-cta button{width:100%;height:42px;border:0;border-radius:12px;background:var(--gold);color:var(--on-gold);font:700 14px var(--font-sans);display:flex;gap:8px;align-items:center;justify-content:center;cursor:pointer;box-shadow:0 8px 20px -8px color-mix(in oklab,var(--gold) 70%,transparent)}
.snv.mini .sn-cta{padding:0;background:none;border:0;margin-top:auto;padding-top:12px}.snv.mini .sn-cta button{width:44px;height:44px;margin:0 auto}
.sn-tg:focus-visible,.sn-it:focus-visible,.sn-cta button:focus-visible{outline:2px solid var(--focus);outline-offset:2px}
@media (prefers-reduced-motion:reduce){.snv,.sn-tg svg{transition:none}}
@supports not ((backdrop-filter:blur(1px)) or (-webkit-backdrop-filter:blur(1px))){.snv,.sn-tg{background:var(--surface-sidebar)}}
'''

SNJS = ('<script>(function(){var n=document.currentScript.previousElementSibling,t=n.querySelector(".sn-tg");'
        'function s(m){n.classList.toggle("mini",m);t.setAttribute("aria-expanded",String(!m));t.setAttribute("aria-label",m?"فتح القايمة":"تصغير القايمة")}'
        's(innerWidth<1180);t.addEventListener("click",function(){s(!n.classList.contains("mini"))})})()</script>')

# portal -> (role, name, initials, [items], (cta title, cta text, cta button, icon))
# an item is (icon, label[, count]); a string is a section title
PORTALS = {
 'ADMIN': ('مدير شؤون الطلاب', 'أ. سمر حامد', 'س', ['الرئيسية', ('home', 'الرئيسية'), ('kanban', 'القبول', 9), ('users', 'الطلاب'), ('calendar-check', 'الحضور'), ('flag', 'السلوك', 3), ('file-text', 'المستندات'),
            'الأنشطة والتواصل', ('calendar', 'الفعاليات'), ('bus', 'الباص'), ('message', 'التواصل')], ('قيد طالب', 'من طلب مقبول دفع العربون', 'قيد جديد', 'plus')),
 'ACAD': ('المنسق الأكاديمي', 'أ. هالة منير', 'ه', ['الرئيسية', ('home', 'الرئيسية'), ('school', 'الفصول والإسناد'), ('clipboard-check', 'الخطط والمنهج', 4), ('eye', 'الزيارات'), ('chart', 'الدرجات', 2), ('list', 'الامتحانات'),
            'الطلاب والمعلمين', ('calendar-check', 'الحضور'), ('users', 'الإرشاد'), ('book', 'التدريب'), ('shield-check', 'الجودة')], ('زيارة صفية', 'سجّل زيارة النهارده', 'زيارة جديدة', 'eye')),
 'TEACHER': ('معلمة رياضيات', 'أ. منى فؤاد', 'م', ['الرئيسية', ('home', 'الرئيسية'), ('school', 'فصولي'), ('calendar-check', 'الحضور'), ('clipboard-check', 'الواجبات', 4), ('chart', 'الدرجات'), ('book', 'المواد'), ('list', 'خطط الدروس'),
            'الرسائل', ('message', 'الرسائل', 2)], ('الحصة 3 · 7/أ', 'بدأت من 5 دقايق', 'تسجيل الحضور', 'calendar-check')),
 'FIN': ('المالية', 'أ. هاني رشاد', 'ه', ['الرئيسية', ('home', 'الرئيسية'), ('cash', 'الخزنة'), ('receipt', 'الفواتير والأقساط'), ('bank', 'التحويلات', 4), ('refresh', 'الاسترداد', 1), ('chart', 'أعمار الديون'),
            'الإعدادات', ('bell', 'التذكير'), ('settings', 'هيكل الرسوم')], ('تحصيل', 'كاش أو فيزا مع إيصال', 'تحصيل جديد', 'cash')),
 'HR': ('الموارد البشرية', 'أ. رانيا سليم', 'ر', ['الرئيسية', ('home', 'الرئيسية'), ('users', 'الموظفين'), ('kanban', 'التوظيف', 5), ('clock', 'الحضور', 2), ('calendar', 'الإجازات', 3), ('wallet', 'المرتبات'),
            'الأداء واللوائح', ('star', 'التقييم'), ('flag', 'التحقيقات'), ('file-text', 'اللوائح')], ('موظف جديد', 'من المقبولين في التوظيف', 'إضافة موظف', 'plus')),
 'SPORT': ('مدير الرياضة', 'كوتش أحمد عادل', 'أ', ['الرئيسية', ('home', 'الرئيسية'), ('ball', 'الرياضات'), ('users', 'الفرق'), ('trophy', 'البطولات'), ('dumbbell', 'الاختبارات'), ('star', 'الموهوبين', 3),
            'المتابعة', ('chart', 'الدرجات'), ('heart-pulse', 'الإصابات', 1), ('file-text', 'التقارير')], ('اختبار النهارده', 'U16 · عدو 30 م', 'إدخال النتايج', 'dumbbell')),
 'CLINIC': ('الممرضة', 'ن. سارة يوسف', 'س', ['الرئيسية', ('home', 'الرئيسية'), ('stethoscope', 'الزيارات'), ('heart-pulse', 'الملفات الصحية'), ('refresh', 'التحديثات', 12), ('shield-check', 'التصاريح الرياضية'),
            'السجل', ('history', 'سجل الاطلاع')], ('زيارة جديدة', 'امسح كارت الطالب', 'تسجيل زيارة', 'stethoscope')),
 'LIB': ('أمين المكتبة', 'أ. نهى كمال', 'ن', ['الرئيسية', ('home', 'الرئيسية'), ('book', 'الكتالوج'), ('barcode', 'الإعارة'), ('chart', 'التقارير')], ('إعارة', 'امسح الكارت ثم الكتاب', 'إعارة جديدة', 'barcode')),
 'IT': ('IT', 'م. كريم طارق', 'ك', ['الرئيسية', ('home', 'الرئيسية'), ('grid', 'الأجهزة'), ('switch', 'التكاملات', 1), ('cloud-up', 'النسخ الاحتياطي'), ('message', 'التذاكر', 2), ('settings', 'الإعدادات')], ('تذكرة جديدة', 'مشكلة جهاز أو مزامنة', 'فتح تذكرة', 'message')),
 'DEV': ('PLATFORM', 'لوحة المطوّرين', ic('command'), ['المنصّة', ('school', 'المدارس'), ('grid', 'الأقسام'), ('settings', 'القالب الافتراضي'), ('refresh', 'الإصدارات'),
            'الدعم', ('message', 'التذاكر', 3), ('wallet', 'الاشتراكات'), ('history', 'سجل الوصول')], ('مدرسة جديدة', 'دومين وداتابيز وسيرفر', 'إضافة مدرسة', 'plus')),
}

# component -> (portal, active item)
NAVMAP = {}
for _p, _a, _names in [
 ('ADMIN', 'القبول', 'ApplicantFile AdmissionAssessment AdmissionDecision ReenrollmentCampaign'),
 ('ADMIN', 'الطلاب', 'StudentRecord EnrollmentWizard GuardianLink WithdrawalClearance CardPrintBatch ActivitiesRecord ResidenceList'),
 ('ADMIN', 'السلوك', 'BehaviorCase'), ('ADMIN', 'المستندات', 'AdminDocuments'), ('ADMIN', 'الحضور', 'ClassQrPrint StaffShell'),
 ('ADMIN', 'الفعاليات', 'EventEditor TripManager'), ('ADMIN', 'الباص', 'RouteManager'), ('ADMIN', 'التواصل', 'BroadcastLog EmergencyBroadcast'),
 ('ACAD', 'الفصول والإسناد', 'AcademicSetup TeacherAssignment'), ('ACAD', 'الخطط والمنهج', 'CurriculumTracker'), ('ACAD', 'الزيارات', 'ClassroomVisit'),
 ('ACAD', 'الدرجات', 'GradeReview ReportCardEditor ImprovementPlan'), ('ACAD', 'الامتحانات', 'DocumentReview ExamPolicy ExamSchedule GradeEntryTracker ResultsPublish'),
 ('ACAD', 'الحضور', 'AttendanceLock'), ('ACAD', 'الإرشاد', 'AdvisingSession ExternalTests ParentsDay'), ('ACAD', 'التدريب', 'TeacherPD'), ('ACAD', 'الجودة', 'QualityStandards'),
 ('TEACHER', 'خطط الدروس', 'LessonPlan'), ('TEACHER', 'المواد', 'MaterialsLibrary'), ('TEACHER', 'الواجبات', 'AssignmentEditor SubmissionGrading'),
 ('FIN', 'هيكل الرسوم', 'FeeStructure'), ('FIN', 'الفواتير والأقساط', 'InstallmentPlan'), ('FIN', 'الاسترداد', 'RefundRequest'), ('FIN', 'أعمار الديون', 'FamilyStatement'),
 ('FIN', 'التذكير', 'ReminderSettings'), ('FIN', 'الخزنة', 'CashierDesk'),
 ('HR', 'الموظفين', 'EmployeeDirectory OnboardingChecklist'), ('HR', 'الحضور', 'StaffAttendance'), ('HR', 'الإجازات', 'LeaveRequest'), ('HR', 'المرتبات', 'PayrollRun Payslip Compensation'),
 ('HR', 'التقييم', 'PerformanceReview'), ('HR', 'التحقيقات', 'ViolationCase GrievanceCase'), ('HR', 'اللوائح', 'PenaltyTable'),
 ('SPORT', 'الرياضات', 'SportsCatalog'), ('SPORT', 'البطولات', 'TournamentSetup'), ('SPORT', 'الفرق', 'SchoolTeams'), ('SPORT', 'الاختبارات', 'TestBattery'),
 ('SPORT', 'الموهوبين', 'TalentPathway'), ('SPORT', 'التقارير', 'SportsReports'), ('SPORT', 'الدرجات', 'SportsGradeWeights PeGradebook'), ('SPORT', 'الإصابات', 'InjuryReport'),
 ('CLINIC', 'الملفات الصحية', 'HealthRecord'), ('CLINIC', 'سجل الاطلاع', 'MedicalAccessLog'), ('CLINIC', 'التحديثات', 'HealthUpdateReview'),
 ('LIB', 'الكتالوج', 'LibraryCatalog'), ('LIB', 'الإعارة', 'LoanDesk'), ('IT', 'التكاملات', 'IntegrationsSettings'), ('IT', 'النسخ الاحتياطي', 'BackupStatus'),
 ('DEV', 'المدارس', 'DevSchools ProvisionWizard'), ('DEV', 'الأقسام', 'ModuleFlags'), ('DEV', 'القالب الافتراضي', 'BrandingEditor'), ('DEV', 'التذاكر', 'SupportAccess'), ('DEV', 'الإصدارات', 'ReleaseRollout')]:
    for _n in _names.split():
        NAVMAP[_n] = (_p, _a)


def sidenav(portal, cur):
    role, name, ini, items, (ct, cp, cb, ci) = PORTALS[portal]
    h = [f'<nav class="snv" aria-label="القايمة الرئيسية · {role}"><button class="sn-tg" type="button" aria-expanded="true" aria-label="تصغير القايمة">{ic("chev-start")}</button>',
         f'<div class="sn-me"><span class="sn-av">{ini}</span><div class="sn-lbl"><small>{role}</small><b>{name}</b></div></div>']
    for it in items:
        if isinstance(it, str):
            h.append(f'<div class="sn-sec">{it}</div>')
            continue
        i, t = it[0], it[1]
        on = t == cur
        cnt = f'<span class="sn-cnt" aria-label="{it[2]} جديد">{it[2]}</span>' if len(it) > 2 else ''
        h.append(f'<a href="#" class="sn-it{" on" if on else ""}"{" aria-current=page" if on else ""} title="{t}">{ic(i)}<span class="sn-lbl">{t}</span>{cnt}</a>')
    h.append(f'<div class="sn-cta"><b class="sn-lbl">{ct}</b><p class="sn-lbl">{cp}</p><button type="button" aria-label="{cb}">{ic(ci)}<span class="sn-lbl">{cb}</span></button></div></nav>')
    return ''.join(h) + SNJS


def shell(name, inner):
    """Wrap a dashboard body in the SideNav layout of its portal (see NAVMAP)."""
    p, a = NAVMAP[name]
    return f'<div class="shl">{sidenav(p, a)}{inner}</div>'


_kit_w = w


def w(name, html, readme):
    if '<!--SNAV-->' in html:
        html = html.replace('<!--SNAV-->', sidenav(*NAVMAP[name]) if name in NAVMAP else '')
    return _kit_w(name, html, readme)
