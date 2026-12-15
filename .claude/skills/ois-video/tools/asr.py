# usage: python3 asr.py <project> [ids,...]  -> transcribes audio/<id>.mp3 with Whisper and compares with script.txt
import sys, re, difflib, subprocess
import numpy as np
from faster_whisper import WhisperModel
D = sys.argv[1]; only = sys.argv[2].split(',') if len(sys.argv) > 2 else None
m = WhisperModel('deepdml/faster-whisper-large-v3-turbo-ct2', device='cpu', compute_type='int8')
norm = lambda s: re.sub(r'[ً-ْـ،,.:!?؟]', '', s).replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ة', 'ه').replace('ى', 'ي').split()
tot = []
for line in open(D + '/script.txt', encoding='utf-8'):
    if '|' not in line: continue
    i, t = line.strip().split('|', 1)
    if only and i not in only: continue
    pcm = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'quiet', '-i', f'{D}/audio/{i}.mp3', '-f', 's16le', '-ac', '1', '-ar', '16000', '-']), np.int16).astype(np.float32) / 32768
    segs, _ = m.transcribe(pcm, language='ar', beam_size=5)
    h = ' '.join(s.text for s in segs).strip()
    a, b = norm(t), norm(h); r = difflib.SequenceMatcher(None, a, b).ratio(); tot.append(r)
    diff = [f'{" ".join(a[i1:i2])} → {" ".join(b[j1:j2])}' for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b).get_opcodes() if op != 'equal']
    print(f'{i} {r:.2f}\n  ASR: {h}\n  DIFF: {" | ".join(diff)}')
print('MEAN', round(sum(tot) / len(tot), 3))
