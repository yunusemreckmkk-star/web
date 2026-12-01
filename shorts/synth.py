"""Telifsiz fon müziği sentezleyici (yalnızca numpy).

Her video için ayrı bir atmosfer üretir: yağmurlu piyano, nostaljik arpej,
Hicaz makamında ud benzeri tını ve müzik kutusu.
"""
import re
import wave

import numpy as np

SR = 44100
_NOTE = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5,
         "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}


def hz(name):
    """'A4' -> 440.0"""
    m = re.fullmatch(r"([A-G][#b]?)(-?\d)", name)
    midi = 12 * (int(m.group(2)) + 1) + _NOTE[m.group(1)]
    return 440.0 * 2.0 ** ((midi - 69) / 12.0)


# --------------------------------------------------------------- DSP yardımcıları
def fft_filter(x, lo=None, hi=None, order=2):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    g = np.ones_like(f)
    if hi:
        g /= np.sqrt(1 + (f / hi) ** (2 * order))
    if lo:
        g /= np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** (2 * order))
    return np.fft.irfft(X * g, n=len(x))


def fftconv(a, b):
    n = len(a) + len(b) - 1
    N = 1 << (n - 1).bit_length()
    return np.fft.irfft(np.fft.rfft(a, N) * np.fft.rfft(b, N), N)[:n]


def reverb_ir(seconds, seed, damp=5000):
    rng = np.random.default_rng(seed)
    L = int(SR * seconds)
    t = np.arange(L) / SR
    ir = rng.standard_normal(L) * np.exp(-t * 6.9 / seconds)
    ir = fft_filter(ir, hi=damp, order=1)
    ir[: int(0.004 * SR)] *= np.linspace(0, 1, int(0.004 * SR))
    ir = np.concatenate([np.zeros(int(0.025 * SR)), ir])
    return ir / np.sqrt(np.sum(ir ** 2))


def stereo_reverb(x, seconds=3.0, wet=0.4, damp=5000):
    out = []
    for seed in (11, 23):
        y = fftconv(x, reverb_ir(seconds, seed, damp))[: len(x)]
        y *= (np.std(x) + 1e-9) / (np.std(y) + 1e-9)
        out.append((1 - wet) * x + wet * y)
    return np.stack(out, axis=1)


def smooth_noise(n, rate_hz, rng):
    """Yavaş değişen (0..1) rastgele eğri."""
    k = max(2, int(n / SR * rate_hz) + 2)
    pts = rng.random(k)
    return np.interp(np.linspace(0, k - 1, n), np.arange(k), pts)


# --------------------------------------------------------------- enstrümanlar
def felt_piano(freq, dur, vel=0.5, rng=None):
    rng = rng or np.random.default_rng()
    N = int(SR * dur)
    t = np.arange(N) / SR
    out = np.zeros(N)
    for k in range(1, 11):
        fk = freq * k * (1 + 0.00025 * k * k)
        if fk > 11000:
            break
        a = np.exp(-0.8 * (k - 1))
        d = (0.7 + 0.5 * k) * (freq / 260) ** 0.35
        out += a * np.sin(2 * np.pi * fk * t + rng.random() * 0.2) * np.exp(-d * t)
    out *= np.minimum(1, t / 0.008)
    thump = rng.standard_normal(N) * np.exp(-t * 80) * 0.05
    out += fft_filter(thump, hi=900)
    r = min(N, int(0.3 * SR))
    out[-r:] *= np.linspace(1, 0, r) ** 2
    return out * vel


def music_box(freq, dur, vel=0.4, rng=None):
    N = int(SR * dur)
    t = np.arange(N) / SR
    partials = [(1.0, 1.0, 2.2), (2.0, 0.25, 4.0), (3.0, 0.08, 6.0), (5.4, 0.12, 9.0), (8.9, 0.04, 14.0)]
    out = sum(a * np.sin(2 * np.pi * freq * m * t) * np.exp(-d * t) for m, a, d in partials)
    out *= np.minimum(1, t / 0.002)
    r = min(N, int(0.2 * SR))
    out[-r:] *= np.linspace(1, 0, r)
    return out * vel


def pluck(freq, dur, vel=0.5, rng=None, bright=0.55, decay=0.9965):
    """Karplus-Strong: ud/saz benzeri telli tını."""
    rng = rng or np.random.default_rng()
    N = int(SR * dur)
    P = max(2, int(round(SR / freq)))
    buf = rng.uniform(-1, 1, P)
    for _ in range(int((1 - bright) * 6)):
        buf = 0.5 * (buf + np.roll(buf, 1))
    out = np.zeros(N + P + 1)
    out[1:P + 1] = buf
    i = P + 1
    while i < len(out):
        end = min(i + P, len(out))
        out[i:end] = decay * 0.5 * (out[i - P:end - P] + out[i - P - 1:end - P - 1])
        i = end
    y = out[P + 1:]
    y = fft_filter(y, hi=freq * 5, order=2)
    r = min(N, int(0.15 * SR))
    y[-r:] *= np.linspace(1, 0, r)
    return y / (np.max(np.abs(y)) + 1e-9) * vel


