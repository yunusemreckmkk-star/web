"""Vertical poetry Shorts: one background image, the poem on screen, the narrator reading it over a quiet score.

Poems come from the project's script.py (POEMS list):
    {"id", "title", "subtitle", "image", "focus" (0..1, horizontal crop centre), "cue" (synth cue),
     "stanzas": [[line, ...], ...], "yt_title", "yt_desc", "tags"}

    DOC_PROJECT=sabahattinali python3 tools/poem_short.py              # all poems
    DOC_PROJECT=sabahattinali python3 tools/poem_short.py daglar       # one poem
    DOC_PROJECT=sabahattinali python3 tools/poem_short.py --tts-only   # narration + pronunciation check only

Multilingual narrators sometimes slip into English on short lines; every stanza clip is checked with Whisper
(tools/qa_pron.py) and re-cut (other punctuation, half stanzas, single lines) until it reads as Turkish.
Poem text itself is never changed.
"""
import asyncio, hashlib, json, os, re, subprocess, sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from project import ROOT, cfg  # noqa: E402
import synth  # noqa: E402
import render  # noqa: E402

W, H, FPS = 1080, 1920, 30
SR = synth.SR
OUT = os.path.join(ROOT, "output", "shorts")
TTS_DIR = os.path.join(ROOT, "build", "poem_tts")
VOICE = os.environ.get("NARRATOR_VOICE") or cfg("NARRATOR_VOICE", "en-AU-WilliamMultilingualNeural")
# Turkish voice used for a whole poem when the multilingual narrator cannot read every stanza in Turkish
FALLBACK = dict(voice=cfg("FALLBACK_VOICE", "tr-TR-AhmetNeural"), rate=cfg("FALLBACK_RATE", "-6%"), pitch="-2Hz")
PRIMARY = dict(voice=VOICE, rate="+0%", pitch="+0Hz")
PROXY = os.environ.get("HTTPS_PROXY") or None

GOLD = (226, 186, 104)
WHITE = (244, 238, 226)
INTRO, STANZA_GAP, CLIP_GAP, OUTRO_HOLD, END_CARD = 2.0, 1.0, 0.3, 1.6, 2.8

F_LINE = render.F_REG
F_TITLE = render.F_ITAL
F_CAPS = render.F_CAPS
F_SANS = render.F_SUB


# ------------------------------------------------------------------ narration
def _sha(text, v=None):
    v = v or PRIMARY
    key = text if v is PRIMARY or v == PRIMARY else json.dumps([text, v], sort_keys=True)
    return hashlib.sha1((v["voice"] + "|" + key).encode()).hexdigest()[:16]


async def _synth_one(text, v):
    import edge_tts
    h = _sha(text, v)
    mp3, js = os.path.join(TTS_DIR, h + ".mp3"), os.path.join(TTS_DIR, h + ".json")
    if os.path.exists(mp3) and os.path.exists(js):
        return mp3, json.load(open(js))
    for attempt in range(8):
        try:
            c = edge_tts.Communicate(text, v["voice"], rate=v["rate"], pitch=v["pitch"], proxy=PROXY,
                                     boundary="WordBoundary")
            audio, words = bytearray(), []
            async for ch in c.stream():
                if ch["type"] == "audio":
                    audio += ch["data"]
                elif ch["type"] == "WordBoundary":
                    words.append([ch["offset"] / 1e7, ch["duration"] / 1e7, ch["text"]])
            if not audio:
                raise RuntimeError("no audio")
            open(mp3, "wb").write(audio)
            json.dump(words, open(js, "w"), ensure_ascii=False)
            return mp3, words
        except Exception as e:  # the service throttles multilingual voices: back off
            print("  retry", attempt, e, flush=True)
            await asyncio.sleep(3 + attempt * 6)
    raise RuntimeError("tts failed: " + text)


def synth_text(text, v=None):
    v = v or PRIMARY
    for attempt in range(4):
        try:
            return asyncio.run(_synth_one(text, v))
        except RuntimeError:
            if attempt == 3:
                raise
            print("  servis yanıt vermiyor, 90 sn bekleniyor", flush=True)
            import time
            time.sleep(90)


def _end(line, last):
    line = line.strip()
    if re.search(r"[.!?;:,…]['\"”]?$", line):
        return line
    return line + ("." if last else ",")


