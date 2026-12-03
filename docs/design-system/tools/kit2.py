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
    return page(group, height, subtitle, U + css, f'<div class="stage"><div class="scr2 glass">{inner}</div></div>')


def NB(cur, items=None):
    items = items or [('home', 'الرئيسية'), ('calendar', 'الجدول'), ('wallet', 'المصروفات'), ('message', 'الرسائل')]
    return '<nav class="nb">' + ''.join(f'<a href="#"{" aria-current=page" if t == cur else ""}><span>{ic(i)}</span>{t}</a>' for i, t in items) + '</nav>'


SB = '<div class="sbar"><span>9:41</span><i></i><span>100%</span></div>'


def phone(title, sub, body, nav='', end=''):
    return (f'<div class="ph2"><div class="mscr">{SB}<div class="abar"><div>{f"<small>{sub}</small>" if sub else ""}<h1>{title}</h1></div>'
            f'{f"<div class=end>{end}</div>" if end else ""}</div><div class="mb">{body}</div>{nav}</div></div>')


def mob(phones, css='', group='', height=680, subtitle=''):
    return page(group, height, subtitle, U + css, f'<div class="stage"><div class="phones">{"".join(phones)}</div></div>')