def pad(freqs, dur, amp=0.05, attack=2.0, release=2.0, bright=0.35, rng=None):
    rng = rng or np.random.default_rng()
    N = int(SR * dur)
    t = np.arange(N) / SR
    out = np.zeros(N)
    for f in freqs:
        for det in (-0.0035, 0.0, 0.0035):
            ph = rng.uniform(0, 2 * np.pi)
            w = 2 * np.pi * f * (1 + det) * t + ph
            out += np.sin(w) + bright * 0.5 * np.sin(2 * w) + bright * 0.18 * np.sin(3 * w)
    env = np.ones(N)
    a, r = int(attack * SR), int(release * SR)
    env[:a] = np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    env[-r:] *= np.cos(np.linspace(0, np.pi / 2, r)) ** 2
    lfo = 1 + 0.12 * np.sin(2 * np.pi * 0.17 * t + rng.random() * 6)
    return out * env * lfo * amp / max(1, len(freqs))


def rain_noise(dur, amp=0.12, rng=None):
    rng = rng or np.random.default_rng(5)
    N = int(SR * dur)
    x = fft_filter(rng.standard_normal(N), lo=400, hi=4500, order=2)
    x /= np.std(x)
    x *= 0.75 + 0.35 * smooth_noise(N, 0.4, rng)
    # tek tük damla/şıpırtı
    t = np.arange(int(0.03 * SR)) / SR
    for pos in rng.integers(0, N - len(t), int(dur * 9)):
        f = rng.uniform(1800, 4500)
        x[pos:pos + len(t)] += rng.uniform(0.6, 2.2) * np.sin(2 * np.pi * f * t) * np.exp(-t * 160)
    return x * amp


def bass_drone(freqs, dur, amp=0.06):
    N = int(SR * dur)
    t = np.arange(N) / SR
    out = sum(np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t) for f in freqs)
    lfo = 0.85 + 0.15 * np.sin(2 * np.pi * 0.11 * t)
    return out * lfo * amp


# --------------------------------------------------------------- yardımcılar
class Score:
    def __init__(self, dur, seed=1):
        self.dur = dur
        self.buf = np.zeros(int(SR * (dur + 4)))
        self.rng = np.random.default_rng(seed)

    def add(self, t, sig, gain=1.0):
        i = int(t * SR)
        if i >= len(self.buf):
            return
        sig = sig[: len(self.buf) - i]
        self.buf[i:i + len(sig)] += sig * gain

    def note(self, t, inst, name, dur, vel, **kw):
        self.add(t, inst(hz(name), dur, vel, rng=self.rng, **kw))


def finish(mono, dur, extra_stereo=None, reverb_s=3.0, wet=0.4, damp=5000, peak=0.8):
    st = stereo_reverb(mono, reverb_s, wet, damp)
    if extra_stereo is not None:
        n = min(len(st), len(extra_stereo))
        st[:n] += extra_stereo[:n]
    st = st[: int(SR * dur)]
    fi, fo = int(0.8 * SR), int(1.8 * SR)
    st[:fi] *= np.linspace(0, 1, fi)[:, None]
    st[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.5
    st *= peak / (np.max(np.abs(st)) + 1e-9)
    return st


def write_wav(path, st):
    data = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())


# --------------------------------------------------------------- parçalar
def track_rain(dur):
    """La minör, yavaş, yağmur sesli piyano."""
    s = Score(dur, seed=3)
    beat = 60 / 62
    bar = 4 * beat
    chords = [  # (bas, pad akoru, melodi)
        ("A2", ["A3", "C4", "E4", "B4"], [(0, "E5", .32), (1.5, "D5", .2), (2, "C5", .26), (3, "B4", .2)]),
        ("F2", ["F3", "A3", "C4", "E4"], [(0, "A4", .3), (2, "C5", .24), (3, "E5", .2)]),
        ("C3", ["C4", "E4", "G4", "D5"], [(0, "G4", .28), (1, "E5", .2), (2, "D5", .22), (3.5, "C5", .18)]),
        ("G2", ["G3", "B3", "D4", "A4"], [(0, "B4", .26), (2, "D5", .22), (3, "G4", .18)]),
    ]
    t, i = 0.3, 0
    while t < dur:
        bass, chord, mel = chords[i % 4]
        s.note(t, felt_piano, bass, bar + 1.5, 0.32)
        s.note(t + 2 * beat, felt_piano, bass.replace("2", "3"), bar, 0.16)
        s.add(t, pad([hz(n) for n in chord], bar + 2.5, amp=0.05, attack=1.5, release=2.2))
        if i >= 1:  # ilk ölçü sadece akor
            for off, name, v in mel:
                up = i >= 4 and off == 0
                s.note(t + off * beat, felt_piano, name.replace("4", "5") if up else name, 3.5, v)
        t += bar
        i += 1
    return finish(s.buf, dur, extra_stereo=np.stack([rain_noise(dur + 4, 0.032, np.random.default_rng(1)),
                                                      rain_noise(dur + 4, 0.032, np.random.default_rng(2))], 1),
                  reverb_s=3.5, wet=0.45)


