"""Original music score and sound effects, synthesised from scratch with numpy.

Everything here is generated procedurally, so the soundtrack carries no
third-party copyright (safe for YouTube Content ID).
"""
import numpy as np
from scipy import signal

SR = 48000
NOTE = {'C': 0, 'C#': 1, 'Db': 1, 'D': 2, 'D#': 3, 'Eb': 3, 'E': 4, 'F': 5, 'F#': 6,
        'Gb': 6, 'G': 7, 'G#': 8, 'Ab': 8, 'A': 9, 'A#': 10, 'Bb': 10, 'B': 11}
QUAL = {'': [0, 4, 7], 'm': [0, 3, 7], 'maj7': [0, 4, 7, 11], 'm7': [0, 3, 7, 10],
        '7': [0, 4, 7, 10], 'sus2': [0, 2, 7], 'sus4': [0, 5, 7], 'dim': [0, 3, 6],
        'add9': [0, 4, 7, 14], 'madd9': [0, 3, 7, 14], 'm6': [0, 3, 7, 9]}


def hz(midi):
    return 440.0 * 2.0 ** ((np.asarray(midi, dtype=np.float64) - 69.0) / 12.0)


def parse_chord(name):
    root = name[:2] if len(name) > 1 and name[1] in '#b' else name[:1]
    return NOTE[root], QUAL[name[len(root):]]


def voicing(name, center=62, n=4):
    root, ivs = parse_chord(name)
    pcs = [(root + i) % 12 for i in ivs]
    out = []
    for pc in pcs:
        cands = [pc + 12 * o for o in range(2, 8)]
        out.append(min(cands, key=lambda m: abs(m - center)))
    out = sorted(set(out))
    if len(out) < n:  # double the root an octave up
        out.append(min([root + 12 * o for o in range(3, 8)], key=lambda m: abs(m - center - 7)))
    return sorted(out)


def bass_note(name, octave=2):
    root, _ = parse_chord(name)
    return root + 12 * (octave + 1)


def env_adsr(n, a, r, sustain=1.0):
    e = np.full(n, sustain, dtype=np.float32)
    na, nr = int(a * SR), int(r * SR)
    na = min(na, n)
    if na > 0:
        e[:na] = np.linspace(0, sustain, na) ** 1.5
    if nr > 0 and nr < n:
        e[-nr:] *= np.linspace(1, 0, nr) ** 1.3
    return e


def lowpass(x, fc, order=2):
    b, a = signal.butter(order, min(fc, SR * 0.45) / (SR / 2), 'low')
    return signal.lfilter(b, a, x, axis=0).astype(np.float32)


def highpass(x, fc, order=2):
    b, a = signal.butter(order, fc / (SR / 2), 'high')
    return signal.lfilter(b, a, x, axis=0).astype(np.float32)


def bandpass(x, lo, hi, order=2):
    b, a = signal.butter(order, [lo / (SR / 2), min(hi, SR * 0.45) / (SR / 2)], 'band')
    return signal.lfilter(b, a, x, axis=0).astype(np.float32)


def peak(x, f, q, gain=1.0):
    b, a = signal.iirpeak(f / (SR / 2), q)
    return (signal.lfilter(b, a, x, axis=0) * gain).astype(np.float32)


def stereo(x, pan=0.0):
    l = np.cos((pan + 1) * np.pi / 4)
    r = np.sin((pan + 1) * np.pi / 4)
    return np.stack([x * l * 1.414, x * r * 1.414], axis=1).astype(np.float32)


def add(buf, x, start):
    s = int(start * SR)
    if s >= len(buf):
        return
    if s < 0:
        x = x[-s:]
        s = 0
    e = min(len(buf), s + len(x))
    buf[s:e] += x[:e - s]


# ------------------------------------------------------------------ reverb
_IR = {}


def reverb_ir(rt=2.8, seed=1):
    key = (rt, seed)
    if key not in _IR:
        rng = np.random.default_rng(seed)
        n = int(rt * SR)
        t = np.arange(n) / SR
        irs = []
        for ch in range(2):
            noise = rng.standard_normal(n).astype(np.float32)
            dec = np.exp(-6.9 * t / rt).astype(np.float32)
            ir = noise * dec
            # darker tail: blend a low-passed copy in progressively
            dark = lowpass(ir, 2500)
            mix = np.clip(t / rt * 1.6, 0, 1)
            ir = ir * (1 - mix) + dark * mix
            pre = int(0.022 * SR)
            ir = np.concatenate([np.zeros(pre, np.float32), ir])
            irs.append(ir / np.sqrt(np.sum(ir ** 2)))
        _IR[key] = irs
    return _IR[key]


def reverb(x, rt=2.8, wet=0.3, seed=1):
    irs = reverb_ir(rt, seed)
    if x.ndim == 1:
        x = stereo(x)
    out = np.zeros((len(x) + len(irs[0]) - 1, 2), np.float32)
    for ch in range(2):
        out[:, ch] = signal.fftconvolve(x[:, ch], irs[ch])
    out[:len(x)] = out[:len(x)] * wet
    out[len(x):] *= wet
    out[:len(x)] += x * (1 - wet * 0.5)
    return out


# ------------------------------------------------------------------ instruments
def saw(freq, n, phase=0.0, vib_rate=4.6, vib_cents=3.0, rng=None):
    t = np.arange(n) / SR
    vib = 2 ** (vib_cents / 1200 * np.sin(2 * np.pi * vib_rate * t + (rng.random() * 6 if rng is not None else 0)))
    ph = np.cumsum(freq * vib / SR) + phase
    return (2 * (ph % 1.0) - 1).astype(np.float32)


