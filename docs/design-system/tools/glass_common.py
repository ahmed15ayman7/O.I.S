import re
FONT='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700&display=swap">'
BASE='''body{margin:0;font-family:var(--font-sans);color:var(--ink);background:var(--surface-page)}*{box-sizing:border-box}
.stage{padding:var(--space-4);direction:rtl;position:relative;isolation:isolate;background:var(--surface-page)}
.card,.glass{background:var(--glass);-webkit-backdrop-filter:blur(var(--blur-md)) saturate(1.5);backdrop-filter:blur(var(--blur-md)) saturate(1.5);border:1px solid var(--glass-border);box-shadow:var(--shadow-card),inset 0 1px 0 var(--glass-highlight)}
.card{border-radius:var(--radius-xl)}
.hd{display:flex;align-items:center;gap:10px;padding-bottom:12px;margin-bottom:12px;border-bottom:1px solid var(--divider)}
.sec{font-size:11px;letter-spacing:.04em;color:var(--ink-muted);padding:4px 2px}
@supports not ((backdrop-filter:blur(1px)) or (-webkit-backdrop-filter:blur(1px))){.card,.glass{background:var(--surface-card)}}
svg.ico{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.75;stroke-linecap:round;stroke-linejoin:round;flex:none}
:focus-visible{outline:2px solid var(--focus);outline-offset:2px}
'''
ICONS={
'flame':'<path d="M12 3c.8 3 5 5.2 5 10a5 5 0 0 1-10 0c0-2.1 1-3.6 2.2-4.6.1 1.9 1 2.9 2.1 3 0-3-1.1-5.1.7-8.4z"/>',
'info':'<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
'calendar-check':'<rect x="4" y="5" width="16" height="15" rx="3"/><path d="M8 3v4M16 3v4M4 10h16M9 15l2 2 4-4"/>',
'calendar-plus':'<rect x="4" y="5" width="16" height="15" rx="3"/><path d="M8 3v4M16 3v4M4 10h16M12 13v5M9.5 15.5h5"/>',
'download':'<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
'home':'<path d="M4 11l8-7 8 7"/><path d="M6 9.5V20h12V9.5M10 20v-5h4v5"/>',
'book':'<path d="M5 5.5A2.5 2.5 0 0 1 7.5 3H19v15H7.5A2.5 2.5 0 0 0 5 20.5z"/><path d="M5 20.5A2.5 2.5 0 0 0 7.5 23H19v-5M9 8h6"/>',
'wallet':'<path d="M19 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2v-2"/><path d="M15 10h6v4h-6a2 2 0 0 1 0-4z"/>',
'bell':'<path d="M6 9a6 6 0 0 1 12 0c0 6 2 7 2 7H4s2-1 2-7"/><path d="M10 20a2 2 0 0 0 4 0"/>',
'chev-start':'<path d="M9 6l6 6-6 6"/>',
'chev-down':'<path d="M6 9l6 6 6-6"/>',
'filter':'<path d="M4 5h16l-6 7.5V19l-4 1.5v-8z"/>',
'bookmark':'<path d="M7 4h10v16l-5-3.5L7 20z"/>',
'alert':'<circle cx="12" cy="12" r="9"/><path d="M12 7.5v5.5M12 16.5h.01"/>',
'check':'<circle cx="12" cy="12" r="9"/><path d="M8.5 12.5l2.5 2.5 4.5-5"/>',
'warn':'<path d="M12 4l9 16H3z"/><path d="M12 10v4M12 17h.01"/>',
'search':'<circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2"/>',
'plus':'<path d="M12 5v14M5 12h14"/>',
'x':'<path d="M6 6l12 12M18 6L6 18"/>',
'users':'<circle cx="9" cy="8" r="3.5"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14c1.9.7 3 2.9 3 6"/>',
'trend-up':'<path d="M4 16l5-5 4 4 7-7M15 8h5v5"/>',
'trend-down':'<path d="M4 8l5 5 4-4 7 7M15 16h5v-5"/>',
'clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
'globe':'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>',
'menu':'<path d="M4 7h16M4 12h16M4 17h10"/>',
}
def ic(name,cls='ico',style=''):
    s=f' style="{style}"' if style else ''
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true"{s}>{ICONS[name]}</svg>'
def page(marker,css,body,script=''):
    sc=f'<script>{script}</script>' if script else ''
    return f'{marker}\n<!doctype html><html><head>{FONT}<style>{BASE}{css}</style></head><body>{body}{sc}</body></html>'
