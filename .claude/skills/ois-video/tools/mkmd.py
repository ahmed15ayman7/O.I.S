# usage: python3 mkmd.py <project> <name> "<title>" "<extra note>"
import json, os, sys, pathlib
OUT = os.environ.get('OUT') or str(pathlib.Path(__file__).resolve().parents[4] / 'video')
p, name, title, note = sys.argv[1:5]
segs = json.load(open(f'{p}/segments.json')); dur = json.load(open(f'{p}/out_plan.json'))['dur']
L = [f'# {title}', '', f'- المدة: {int(dur // 60)}:{int(dur % 60):02d} · 1920×1080 · 30fps · −16 LUFS',
     '- الصوت: ' + next(iter(segs.values()))['voice'] + '.']
if note: L.append('- ' + note)
L += ['', '## السكريبت', ''] + [f'- **{k}**: {v["text"]}' for k, v in segs.items()]
open(f'{OUT}/{name}.md', 'w').write('\n'.join(L) + '\n')