def pad(chord, dur, bright=1400, amp=0.12, rng=None, attack=1.4, release=1.8):
    rng = rng or np.random.default_rng(0)
    n = int((dur + release) * SR)
    out = np.zeros((n, 2), np.float32)
    detunes = [-11, -4, 0, 5, 12]
    for m in chord:
        f0 = hz(m)
        for ch in range(2):
            acc = np.zeros(n, np.float32)
            for d in detunes:
                acc += saw(f0 * 2 ** ((d + rng.normal(0, 1.5)) / 1200), n, rng.random(), rng=rng)
            out[:, ch] += acc / len(detunes)
    out = lowpass(out, bright, 2)
    out = lowpass(out, bright * 1.5, 1)
    e = env_adsr(n, attack, release)
    return out * e[:, None] * amp


_PIANO = {}


def piano_note(m, vel=0.7, dur=4.0):
    key = (int(m), round(vel, 1), round(min(dur, 6.0), 1))
    if key in _PIANO:
        return _PIANO[key]
    f0 = float(hz(m))
    n = int((dur + 1.2) * SR)
    t = np.arange(n) / SR
    B = 0.00025
    x = np.zeros(n, np.float32)
    t2 = 2.8 * (261.6 / f0) ** 0.55
    for k in range(1, 13):
        fk = k * f0 * np.sqrt(1 + B * k * k)
        if fk > SR * 0.45:
            break
        ak = (1.0 / k ** 1.1) * np.exp(-k * f0 / (2600 + 4000 * vel))
        tau1 = 0.35 / (1 + 0.3 * k)
        tau2 = t2 / (1 + 0.25 * (k - 1))
        e = 0.55 * np.exp(-t / tau1) + 0.45 * np.exp(-t / tau2)
        x += (ak * e * (np.sin(2 * np.pi * fk * t) + 0.6 * np.sin(2 * np.pi * fk * 1.0007 * t + 1.3))).astype(np.float32)
    ham = np.random.default_rng(int(m)).standard_normal(int(0.03 * SR)).astype(np.float32)
    ham = lowpass(ham * np.exp(-np.arange(len(ham)) / (0.004 * SR)), 2200) * 0.15
    x[:len(ham)] += ham
    rel = np.ones(n, np.float32)
    nr = int(0.35 * SR)
    s = int(dur * SR)
    if s + nr < n:
        rel[s:s + nr] = np.linspace(1, 0, nr)
        rel[s + nr:] = 0
    x *= rel
    x *= vel * 0.22
    _PIANO[key] = x
    return x


def choir(chord, dur, amp=0.07, vowel='a', rng=None, attack=2.0, release=2.2):
    rng = rng or np.random.default_rng(3)
    forms = {'a': [(750, 7, 1.0), (1150, 9, 0.55), (2800, 14, 0.18)],
             'o': [(470, 6, 1.0), (850, 8, 0.45), (2700, 14, 0.12)],
             'u': [(350, 6, 1.0), (700, 8, 0.25), (2600, 14, 0.08)]}[vowel]
    n = int((dur + release) * SR)
    out = np.zeros((n, 2), np.float32)
    for m in chord:
        for ch in range(2):
            src = np.zeros(n, np.float32)
            for v in range(3):
                f = hz(m) * 2 ** (rng.normal(0, 6) / 1200)
                src += saw(f, n, rng.random(), vib_rate=5.2 + rng.random(), vib_cents=14, rng=rng)
            src = lowpass(src, 4000)
            y = np.zeros(n, np.float32)
            for f, q, g in forms:
                y += peak(src, f, q, g)
            out[:, ch] += y
    e = env_adsr(n, attack, release)
    return out * e[:, None] * amp


def drone(m, dur, amp=0.12):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = float(hz(m))
    x = (np.sin(2 * np.pi * f * t) + 0.45 * np.sin(2 * np.pi * 2 * f * t + 0.7)
         + 0.2 * np.sin(2 * np.pi * 3.01 * f * t))
    x *= 0.8 + 0.2 * np.sin(2 * np.pi * 0.07 * t)
    x = x.astype(np.float32) * env_adsr(n, 2.5, 3.0) * amp
    return stereo(x)


def string_line(notes, total, amp=0.1, bright=2600, rng=None):
    """Solo cello/viola-like line. notes = [(midi, start, dur), ...]"""
    rng = rng or np.random.default_rng(5)
    n = int(total * SR)
    out = np.zeros(n, np.float32)
    for m, st, du in notes:
        nn = int((du + 0.5) * SR)
        t = np.arange(nn) / SR
        vib_depth = np.clip((t - 0.35) / 0.6, 0, 1) * 13
        vib = 2 ** (vib_depth / 1200 * np.sin(2 * np.pi * 5.1 * t))
        ph = np.cumsum(hz(m) * vib / SR)
        x = (2 * (ph % 1) - 1).astype(np.float32)
        x += 0.5 * (2 * ((ph * 1.003) % 1) - 1).astype(np.float32)
        x = lowpass(x, bright)
        x = peak(x, 420, 2.5, 0.8) + peak(x, 1300, 3, 0.4) + x * 0.4
        e = env_adsr(nn, 0.28, 0.45)
        add(out, x * e, st)
    return stereo(out * amp, -0.15)


def timpani(m, amp=0.5):
    n = int(2.2 * SR)
    t = np.arange(n) / SR
    f = hz(m) * (1 + 0.04 * np.exp(-t / 0.08))
    ph = np.cumsum(f / SR)
    x = np.sin(2 * np.pi * ph) * np.exp(-t / 0.7) + 0.4 * np.sin(2 * np.pi * ph * 1.5) * np.exp(-t / 0.4)
    nz = np.random.default_rng(7).standard_normal(n) * np.exp(-t / 0.02) * 0.3
    x = x + lowpass(nz.astype(np.float32), 800)
    return stereo((x * amp).astype(np.float32))


def celesta(m, vel=0.5):
    n = int(2.5 * SR)
    t = np.arange(n) / SR
    f = float(hz(m))
    x = (np.sin(2 * np.pi * f * t) * np.exp(-t / 0.9) + 0.25 * np.sin(2 * np.pi * 4.0 * f * t) * np.exp(-t / 0.15)
         + 0.1 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t / 0.4))
    return (x * vel * 0.18).astype(np.float32)


