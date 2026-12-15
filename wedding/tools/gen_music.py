#!/usr/bin/env python3
"""Synthesises a royal sitar/tanpura style loop (Raga Yaman feel) -> assets/wedding-music.mp3
Replace the mp3 with any track of the same name (or change CONFIG.music.src)."""
import numpy as np, wave, subprocess, os
SR = 32000
here = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(here, '..', 'assets')
BPM = 72; beat = 60 / BPM
phr = {
 'A': [(7,1),(9,1),(11,2),(12,1),(11,1),(9,1),(7,1),(6,1),(7,1),(4,2),(2,1),(4,1),(0,2)],
 'B': [(4,1),(7,1),(9,1),(11,1),(12,2),(14,1),(12,1),(11,1),(9,1),(7,1),(6,1),(7,3),(4,1)],
 'C': [(12,1),(14,1),(16,2),(14,1),(12,1),(11,1),(9,1),(7,1),(9,1),(11,1),(7,1),(4,2),(0,2)],
}
seq = phr['A'] + phr['B'] + phr['A'] + phr['C']
total = sum(d for _, d in seq) * beat
N = int((total) * SR); TAIL = int(6 * SR)
buf_m = np.zeros(N + TAIL); buf_d = np.zeros(N + TAIL); buf_p = np.zeros(N + TAIL)

def tone(f, dur, decay=2.2, nh=11):
    t = np.arange(int(dur * SR)) / SR; s = np.zeros_like(t)
    for h in range(1, nh):
        s += (1 / h**1.25) * np.exp(-t * (decay + h * .8)) * np.sin(2 * np.pi * f * h * (1 + .0005 * h * h) * t)
    s *= np.minimum(1, t / .004)
    return np.tanh(2.0 * s)

C4 = 261.63
t0 = 0.0
for semi, d in seq:
    f = C4 * 2 ** (semi / 12)
    n = tone(f, 3.2)
    i = int(t0 * SR); buf_m[i:i + len(n)] += n * .55
    t0 += d * beat
# tanpura drone: Pa Sa Sa Sa(low) cycle
strings = [196.0, 261.63, 261.63, 130.81]
k = 0; t = 0.0
while t < total:
    n = tone(strings[k % 4], 5.5, decay=.55, nh=14)
    i = int(t * SR); L = min(len(n), len(buf_d) - i); buf_d[i:i + L] += n[:L] * .22
    t += beat * .85; k += 1
# soft frame drum
for b in range(int(total / beat)):
    i = int(b * beat * SR); tt = np.arange(int(.35 * SR)) / SR
    f = 55 + 90 * np.exp(-tt * 18)
    th = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9) * (.38 if b % 4 == 0 else .2)
    buf_p[i:i + len(th)] += th
    if b % 2 == 1:
        tk = np.random.randn(int(.05 * SR)) * np.exp(-np.arange(int(.05 * SR)) / SR * 90) * .05
        j = i + int(beat * SR * .5); buf_p[j:j + len(tk)] += tk
def wrap(x):
    y = x[:N].copy(); y[:TAIL] += x[N:N + TAIL]; return y
m, d, p = wrap(buf_m), wrap(buf_d), wrap(buf_p)
rev = m.copy()
for dl, g in [(.23, .38), (.41, .28), (.67, .2), (1.1, .12)]:
    rev += g * np.roll(m, int(dl * SR))
mix = rev * .8 + d + p
mix = np.tanh(mix * .9); mix /= np.max(np.abs(mix)); mix *= .8
fade = int(.05 * SR); mix[:fade] *= np.linspace(0, 1, fade); mix[-fade:] *= np.linspace(1, 0, fade)
L = mix; R = np.roll(mix, int(.012 * SR))
st = np.stack([L, R], 1)
wav = os.path.join(here, 'tmp.wav')
with wave.open(wav, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-codec:a', 'libmp3lame', '-b:a', '96k', os.path.join(out, 'wedding-music.mp3')], check=True)
os.remove(wav); print('ok', round(total), 's')
