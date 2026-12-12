"""Vertical YouTube Shorts (1080x1920) cut from a finished documentary.

Each short is a run of narration lines from the long video (project SHORTS list):
  {"id": ..., "lines": (first, last), "hook": "text with *highlighted* words", "title": ..., "tags": [...]}

Layout: blurred backdrop, the documentary picture as a square panel, a hook title on top,
big word-by-word captions, and a "full documentary on the channel" end card.

    DOC_PROJECT=dumas python3 tools/shorts.py [id ...]
"""
import functools, json, math, os, re, subprocess, sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from project import ROOT, cfg  # noqa: E402
import render  # noqa: E402
import mix  # noqa: E402

SW, SH, FPS = 1080, 1920, 30
BUILD = os.path.join(ROOT, "build")
OUT = os.path.join(ROOT, "output", "shorts")
F_BLACK = "/usr/share/fonts/opentype/montserrat/Montserrat-Black.otf"
F_XBOLD = "/usr/share/fonts/opentype/montserrat/Montserrat-ExtraBold.otf"
YELLOW = (255, 214, 64)
WHITE = (255, 255, 255)
PANEL_Y = 430          # top of the square picture panel
CAPTION_Y = 1380       # caption centre line (inside the Shorts safe area)
END_CARD = cfg("SHORTS_END_CARD", 2.6)   # seconds; 0 = no end card, so a short loops straight back to its hook
HOOK_FADE = cfg("SHORTS_HOOK_FADE", 0.35)  # 0 = hook title already on the first frame
LEAD = cfg("SHORTS_LEAD", 0.25)          # seconds of picture/sound before the first word
FADE_IN = cfg("SHORTS_FADE_IN", 0.25)    # audio fade-in at the start of a short


@functools.lru_cache(maxsize=None)
def font(path, size):
    return ImageFont.truetype(path, size)


from project import tr_upper  # noqa: E402,F401  (Turkish casing; LATIN_CAPS keeps foreign names)


# ------------------------------------------------------------------ text layers
def _rich_words(text):
    """'a *b c* d' -> [('a', False), ('b', True), ('c', True), ('d', False)]"""
    out, hi = [], False
    for w in text.split():
        start, end = w.startswith("*"), w.endswith("*")
        clean = w.strip("*")
        if start:
            hi = True
        out.append((clean, hi))
        if end:
            hi = False
    return out


def _wrap(words, f, maxw):
    lines, cur = [], []
    for w, h in words:
        test = " ".join(x for x, _ in cur + [(w, h)])
        if cur and f.getlength(test) > maxw:
            lines.append(cur)
            cur = [(w, h)]
        else:
            cur.append((w, h))
    if cur:
        lines.append(cur)
    return lines


def _draw_line(d, y, words, f, stroke, colors=(WHITE, YELLOW)):
    space = f.getlength(" ")
    total = sum(f.getlength(w) for w, _ in words) + space * (len(words) - 1)
    x = (SW - total) / 2
    for w, h in words:
        d.text((x, y), w, font=f, fill=colors[1] if h else colors[0], stroke_width=stroke, stroke_fill=(0, 0, 0))
        x += f.getlength(w) + space


@functools.lru_cache(maxsize=None)
def hook_layer(text):
    L = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    size = 70
    words = [(tr_upper(w), h) for w, h in _rich_words(text)]
    while True:
        f = font(F_BLACK, size)
        lines = _wrap(words, f, SW - 120)
        if len(lines) <= 3 or size <= 50:
            break
        size -= 4
    lh = int(size * 1.18)
    y = PANEL_Y - 40 - lh * len(lines)
    for ln in lines:
        _draw_line(d, y, ln, f, 5)
        y += lh
    return render.layer_to_np(L)


