# split the two ElevenLabs takes into per-scene clips + word timings aligned to the script tokens
import json, re, difflib, subprocess, sys
# usage: split.py <project> <take>:<first scene id> ...   (takes are el/<take>.mp3 + el/<take>.json)
PRJ = sys.argv[1]; TK = [a.split(':') for a in sys.argv[2:]]
norm = lambda s: re.sub(r'[ً-ْـ]', '', s).replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ة','ه').replace('ى','ي')
key = lambda s: re.sub(r'[^\w]', '', norm(s)).lower()
L = [l.split('|',1) for l in open(PRJ + '/script.txt', encoding='utf-8').read().strip().split('\n')]
ix = [[k for k,_ in L].index(f) for _, f in TK] + [len(L)]
segs = {}
for n_, (x, _) in enumerate(TK):
    P = L[ix[n_]:ix[n_ + 1]]
    W = json.load(open(f'el/{x}.json'))
    toks = [[k, t, None, None] for k, v in P for t in v.split()]
    a = [key(t[1]) for t in toks]; b = [key(w['w']) for w in W]
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal' or (op == 'replace' and i2 - i1 == j2 - j1):
            for d in range(i2 - i1): toks[i1 + d][2:] = [W[j1 + d]['s'], W[j1 + d]['e']]
        elif op == 'replace':  # spread the block's time over its script tokens
            s, e = W[j1]['s'], W[j2 - 1]['e']
            for d in range(i2 - i1): toks[i1 + d][2:] = [s + (e - s) * d / (i2 - i1), s + (e - s) * (d + 1) / (i2 - i1)]
        # delete: not spoken -> stays None and is dropped from the caption
    # tokens the ASR missed are usually spoken (misheard Latin, merged words): give them time between their timed neighbours
    i = 0
    while i < len(toks):
        if toks[i][2] is None and 0 < i:
            j = i
            while j < len(toks) and toks[j][2] is None: j += 1
            if j < len(toks) and toks[i - 1][0] == toks[i][0]:
                p, q = toks[i - 1], toks[j]
                if q[2] - p[3] >= .25 * (j - i): s0, e0, grp = p[3], q[2] - (.15 if q[0] != p[0] else 0), toks[i:j]
                elif q[0] != p[0]: s0, e0, grp = p[2], p[3], toks[i - 1:j]
                else: s0, e0, grp = p[2], q[3], toks[i - 1:j + 1]
                for d, t in enumerate(grp): t[2:] = [s0 + (e0 - s0) * d / len(grp), s0 + (e0 - s0) * (d + 1) / len(grp)]
            i = j
        i += 1
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'el/{x}.mp3']))
    ids = [k for k, _ in P]
    for n, k in enumerate(ids):
        T = [t for t in toks if t[0] == k and t[2] is not None]
        nxt = [t for t in toks if n + 1 < len(ids) and t[0] == ids[n + 1] and t[2] is not None]
        s0 = max(0, T[0][2] - .08); e0 = min(T[-1][3] + .25, (nxt[0][2] - .05) if nxt else dur)
        subprocess.check_call(['ffmpeg', '-y', '-v', 'error', '-ss', f'{s0:.3f}', '-to', f'{e0:.3f}', '-i', f'el/{x}.mp3', '-af', 'afade=t=out:st=%.3f:d=0.06' % (e0 - s0 - .06), '-c:a', 'libmp3lame', '-q:a', '2', f'{PRJ}/audio/{k}.mp3'])
        src = dict(L)[k]
        segs[k] = {'text': ' '.join(t[1] for t in T), 'src': src, 'voice': 'elevenlabs-sattar', 'dur': e0 - s0,
                   'words': [{'w': t[1], 's': round(t[2] - s0, 3), 'e': round(t[3] - s0, 3)} for t in T]}
json.dump(segs, open(PRJ + '/segments.json', 'w'), ensure_ascii=False, indent=1)
print(len(segs), 'scenes', round(sum(v['dur'] for v in segs.values()) / 60, 2), 'min')
print(segs['intro']['text'])
