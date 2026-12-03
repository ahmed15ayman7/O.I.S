"""Shared kit for the MVP component generators (gen_m1..gen_m5).

One icon set (ICONS) used by every preview and exported to assets/Icons,
plus the shared control CSS (buttons, inputs, badges) so every new
component looks like Button / FormField / Badge.
Run: python3 tools/gen_m1.py  (and m2..m5), then node tools/check.mjs <Comp...>
"""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glass_common import FONT, BASE, ICONS

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
P = os.path.join(ROOT, 'components') + '/'

# Icon set: 24x24, outline, stroke 1.75 (Tabler style). Keys are the public icon names.
ICONS.update({
 'tick': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-8 8-8s8 3.6 8 8"/>',
 'user-check': '<circle cx="9" cy="8" r="4"/><path d="M2 21c0-3.9 3.1-7 7-7 1.4 0 2.6.4 3.7 1M15 19l2 2 4-4"/>',
 'user-x': '<circle cx="9" cy="8" r="4"/><path d="M2 21c0-3.9 3.1-7 7-7 1.4 0 2.6.4 3.7 1M16 16l5 5M21 16l-5 5"/>',
 'lock': '<rect x="5" y="11" width="14" height="10" rx="2.5"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 'unlock': '<rect x="5" y="11" width="14" height="10" rx="2.5"/><path d="M8 11V8a4 4 0 0 1 7.5-2"/>',
 'expand': '<path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/>',
 'shrink': '<path d="M4 14h6v6M20 10h-6V4M14 10l7-7M3 21l7-7"/>',
 'minus': '<path d="M5 12h14"/>',
 'zoom-in': '<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3M11 8v6M8 11h6"/>',
 'zoom-out': '<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3M8 11h6"/>',
 'fit-speed': '<circle cx="14.5" cy="13.5" r="6.5"/><path d="M14.5 13.5V10M12.5 3.5h4M14.5 3.5V7M19.5 7.5l1.3-1.3M2.5 10.5h4M1.5 14h4M2.5 17.5h4"/>',
 'fit-strength': '<path d="M20.5 20H8.5C5.7 20 4 18.3 4 15.5V8c0-2 1.3-3.5 3.2-3.5h1.3c1.6 0 2.7 1.1 2.7 2.7V10l-1 2.2c1.6-1.6 3.8-2.1 6-1.3 2.6.9 4.3 3.3 4.3 6V20z"/><path d="M10.2 12.2c.8 1.9 2.8 2.7 5 2.3"/>',
 'fit-endurance': '<path d="M12 3.5v7.5M12 11l-2.5 2M12 11l2.5 2"/><path d="M8.6 6.2C5.8 7 3.5 11.2 3.5 16.3c0 2.3 1.3 3.7 3.1 3.7 1.9 0 3-1.3 3-3.4V8.4c0-1.5-.4-2.4-1-2.2zM15.4 6.2c2.8.8 5.1 5 5.1 10.1 0 2.3-1.3 3.7-3.1 3.7-1.9 0-3-1.3-3-3.4V8.4c0-1.5.4-2.4 1-2.2z"/>',
 'fit-agility': '<path d="M3 20.5h18"/><path d="M5 20.5l1.5-4.5 1.5 4.5M16 20.5l1.5-4.5 1.5 4.5"/><path d="M4 12.5l4-6 4 5 4-6 4 4"/><path d="M17.5 9.5H20V12"/>',
 'fit-flexibility': '<circle cx="6.5" cy="8" r="2"/><path d="M2.5 20h19M4.5 20l2.5-7 3.5 1.8L20 17M8.8 11.3l5.7 1.4 5 .3"/>',
 'fit-balance': '<circle cx="12" cy="4.5" r="2"/><path d="M4 9.5l8-1.3 8 1.3M12 8.2v6.3M12 14.5l-.5 7M12 14.5l4.5 1.5-1 3.5"/>',
 'fit-coordination': '<circle cx="12" cy="4.5" r="2"/><path d="M12 7v6.5l-2.2 5.5M12 13.5l2.2 5.5M8.8 10.2L12 9l3.2 1.2"/><path d="M8.8 10.2C4.5 11.5 2.8 16.5 5 21h14c2.2-4.5.5-9.5-3.8-10.8"/>',
 'fit-body': '<rect x="2.5" y="8" width="19" height="8" rx="1.8"/><path d="M6.5 8v3M10.5 8v4.5M14.5 8v3M18.5 8v4.5"/>',
 'fit-skill': '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
 'stopwatch': '<circle cx="12" cy="13.5" r="7.5"/><path d="M12 13.5V9.5M10 2.5h4M12 2.5V6M18.5 6.5l1.5-1.5"/>',
 'sprint': '<circle cx="15" cy="4.5" r="2"/><path d="M8 21l3.5-6 3 2.5V21M11.5 15l1.5-6-4 1.2L7 13.5M13 9l2.5 3 3.5.6"/>',
 'jump': '<circle cx="10" cy="4.5" r="2"/><path d="M10 7v6.5M6.5 10.5L10 8.5l3.5 2M7.5 18l2.5-4.5 2.5 4.5M3 21h11"/><path d="M19 14V4M16.5 6.5L19 4l2.5 2.5"/>',
 'hang': '<path d="M3 3.5h18"/><circle cx="12" cy="9.5" r="2"/><path d="M8.5 3.5l2 4.3M15.5 3.5l-2 4.3M12 11.5V17M12 17l-2 4.5M12 17l2 4.5"/>',
 'plank': '<circle cx="4.5" cy="9.5" r="2"/><path d="M2.5 19.5h19M6.7 10.8l13.3 5.4M8.2 11.4v8.1M20 16.2v3.3"/>',
 'scale': '<rect x="3.5" y="3.5" width="17" height="17" rx="4"/><path d="M8 10a5 5 0 0 1 8 0M12 10l1.8-2.2"/>',
 'eye': '<path d="M2.5 12S6 5 12 5s9.5 7 9.5 7-3.5 7-9.5 7-9.5-7-9.5-7z"/><circle cx="12" cy="12" r="3"/>',
 'eye-off': '<path d="M4 4l16 16M10.6 6.1A9.5 9.5 0 0 1 12 6c6 0 9.5 6 9.5 6a16 16 0 0 1-2.6 3.3M6.5 7.6A15.6 15.6 0 0 0 2.5 12S6 18 12 18c1.5 0 2.9-.4 4.1-1"/><path d="M9.9 9.9a3 3 0 0 0 4.2 4.2"/>',
 'shield': '<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/>',
 'shield-check': '<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 'key': '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3M14 9l2 2"/>',
 'upload': '<path d="M12 20V9M7 14l5-5 5 5M5 4h14"/>',
 'cloud-up': '<path d="M7 18a4.5 4.5 0 0 1-.6-9A6 6 0 0 1 18 8.5a4.5 4.5 0 0 1-.5 9.5"/><path d="M12 13v8M9 16l3-3 3 3"/>',
 'file': '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/>',
 'file-text': '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
 'paperclip': '<path d="M15 7l-6.5 6.5a2.1 2.1 0 0 0 3 3L18 10a4.2 4.2 0 0 0-6-6l-6.5 6.5a6.4 6.4 0 0 0 9 9L21 13"/>',
 'image': '<rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="9" cy="10" r="2"/><path d="M21 16l-5-5-9 9"/>',
 'camera': '<path d="M4 8h3l2-3h6l2 3h3a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1z"/><circle cx="12" cy="13" r="3.5"/>',
 'qr': '<rect x="4" y="4" width="6" height="6" rx="1"/><rect x="14" y="4" width="6" height="6" rx="1"/><rect x="4" y="14" width="6" height="6" rx="1"/><path d="M14 14h2v2h-2zM18 14h2M14 18h2v2M18 18h2v2"/>',
 'scan': '<path d="M4 8V6a2 2 0 0 1 2-2h2M16 4h2a2 2 0 0 1 2 2v2M20 16v2a2 2 0 0 1-2 2h-2M8 20H6a2 2 0 0 1-2-2v-2M4 12h16"/>',
 'barcode': '<path d="M4 6v12M7 6v12M10 6v12M14 6v12M16 6v12M20 6v12"/>',
 'map-pin': '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 'gps-off': '<path d="M4 4l16 16M9.3 4.6A7 7 0 0 1 19 10c0 1.6-.8 3.4-1.8 5M15 19.3A40 40 0 0 1 12 21s-7-6.2-7-11c0-.8.1-1.6.4-2.3"/>',
 'wifi-off': '<path d="M4 4l16 16M8.5 16.5a5 5 0 0 1 7 0M5 13a10 10 0 0 1 4.4-2.6M12 9c2.7 0 5.2 1.1 7 2.9M2 9.5a15 15 0 0 1 3.5-2.3M12 20h.01"/>',
 'refresh': '<path d="M20 11a8 8 0 0 0-14.9-3.5M4 4v4h4M4 13a8 8 0 0 0 14.9 3.5M20 20v-4h-4"/>',
 'calendar': '<rect x="4" y="5" width="16" height="15" rx="3"/><path d="M8 3v4M16 3v4M4 10h16"/>',
 'chev-end': '<path d="M15 6l-6 6 6 6"/>',
 'chev-up': '<path d="M6 15l6-6 6 6"/>',
 'arrow-end': '<path d="M19 12H5M11 6l-6 6 6 6"/>',
 'arrow-start': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'dots': '<circle cx="12" cy="5" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="12" cy="19" r="1"/>',
 'edit': '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
 'trash': '<path d="M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3"/>',
 'copy': '<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/>',
 'printer': '<path d="M7 9V3h10v6M7 17H5a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2h-2"/><rect x="7" y="14" width="10" height="7" rx="1"/>',
 'send': '<path d="M20 4L3 11l7 2 2 7z"/><path d="M10 13l10-9"/>',
 'message': '<path d="M5 18l-2 3V6a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2z"/><path d="M8 9h8M8 13h5"/>',
 'megaphone': '<path d="M4 10v4a1 1 0 0 0 1 1h3l8 5V4L8 9H5a1 1 0 0 0-1 1z"/><path d="M19 9a4 4 0 0 1 0 6"/>',
 'star': '<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z"/>',
 'trophy': '<path d="M8 4h8v5a4 4 0 0 1-8 0zM8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4M12 13v4M8 20h8M9 17h6"/>',
 'ball': '<circle cx="12" cy="12" r="9"/><path d="M12 7l4 3-1.5 4.5h-5L8 10zM12 7V3M16 10l4-1M14.5 14.5L17 18M9.5 14.5L7 18M8 10L4 9"/>',
 'whistle': '<path d="M3 11a5 5 0 1 0 10 0V9h8V6H8a5 5 0 0 0-5 5z"/><circle cx="8" cy="11" r="1.5"/>',
 'heart-pulse': '<path d="M12 20s-8-4.6-8-10.5A4.5 4.5 0 0 1 12 7a4.5 4.5 0 0 1 8 2.5C20 15.4 12 20 12 20z"/><path d="M4 12h4l2-3 3 5 2-2h5"/>',
 'stethoscope': '<path d="M6 3v6a4 4 0 0 0 8 0V3M10 13v2a5 5 0 0 0 10 0v-2"/><circle cx="20" cy="11" r="2"/>',
 'bus': '<rect x="4" y="3" width="16" height="15" rx="3"/><path d="M4 11h16M8 18v3M16 18v3M8 14.5h.01M16 14.5h.01"/>',
 'school': '<path d="M3 9l9-5 9 5-9 5z"/><path d="M7 11.2V16c0 1.7 2.2 3 5 3s5-1.3 5-3v-4.8M21 9v6"/>',
 'briefcase': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/>',
 'settings': '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-2.9 1.2V21a2 2 0 0 1-4 0v-.1A1.7 1.7 0 0 0 7 19.7l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1A1.7 1.7 0 0 0 3 14H3a2 2 0 0 1 0-4h.1A1.7 1.7 0 0 0 4.3 7l-.1-.1A2 2 0 1 1 7 4.1l.1.1A1.7 1.7 0 0 0 10 3V3a2 2 0 0 1 4 0v.1a1.7 1.7 0 0 0 2.9 1.2l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1A1.7 1.7 0 0 0 21 10h0a2 2 0 0 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
 'logout': '<path d="M14 8V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h7a2 2 0 0 0 2-2v-3M9 12h12M18 9l3 3-3 3"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 3v1M12 20v1M3 12h1M20 12h1M5.6 5.6l.7.7M17.7 17.7l.7.7M5.6 18.4l.7-.7M17.7 6.3l.7-.7"/>',
 'moon': '<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>',
 'history': '<path d="M3 12a9 9 0 1 0 3-6.7L3 8M3 3v5h5M12 8v4l3 2"/>',
 'sort': '<path d="M7 4v16M4 7l3-3 3 3M17 20V4M14 17l3 3 3-3"/>',
 'grid': '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
 'list': '<path d="M9 6h11M9 12h11M9 18h11M4.5 6h.01M4.5 12h.01M4.5 18h.01"/>',
 'flag': '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
 'clipboard-check': '<path d="M9 4H7a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2h-2"/><rect x="9" y="2.5" width="6" height="3.5" rx="1"/><path d="M9 14l2 2 4-4"/>',
 'hourglass': '<path d="M7 3h10M7 21h10M8 3v3a4 4 0 0 0 8 0V3M8 21v-3a4 4 0 0 1 8 0v3"/>',
 'cash': '<rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/><path d="M6 9v.01M18 15v.01"/>',
 'receipt': '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6M9 16h3"/>',
 'bank': '<path d="M3 10l9-6 9 6M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 21h18"/>',
 'chart': '<path d="M4 20V10M10 20V4M16 20v-7M3 20h18"/>',
 'tag': '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/>',
 'pin': '<path d="M9 4h6l-1 6 4 3H6l4-3zM12 13v8"/>',
 'mic': '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
 'apple': '<path d="M12 7c-1-2-3-2.5-4.5-2C5 6 4 9 5 13s3.5 8 5.5 7c.8-.4 2.2-.4 3 0 2 1 4.5-3 5.5-7s0-7-2.5-8C15 4.5 13 5 12 7zM12 7c0-2 1-3.5 3-4"/>',
 'dumbbell': '<path d="M3 10v4M6 7v10M18 7v10M21 10v4M6 12h12"/>',
 'id-card': '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2"/><path d="M6 16c.5-1.5 1.6-2.2 3-2.2s2.5.7 3 2.2M14 10h4M14 13h3"/>',
 'certificate': '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M7 8h10M7 11h6"/><circle cx="16" cy="17" r="2.5"/><path d="M14.5 19l-.5 3 2-1 2 1-.5-3"/>',
 'layout': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M9 4v16M9 10h12"/>',
 'kanban': '<rect x="3" y="4" width="5" height="14" rx="1.5"/><rect x="10" y="4" width="5" height="9" rx="1.5"/><rect x="17" y="4" width="4" height="11" rx="1.5"/>',
 'command': '<path d="M9 9V6a3 3 0 1 0-3 3h12a3 3 0 1 0-3-3v12a3 3 0 1 0 3-3H6a3 3 0 1 0 3 3z"/>',
 'switch': '<path d="M4 8h13M14 5l3 3-3 3M20 16H7M10 13l-3 3 3 3"/>',
 'baby': '<circle cx="12" cy="7" r="3"/><path d="M6 21v-4a6 6 0 0 1 12 0v4M9 21v-3M15 21v-3"/>',
})

