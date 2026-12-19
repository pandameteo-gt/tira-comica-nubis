# Mezcla la radionovela: voces de Azure + marimba + ambientes, una pista MP3 por página del libro.
import json, subprocess, numpy as np, os
SR = 24000
R = np.random.default_rng(7)
IN, OUT = '/home/claude/radio/in/voz/', '/home/claude/book2/audio/'
os.makedirs(OUT, exist_ok=True)

def load(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    return x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 0.11          # same loudness for every voice

def env(n, a=0.004, d=None):
    t = np.arange(n) / SR
    e = np.minimum(1, t / a)
    return e * (np.exp(-t / d) if d else 1)

def marimba(f, dur=1.2, amp=0.25):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.sin(2*np.pi*f*t) * np.exp(-t/0.45) + 0.35*np.sin(2*np.pi*f*3.93*t) * np.exp(-t/0.08) + 0.12*np.sin(2*np.pi*f*9.2*t)*np.exp(-t/0.02)
    return (s * env(n, 0.002) * amp).astype(np.float32)

def seq(notes, step):
    out = np.zeros(int((len(notes) * step + 1.4) * SR), np.float32)
    for k, f in enumerate(notes):
        if f is None: continue
        m = marimba(f); i = int(k * step * SR); out[i:i + len(m)] += m
    return out

N = {'G4': 392.0, 'A4': 440.0, 'B4': 493.9, 'C5': 523.3, 'D5': 587.3, 'E5': 659.3, 'G5': 784.0, 'D4': 293.7}
theme = seq([N['G4'], N['B4'], N['D5'], N['G5'], None, N['E5'], N['D5'], N['B4'], N['C5'], N['D5'], N['G4'], N['B4'], N['D5'], N['G5']], 0.17)
stinger = seq([N['D5'], N['B4'], N['G5']], 0.12) * 0.8
outro = seq([N['G5'], N['D5'], N['B4'], N['A4'], N['B4'], N['G4'], None, N['D4'], N['G4']], 0.2)

def lowpass(x, a):
    y = np.empty_like(x); acc = 0.0
    # simple one-pole filter, vectorised with lfilter-like recursion via scipy if available
    from scipy.signal import lfilter
    return lfilter([1 - a], [1, -a], x).astype(np.float32)

def wind(n):
    w = lowpass(R.standard_normal(n).astype(np.float32), 0.985)
    lfo = 0.55 + 0.45 * np.sin(2*np.pi*np.arange(n)/SR*0.17 + R.uniform(0, 6))
    return w / (np.abs(w).max() + 1e-9) * lfo * 0.05

def birds(n):
    out = np.zeros(n, np.float32); t0 = 0.4
    while t0 < n / SR - 0.5:
        f0 = R.uniform(2600, 4200)
        for c in range(R.integers(2, 5)):
            d = R.uniform(0.05, 0.11); m = int(d * SR); t = np.arange(m) / SR
            f = f0 * (1 + 0.35 * np.sin(np.pi * t / d))
            ch = np.sin(2*np.pi*np.cumsum(f)/SR) * np.sin(np.pi*t/d) ** 2 * 0.035
            i = int((t0 + c * d * 1.3) * SR); out[i:i+m] += ch[:max(0, min(m, n - i))]
        t0 += R.uniform(1.2, 3.0)
    return out + wind(n) * 0.35

def room(n):
    r = lowpass(R.standard_normal(n).astype(np.float32), 0.995)
    return r / (np.abs(r).max() + 1e-9) * 0.012

def rain(n):
    r = R.standard_normal(n).astype(np.float32)
    r = r - lowpass(r, 0.9)                     # keep the hiss
    drops = (R.random(n) < 0.0015) * R.uniform(0.2, 1, n)
    return (r * 0.02 + lowpass(drops.astype(np.float32), 0.6) * 0.15).astype(np.float32)

def pad(n):  # gentle marimba roll for the photo pages
    out = np.zeros(n, np.float32); k = 0
    notes = [N['G4'], N['B4'], N['D5'], N['B4']]
    for i in range(0, n, int(0.5 * SR)):
        m = marimba(notes[k % 4], 1.0, 0.06); out[i:i+len(m)] += m[:max(0, min(len(m), n - i))]; k += 1
    return out

AMB = {0: wind, 1: wind, 2: wind, 3: wind, 4: birds, 5: pad, 6: pad, 7: birds, 8: room, 9: room, 10: birds, 11: birds,
       12: birds, 13: room, 14: room, 15: rain, 16: room, 17: room, 18: room, 19: room, 20: room, 21: room, 22: pad, 23: birds}

plan = json.load(open('/home/claude/radio/plan.json'))
for pg in plan:
    i = pg['page']; parts = []
    lead = theme if i == 0 else stinger
    parts.append(('fx', lead))
    for k, sid in enumerate(pg['segs']):
        parts.append(('gap', 0.25 if k == 0 else 0.5))
        parts.append(('v', load(IN + sid + '.mp3')))
    if i == len(plan) - 1:
        parts.append(('gap', 0.4)); parts.append(('fx', outro))
    parts.append(('gap', 0.7))
    # lay out: the lead sting overlaps the first voice a little
    total = sum(len(p[1]) if p[0] != 'gap' else int(p[1] * SR) for p in parts)
    out = np.zeros(total + SR, np.float32); pos = 0
    for kind, p in parts:
        if kind == 'gap': pos += int(p * SR); continue
        out[pos:pos + len(p)] += p
        pos += len(p) if kind == 'v' else int(len(p) * (0.55 if p is lead else 1))
    out = out[:pos + int(0.3 * SR)]
    amb = AMB[i](len(out))
    fade = np.minimum(1, np.minimum(np.arange(len(out)), np.arange(len(out))[::-1]) / (0.8 * SR))
    mix = out + amb * fade
    mix = np.tanh(mix * 1.4) / 1.4                      # soft limit
    pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '56k', OUT + f'p{i:02d}.mp3'], input=pcm)
    print(i, round(len(mix) / SR, 1), 's', flush=True)