@functools.lru_cache(maxsize=None)
def caption_layer(chunk, active):
    """chunk: tuple of words, active: index of the word being spoken."""
    L = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    size = 84
    words = [(tr_upper(w), i == active) for i, w in enumerate(chunk)]
    while True:
        f = font(F_BLACK, size)
        lines = _wrap(words, f, SW - 110)
        if len(lines) <= 2 or size <= 56:
            break
        size -= 6
    lh = int(size * 1.15)
    y = CAPTION_Y - lh * len(lines) / 2
    for ln in lines:
        _draw_line(d, y, ln, f, 8)
        y += lh
    return render.layer_to_np(L)


@functools.lru_cache(maxsize=None)
def end_layer():
    L = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    f1 = font(F_BLACK, 78)
    f2 = font(F_XBOLD, 46)
    _draw_line(d, 820, [("TAM", False), ("BELGESEL", True)], f1, 6)
    _draw_line(d, 915, [("KANALIMIZDA", False)], f1, 6)
    _draw_line(d, 1040, [("Yazarım", False), ("Kimdir", False)], f2, 4)
    return render.layer_to_np(L)


# ------------------------------------------------------------------ captions timing
_Q_OPEN = re.compile(r"^'(?=\w)")
_Q_CLOSE = re.compile(r"(?<=[\w.,!?;:…])'(?=[.,!?;:…]*$)")


def qmarks(w):
    """Straight single quotes used as quotation marks -> “ ” (apostrophes inside words, Çehov'un, stay)."""
    return _Q_CLOSE.sub("”", _Q_OPEN.sub("“", w))


def caption_chunks(lines, t0):
    """Group spoken words into short caption chunks: [(start, end, words, word_starts)]."""
    toks = []
    for ln in lines:
        toks += [(a, b, qmarks(w)) for a, b, w in mix.display_tokens(ln)]
    chunks, cur = [], []
    for k, tok in enumerate(toks):
        cur.append(tok)
        txt = " ".join(w for _, _, w in cur)
        brk = tok[2].rstrip("”").endswith((".", ",", "?", "!", ":", "...", ";")) or len(cur) >= 3 or len(txt) > 20
        if brk or k == len(toks) - 1:
            chunks.append(cur)
            cur = []
    out = []
    for i, ch in enumerate(chunks):
        a = ch[0][0] - t0
        b = (chunks[i + 1][0][0] - t0) if i + 1 < len(chunks) else ch[-1][1] - t0 + 0.4
        if b - a > 2.5 and i + 1 < len(chunks):  # don't keep a caption up through a long pause
            b = ch[-1][1] - t0 + 0.35
        out.append((a, b, tuple(w for _, _, w in ch), tuple(s - t0 for s, _, _ in ch)))
    return out


# ------------------------------------------------------------------ frames
def compose(frame16x9, t, dur, hook, chunks):
    small = cv2.resize(frame16x9, (192, 108), interpolation=cv2.INTER_AREA)
    bg = cv2.resize(render.cover(small, 108, 192), (SW, SH), interpolation=cv2.INTER_LINEAR)
    bg = cv2.GaussianBlur(bg, (0, 0), 18)
    out = (bg.astype(np.float32) * 0.42).astype(np.uint8)
    x0 = (1920 - 1080) // 2
    panel = frame16x9[:, x0:x0 + 1080]
    out[PANEL_Y:PANEL_Y + 1080] = panel
    # soft edges where the panel meets the backdrop
    for k in range(24):
        a = (k + 1) / 25
        for y in (PANEL_Y + k, PANEL_Y + 1079 - k):
            out[y] = (out[y].astype(np.float32) * a + bg[y].astype(np.float32) * 0.42 * (1 - a)).astype(np.uint8)
    out = np.ascontiguousarray(out)
    end_t = dur - END_CARD
    if t < end_t + 0.3:
        fade_in = t / HOOK_FADE if HOOK_FADE > 0 else 1.0
        render.blend(out, hook_layer(hook), min(1.0, fade_in, (end_t + 0.3 - t) / 0.3))
        for a, b, words, starts in chunks:
            if a <= t < b:
                active = max(i for i, s in enumerate(starts) if s <= t + 0.03) if t >= starts[0] else 0
                render.blend(out, caption_layer(words, active), 1.0)
                break
    if END_CARD > 0 and t >= end_t:
        k = min(1.0, (t - end_t) / 0.4)
        out = cv2.convertScaleAbs(out, alpha=1 - 0.6 * k)
        out = np.ascontiguousarray(out)
        render.blend(out, end_layer(), k)
    return out