ICON_GROUPS = [
 ('عام', ['home','search','menu','plus','x','tick','check','edit','trash','copy','dots','filter','sort','grid','list','settings','refresh','history','tag','pin','flag','layout','command','switch','minus','expand','shrink','zoom-in','zoom-out']),
 ('اتجاهات (بتتقلب مع اللغة)', ['chev-start','chev-end','chev-down','chev-up','arrow-start','arrow-end']),
 ('الحالات', ['info','alert','warn','flame','clock','hourglass','lock','unlock','eye','eye-off','shield','shield-check','wifi-off','gps-off']),
 ('أشخاص', ['user','users','user-check','user-x','baby','id-card','key','logout']),
 ('ملفات وتواصل', ['file','file-text','paperclip','upload','cloud-up','download','image','camera','printer','send','message','megaphone','mail','phone','bell','mic']),
 ('المدرسة', ['school','book','calendar','calendar-check','calendar-plus','clipboard-check','certificate','qr','scan','barcode','map-pin','bus','briefcase','kanban','chart','trend-up','trend-down','globe','sun','moon']),
 ('المالية', ['wallet','cash','receipt','bank','bookmark']),
 ('الرياضة والصحة', ['trophy','ball','whistle','dumbbell','apple','heart-pulse','stethoscope','star']),
 ('الاختبارات البدنية', ['fit-speed','fit-strength','fit-endurance','fit-agility','fit-flexibility','fit-balance','fit-coordination','fit-body','fit-skill','stopwatch','sprint','jump','hang','plank','scale']),
]


