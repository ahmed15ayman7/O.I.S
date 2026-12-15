# usage: python3 tts.py <project dir>  -> reads script.txt (id|text), writes audio/<id>.mp3 + segments.json
import asyncio, json, os, re, sys, subprocess, edge_tts
D = sys.argv[1]; VOICE = os.environ.get('VOICE', 'ar-EG-ShakirNeural'); RATE = os.environ.get('RATE', '+6%')
os.makedirs(D + '/audio', exist_ok=True)
lines = [l.split('|', 1) for l in open(D + '/script.txt', encoding='utf-8').read().strip().split('\n') if '|' in l]
segs = json.load(open(D + '/segments.json')) if os.path.exists(D + '/segments.json') else {}
async def one(i, text):
    for attempt in range(10):
        try:
            c = edge_tts.Communicate(text, VOICE, rate=RATE, proxy=os.environ.get('HTTPS_PROXY'), boundary='WordBoundary')
            words, audio = [], bytearray()
            async for ch in c.stream():
                if ch['type'] == 'audio': audio += ch['data']
                elif ch['type'] == 'WordBoundary':
                    words.append({'w': ch['text'], 's': ch['offset'] / 1e7, 'e': (ch['offset'] + ch['duration']) / 1e7})
            if not audio: raise RuntimeError('no audio')
            p = f'{D}/audio/{i}.mp3'; open(p, 'wb').write(audio)
            dur = float(subprocess.check_output(['ffprobe', '-v', 'quiet', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))
            # captions show the text without the pronunciation marks; the voice reads it with them
            return {'text': re.sub('[\u064B-\u0652]', '', text), 'src': text, 'voice': VOICE, 'dur': dur, 'words': words}
        except Exception as e:
            print('retry', i, attempt, str(e)[:80]); await asyncio.sleep(2 + attempt * 2)
    raise SystemExit('TTS failed for ' + i)
async def main():
    for i, t in lines:
        t = t.strip()
        if segs.get(i, {}).get('src') == t and segs[i].get('voice') == VOICE and os.path.exists(f'{D}/audio/{i}.mp3'): continue  # unchanged line: keep
        segs[i] = await one(i, t); print(i, round(segs[i]['dur'], 2), len(segs[i]['words']), 'words')
        json.dump(segs, open(D + '/segments.json', 'w'), ensure_ascii=False, indent=1)
    json.dump({i: segs[i] for i, _ in lines}, open(D + '/segments.json', 'w'), ensure_ascii=False, indent=1)
asyncio.run(main())