def make_short(sh, ev, comp):
    a, b = sh["lines"]
    lines = ev["lines"][a:b + 1]
    t0 = max(0.0, lines[0]["t"] - LEAD)
    t_speech_end = lines[-1]["t"] + lines[-1]["dur"] + 0.35
    dur = (t_speech_end - t0) + END_CARD
    chunks = caption_chunks(lines, t0)
    os.makedirs(OUT, exist_ok=True)
    tmp_v = os.path.join(BUILD, f"short_{sh['id']}_v.mp4")
    out = os.path.join(OUT, f"{sh['id']}.mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{SW}x{SH}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", tmp_v]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = int(round(dur * FPS))
    f_start = int(round(t0 * FPS))
    last = None
    for i in range(n):
        t = i / FPS
        tt = min(t0 + t, t_speech_end + 0.4)  # freeze the picture under the end card
        fi = int(round(tt * FPS))
        if t0 + t <= t_speech_end + 0.4 or last is None:
            last = comp.frame(fi)
        p.stdin.write(compose(last, t, dur, sh["hook"], chunks).tobytes())
    p.stdin.close()
    p.wait()
    # audio: the documentary mix for the same span, faded, then the end card under a short tail
    fade_st, fade_d = (t_speech_end - t0 + 0.1, 0.5) if END_CARD > 0 else (max(0.0, dur - 0.4), 0.4)
    af = (f"atrim=start={t0:.3f}:end={t_speech_end + 0.6:.3f},asetpts=PTS-STARTPTS,"
          f"afade=t=in:d={FADE_IN:.3f},afade=t=out:st={fade_st:.3f}:d={fade_d:.3f},apad=whole_dur={dur:.3f}")
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp_v, "-i", os.path.join(BUILD, "mix.wav"),
                           "-filter_complex", f"[1:a]{af}[a]", "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                           "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out])
    os.remove(tmp_v)
    return out, dur


def write_meta(shorts):
    """Titles/descriptions for every configured short whose video exists."""
    Y = cfg("YOUTUBE", {})
    suffix = cfg("SHORTS_DESC_SUFFIX", " Tam belgesel kanalımızda.")
    meta = []
    for sh in shorts:
        path = os.path.join(OUT, f"{sh['id']}.mp4")
        if not os.path.exists(path):
            continue
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                             "-of", "csv=p=0", path]))
        related = f"İLGİLİ VİDEO (Shorts düzenleyicisinde seçin): {Y['title']}\n" if Y.get("title") else ""
        meta.append(f"== {sh['id']}.mp4  ({dur:.0f} sn)\nBAŞLIK: {sh['title']}\n"
                    f"AÇIKLAMA: {sh.get('desc', '')}{suffix}\n"
                    f"{' '.join(sh.get('tags', []))} #Shorts\n" + related)
    if meta:
        with open(os.path.join(OUT, "shorts_basliklar.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(meta))


def main():
    shorts = cfg("SHORTS", [])
    if "--meta-only" not in sys.argv:
        ev = json.load(open(os.path.join(BUILD, "timeline.json")))
        comp = render.Composer(ev, overlays=False)
        want = set(a for a in sys.argv[1:] if not a.startswith("--"))
        for sh in shorts:
            if want and sh["id"] not in want:
                continue
            out, dur = make_short(sh, ev, comp)
            print(f"ok {out} {dur:.1f}s", flush=True)
    os.makedirs(OUT, exist_ok=True)
    write_meta(shorts)


if __name__ == "__main__":
    main()