def bell(m=50, amp=0.5, dur=7.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = float(hz(m))
    ratios = [(0.5, 1.0, 4.5), (1.0, 0.8, 3.0), (1.19, 0.6, 2.2), (1.5, 0.45, 1.8), (2.0, 0.5, 1.5),
              (2.52, 0.3, 1.0), (3.0, 0.25, 0.8), (4.17, 0.15, 0.5), (5.43, 0.08, 0.3)]
    x = np.zeros(n)
    for r, a, tau in ratios:
        x += a * np.sin(2 * np.pi * f * r * t + r) * np.exp(-t / tau)
    x += np.random.default_rng(2).standard_normal(n) * np.exp(-t / 0.01) * 0.2
    return stereo((x * amp * 0.25).astype(np.float32))


# ------------------------------------------------------------------ melody helper
def gen_melody(chords, chord_dur, rng, lo=67, hi=81, density=0.6, scale=None):
    """A gentle, mostly stepwise melody that lands on chord tones."""
    notes = []
    prev = (lo + hi) // 2
    for ci, ch in enumerate(chords):
        root, ivs = parse_chord(ch)
        tones = [(root + i) % 12 for i in ivs]
        t0 = ci * chord_dur
        beats = [0.0, 0.5, 0.75] if rng.random() < density else [0.0, 0.5]
        if rng.random() < 0.3:
            beats = [0.0]
        for bi, b in enumerate(beats):
            cands = [m for m in range(lo, hi + 1) if (m % 12) in tones or (bi > 0 and scale and (m % 12) in scale)]
            cands.sort(key=lambda m: abs(m - prev) + rng.random() * 3)
            m = cands[0] if abs(cands[0] - prev) > 0 or len(cands) == 1 else cands[1]
            nxt = beats[bi + 1] if bi + 1 < len(beats) else 1.0
            notes.append((m, t0 + b * chord_dur, (nxt - b) * chord_dur))
            prev = m
    return notes


# ------------------------------------------------------------------ cues
CUES = {
    # name: progression, chord seconds, style flags
    'tension':   dict(prog=['Dm', 'Dm', 'Bb', 'A'], cd=6.0, pad=0.07, bright=700, drone=38, pulse='heart',
                      cluster=True, piano=None, choir=0.0),
    'reveal':    dict(prog=['Dm', 'Bb', 'F', 'C', 'Dm', 'Bb', 'Gm', 'A'], cd=4.5, pad=0.11, bright=1500, drone=38,
                      piano='sparse', choir=0.05, boom=True),
    'childhood': dict(prog=['Am', 'F', 'C', 'G', 'Am', 'F', 'Dm', 'E'], cd=4.0, pad=0.06, bright=1200,
                      piano='arp', melody=True, choir=0.0),
    'dark':      dict(prog=['Dm', 'Dm', 'Bb', 'Gm', 'Dm', 'A'], cd=5.5, pad=0.08, bright=800, drone=38,
                      piano='low', choir=0.0),
    'rise':      dict(prog=['D', 'A', 'Bm', 'G', 'D', 'A', 'G', 'A'], cd=3.6, pad=0.07, bright=1800,
                      piano='arp', melody=True, choir=0.0),
    'arrest':    dict(prog=['Cm', 'Cm', 'Ab', 'G', 'Cm', 'Fm', 'Ab', 'G'], cd=3.2, pad=0.07, bright=900, drone=36,
                      pulse='ostinato', timp=True, choir=0.0),
    'hope':      dict(prog=['F', 'C', 'Dm', 'Bb', 'F', 'C', 'Bb', 'C'], cd=4.2, pad=0.09, bright=1700,
                      piano='arp', melody=True, choir=0.04),
    'siberia':   dict(prog=['Dm', 'Gm', 'Dm', 'A', 'Dm', 'Bb', 'Gm', 'A'], cd=6.0, pad=0.05, bright=900, drone=38,
                      piano=None, choir=0.10, vowel='o'),
    'gamble':    dict(prog=['Em', 'Em', 'Am', 'B7', 'Em', 'C', 'Am', 'B7'], cd=2.4, pad=0.035, bright=1100,
                      piano='waltz', melody='celesta', choir=0.0),
    'grief':     dict(prog=['Bm', 'G', 'D', 'F#', 'Bm', 'Em', 'G', 'F#'], cd=5.0, pad=0.07, bright=1100,
                      piano='sparse', cello=True, choir=0.0),
    'deadline':  dict(prog=['Am', 'Am', 'F', 'E', 'Am', 'Dm', 'F', 'E'], cd=2.6, pad=0.06, bright=1100, drone=33,
                      pulse='ostinato', tick=True, choir=0.0),
    'love':      dict(prog=['C', 'G', 'Am', 'F', 'C', 'Em', 'F', 'G'], cd=3.8, pad=0.06, bright=1600,
                      piano='arp', melody=True, choir=0.0),
    'exile':     dict(prog=['Gm', 'Eb', 'Bb', 'F', 'Gm', 'Cm', 'D', 'D'], cd=4.0, pad=0.07, bright=1300,
                      piano='arp', choir=0.0),
    'karamazov': dict(prog=['Dm', 'Bb', 'C', 'F', 'Gm', 'Dm', 'Bb', 'A'], cd=5.0, pad=0.08, bright=1300, drone=38,
                      piano='sparse', choir=0.10, vowel='a'),
    'triumph':   dict(prog=['D', 'G', 'A', 'D', 'Bm', 'G', 'A', 'A'], cd=3.6, pad=0.11, bright=2400,
                      piano='chord', choir=0.09, timp=True, melody=True),
    'death':     dict(prog=['Dm', 'Bb', 'Gm', 'A', 'Dm', 'Gm', 'Bb', 'A'], cd=6.0, pad=0.05, bright=800, drone=38,
                      piano='sparse', choir=0.05, vowel='u'),
    'adventure': dict(prog=['D', 'G', 'A', 'D', 'Bm', 'G', 'Em', 'A'], cd=2.4, pad=0.07, bright=2300,
                      piano='chord', pulse='ostinato', timp=True, timp_every=2, melody=True, choir=0.0),
    'festive':   dict(prog=['C', 'F', 'G', 'C', 'Am', 'F', 'D7', 'G'], cd=2.7, pad=0.045, bright=1900,
                      piano='waltz', melody='celesta', choir=0.0),
    # quiet beds for poetry readings
    'gazel':     dict(prog=['Dm', 'Gm', 'A7', 'Dm', 'Bb', 'Gm', 'A7', 'Dm'], cd=4.4, pad=0.06, bright=1150,
                      piano='sparse', cello=True, choir=0.0),
    'yayla':     dict(prog=['Em', 'D', 'C', 'B7', 'Em', 'Am', 'B7', 'Em'], cd=4.8, pad=0.055, bright=1300, drone=40,
                      piano='sparse', choir=0.05, vowel='o'),
    'finale':    dict(prog=['D', 'A', 'Bm', 'G', 'D', 'A', 'G', 'A', 'Bm', 'G', 'D', 'A'], cd=4.4, pad=0.09,
                      bright=2000, piano='arp', melody=True, choir=0.08, build=True, cello=True),
}


def render_cue(name, dur, seed=0):
    c = CUES[name]
    rng = np.random.default_rng(seed + sum(map(ord, name)))
    n = int(dur * SR)
    buf = np.zeros((n + int(4 * SR), 2), np.float32)
    cd = c['cd']
    nchords = int(np.ceil(dur / cd)) + 1
    prog = [c['prog'][i % len(c['prog'])] for i in range(nchords)]
    build = c.get('build')

    def lvl(t):  # dynamic curve for building cues
        if not build:
            return 1.0
        return 0.45 + 0.75 * min(1.0, t / max(dur * 0.85, 1))

    # sustained layers
    for i, ch in enumerate(prog):
        t0 = i * cd
        if t0 > dur:
            break
        g = lvl(t0)
        if c.get('pad'):
            add(buf, pad(voicing(ch, 60), cd + 0.4, c['bright'] * (0.8 + 0.4 * g), c['pad'] * g, rng), t0)
            add(buf, stereo(lowpass(pad([bass_note(ch, 1)], cd + 0.4, 500, c['pad'] * 0.8 * g, rng)[:, 0], 300)), t0)
        if c.get('choir'):
            add(buf, choir(voicing(ch, 55, 3), cd + 0.6, c['choir'] * g, c.get('vowel', 'a'), rng), t0)
        if c.get('timp') and i % c.get('timp_every', 4) == 0:
            add(buf, timpani(bass_note(ch, 1), 0.35 * g), t0)
        p = c.get('piano')
        if p == 'arp':
            notes = voicing(ch, 64)
            pat = [notes[0] - 12, notes[0], notes[1], notes[2], notes[1] + 12 if len(notes) > 1 else notes[0], notes[2]]
            step = cd / len(pat)
            for k, m in enumerate(pat):
                add(buf, stereo(piano_note(m, 0.35 + 0.25 * g * (k == 0) + rng.normal(0, 0.03), step * 2.5), 0.1), t0 + k * step)
        elif p == 'sparse':
            for k in range(2):
                m = voicing(ch, 66)[rng.integers(0, 3)]
                add(buf, stereo(piano_note(m, 0.38, cd), rng.uniform(-0.3, 0.3)), t0 + k * cd / 2 + rng.uniform(0, 0.2))
        elif p == 'low':
            add(buf, stereo(piano_note(bass_note(ch, 2), 0.5, cd), -0.2), t0)
            if rng.random() < 0.5:
                add(buf, stereo(piano_note(voicing(ch, 62)[1], 0.3, cd * 0.6), 0.2), t0 + cd * 0.5)
        elif p == 'chord':
            for m in voicing(ch, 62):
                add(buf, stereo(piano_note(m, 0.45 * g, cd)), t0)
            add(buf, stereo(piano_note(bass_note(ch, 2), 0.5 * g, cd)), t0)
        elif p == 'waltz':
            beat = cd / 3
            add(buf, stereo(piano_note(bass_note(ch, 2), 0.45, beat * 1.5), -0.2), t0)
            for b in (1, 2):
                for m in voicing(ch, 60)[:3]:
                    add(buf, stereo(piano_note(m, 0.22, beat * 0.6), 0.15), t0 + b * beat)
        pulse = c.get('pulse')
        if pulse == 'ostinato':
            step = cd / 8
            for k in range(8):
                m = bass_note(ch, 2) + (12 if k % 4 == 2 else 0)
                x = pad([m], step * 0.55, 1200, 0.16 * g, rng, attack=0.01, release=0.08)
                add(buf, x, t0 + k * step)
        if c.get('tick'):
            for k in range(int(cd / 0.6)):
                add(buf, stereo(tick(k % 2 == 0) * 0.5, 0.3), t0 + k * 0.6)

    if c.get('drone'):
        add(buf, drone(c['drone'], dur + 2, 0.10), 0)
    if c.get('pulse') == 'heart':
        t = 0.8
        while t < dur:
            add(buf, heartbeat_one(0.55 + 0.35 * t / dur), t)
            t += max(0.62, 1.0 - 0.35 * t / dur)
    if c.get('cluster'):
        nn = int(dur * SR)
        tt = np.arange(nn) / SR
        cl = np.zeros(nn, np.float32)
        for m in (69, 70, 74, 75):
            cl += saw(hz(m), nn, rng.random(), vib_rate=6.5, vib_cents=8, rng=rng)
        cl = lowpass(cl, 1800) * (0.004 + 0.03 * (tt / dur) ** 2) * (1 + 0.5 * np.sin(2 * np.pi * 7 * tt))
        add(buf, stereo(cl.astype(np.float32), 0.3), 0)
    if c.get('melody'):
        scale = None
        mel = gen_melody(prog, cd, rng, 69, 84, 0.55)
        for m, st, du in mel:
            if st > dur - 1:
                break
            g = lvl(st)
            if c['melody'] == 'celesta':
                add(buf, stereo(celesta(m + 12, 0.5), 0.25), st)
            else:
                add(buf, stereo(piano_note(m, 0.42 * g + 0.08, du * 1.3), 0.15), st)
    if c.get('cello'):
        mel = gen_melody(prog, cd, np.random.default_rng(seed + 11), 50, 62, 0.2)
        mel = [(m, st, du) for m, st, du in mel if st < dur - 2]
        add(buf, string_line(mel, dur + 3, 0.05, rng=rng), 0)
    if c.get('boom'):
        add(buf, boom(0.9), 0)

    out = reverb(buf, 3.2, 0.32, seed=4)[:n]
    # gentle fades
    fi, fo = int(1.2 * SR), int(2.5 * SR)
    out[:fi] *= np.linspace(0, 1, fi)[:, None]
    out[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return out.astype(np.float32)


# ------------------------------------------------------------------ sound effects
def noise(n, seed=0, color='white'):
    rng = np.random.default_rng(seed)
    x = rng.standard_normal(n).astype(np.float32)
    if color == 'pink':
        b = [0.049922035, -0.095993537, 0.050612699, -0.004408786]
        a = [1, -2.494956002, 2.017265875, -0.522189400]
        x = signal.lfilter(b, a, x).astype(np.float32) * 8
    elif color == 'brown':
        x = np.cumsum(x).astype(np.float32)
        x = highpass(x, 20) * 0.02
    return x


def tick(hi=True):
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    f = 3200 if hi else 2500
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.004) + 0.5 * np.sin(2 * np.pi * f * 1.7 * t) * np.exp(-t / 0.002)
    x += noise(n, 1) * np.exp(-t / 0.002) * 0.4
    return (x * 0.25).astype(np.float32)


def heartbeat_one(amp=0.6):
    n = int(0.6 * SR)
    t = np.arange(n) / SR
    def thump(t0, a):
        tt = np.clip(t - t0, 0, None)
        return a * np.sin(2 * np.pi * (48 + 20 * np.exp(-tt / 0.03)) * tt) * np.exp(-tt / 0.07) * (t >= t0)
    x = thump(0, 1.0) + thump(0.22, 0.7)
    return stereo((x * amp * 0.9).astype(np.float32))


def sfx_wind(dur=20.0, seed=3):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.zeros((n, 2), np.float32)
    for ch in range(2):
        x = noise(n, seed + ch, 'pink')
        lfo = 0.5 + 0.5 * np.sin(2 * np.pi * (0.07 + 0.02 * ch) * t + ch) * np.sin(2 * np.pi * 0.023 * t + 1)
        lo = bandpass(x, 250, 900) * (0.4 + 0.6 * lfo)
        hi = bandpass(x, 900, 2600) * (0.15 + 0.5 * lfo ** 2)
        out[:, ch] = lo + hi * 0.5
    out *= env_adsr(n, 2.5, 3.0)[:, None] * 0.18
    return out


def sfx_drumroll(dur=3.6):
    n = int((dur + 1.0) * SR)
    out = np.zeros(n, np.float32)
    rng = np.random.default_rng(9)
    t = 0.0
    while t < dur:
        g = 0.25 + 0.75 * (t / dur) ** 1.4
        m = int(0.09 * SR)
        tt = np.arange(m) / SR
        hit = noise(m, int(t * 1000)) * np.exp(-tt / 0.035)
        hit = bandpass(hit, 180, 6000) + 0.6 * np.sin(2 * np.pi * 190 * tt) * np.exp(-tt / 0.03)
        add(out, (hit * g * rng.uniform(0.75, 1.0)).astype(np.float32), t)
        t += 1 / 17.0 + rng.normal(0, 0.003)
    # final accent
    m = int(0.5 * SR)
    tt = np.arange(m) / SR
    acc = bandpass(noise(m, 99) * np.exp(-tt / 0.12), 120, 5000) + np.sin(2 * np.pi * 110 * tt) * np.exp(-tt / 0.15)
    add(out, acc.astype(np.float32) * 1.1, dur)
    return reverb(stereo(out * 0.45), 1.8, 0.25, seed=6)[:n]


def sfx_gallop(dur=3.0):
    n = int((dur + 0.5) * SR)
    out = np.zeros(n, np.float32)
    rng = np.random.default_rng(12)
    t = 0.0
    pattern = [0.0, 0.09, 0.18]
    while t < dur:
        g = 0.15 + 0.85 * (t / dur) ** 1.2
        for p in pattern:
            m = int(0.08 * SR)
            tt = np.arange(m) / SR
            h = bandpass(noise(m, rng.integers(1e6)), 90, 1800) * np.exp(-tt / 0.018)
            h += 0.7 * np.sin(2 * np.pi * 85 * tt) * np.exp(-tt / 0.03)
            add(out, (h * g * rng.uniform(0.7, 1)).astype(np.float32), t + p + rng.normal(0, 0.006))
        t += 0.42
    pan = np.linspace(-0.6, 0.2, n)
    st = np.stack([out * np.cos((pan + 1) * np.pi / 4), out * np.sin((pan + 1) * np.pi / 4)], 1) * 1.4
    return reverb(st.astype(np.float32) * 0.6, 1.2, 0.2, seed=8)[:n]


def sfx_knock(times=(0, 0.32, 0.64), amp=0.8):
    n = int(2.0 * SR)
    out = np.zeros(n, np.float32)
    for i, t0 in enumerate(times):
        m = int(0.25 * SR)
        tt = np.arange(m) / SR
        x = bandpass(noise(m, i + 4), 90, 900) * np.exp(-tt / 0.02)
        x += 0.8 * np.sin(2 * np.pi * 140 * tt) * np.exp(-tt / 0.05) + 0.4 * np.sin(2 * np.pi * 310 * tt) * np.exp(-tt / 0.03)
        add(out, x.astype(np.float32), t0)
    return reverb(stereo(out * amp * 0.6), 1.0, 0.3, seed=9)[:n]


def sfx_stamp():
    """A rubber stamp hitting paper: one dull knock over a short low thud."""
    out = boom(0.35)
    add(out, sfx_knock(times=(0,), amp=1.1), 0.0)
    return out


def sfx_chains(dur=3.0):
    n = int((dur + 0.6) * SR)
    out = np.zeros(n, np.float32)
    rng = np.random.default_rng(21)
    t = 0.0
    while t < dur:
        m = int(0.25 * SR)
        tt = np.arange(m) / SR
        x = np.zeros(m)
        base = rng.uniform(1800, 4200)
        for r in (1.0, 1.47, 2.09, 2.81, 3.6):
            x += np.sin(2 * np.pi * base * r * tt + rng.random() * 6) * np.exp(-tt / rng.uniform(0.02, 0.08)) / r
        add(out, (x * rng.uniform(0.2, 0.6)).astype(np.float32), t)
        t += rng.choice([0.05, 0.08, 0.12, 0.35, 0.5])
    return reverb(stereo(out * 0.35, 0.2), 1.0, 0.2, seed=10)[:n]


def sfx_clock(dur=6.0):
    n = int((dur + 0.3) * SR)
    out = np.zeros(n, np.float32)
    for k in range(int(dur)):
        add(out, tick(k % 2 == 0) * 1.4, k * 1.0)
    return reverb(stereo(out * 0.6, 0.1), 0.8, 0.25, seed=11)[:n]


def sfx_roulette(dur=5.0):
    n = int((dur + 0.8) * SR)
    out = np.zeros(n, np.float32)
    rng = np.random.default_rng(31)
    t = 0.0
    spin = 3.6
    while t < spin:
        rate = 14 * (1 - t / spin) ** 1.3 + 2.5
        m = int(0.03 * SR)
        tt = np.arange(m) / SR
        x = bandpass(noise(m, rng.integers(1e6)), 1500, 7000) * np.exp(-tt / 0.006)
        add(out, x.astype(np.float32) * 0.35 * (0.6 + 0.4 * (1 - t / spin)), t)
        t += 1 / rate
    # bounces into a pocket
    for k, dt in enumerate([0.0, 0.18, 0.31, 0.4, 0.46]):
        m = int(0.05 * SR)
        tt = np.arange(m) / SR
        x = np.sin(2 * np.pi * 2600 * tt) * np.exp(-tt / 0.008) + bandpass(noise(m, k), 1000, 6000) * np.exp(-tt / 0.005)
        add(out, x.astype(np.float32) * (0.5 - 0.08 * k), spin + dt)
    return reverb(stereo(out * 0.8, 0.15), 1.0, 0.25, seed=12)[:n]


def sfx_pen(dur=5.0):
    n = int(dur * SR)
    out = np.zeros(n, np.float32)
    rng = np.random.default_rng(41)
    t = 0.0
    while t < dur - 0.3:
        sl = rng.uniform(0.08, 0.35)
        m = int(sl * SR)
        tt = np.arange(m) / SR
        x = bandpass(noise(m, rng.integers(1e6)), 2500, 9000) * np.sin(np.pi * tt / sl) ** 2
        x *= 1 + 0.6 * np.sin(2 * np.pi * rng.uniform(12, 30) * tt)
        add(out, (x * rng.uniform(0.1, 0.25)).astype(np.float32), t)
        t += sl + rng.uniform(0.03, 0.25)
    return stereo(out * 0.6, 0.2)


def sfx_applause(dur=7.0):
    n = int(dur * SR)
    out = np.zeros((n, 2), np.float32)
    rng = np.random.default_rng(51)
    m = int(0.02 * SR)
    tt = np.arange(m) / SR
    claps = [bandpass(noise(m, s), 700, 5000) * np.exp(-tt / 0.004) for s in range(40)]
    density = lambda t: 260 * min(1, t / 1.2) * min(1, (dur - t) / 2.5)
    t = 0.0
    while t < dur:
        d = max(density(t), 5)
        c = claps[rng.integers(0, 40)] * rng.uniform(0.2, 1.0)
        pan = rng.uniform(-0.9, 0.9)
        s = int(t * SR)
        e = min(n, s + m)
        out[s:e, 0] += c[:e - s] * np.cos((pan + 1) * np.pi / 4)
        out[s:e, 1] += c[:e - s] * np.sin((pan + 1) * np.pi / 4)
        t += rng.exponential(1 / d)
    return reverb(out * 0.22, 2.2, 0.35, seed=13)[:n]


def boom(amp=0.8):
    n = int(4.0 * SR)
    t = np.arange(n) / SR
    f = 32 + 50 * np.exp(-t / 0.15)
    x = np.sin(2 * np.pi * np.cumsum(f / SR)) * np.exp(-t / 1.1)
    x += lowpass(noise(n, 61) * np.exp(-t / 0.25), 400) * 0.5
    return reverb(stereo((x * amp * 0.6).astype(np.float32)), 3.0, 0.3, seed=14)[:n]


def whoosh(dur=1.6, amp=0.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = noise(n, 71, 'pink')
    env = np.sin(np.pi * (t / dur) ** 1.6) ** 2
    out = np.zeros(n, np.float32)
    # sweeping band-pass approximated by blending three bands
    bands = [bandpass(x, 200, 600), bandpass(x, 600, 1800), bandpass(x, 1800, 5000)]
    pos = t / dur
    w = [np.clip(1 - abs(pos * 2 - k) , 0, 1) for k in range(3)]
    for b, ww in zip(bands, w):
        out += b * ww
    return stereo((out * env * amp * 0.5).astype(np.float32))


def sfx_chapter():
    n = int(4.5 * SR)
    out = np.zeros((n, 2), np.float32)
    add(out, whoosh(1.4, 0.45), 0.0)
    add(out, boom(0.75), 1.1)
    return out


def sfx_sword():
    n = int(2.2 * SR)
    out = np.zeros(n, np.float32)
    rng = np.random.default_rng(81)
    for t0, g in ((0.0, 0.8), (0.55, 1.0)):
        m = int(0.18 * SR)
        tt = np.arange(m) / SR
        shing = highpass(noise(m, rng.integers(1e6)), 3000) * (tt / 0.18) ** 2 * 0.25
        add(out, shing.astype(np.float32) * g, t0)
        m = int(1.2 * SR)
        tt = np.arange(m) / SR
        x = np.zeros(m)
        for f, a, tau in ((1870, 1.0, 0.45), (2930, 0.7, 0.35), (4410, 0.5, 0.25), (6150, 0.35, 0.18), (8020, 0.2, 0.1)):
            x += a * np.sin(2 * np.pi * f * rng.uniform(0.98, 1.02) * tt) * np.exp(-tt / tau)
        x += bandpass(noise(m, rng.integers(1e6)), 2000, 9000) * np.exp(-tt / 0.01) * 0.8
        add(out, (x * 0.18 * g).astype(np.float32), t0 + 0.17)
    return reverb(stereo(out, 0.1), 1.4, 0.25, seed=16)[:n]


def sfx_waves(dur=14.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.zeros((n, 2), np.float32)
    for ch in range(2):
        x = noise(n, 90 + ch, 'pink')
        swell = (0.35 + 0.65 * np.clip(np.sin(2 * np.pi * t / (6.5 + ch * 0.7) + ch), 0, 1) ** 2)
        lo = lowpass(x, 700) * swell
        hi = bandpass(x, 1200, 6000) * swell ** 3 * 0.35
        out[:, ch] = lo + hi
    return out * env_adsr(n, 2.0, 3.0)[:, None] * 0.22


def sfx_cannon():
    n = int(4.5 * SR)
    out = np.zeros((n, 2), np.float32)
    add(out, boom(1.0), 0.0)
    m = int(0.4 * SR)
    tt = np.arange(m) / SR
    crack = bandpass(noise(m, 5), 300, 5000) * np.exp(-tt / 0.05)
    add(out, stereo(crack.astype(np.float32) * 0.5), 0.0)
    add(out, boom(0.45), 1.6)
    return out


def sfx_fireworks(dur=6.0):
    n = int(dur * SR)
    out = np.zeros(n, np.float32)
    rng = np.random.default_rng(91)
    t = 0.2
    while t < dur - 1.5:
        m = int(0.6 * SR)
        tt = np.arange(m) / SR
        pop = bandpass(noise(m, rng.integers(1e6)), 150, 3000) * np.exp(-tt / 0.06) + \
            np.sin(2 * np.pi * 70 * tt) * np.exp(-tt / 0.1)
        add(out, (pop * rng.uniform(0.4, 0.8)).astype(np.float32), t)
        for k in range(int(rng.integers(20, 50))):  # crackle
            c = int(0.004 * SR)
            add(out, (noise(c, rng.integers(1e6)) * rng.uniform(0.05, 0.2)).astype(np.float32),
                t + 0.15 + rng.exponential(0.35))
        t += rng.uniform(0.6, 1.4)
    return reverb(stereo(out * 0.6), 2.4, 0.35, seed=17)[:n]


def sfx_coin():
    n = int(1.6 * SR)
    out = np.zeros(n, np.float32)
    for k, (t0, g) in enumerate(((0.0, 1.0), (0.21, 0.55), (0.36, 0.3), (0.45, 0.15))):
        m = int(0.6 * SR)
        tt = np.arange(m) / SR
        x = np.zeros(m)
        for f, a, tau in ((4120, 1.0, 0.25), (6330, 0.6, 0.15), (8870, 0.35, 0.08), (2760, 0.3, 0.2)):
            x += a * np.sin(2 * np.pi * f * tt + k) * np.exp(-tt / tau)
        add(out, (x * g * 0.12).astype(np.float32), t0)
    return reverb(stereo(out, 0.1), 0.9, 0.2, seed=18)[:n]


def sfx_train(dur=8.0):
    """Steam train passing: clickety-clack of rail joints over a rumble, with a distant whistle."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.zeros(n, np.float32)
    rum = lowpass(noise(n, 101, 'brown'), 180) * 2.5
    out += rum * (0.5 + 0.5 * np.sin(np.pi * t / dur))
    k = 0.0
    while k < dur:
        for dt in (0.0, 0.11):
            m = int(0.06 * SR)
            tt = np.arange(m) / SR
            c = bandpass(noise(m, int(k * 100) + int(dt * 1000)), 200, 2500) * np.exp(-tt / 0.012) + \
                0.5 * np.sin(2 * np.pi * 120 * tt) * np.exp(-tt / 0.02)
            add(out, (c * 0.5 * (0.4 + 0.6 * np.sin(np.pi * min(k / dur, 1)))).astype(np.float32), k + dt)
        k += 0.62
    m = int(2.2 * SR)
    tt = np.arange(m) / SR
    wh = np.zeros(m)
    for f, a in ((523, 1.0), (659, 0.7), (784, 0.5), (1046, 0.25)):
        wh += a * np.sin(2 * np.pi * f * (1 + 0.01 * np.sin(2 * np.pi * 5 * tt)) * tt)
    wh = lowpass((wh * env_adsr(m, 0.15, 0.8)).astype(np.float32), 2500) * 0.12
    add(out, wh, 1.2)
    return reverb(stereo(out * 0.7), 2.0, 0.3, seed=19)[:n]


def sfx_fire(dur=14.0, seed=21):
    """A large open fire: low flickering roar, faint hiss and random wood crackles."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    out = np.zeros((n, 2), np.float32)
    for ch in range(2):
        roar = lowpass(noise(n, seed + ch, 'brown'), 380)
        roar /= np.abs(roar).max() + 1e-6
        flick = 0.65 + 0.35 * np.sin(2 * np.pi * (0.31 + 0.07 * ch) * t + ch) * np.sin(2 * np.pi * 0.11 * t + 2 * ch)
        hiss = bandpass(noise(n, seed + 10 + ch, 'pink'), 2200, 6500)
        hiss /= np.abs(hiss).max() + 1e-6
        out[:, ch] = roar * flick * 0.5 + hiss * 0.04
    m = int(0.012 * SR)
    tt = np.arange(m) / SR
    bursts = []
    for s in range(30):
        b = bandpass(noise(m, 100 + s), 1200, 7000) * np.exp(-tt / rng.uniform(0.0015, 0.004))
        bursts.append(b / (np.abs(b).max() + 1e-6))
    tc = 0.0
    while tc < dur:
        b = bursts[rng.integers(0, 30)] * rng.uniform(0.08, 0.45) * (2.0 if rng.random() < 0.06 else 1.0)
        pan = rng.uniform(-0.8, 0.8)
        s = int(tc * SR)
        e = min(n, s + m)
        out[s:e, 0] += b[:e - s] * np.cos((pan + 1) * np.pi / 4)
        out[s:e, 1] += b[:e - s] * np.sin((pan + 1) * np.pi / 4)
        tc += rng.exponential(1 / 14.0)
    out *= env_adsr(n, 1.5, 3.0)[:, None] * 0.3
    return out.astype(np.float32)


def sfx_shot(seed=61):
    """A single distant rifle shot on a front line: sharp crack, short thump, echo off the hills."""
    n = int(4.0 * SR)
    out = np.zeros(n, np.float32)
    m = int(0.12 * SR)
    tt = np.arange(m) / SR
    crack = bandpass(noise(m, seed), 700, 9000) * np.exp(-tt / 0.006)
    crack += 0.5 * bandpass(noise(m, seed + 1), 120, 900) * np.exp(-tt / 0.03)
    crack += 0.35 * np.sin(2 * np.pi * 95 * tt) * np.exp(-tt / 0.04)
    crack /= np.abs(crack).max() + 1e-6
    add(out, (crack * 0.9).astype(np.float32), 0.05)
    for d, g in ((0.42, 0.22), (0.95, 0.12), (1.6, 0.06)):  # hill echoes
        e = lowpass(crack, 2500) * g
        add(out, e.astype(np.float32), 0.05 + d)
    return reverb(stereo(out * 0.8, -0.15), 2.6, 0.35, seed=19)[:n]


def sfx_typewriter(dur=6.0, seed=71):
    """A manual typewriter: uneven key strikes, short pauses, then a bell and the carriage return."""
    n = int((dur + 1.2) * SR)
    out = np.zeros(n, np.float32)
    rng = np.random.default_rng(seed)
    m = int(0.09 * SR)
    tt = np.arange(m) / SR
    t = 0.1
    while t < dur - 0.9:
        k = bandpass(noise(m, rng.integers(1e6)), 1500, 7000) * np.exp(-tt / 0.004)
        k += 0.6 * np.sin(2 * np.pi * rng.uniform(150, 210) * tt) * np.exp(-tt / 0.012)
        k += 0.12 * np.sin(2 * np.pi * rng.uniform(2400, 3100) * tt) * np.exp(-tt / 0.02)
        add(out, (k * rng.uniform(0.25, 0.45)).astype(np.float32), t)
        t += rng.uniform(0.09, 0.2) + (rng.uniform(0.25, 0.5) if rng.random() < 0.12 else 0.0)
    tb = dur - 0.7
    mb = int(1.0 * SR)
    tb_ = np.arange(mb) / SR
    ding = sum(a * np.sin(2 * np.pi * f * tb_) * np.exp(-tb_ / tau)
               for f, a, tau in ((2640, 1.0, 0.35), (5280, 0.3, 0.15), (3960, 0.2, 0.2)))
    add(out, (ding * 0.12).astype(np.float32), tb)
    mr = int(0.45 * SR)
    tr = np.arange(mr) / SR
    zip_ = bandpass(noise(mr, rng.integers(1e6)), 800, 4000) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 38 * tr))) * np.exp(-tr / 0.3)
    add(out, (zip_ * 0.12).astype(np.float32), tb + 0.25)
    thunk = bandpass(noise(m, 7), 80, 600) * np.exp(-tt / 0.03)
    add(out, (thunk * 0.5).astype(np.float32), tb + 0.72)
    return reverb(stereo(out * 0.7, 0.1), 0.7, 0.15, seed=20)[:n]


