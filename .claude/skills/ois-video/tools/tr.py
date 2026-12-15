# usage (from the work dir): python3 tr.py <take> ...  -> transcribes el/<take>.mp3 with word timestamps into el/<take>.json
import json, subprocess, sys, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel('deepdml/faster-whisper-large-v3-turbo-ct2', device='cpu', compute_type='int8')
for x in sys.argv[1:]:
    pcm = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'quiet', '-i', f'el/{x}.mp3', '-f', 's16le', '-ac', '1', '-ar', '16000', '-']), np.int16).astype(np.float32) / 32768
    segs, _ = m.transcribe(pcm, language='ar', beam_size=5, word_timestamps=True, vad_filter=False)
    W = [{'w': w.word.strip(), 's': w.start, 'e': w.end} for s in segs for w in s.words]
    json.dump(W, open(f'el/{x}.json', 'w'), ensure_ascii=False); print(x, len(W), 'words', ' '.join(w['w'] for w in W[:25]))
