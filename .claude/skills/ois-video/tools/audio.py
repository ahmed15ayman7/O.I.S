# usage: python3 audio.py <project>  -> <project>/out/mix.wav (voice + UI sounds from the plan + a ducked music bed)
import json, subprocess, sys, wave
import numpy as np
D = sys.argv[1]; SR = 48000
plan = json.load(open(D + '/out_plan.json')); dur = plan['dur'] + .5
N = int(dur * SR); voice = np.zeros(N); sfx = np.zeros(N)
rng = np.random.default_rng(7)

def load(p):
    raw = subprocess.check_output(['ffmpeg', '-v', 'quiet', '-i', p, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'])
    return np.frombuffer(raw, np.int16).astype(np.float64) / 32768

def put(buf, t, x, g=1.0):
    i = int(t * SR); x = x[:max(0, N - i)]; buf[i:i + len(x)] += x * g

for s in plan['scenes']:
    if s['voice'] is not None:
        put(voice, s['voice'], load(f"{D}/audio/{s['id']}.mp3"))

def env(n, a, d):  # attack/decay envelope in seconds
    t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)
def lp(x, k):  # crude low-pass: moving average of k samples
    c = np.cumsum(np.concatenate([np.zeros(k // 2 + 1), x, np.zeros(k)]))  # O(N) moving average, same as np.convolve 'same'
    return (c[k:] - c[:-k])[:len(x)] / k
def tone(f, n): return np.sin(2 * np.pi * f * np.arange(n) / SR)

def snd(k):
    if k == 'click':
        n = int(.05 * SR); return (tone(2300, n) * .35 + lp(rng.standard_normal(n), 6) * .5) * env(n, .001, .008) * .5
    if k == 'tick':
        n = int(.03 * SR); return lp(rng.standard_normal(n), 3) * env(n, .0005, .005) * .25
    if k == 'pop':
        n = int(.12 * SR); f = np.linspace(500, 900, n); return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .003, .04) * .35
    if k == 'whoosh':
        n = int(.55 * SR); x = rng.standard_normal(n); t = np.arange(n) / n
        lo = lp(x, 40) * np.sin(np.pi * t) ** 2; hi = (x - lp(x, 8)) * np.sin(np.pi * t) ** 3 * .25
        return (lo * 1.4 + hi) * .22
    if k == 'impact':
        n = int(.9 * SR); f = np.linspace(110, 45, n)
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .25) + lp(rng.standard_normal(n), 30) * env(n, .001, .06) * .6) * .5
    if k == 'shimmer':
        out = np.zeros(int(1.6 * SR))
        for j, f in enumerate([1318.5, 1568, 1975.5, 2637]):
            n = int(1.2 * SR); x = tone(f, n) * env(n, .005, .35) * .08; i = int(j * .09 * SR); out[i:i + n] += x
        return out
    if k == 'chime':
        n = int(.9 * SR); return (tone(880, n) + .6 * tone(1320, n)) * env(n, .004, .25) * .12
    return np.zeros(1)

for c in plan['cues']:
    put(sfx, c['t'], snd(c['k']), c.get('v', 1))

# music bed: slow pad on Am–F–C–G, soft harmonics, low-passed
chords = [[220, 261.63, 329.63], [174.61, 220, 261.63], [196, 261.63, 329.63], [196, 246.94, 293.66]]
bar = 4.0; music = np.zeros(N); n = int(bar * SR); t = np.arange(n) / SR
fade = np.minimum(1, np.minimum(t / 1.2, (bar - t) / 1.2))
for b in range(int(dur / bar) + 1):
    seg = np.zeros(n)
    for f in chords[b % 4]:
        for h, g in ((1, 1), (2, .25), (.5, .5)):
            seg += np.sin(2 * np.pi * f * h * t + b) * g
    i = int(b * bar * SR); m = min(n, N - i)
    if m > 0: music[i:i + m] += (seg * fade)[:m]
music = lp(music, 24); music /= np.abs(music).max() + 1e-9
# duck under the voice
ve = lp(np.abs(voice), int(.25 * SR)); duck = 1 - .6 * np.clip(ve / (ve.max() * .25 + 1e-9), 0, 1)
gm = 10 ** (-24 / 20)
fadeio = np.minimum(1, np.minimum(np.arange(N) / (2 * SR), (N - np.arange(N)) / (2.5 * SR)))
mix = voice * .9 + sfx + music * gm * duck * fadeio
mix /= max(1, np.abs(mix).max() / .95)
st = np.stack([mix, mix], 1)
with wave.open(D + '/out/mix.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
print('mix', round(dur, 1), 's,', len(plan['cues']), 'cues')