SFX = {
    'fire': lambda: sfx_fire(14.0),
    'shot': sfx_shot,
    'typewriter': lambda: sfx_typewriter(6.0),
    'train': lambda: sfx_train(8.0),
    'sword': sfx_sword,
    'waves': lambda: sfx_waves(14.0),
    'cannon': sfx_cannon,
    'fireworks': lambda: sfx_fireworks(6.0),
    'coin': sfx_coin,
    'wind': lambda: sfx_wind(22.0),
    'drumroll': lambda: sfx_drumroll(3.6),
    'gallop': lambda: sfx_gallop(2.6),
    'heartbeat': lambda: np.concatenate([heartbeat_one(0.5 + 0.05 * i) for i in range(9)]),
    'knock': lambda: sfx_knock(),
    'chains': lambda: sfx_chains(2.6),
    'clock': lambda: sfx_clock(6.0),
    'roulette': lambda: sfx_roulette(),
    'pen': lambda: sfx_pen(6.0),
    'bell': lambda: reverb(bell(50, 0.8), 3.5, 0.35, seed=15),
    'applause': lambda: sfx_applause(7.0),
    'boom': lambda: boom(0.9),
    'chapter': sfx_chapter,
    'whoosh': lambda: whoosh(1.6, 0.4),
    'stamp': sfx_stamp,
}
