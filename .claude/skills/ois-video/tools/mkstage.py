# usage (from the work dir): python3 <skill>/tools/mkstage.py <project> "<intro subtitle>" "<outro subtitle>" "chip1:word1|chip2:word2|..."
# writes <project>/stage.html from the skill template; each chip pops in when the intro narration says its word
import sys, pathlib
p, sub, osub, chips = sys.argv[1:5]
ch = ''.join(f'<div class="chip" data-w="{c.split(":")[1]}"><b>{i+1}</b>{c.split(":")[0]}</div>' for i, c in enumerate(chips.split('|')))
s = (pathlib.Path(__file__).resolve().parents[1] / 'template/stage.html').read_text(encoding='utf-8')
s = s.replace('جولة الموارد البشرية الكاملة · Full HR tour', sub).replace('الموارد البشرية · Human resources', osub)
a = s.index('<div class="chips">') + len('<div class="chips">'); b = s.index('</div></div>', a)
s = s[:a] + ch + s[b:]
pathlib.Path(p).mkdir(exist_ok=True); open(f'{p}/stage.html', 'w', encoding='utf-8').write(s)
print('stage', p)