def variants(lines):
    """Ways to cut a stanza into clips, gentlest first. Each variant: list of (text, [line indices])."""
    n = len(lines)
    v0 = [(" ".join(_end(l, i == n - 1) for i, l in enumerate(lines)), list(range(n)))]
    def full_stop(l):
        l = re.sub(r"[,;:]+$", "", l.strip())
        return l if re.search(r"[.!?…]['\"”]?$", l) else l + "."
    v1 = [(" ".join(full_stop(l) for l in lines), list(range(n)))]
    half = (n + 1) // 2
    v2 = [(" ".join(_end(l, i == half - 1) for i, l in enumerate(lines[:half])), list(range(half))),
          (" ".join(_end(l, i == n - half - 1) for i, l in enumerate(lines[half:])), list(range(half, n)))]
    v3 = [(_end(l, True), [i]) for i, l in enumerate(lines)]
    out, seen = [], set()
    for v in (v0, v1, v2, v3):
        key = tuple(t for t, _ in v)
        if key not in seen:
            seen.add(key)
            out.append(v)
    return out


def clean_clip(mp3, words):
    import qa_pron
    return not qa_pron.check_clip(mp3, words)


def stanza_clips(lines, check=True, v=None):
    """Pick the first cut of the stanza whose clips all read as Turkish."""
    best = None
    for k, cut in enumerate(variants(lines)):
        clips = []
        ok = True
        for text, idx in cut:
            mp3, words = synth_text(text, v)
            good = clean_clip(mp3, words) if check else True
            clips.append({"text": text, "lines": idx, "mp3": mp3, "words": words, "clean": good})
            ok = ok and good
        if best is None:
            best = clips
        if ok:
            return clips, k
        print(f"    kesim {k}: Türkçe dışı okuma var, başka kesim deneniyor", flush=True)
    return best, -1


def line_spans(clip, lines):
    """Map the clip's word boundaries to its poem lines -> [(line index, t0, t1)] relative to the clip."""
    toks = []
    for li in clip["lines"]:
        n = len([w for w in lines[li].split() if re.search(r"\w", w)])
        toks += [li] * n
    words = clip["words"]
    spans = {}
    if len(words) == len(toks):
        for (off, du, _), li in zip(words, toks):
            a, b = spans.get(li, (off, off + du))
            spans[li] = (min(a, off), max(b, off + du))
    else:  # fall back to character proportions
        total = words[-1][0] + words[-1][1] if words else 1.0
        lens = [len(lines[li]) for li in clip["lines"]]
        t = words[0][0] if words else 0.0
        span = total - t
        for li, L in zip(clip["lines"], lens):
            d = span * L / sum(lens)
            spans[li] = (t, t + d)
            t += d
    return [(li, *spans[li]) for li in clip["lines"]]


def load_audio(mp3):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", mp3, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


# ------------------------------------------------------------------ timeline
def build_timeline(poem, check=True, v=None):
    stanzas = poem["stanzas"]
    t = INTRO
    ev = {"stanzas": [], "clips": []}
    for si, lines in enumerate(stanzas):
        clips, how = stanza_clips(lines, check, v)
        st = {"t0": t, "lines": []}
        for ci, c in enumerate(clips):
            dur = len(load_audio(c["mp3"])) / SR
            for li, a, b in line_spans(c, lines):
                st["lines"].append({"i": li, "a": t + a, "b": t + b})
            ev["clips"].append({"mp3": c["mp3"], "t": t, "clean": c["clean"]})
            last_word = c["words"][-1][0] + c["words"][-1][1] if c["words"] else dur
            t += last_word + (CLIP_GAP if ci < len(clips) - 1 else 0)
        st["lines"].sort(key=lambda x: x["i"])
        # a line stays active until the next one starts
        for k in range(len(st["lines"]) - 1):
            st["lines"][k]["b"] = max(st["lines"][k]["b"], st["lines"][k + 1]["a"] - 0.05)
        st["t1"] = t
        st["cut"] = how
        ev["stanzas"].append(st)
        t += STANZA_GAP
    ev["poem_end"] = t - STANZA_GAP
    ev["end_card"] = ev["poem_end"] + OUTRO_HOLD
    ev["total"] = ev["end_card"] + END_CARD
    ev["voice"] = (v or PRIMARY)["voice"]
    return ev