def track_paper(dur):
    """Do majör, nostaljik kırık akorlar."""
    s = Score(dur, seed=4)
    beat = 60 / 74
    prog = [["F2", "C4", "E4", "A4"], ["E2", "B3", "D4", "G4"], ["D2", "A3", "C4", "F4"], ["C2", "G3", "C4", "E4"]]
    tops = ["C5", "B4", "A4", "G4"]
    t, i = 0.2, 0
    while t < dur:
        ch = prog[i % 4]
        s.note(t, felt_piano, ch[0], 5, 0.30)
        pattern = [ch[1], ch[2], ch[3], tops[i % 4], ch[3], ch[2], ch[1], ch[2]]
        for k, name in enumerate(pattern):
            s.note(t + k * beat / 2, felt_piano, name, 2.5, 0.17 if k % 2 else 0.22)
        if i % 2 == 1:
            s.note(t + 2 * beat, felt_piano, tops[(i + 1) % 4].replace("4", "5"), 3, 0.18)
        t += 4 * beat
        i += 1
    return finish(s.buf, dur, reverb_s=2.8, wet=0.38)


def track_hicaz(dur):
    """Re Hicaz: dem sesi üzerinde ud benzeri ezgi."""
    s = Score(dur, seed=6)
    b = 0.62
    phrase = [("A3", 2), ("G3", 1), ("F#3", 1), ("Eb3", 2), ("D3", 4),
              ("D3", 1), ("Eb3", 1), ("F#3", 1), ("G3", 1), ("A3", 4),
              ("Bb3", 1), ("A3", 1), ("G3", 1), ("F#3", 2), ("G3", 1), ("F#3", 1), ("Eb3", 1), ("D3", 5)]
    s.add(0, bass_drone([hz("D2"), hz("A2")], dur + 3, amp=0.035))
    s.add(0, pad([hz("D3"), hz("A3"), hz("D4")], dur + 3, amp=0.05, attack=3, release=3, bright=0.2))
    t = 1.2
    while t < dur - 1:
        for name, beats in phrase:
            if t > dur - 1:
                break
            s.note(t, pluck, name, beats * b + 1.2, 0.30)
            if beats >= 2:  # tremolo yerine hafif tekrar
                s.note(t + b, pluck, name, beats * b, 0.12)
            t += beats * b
        t += 2 * b
    return finish(s.buf, dur, reverb_s=3.2, wet=0.42, damp=4000)


def track_musicbox(dur):
    """Fa majör, rüya gibi müzik kutusu."""
    s = Score(dur, seed=8)
    beat = 60 / 68
    prog = [(["F3", "A3", "C4", "E4", "G4"], ["F5", "A5", "C6", "E6", "G5", "C6", "A5", "E5"]),
            (["D3", "F3", "A3", "C4", "E4"], ["D5", "F5", "A5", "C6", "E6", "A5", "F5", "C5"]),
            (["Bb2", "D3", "F3", "A3", "C4"], ["Bb4", "D5", "F5", "A5", "C6", "A5", "F5", "D5"]),
            (["C3", "F3", "G3", "Bb3", "D4"], ["C5", "F5", "G5", "Bb5", "D6", "Bb5", "G5", "E5"])]
    t, i = 0.2, 0
    while t < dur:
        chord, arp = prog[i % 4]
        s.add(t, pad([hz(n) for n in chord], 4 * beat + 3, amp=0.06, attack=1.8, release=2.5, bright=0.25))
        s.note(t, felt_piano, chord[0], 5, 0.18)
        for k, name in enumerate(arp):
            s.note(t + k * beat / 2, music_box, name, 2.2, 0.16 if k % 2 else 0.2)
        t += 4 * beat
        i += 1
    return finish(s.buf, dur, reverb_s=4.0, wet=0.5)


TRACKS = {"rain": track_rain, "paper": track_paper, "hicaz": track_hicaz, "musicbox": track_musicbox}