def ic(name, cls='ico', style=''):
    s = f' style="{style}"' if style else ''
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true"{s}>{ICONS[name]}</svg>'


# Shared controls: same values as Button / FormField / Badge previews.
KIT = '''
.b{font:500 14px/20px var(--font-sans);height:42px;padding:0 18px;border-radius:12px;border:0;cursor:pointer;display:inline-flex;gap:8px;align-items:center;justify-content:center;white-space:nowrap;transition:transform .12s,background .15s;color:var(--ink);background:transparent}
.b:active{transform:translateY(1px)}
.b.p{background:var(--action);color:var(--on-action);box-shadow:0 8px 20px -10px var(--action),inset 0 1px 0 rgba(255,255,255,.18)}.b.p:hover{background:var(--action-hover)}
.b.s{background:var(--primary-tint);color:var(--primary)}
.b.g{color:var(--primary)}.b.g:hover{background:color-mix(in oklab,var(--primary) 8%,transparent)}
.b.d{background:var(--flame);color:var(--on-flame);box-shadow:0 8px 20px -10px var(--flame)}
.b.o{background:var(--surface-card);border:1px solid var(--border);color:var(--ink)}
.b.sm{height:34px;padding:0 12px;font-size:13px;border-radius:10px}
.b.ic{width:42px;padding:0}.b.sm.ic{width:34px}
.b[disabled]{opacity:.45;cursor:not-allowed;box-shadow:none}
.l{display:block;font:500 13px/18px var(--font-sans);margin-block-end:6px;color:var(--ink)}
.i{width:100%;height:44px;border:1px solid var(--border-strong);border-radius:12px;background:var(--surface-card);color:var(--ink);padding:0 14px;font:400 14px var(--font-sans);box-shadow:inset 0 1px 2px rgba(15,27,61,.06);display:flex;align-items:center;gap:8px}
.i:focus,.i.f{outline:0;border-color:var(--primary);box-shadow:0 0 0 4px color-mix(in oklab,var(--focus) 30%,transparent)}
.i::placeholder,.ph{color:var(--ink-muted)}
.hint{display:flex;gap:6px;font-size:12px;line-height:18px;color:var(--ink-muted);margin-block-start:6px}.hint svg{width:15px;height:15px;margin-top:1px}
.err .i{border-color:var(--flame);background:color-mix(in oklab,var(--flame-tint) 40%,var(--surface-card))}.err .hint{color:var(--flame-ink)}
.bd{display:inline-flex;align-items:center;gap:6px;font:500 12px/18px var(--font-sans);padding:2px 10px 2px 12px;border-radius:var(--radius-pill);border:1px solid color-mix(in oklab,currentColor 18%,transparent);white-space:nowrap}
.bd::before{content:"";width:6px;height:6px;border-radius:50%;background:currentColor}
.bd.ok{background:var(--success-tint);color:var(--success)}.bd.wr{background:var(--warning-tint);color:var(--warning)}.bd.fl{background:var(--flame-tint);color:var(--flame-ink)}.bd.gd{background:var(--gold-tint);color:var(--gold-ink)}.bd.pr{background:var(--primary-tint);color:var(--primary)}.bd.mu{background:color-mix(in oklab,var(--ink) 6%,transparent);color:var(--ink-muted)}
.pad{padding:18px}
.hd b{font:700 16px/24px var(--font-sans)}.hd small{font-size:12px;color:var(--ink-muted)}.hd .end{margin-inline-start:auto}
.mu{color:var(--ink-muted)}.num{font-variant-numeric:tabular-nums}
.av{width:36px;height:36px;border-radius:50%;flex:none;display:grid;place-items:center;font:700 13px var(--font-sans);background:var(--primary-tint);color:var(--primary)}
.av.g{background:var(--gold);color:var(--on-gold)}
.row{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.pop{background:var(--glass);-webkit-backdrop-filter:blur(var(--blur-lg)) saturate(1.5);backdrop-filter:blur(var(--blur-lg)) saturate(1.5);border:1px solid var(--glass-border);box-shadow:var(--shadow-popover),inset 0 1px 0 var(--glass-highlight);border-radius:16px}
@supports not ((backdrop-filter:blur(1px)) or (-webkit-backdrop-filter:blur(1px))){.pop{background:var(--surface-card)}}
.ltr{direction:ltr}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
'''


def page(group, height, subtitle, css, body, script=''):
    marker = f'<!-- @dsCard group="{group}" height={height} subtitle="{subtitle}" -->'
    sc = f'<script>{script}</script>' if script else ''
    return f'{marker}\n<!doctype html><html><head>{FONT}<style>{BASE}{KIT}{css}</style></head><body>{body}{sc}</body></html>'


def w(name, html, readme):
    os.makedirs(P + name, exist_ok=True)
    open(P + name + '/preview.html', 'w').write(html)
    open(P + name + '/README.md', 'w').write(readme.strip() + '\n')


CREST = '../../assets/Logos/ois-crest.png'


def qr(seed=7, n=21, size=88, cls='qr'):
    """A real, scannable QR in the O.I.S. style (see tools/qr.py and the QrCode component).
    The payload is a short opaque code, like the signed IDs the backend issues. n is kept for old calls."""
    import qr as _qr
    return _qr.svg('OIS:' + _qr.code(seed), size=size, cls=cls, card=size >= 48)