# ------------------------------------------------------------------ pictures
def fit_font(path, size, text, maxw, tracking=0):
    while size > 20 and render.text_width(text, render.font(path, size), tracking) > maxw:
        size -= 2
    return render.font(path, size)


def background(poem):
    img = cv2.cvtColor(cv2.imread(os.path.join(ROOT, "assets", "img", poem["image"] + ".jpg")), cv2.COLOR_BGR2RGB)
    h, w = img.shape[:2]
    # 9:16 crop around the requested horizontal focus, a little larger than the frame for the slow zoom
    cw = min(w, int(h * W / H))
    ch = int(cw * H / W)
    cx = int(np.clip(poem.get("focus", 0.5) * w - cw / 2, 0, w - cw))
    cy = int(np.clip(poem.get("focus_y", 0.5) * h - ch / 2, 0, h - ch))
    crop = img[cy:cy + ch, cx:cx + cw]
    big = cv2.resize(crop, (int(W * 1.12), int(H * 1.12)), interpolation=cv2.INTER_CUBIC)
    g = big.astype(np.float32)
    lum = g.mean(axis=2, keepdims=True)
    g = lum + (g - lum) * 0.55                      # muted colour
    g = g * 0.50                                    # dark enough for white text
    yy = np.linspace(-1, 1, g.shape[0])[:, None]
    xx = np.linspace(-1, 1, g.shape[1])[None, :]
    vig = 1 - 0.45 * np.clip(np.sqrt(xx ** 2 * 0.7 + yy ** 2) - 0.35, 0, 1)
    band = 1 - 0.30 * np.exp(-((yy - 0.02) / 0.42) ** 2)  # extra shade behind the stanza
    g = g * (vig * band)[..., None]
    shift = int(poem.get("shift", 0) * 1.12)     # push the picture down (e.g. to keep a face clear of the title)
    if shift:
        ov = 160                                  # rows over which the filler fades into the picture
        band = cv2.resize(cv2.GaussianBlur(g[30:150], (0, 0), 12), (g.shape[1], shift + ov),
                          interpolation=cv2.INTER_LINEAR) * np.linspace(0.3, 0.6, shift + ov)[:, None, None]
        moved = np.concatenate([band[:shift], g[:-shift]], axis=0)
        a = np.linspace(0.0, 1.0, ov)[:, None, None]
        ramp_img = np.linspace(0.6, 1.0, ov)[:, None, None]
        moved[shift:shift + ov] = band[shift:] * (1 - a) + moved[shift:shift + ov] * ramp_img * a
        g = moved
    return np.clip(g, 0, 255).astype(np.uint8)


def bg_frame(big, t, total):
    z = 1.0 + 0.10 * (t / max(total, 1))          # slow push-in over the whole poem
    bh, bw = big.shape[:2]
    cw, ch = int(bw / z), int(bh / z)
    x0, y0 = (bw - cw) // 2, (bh - ch) // 2
    return cv2.resize(big[y0:y0 + ch, x0:x0 + cw], (W, H), interpolation=cv2.INTER_LINEAR)


def shadowed(layer, radius=8, strength=1.7):
    a = layer.split()[3]
    sh = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    sh.putalpha(a.filter(ImageFilter.GaussianBlur(radius)).point(lambda v: min(255, int(v * strength))))
    return Image.alpha_composite(sh, layer)


def header_layer(poem):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    fa = render.font(F_CAPS, 34)
    name = "SABAHATTİN ALİ"
    render.draw_tracked(d, ((W - render.text_width(name, fa, 7)) // 2, 196), name, fa, GOLD + (255,), 7)
    ft = fit_font(F_TITLE, 104, poem["title"], W - 140)
    tw = d.textlength(poem["title"], font=ft)
    d.text(((W - tw) / 2, 248), poem["title"], font=ft, fill=WHITE + (255,))
    y = 248 + ft.size + 24
    if poem.get("subtitle"):
        fs = render.font(F_CAPS, 32)
        sub = poem["subtitle"].upper()
        render.draw_tracked(d, ((W - render.text_width(sub, fs, 5)) // 2, y), sub, fs, (200, 192, 176, 255), 5)
        y += 56
    d.line([(W / 2 - 70, y + 14), (W / 2 + 70, y + 14)], fill=GOLD + (200,), width=2)
    d.ellipse([W / 2 - 5, y + 9, W / 2 + 5, y + 19], fill=GOLD + (255,))
    fb = render.font(F_SANS, 30)
    tag = "Yazarım Kimdir"
    d.text(((W - d.textlength(tag, font=fb)) / 2, 1792), tag, font=fb, fill=(220, 212, 196, 200))
    return np.array(shadowed(L))


class StanzaPainter:
    def __init__(self, poem):
        self.poem = poem
        self.cache = {}
        allw = [l for s in poem["stanzas"] for l in s]
        size = 66
        while size > 40 and max(render.text_width(l, render.font(F_LINE, size)) for l in allw) > W - 120:
            size -= 2
        self.font = render.font(F_LINE, size)
        self.lh = int(size * 1.55)

    def layer(self, si, active, read):
        key = (si, active, read)
        if key in self.cache:
            return self.cache[key]
        lines = self.poem["stanzas"][si]
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(L)
        y0 = 1010 - self.lh * len(lines) // 2
        for i, line in enumerate(lines):
            if i == active:
                col = GOLD + (255,)
            elif i < read:
                col = WHITE + (225,)
            else:
                col = WHITE + (105,)
            tw = d.textlength(line, font=self.font)
            d.text(((W - tw) / 2, y0 + i * self.lh), line, font=self.font, fill=col)
        arr = np.array(shadowed(L, 7, 1.5))
        self.cache[key] = arr
        return arr


def end_layer():
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    f1 = render.font(F_CAPS, 40)
    f2 = render.font(F_TITLE, 84)
    f3 = render.font(F_SANS, 44)
    t1, t2, t3 = "DAHA FAZLA ŞİİR İÇİN", "Yazarım Kimdir", "Abone ol"
    render.draw_tracked(d, ((W - render.text_width(t1, f1, 6)) // 2, 860), t1, f1, GOLD + (255,), 6)
    d.text(((W - d.textlength(t2, font=f2)) / 2, 920), t2, font=f2, fill=WHITE + (255,))
    bw = d.textlength(t3, font=f3) + 80
    d.rounded_rectangle([(W - bw) / 2, 1060, (W + bw) / 2, 1140], radius=40, fill=(190, 40, 35, 235))
    d.text(((W - d.textlength(t3, font=f3)) / 2, 1074), t3, font=f3, fill=(255, 255, 255, 255))
    return np.array(shadowed(L))


def over(base, layer, alpha=1.0):
    if alpha <= 0:
        return base
    a = layer[..., 3:4].astype(np.float32) * (alpha / 255.0)
    return (base.astype(np.float32) * (1 - a) + layer[..., :3].astype(np.float32) * a).astype(np.uint8)


def ramp(t, a, b, fade=0.35):
    if t < a - fade or t > b + fade:
        return 0.0
    return float(np.clip(min((t - (a - fade)) / fade, ((b + fade) - t) / fade, 1.0), 0, 1))


def render_video(poem, ev, out_mp4, wav):
    big = background(poem)
    head = header_layer(poem)
    endl = end_layer()
    painter = StanzaPainter(poem)
    total = ev["total"]
    nf = int(total * FPS)
    rng = np.random.default_rng(7)
    grain = [rng.normal(0, 3.2, (H // 2, W // 2, 1)).astype(np.float32) for _ in range(6)]
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "23",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out_mp4]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(nf):
        t = f / FPS
        fr = bg_frame(big, t, total)
        g = cv2.resize(grain[f % 6], (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
        fr = np.clip(fr.astype(np.float32) + g, 0, 255).astype(np.uint8)
        head_a = min(1.0, t / 0.8) * (1 - np.clip((t - ev["end_card"] + 0.7) / 0.5, 0, 1))
        fr = over(fr, head, head_a)
        for si, st in enumerate(ev["stanzas"]):
            last = si == len(ev["stanzas"]) - 1
            a0 = st["t0"] - (0.9 if si == 0 else 0.45)
            a1 = (ev["end_card"] - 0.4) if last else st["t1"] + 0.35
            alpha = ramp(t, a0, a1, 0.35)
            if alpha <= 0:
                continue
            active, read = -1, 0
            for ln in st["lines"]:
                if t >= ln["a"] - 0.08:
                    read = ln["i"] + 1
                    if t < ln["b"] + 0.15 and not (last and t > ev["poem_end"] + 0.4):
                        active = ln["i"]
            if active >= 0:
                read = active
            fr = over(fr, painter.layer(si, active, read), alpha)
        if t > ev["end_card"] - 0.15:
            fr = over(fr, endl, min(1.0, (t - ev["end_card"] + 0.15) / 0.5))
        # progress hairline
        prog = min(1.0, t / max(ev["poem_end"], 1))
        fr[1772:1775, 90:90 + int((W - 180) * prog)] = GOLD
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    p.wait()


# ------------------------------------------------------------------ sound
def mix_audio(poem, ev, wav):
    n = int(ev["total"] * SR) + SR
    voice = np.zeros(n, np.float32)
    for c in ev["clips"]:
        a = load_audio(c["mp3"])
        i = int(c["t"] * SR)
        voice[i:i + len(a)] += a[: max(0, n - i)]
    voice = voice / (np.abs(voice).max() + 1e-6) * 0.85
    wet = synth.reverb(np.stack([voice, voice], 1), rt=1.5, wet=0.10, seed=3)[:n]
    music = synth.render_cue(poem["cue"], n / SR, seed=11)[:n]
    if len(music) < n:
        music = np.pad(music, ((0, n - len(music)), (0, 0)))
    env = np.convolve(np.abs(voice), np.ones(int(0.25 * SR)) / int(0.25 * SR), mode="same")
    env = np.clip(env / (np.percentile(env[env > 1e-4], 90) + 1e-6), 0, 1) if (env > 1e-4).any() else env
    duck = 1.0 - 0.55 * env
    t = np.arange(n) / SR
    fade = np.clip(t / 2.0, 0, 1) * np.clip((ev["total"] + 0.6 - t) / 3.0, 0, 1)
    music = music / (np.abs(music).max() + 1e-6) * 0.55 * (duck * fade)[:, None]
    mix = wet + music
    raw = os.path.join(ROOT, "build", poem["id"] + "_raw.wav")
    import scipy.io.wavfile as wf
    wf.write(raw, SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af",
                    "highpass=f=40,loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR), wav], check=True)


# ------------------------------------------------------------------ texts
def meta(poems):
    lines = []
    for p in poems:
        text = "\n\n".join("\n".join(s) for s in p["stanzas"])
        lines += [f"=== {p['id']}.mp4", "BAŞLIK: " + p["yt_title"], "AÇIKLAMA:", p["yt_desc"], "",
                  text, "", "— Sabahattin Ali", "",
                  "Seslendirme ve müzik: Yazarım Kimdir. Arka plan görseli: Wikimedia Commons.",
                  " ".join(p["tags"] + ["#shorts"]), ""]
    with open(os.path.join(OUT, "siir_shorts_basliklar.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(TTS_DIR, exist_ok=True)
    poems = cfg("POEMS")
    want = [a for a in sys.argv[1:] if not a.startswith("--")]
    todo = [p for p in poems if not want or p["id"] in want]
    for p in todo:
        print("==", p["id"], flush=True)
        check = "--no-check" not in sys.argv
        forced = p.get("voice") == "fallback"
        ev = build_timeline(p, check and not forced, FALLBACK if forced else None)
        if not forced and any(s["cut"] < 0 for s in ev["stanzas"]):
            print("   William bu şiirin her dörtlüğünü Türkçe okuyamadı; şiirin tamamı Türkçe sesle okunuyor", flush=True)
            ev = build_timeline(p, False, FALLBACK)
        json.dump(ev, open(os.path.join(ROOT, "build", p["id"] + "_timeline.json"), "w"), ensure_ascii=False, indent=1)
        dirty = [i for i, s in enumerate(ev["stanzas"]) if s["cut"] < 0]
        print(f"   ses {ev['voice']}, süre {ev['total']:.1f} sn, kesimler {[s['cut'] for s in ev['stanzas']]}"
              + (f", TEMİZLENEMEYEN dörtlükler: {dirty}" if dirty else ""), flush=True)
        if "--tts-only" in sys.argv:
            continue
        wav = os.path.join(ROOT, "build", p["id"] + ".wav")
        mix_audio(p, ev, wav)
        out = os.path.join(OUT, p["id"] + ".mp4")
        render_video(p, ev, out, wav)
        print("   ok", out, flush=True)
    meta(poems)


if __name__ == "__main__":
    main()
