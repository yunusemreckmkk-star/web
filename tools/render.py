"""Render the documentary video frames (OpenCV) and encode them with ffmpeg.

usage: python3 tools/render.py [--chunks 4] [--start S --end E --out file.mp4] [--preview]
"""
import argparse, json, math, os, subprocess, sys, functools
from concurrent.futures import ProcessPoolExecutor

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from project import ROOT, cfg  # noqa: E402
IMG = os.path.join(ROOT, "assets", "img")
BUILD = os.path.join(ROOT, "build")
W, H, FPS = 1920, 1080, 30
XF = 0.9  # visual cross-fade seconds

FONT_DIR = os.path.join(ROOT, "assets", "fonts")


def _font_path(name, system_dir):
    local = os.path.join(FONT_DIR, name)
    return local if os.path.exists(local) else os.path.join(system_dir, name)


# apt-get install fonts-linuxlibertine fonts-ebgaramond
F_CAPS = _font_path("LinLibertine_R.otf", "/usr/share/fonts/opentype/linux-libertine")
F_CAPS_B = _font_path("LinLibertine_RB.otf", "/usr/share/fonts/opentype/linux-libertine")
F_ITAL = _font_path("EBGaramond12-Italic.otf", "/usr/share/fonts/opentype/ebgaramond")
F_REG = _font_path("EBGaramond12-Regular.otf", "/usr/share/fonts/opentype/ebgaramond")

GOLD = (206, 172, 108)
CREAM = (241, 233, 214)


from project import tr_upper  # noqa: E402,F401  (Turkish casing; LATIN_CAPS keeps foreign names)


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def ease_io(x):
    x = min(1.0, max(0.0, x))
    return 0.5 - 0.5 * math.cos(math.pi * x)


# ------------------------------------------------------------------ grading
def grade(rgb):
    """rgb uint8 -> graded uint8 (warm, slightly desaturated, film-like)."""
    x = rgb.astype(np.float32) / 255.0
    lum = (x[..., 0] * 0.299 + x[..., 1] * 0.587 + x[..., 2] * 0.114)[..., None]
    m = float(lum.mean())
    if m > 0.40:  # tame bright engravings / paper so every shot sits in the same dark mood
        g = math.log(0.40) / math.log(m)
        x = np.power(np.clip(x, 1e-4, 1), g)
        lum = (x[..., 0] * 0.299 + x[..., 1] * 0.587 + x[..., 2] * 0.114)[..., None]
    x = lum + (x - lum) * 0.72
    sep = lum * np.array([1.07, 0.97, 0.80], np.float32)
    x = x * 0.74 + sep * 0.26
    x = np.clip(0.5 + (x - 0.5) * 1.07, 0, 1)
    x = 0.018 + x * 0.965
    return (np.clip(x, 0, 1) * 255).astype(np.uint8)


# fractional crops (left, top, right, bottom) that remove print margins / captions
CROP = cfg("CROP", {})
UNGRADED = set(cfg("UNGRADED", ()))  # image names drawn without the sepia grade (e.g. generated cards)


MAX_SIDE = 3000  # larger sources only cost memory; no canvas needs more


@functools.lru_cache(maxsize=6)
def load_img(name):
    im = cv2.imread(os.path.join(IMG, name + ".jpg"), cv2.IMREAD_COLOR)
    if im is None:
        raise FileNotFoundError(name)
    h0, w0 = im.shape[:2]
    if max(h0, w0) > MAX_SIDE:
        k = MAX_SIDE / max(h0, w0)
        im = cv2.resize(im, (int(w0 * k), int(h0 * k)), interpolation=cv2.INTER_AREA)
    if name in CROP:
        h, w = im.shape[:2]
        l, t, r, b = CROP[name]
        im = im[int(h * t):int(h * (1 - b)), int(w * l):int(w * (1 - r))]
    return cv2.cvtColor(im, cv2.COLOR_BGR2RGB)


def cover(img, w, h):
    ih, iw = img.shape[:2]
    s = max(w / iw, h / ih)
    nw, nh = int(math.ceil(iw * s)), int(math.ceil(ih * s))
    r = cv2.resize(img, (nw, nh), interpolation=cv2.INTER_LANCZOS4 if s > 1 else cv2.INTER_AREA)
    x0, y0 = (nw - w) // 2, (nh - h) // 2
    return r[y0:y0 + h, x0:x0 + w]


def auto_mode(img, mode):
    if mode:
        return mode
    h, w = img.shape[:2]
    a = w / h
    if a > 2.6:
        return "pan"
    if a < 1.3 or w < 1150:
        return "framed"
    return "fill"


ZMAX = 1.36


@functools.lru_cache(maxsize=24)
def canvas(name, mode):
    """Returns (canvas uint8 RGB, hv0, focus_map) — canvas sized so s=1 at zoom 1."""
    if name == "__map__":
        return map_base(), 1.0, None
    img = load_img(name)
    img = img if name in UNGRADED else grade(img)  # UNGRADED: graphics that keep their own colours
    mode = auto_mode(img, mode)
    if mode == "fill":
        ih, iw = img.shape[:2]
        a = iw / ih
        if a >= 16 / 9:
            hc = H
            wc = int(round(hc * a))
            hv0 = 1.0
        else:
            wc = W
            hc = int(round(wc / a))
            hv0 = (wc / hc) * 9 / 16
        c = cv2.resize(img, (wc, hc), interpolation=cv2.INTER_LANCZOS4 if wc > iw else cv2.INTER_AREA)
        return c, hv0, ("fill", 0, 0, 1, 1)
    if mode == "pan":
        ih, iw = img.shape[:2]
        th = int(H * 0.62)
        tw = int(iw * th / ih)
        fg = cv2.resize(img, (tw, th), interpolation=cv2.INTER_LANCZOS4)
        wc = tw + int(W * 0.5)
        c = np.zeros((H, wc, 3), np.uint8)
        bg = cover(img, wc, H)
        bg = cv2.GaussianBlur(bg, (0, 0), 40)
        c[:] = (bg.astype(np.float32) * 0.28).astype(np.uint8)
        x0, y0 = (wc - tw) // 2, (H - th) // 2
        sh = np.zeros((H, wc), np.float32)
        sh[y0 + 14:y0 + th + 14, x0 + 10:x0 + tw + 10] = 1
        sh = cv2.GaussianBlur(sh, (0, 0), 18)[..., None]
        c = (c * (1 - 0.75 * sh)).astype(np.uint8)
        c[y0:y0 + th, x0:x0 + tw] = fg
        return c, 1.0, ("pan", x0 / wc, y0 / H, tw / wc, th / H)
    # framed
    cw, ch = W, H
    bg = cover(img, cw, ch)
    bg = cv2.GaussianBlur(bg, (0, 0), 45)
    c = (bg.astype(np.float32) * 0.33).astype(np.float32)
    ih, iw = img.shape[:2]
    s = min(ch * 0.84 / ih, cw * 0.78 / iw)
    tw, th = int(iw * s), int(ih * s)
    fg = cv2.resize(img, (tw, th), interpolation=cv2.INTER_LANCZOS4 if s > 1 else cv2.INTER_AREA)
    bd = 7
    x0, y0 = (cw - tw) // 2, (ch - th) // 2
    sh = np.zeros((ch, cw), np.float32)
    sh[y0 + 16:y0 + th + 16, x0 + 12:x0 + tw + 12] = 1
    sh = cv2.GaussianBlur(sh, (0, 0), 22)[..., None]
    c = c * (1 - 0.8 * sh)
    c[y0 - bd:y0 + th + bd, x0 - bd:x0 + tw + bd] = np.array([222, 212, 190], np.float32) * 0.92
    c[y0:y0 + th, x0:x0 + tw] = fg
    c = np.clip(c, 0, 255).astype(np.uint8)
    # upscale canvas a bit so zoom-ins stay crisp-ish
    c = cv2.resize(c, (int(cw * 1.12), int(ch * 1.12)), interpolation=cv2.INTER_CUBIC)
    return c, 1.0, ("framed", x0 / cw, y0 / ch, tw / cw, th / ch)


def view_params(v, p):
    """Return (cx, cy, hv) normalized canvas view for visual v at progress p∈[0,1]."""
    c, hv0, fm = canvas(v["img"], v.get("mode"))
    hc, wc = c.shape[:2]
    move = v.get("move") or "in"
    zend = v.get("zoom") or (1.16 if fm and fm[0] == "fill" else 1.10)
    focus = v.get("focus")
    # map focus from image coords into canvas coords
    if focus and fm:
        _, fx0, fy0, fw, fh = fm
        fxc, fyc = fx0 + focus[0] * fw, fy0 + focus[1] * fh
    else:
        fxc, fyc = 0.5, 0.5
    q = ease_io(p)
    if move == "in":
        z = 1.0 + (zend - 1.0) * q
        cx = 0.5 + (fxc - 0.5) * q
        cy = 0.5 + (fyc - 0.5) * q
    elif move == "out":
        z = zend - (zend - 1.0) * q
        cx = fxc + (0.5 - fxc) * q
        cy = fyc + (0.5 - fyc) * q
    elif move in ("left", "right"):
        z = 1.12 if v.get("zoom") is None else v["zoom"]
        a, b = (0.0, 1.0) if move == "right" else (1.0, 0.0)
        cx = a + (b - a) * q
        cy = fyc if focus else 0.5
    elif move in ("up", "down"):
        z = 1.14 if v.get("zoom") is None else v["zoom"]
        a, b = (0.0, 1.0) if move == "down" else (1.0, 0.0)
        cy = a + (b - a) * q
        cx = fxc if focus else 0.5
    elif move == "pan":
        z = 1.0
        cy = 0.5
        cx = 0.0 + q
    else:
        z, cx, cy = 1.0, 0.5, 0.5
    hv = hv0 / z
    wv = hv * (16 / 9) * hc / wc
    if wv > 1:
        wv = 1.0
        hv = wv * (9 / 16) * wc / hc
    # cx/cy given as 0..1 "travel" for pans; clamp center so the view stays inside
    if move in ("left", "right", "pan"):
        cx = wv / 2 + (1 - wv) * cx
    if move in ("up", "down"):
        cy = hv / 2 + (1 - hv) * cy
    cx = min(max(cx, wv / 2), 1 - wv / 2)
    cy = min(max(cy, hv / 2), 1 - hv / 2)
    return c, cx, cy, hv, wv


def draw_visual(v, t):
    dur = max(v["end"] - v["start"], 0.1)
    p = (t - v["start"] + XF / 2) / (dur + XF)
    if v["img"] == "__map__":
        return map_frame(min(1.0, max(0.0, (t - v["start"]) / max(dur - 0.8, 1.0))))
    c, cx, cy, hv, wv = view_params(v, p)
    hc, wc = c.shape[:2]
    s = hv * hc / H
    x0 = cx * wc - (W * s) / 2
    y0 = cy * hc - (H * s) / 2
    M = np.array([[1 / s, 0, -x0 / s], [0, 1 / s, -y0 / s]], np.float32)
    return cv2.warpAffine(c, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


# ------------------------------------------------------------------ text
@functools.lru_cache(maxsize=None)
def font(path, size):
    return ImageFont.truetype(path, size)


def text_width(txt, f, tracking=0):
    w = 0
    for ch in txt:
        w += f.getlength(ch) + tracking
    return w - tracking if txt else 0


def draw_tracked(d, xy, txt, f, fill, tracking=0):
    x, y = xy
    for ch in txt:
        d.text((x, y), ch, font=f, fill=fill)
        x += f.getlength(ch) + tracking


def rgba_layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def with_shadow(layer, radius=6, alpha=170):
    a = layer.split()[3]
    sh = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    sh.putalpha(a.filter(ImageFilter.GaussianBlur(radius)).point(lambda v: v * alpha // 255))
    out = Image.alpha_composite(sh, layer)
    return out


def layer_to_np(layer):
    u = np.asarray(layer)
    ys, xs = np.nonzero(u[..., 3] > 0)
    if len(ys) == 0:
        return None
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    # copy the crop: a view would keep the whole full-frame array alive in the caches
    crop = u[y0:y1, x0:x1].astype(np.float32)
    return (int(x0), int(y0), np.ascontiguousarray(crop[..., :3]), np.ascontiguousarray(crop[..., 3:] / 255.0))


def blend(frame, ov, alpha):
    if ov is None or alpha <= 0.003:
        return
    x0, y0, rgb, a = ov
    h, w = a.shape[:2]
    reg = frame[y0:y0 + h, x0:x0 + w].astype(np.float32)
    k = a * alpha
    frame[y0:y0 + h, x0:x0 + w] = (reg * (1 - k) + rgb * k).astype(np.uint8)


def ornament(d, cx, y, half=150, color=GOLD):
    d.line([(cx - half, y), (cx - 14, y)], fill=color + (255,), width=2)
    d.line([(cx + 14, y), (cx + half, y)], fill=color + (255,), width=2)
    d.polygon([(cx, y - 7), (cx + 7, y), (cx, y + 7), (cx - 7, y)], fill=color + (255,))


@functools.lru_cache(maxsize=None)
def caption_layer(text):
    L = rgba_layer()
    d = ImageDraw.Draw(L)
    f = font(F_CAPS, 34)
    txt = tr_upper(text)
    x, y = (112, 64) if cfg("BURN_SUBS", False) else (112, 944)
    tw = text_width(txt, f, 4) + 66
    back = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(back).rounded_rectangle([x - 50, y - 26, x + tw + 50, y + 66], 30, fill=(0, 0, 0, 150))
    L = Image.alpha_composite(L, back.filter(ImageFilter.GaussianBlur(26)))
    d = ImageDraw.Draw(L)
    d.line([(x, y + 21), (x + 46, y + 21)], fill=GOLD + (255,), width=2)
    draw_tracked(d, (x + 66, y), txt, f, CREAM + (255,), tracking=4)
    return layer_to_np(with_shadow(L, 5, 200))


def wrap(text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        tst = (cur + " " + w).strip()
        if f.getlength(tst) <= maxw:
            cur = tst
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


@functools.lru_cache(maxsize=None)
def quote_layer(text, source):
    L = rgba_layer()
    d = ImageDraw.Draw(L)
    size = 66 if len(text) < 90 else 56 if len(text) < 150 else 50
    f = font(F_ITAL, size)
    lines = wrap("“" + text + "”", f, 1380)
    lh = int(size * 1.38)
    total = lh * len(lines) + 90
    y = (H - total) // 2 - 10
    for ln in lines:
        w = f.getlength(ln)
        d.text(((W - w) / 2, y), ln, font=f, fill=CREAM + (255,))
        y += lh
    y += 26
    ornament(d, W // 2, y, 110)
    if source:
        fs = font(F_CAPS, 30)
        st = tr_upper(source)
        sw = text_width(st, fs, 3)
        draw_tracked(d, ((W - sw) / 2, y + 26), st, fs, GOLD + (255,), 3)
    return layer_to_np(with_shadow(L, 8, 220))


F_SUB = "/usr/share/fonts/opentype/montserrat/Montserrat-SemiBold.otf"
SUB_GOLD = (246, 203, 92)


@functools.lru_cache(maxsize=96)
def subtitle_layer(words, split, active):
    """Burned-in subtitle: up to two centred lines at the bottom, the spoken word in gold."""
    L = rgba_layer()
    d = ImageDraw.Draw(L)
    f = font(F_SUB, 50)
    lines = [list(range(0, split)), list(range(split, len(words)))] if split else [list(range(len(words)))]
    lh = 66
    y = 1012 - lh * len(lines)
    space = f.getlength(" ")
    for idx in lines:
        total = sum(f.getlength(words[i]) for i in idx) + space * (len(idx) - 1)
        x = (W - total) / 2
        for i in idx:
            col = SUB_GOLD if i == active else (250, 248, 242)
            d.text((x, y), words[i], font=f, fill=col + (255,), stroke_width=4, stroke_fill=(0, 0, 0, 255))
            x += f.getlength(words[i]) + space
        y += lh
    return layer_to_np(with_shadow(L, 6, 170))


@functools.lru_cache(maxsize=None)
def counter_layer(text):
    L = rgba_layer()
    d = ImageDraw.Draw(L)
    f = font(F_CAPS, 220)
    txt = tr_upper(text)
    w = text_width(txt, f, 18)
    draw_tracked(d, ((W - w) / 2, 360), txt, f, CREAM + (255,), 18)
    fs = font(F_CAPS, 36)
    sub = tr_upper(cfg("COUNTER_SUB", ""))
    sw = text_width(sub, fs, 8)
    draw_tracked(d, ((W - sw) / 2, 660), sub, fs, GOLD + (255,), 8)
    return layer_to_np(with_shadow(L, 12, 230))


def dark_paper(seed=3):
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
    base = np.clip(1.0 - r * 0.75, 0.15, 1)[..., None] * np.array([34, 27, 21], np.float32)
    n = cv2.GaussianBlur(rng.standard_normal((H, W)).astype(np.float32), (0, 0), 2.5)[..., None] * 3.5
    n2 = cv2.GaussianBlur(rng.standard_normal((H // 8, W // 8)).astype(np.float32), (0, 0), 3)
    n2 = cv2.resize(n2, (W, H))[..., None] * 6
    return np.clip(base + n + n2, 0, 255).astype(np.uint8)


@functools.lru_cache(maxsize=None)
def chapter_frame(no, title, years):
    bg = Image.fromarray(dark_paper(hash(no) % 100))
    L = rgba_layer()
    d = ImageDraw.Draw(L)
    fbig = font(F_CAPS, 520)
    # huge faint roman numeral in the background
    nw = fbig.getlength(no)
    d.text(((W - nw) / 2, 120), no, font=fbig, fill=(206, 172, 108, 22))
    fs = font(F_CAPS, 40)
    lab = "BÖLÜM " + no
    lw = text_width(lab, fs, 12)
    draw_tracked(d, ((W - lw) / 2, 330), lab, fs, GOLD + (255,), 12)
    ft = font(F_CAPS, 104)
    tt = tr_upper(title)
    tw = text_width(tt, ft, 10)
    if tw > 1700:
        ft = font(F_CAPS, 84)
        tw = text_width(tt, ft, 8)
    draw_tracked(d, ((W - tw) / 2, 430), tt, ft, CREAM + (255,), 10 if ft.size == 104 else 8)
    ornament(d, W // 2, 600, 210)
    fy = font(F_ITAL, 50)
    yw = fy.getlength(years)
    d.text(((W - yw) / 2, 630), years, font=fy, fill=(214, 200, 172, 255))
    out = Image.alpha_composite(bg.convert("RGBA"), with_shadow(L, 10, 200))
    return np.asarray(out.convert("RGB"))


@functools.lru_cache(maxsize=None)
def title_frame():
    T = cfg("TITLE")
    c, _, _ = canvas(T["image"], "fill")
    bg = cover(c, W, H).astype(np.float32) * 0.30
    # push the portrait to the right, darken left
    grad = np.clip(np.linspace(0.25, 1.15, W), 0, 1)[None, :, None]
    bg = (bg * grad).astype(np.uint8)
    L = rgba_layer()
    d = ImageDraw.Draw(L)
    t = T["name"]
    size, track = 168, 22
    while text_width(t, font(F_CAPS, size), track) > 1640:
        size -= 6
        track = max(10, track - 1)
    f = font(F_CAPS, size)
    w = text_width(t, f, track)
    draw_tracked(d, ((W - w) / 2, 360 + (168 - size) * 0.6), t, f, CREAM + (255,), track)
    ornament(d, W // 2, 590, 260)
    fs = font(F_ITAL, 62)
    s = T["subtitle"]
    sw = fs.getlength(s)
    d.text(((W - sw) / 2, 620), s, font=fs, fill=(220, 204, 170, 255))
    fy = font(F_CAPS, 32)
    y = T["years"]
    yw = text_width(y, fy, 10)
    draw_tracked(d, ((W - yw) / 2, 730), y, fy, GOLD + (255,), 10)
    out = Image.alpha_composite(Image.fromarray(bg).convert("RGBA"), with_shadow(L, 12, 230))
    return np.asarray(out.convert("RGB"))


@functools.lru_cache(maxsize=None)
def end_layer():
    E = cfg("END")
    L = rgba_layer()
    d = ImageDraw.Draw(L)
    f = font(F_CAPS, 64)
    t = E["name"]
    w = text_width(t, f, 8)
    draw_tracked(d, ((W - w) / 2, 150), t, f, CREAM + (255,), 8)
    ornament(d, W // 2, 250, 200)
    fy = font(F_ITAL, 48)
    y = E["years"]
    d.text(((W - fy.getlength(y)) / 2, 272), y, font=fy, fill=(214, 200, 172, 255))
    return layer_to_np(with_shadow(L, 10, 230))


# ------------------------------------------------------------------ map
def MAPCFG():
    return cfg("MAP")


def proj(lon, lat):
    P = MAPCFG()["proj"]
    return (P["x0"] + (lon - P["lon0"]) * P["kx"] * P["scale"], P["y0"] + (P["lat0"] - lat) * P["scale"])


def route_cities():
    return MAPCFG()["route"]


@functools.lru_cache(maxsize=None)
def map_base():
    M = MAPCFG()
    img = Image.fromarray(dark_paper(11)).convert("RGBA")
    land = land_layer()
    if land is not None:
        img = Image.alpha_composite(img, land)
    L = rgba_layer()
    d = ImageDraw.Draw(L)
    g = M["grid"]
    for lon in np.arange(g["lon"][0], g["lon"][1] + 0.01, g["lon"][2]):
        pts = [proj(lon, la) for la in np.linspace(g["lat"][0], g["lat"][1], 30)]
        d.line(pts, fill=(206, 172, 108, 28), width=1)
    for lat in np.arange(g["lat"][0], g["lat"][1] + 0.01, g["lat"][2]):
        pts = [proj(lo, lat) for lo in np.linspace(g["lon"][0], g["lon"][1], 40)]
        d.line(pts, fill=(206, 172, 108, 28), width=1)
    ft = font(F_CAPS, 44)
    tt = tr_upper(M["title"])
    tw = text_width(tt, ft, 10)
    draw_tracked(d, ((W - tw) / 2, 90), tt, ft, CREAM + (255,), 10)
    ornament(d, W // 2, 170, 180)
    fs = font(F_ITAL, 40 if not cfg("BURN_SUBS", False) else 34)
    s = M["footer"]
    fy = 200 if cfg("BURN_SUBS", False) else 930  # keep clear of burned-in subtitles
    d.text(((W - fs.getlength(s)) / 2, fy), s, font=fs, fill=(214, 200, 172, 255))
    for name, lo, la in M.get("refs", []):
        mx, my = proj(lo, la)
        d.ellipse([mx - 5, my - 5, mx + 5, my + 5], fill=(160, 150, 130, 140))
        d.text((mx - 40, my + 14), name, font=font(F_ITAL, 30), fill=(170, 160, 140, 150))
    for name, lo, la in M.get("texts", []):
        mx, my = proj(lo, la)
        fz = font(F_CAPS, 30)
        tn = tr_upper(name)
        d.text((mx - text_width(tn, fz, 0) / 2, my), tn, font=fz, fill=(206, 172, 108, 90))
    out = Image.alpha_composite(img, L)
    return np.asarray(out.convert("RGB"))


@functools.lru_cache(maxsize=None)
def land_layer():
    """Faint land silhouette from the global_land_mask package (optional)."""
    try:
        from global_land_mask import globe
    except Exception:
        return None
    P = MAPCFG()["proj"]
    xs = np.arange(0, W, 2)
    ys = np.arange(0, H, 2)
    X, Y = np.meshgrid(xs, ys)
    lon = P["lon0"] + (X - P["x0"]) / (P["kx"] * P["scale"])
    lat = P["lat0"] - (Y - P["y0"]) / P["scale"]
    ok = (lat > -89) & (lat < 89) & (lon > -180) & (lon < 180)
    m = np.zeros(X.shape, bool)
    m[ok] = globe.is_land(lat[ok], lon[ok])
    m = cv2.resize(m.astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)
    m = cv2.GaussianBlur(m, (0, 0), 1.2)
    edge = np.clip(np.abs(cv2.Laplacian(m, cv2.CV_32F, ksize=3)) * 3, 0, 1)
    a = np.clip(m * 38 + edge * 110, 0, 255).astype(np.uint8)
    rgba = np.zeros((H, W, 4), np.uint8)
    rgba[..., 0], rgba[..., 1], rgba[..., 2] = 206, 172, 108
    rgba[..., 3] = a
    return Image.fromarray(rgba, "RGBA")


def route_points():
    M = MAPCFG()
    pts = [proj(c[1], c[2]) for c in route_cities()]
    out = []
    for a, b in zip(pts[:-1], pts[1:]):
        seg_len = math.hypot(b[0] - a[0], b[1] - a[1])
        curve = M.get("curve", -18)
        bend = curve * seg_len if abs(curve) < 1 else curve
        for s in np.linspace(0, 1, 40, endpoint=False):
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + bend
            x = (1 - s) ** 2 * a[0] + 2 * (1 - s) * s * mx + s * s * b[0]
            y = (1 - s) ** 2 * a[1] + 2 * (1 - s) * s * my + s * s * b[1]
            out.append((x, y))
    out.append(pts[-1])
    return out


@functools.lru_cache(maxsize=None)
def city_label(name, x, y, below=False, right=False):
    L = rgba_layer()
    d = ImageDraw.Draw(L)
    f = font(F_CAPS, 36)
    t = tr_upper(name)
    w = text_width(t, f, 4)
    if right:  # beside the marker, e.g. where the route arrives from above
        xx, yy = min(x + 28, W - w - 40), y - 30
    else:
        xx, yy = min(max(x - w / 2, 40), W - w - 40), (y + 22 if below else y - 62)
    draw_tracked(d, (xx, yy), t, f, CREAM + (255,), 4)
    return layer_to_np(with_shadow(L, 5, 220))


def map_frame(p):
    fr = map_base().copy()
    pts = route_points()
    kv = (len(pts) + 12) * ease_io(min(1.0, p * 1.15))  # +12: the last city's label still gets its fade-in
    k = max(1, min(len(pts), int(kv)))
    arr = np.array(pts[:k], np.float32)
    # dashed route
    for i in range(0, k - 1, 2):
        cv2.line(fr, tuple(np.int32(arr[i] * 16)), tuple(np.int32(arr[i + 1] * 16)), GOLD, 4, cv2.LINE_AA, shift=4)
    head = arr[-1]
    cv2.circle(fr, tuple(np.int32(head * 16)), 10 * 16, (240, 220, 170), -1, cv2.LINE_AA, shift=4)
    seg = 40
    for i, c in enumerate(route_cities()):
        name, lo, la = c[0], c[1], c[2]
        below = len(c) > 3 and c[3] == "below"
        right = len(c) > 3 and c[3] == "right"
        if i * seg <= k:
            x, y = proj(lo, la)
            cv2.circle(fr, (int(x * 16), int(y * 16)), 9 * 16, CREAM, -1, cv2.LINE_AA, shift=4)
            cv2.circle(fr, (int(x * 16), int(y * 16)), 15 * 16, GOLD, 2, cv2.LINE_AA, shift=4)
            appear = min(1.0, (kv - i * seg) / 12.0 + (1 if i == 0 else 0))
            blend(fr, city_label(name, x, y, below, right), appear)
    return fr


# ------------------------------------------------------------------ film look
class Film:
    def __init__(self, seed=0):
        rng = np.random.default_rng(seed)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        v = np.clip(1.0 - 0.42 * np.clip(r - 0.35, 0, None) ** 1.6, 0, 1)
        self.vig = np.repeat((v * 255)[..., None], 3, 2).astype(np.uint8)
        self.grain = []
        for i in range(12):
            g = rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32)
            g = cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR)
            g = np.clip(128 + g * 5.0, 0, 255).astype(np.uint8)
            self.grain.append(cv2.merge([g, g, g]))
        n = 420
        self.fl = dict(x=rng.uniform(0, W, n), y=rng.uniform(0, H, n), r=rng.uniform(0.8, 4.2, n) ** 1.3 * 0.75,
                       v=rng.uniform(35, 130, n), a=rng.uniform(8, 40, n), w=rng.uniform(0.3, 1.2, n),
                       ph=rng.uniform(0, 6.28, n), b=rng.uniform(120, 255, n))

    def snow(self, frame, t, inten):
        if inten <= 0.01:
            return frame
        f = self.fl
        ov = np.zeros((H, W), np.uint8)
        ys = (f["y"] + f["v"] * t) % (H + 40) - 20
        xs = (f["x"] + f["a"] * np.sin(f["w"] * t + f["ph"]) + 25 * t) % (W + 40) - 20
        for x, y, r, b in zip(xs, ys, f["r"], f["b"]):
            cv2.circle(ov, (int(x * 4), int(y * 4)), max(1, int(r * 4)), int(b), -1, cv2.LINE_AA, shift=2)
        ov = cv2.GaussianBlur(ov, (0, 0), 1.1)
        ov = (ov.astype(np.float32) * (0.85 * inten)).astype(np.uint8)
        return cv2.add(frame, cv2.merge([ov, ov, ov]))

    def finish(self, frame, fi, t, fade=1.0):
        flick = 1.0 + 0.010 * math.sin(t * 17.3) + 0.008 * math.sin(t * 7.1 + 1.3) + 0.006 * math.sin(t * 31.7)
        frame = cv2.multiply(frame, self.vig, scale=flick * fade / 255.0)
        g = self.grain[(fi // 2) % len(self.grain)]
        frame = cv2.addWeighted(frame, 1.0, g, 0.5, -128 * 0.5)
        rng = np.random.default_rng(fi * 7919 + 13)
        if rng.random() < 0.18:
            for _ in range(rng.integers(1, 4)):
                x, y = int(rng.uniform(0, W)), int(rng.uniform(0, H))
                col = (20, 18, 15) if rng.random() < 0.6 else (225, 215, 195)
                cv2.circle(frame, (x, y), int(rng.integers(1, 3)), col, -1, cv2.LINE_AA)
        if (fi // 3) % 97 == 41:
            x = int(np.random.default_rng(fi // 3).uniform(100, W - 100))
            cv2.line(frame, (x, 0), (x + int(rng.integers(-6, 6)), H), (200, 190, 170), 1, cv2.LINE_AA)
        return frame


# ------------------------------------------------------------------ shot splitting
def alt_framing(v, mode, i, small):
    f = v.get("focus") or ((0.5, 0.35) if mode == "framed" else (0.5, 0.5))
    if mode == "framed":
        z = 1.22 if small else 1.5
        return [{"move": "in", "zoom": z, "focus": f}, {"move": "out", "zoom": min(z, 1.3), "focus": f}][(i - 1) % 2]
    opts = [{"move": "left" if v.get("move") == "right" else "right", "zoom": 1.28, "focus": (0.5, f[1])},
            {"move": "in", "zoom": 1.32, "focus": (0.3 if f[0] >= 0.5 else 0.7, f[1])}]
    return opts[(i - 1) % 2]


def split_visuals(vis, ev, max_len=None, target=9.5):
    """Long shots are cut into several framings of the same picture to keep the pace up."""
    max_len = max_len or cfg("SHOT_MAX", 13.0)  # projects with text cards raise this so cards are never re-framed
    out = []
    end_start = ev["end"]["start"] if ev.get("end") else 1e9
    for v in vis:
        dur = v["end"] - v["start"]
        if v["img"] == "__map__" or v.get("move") == "pan" or dur <= max_len or v["start"] <= end_start < v["end"]:
            out.append(v)
            continue
        img = load_img(v["img"])
        mode = auto_mode(img, v.get("mode"))
        small = img.shape[1] < 600
        n = int(math.ceil(dur / target))
        b = np.linspace(v["start"], v["end"], n + 1)
        for i in range(n):
            p = dict(v)
            p["start"], p["end"] = float(b[i]), float(b[i + 1])
            if i > 0:
                p.update(alt_framing(v, mode, i, small))
            out.append(p)
    return out


# ------------------------------------------------------------------ frame compositor
class Composer:
    def __init__(self, ev, overlays=True):
        self.ev = ev
        self.overlays = overlays  # False: picture only (Shorts draw their own text)
        self.cues = []
        if overlays and cfg("BURN_SUBS", False):
            import mix
            self.cues = mix.build_cues(ev)
            self._cue_i = 0
        self.film = Film(0)
        self.vis = split_visuals(ev["visuals"], ev)
        snow = []
        state, t0 = False, 0
        for f in sorted(ev["fx"], key=lambda e: e["t"]):
            if f["name"] != "snow":
                continue
            if f["on"] and not state:
                state, t0 = True, f["t"]
            elif not f["on"] and state:
                snow.append((t0, f["t"]))
                state = False
        if state:
            snow.append((t0, ev["total"]))
        self.snow = snow

    def cue_at(self, t):
        import bisect
        if not hasattr(self, "_cue_starts"):
            self._cue_starts = [c["a"] for c in self.cues]
        i = bisect.bisect_right(self._cue_starts, t) - 1
        if 0 <= i < len(self.cues) and t < self.cues[i]["b"]:
            return self.cues[i]
        return None

    def snow_int(self, t):
        best = 0.0
        for a, b in self.snow:
            best = max(best, min(ease((t - a) / 2.0), ease((b - t) / 2.0)))
        return best

    def frame(self, fi):
        t = fi / FPS
        ev = self.ev
        out = None
        # chapter / title cards
        for c in ev["chapters"]:
            if c["start"] <= t < c["end"]:
                card = chapter_frame(c["no"], c["title"], c["years"])
                p = (t - c["start"]) / (c["end"] - c["start"])
                z = 1.0 + 0.045 * p
                M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, z)
                out = cv2.warpAffine(card, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
                a = min(ease((t - c["start"] - 0.5) / 0.9), ease((c["end"] - t) / 0.7))
                out = cv2.convertScaleAbs(out, alpha=a)
                break
        if out is None and ev["title"] and ev["title"]["start"] <= t < ev["title"]["end"]:
            ti = ev["title"]
            card = title_frame()
            p = (t - ti["start"]) / (ti["end"] - ti["start"])
            M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, 1.0 + 0.06 * p)
            out = cv2.warpAffine(card, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            a = min(ease((t - ti["start"] - 0.3) / 1.2), ease((ti["end"] - t) / 0.9))
            out = cv2.convertScaleAbs(out, alpha=a)
        if out is None:
            act = [v for v in self.vis if v["start"] - XF / 2 <= t < v["end"] + XF / 2]
            if not act:
                out = np.zeros((H, W, 3), np.uint8)
            else:
                layers = []
                for v in act:
                    w = min(ease((t - (v["start"] - XF / 2)) / XF), ease(((v["end"] + XF / 2) - t) / XF))
                    layers.append((w, v))
                layers.sort(key=lambda x: x[1]["start"])
                out = draw_visual(layers[0][1], t)
                if len(layers) > 1:
                    top = draw_visual(layers[-1][1], t)
                    w = layers[-1][0]
                    out = cv2.addWeighted(out, 1 - w, top, w, 0)
                else:
                    # fade from/to black around chapter cards
                    w = layers[0][0]
                    v = layers[0][1]
                    near_card = any(abs(v["start"] - c["end"]) < 0.01 or abs(v["end"] - c["start"] - 0.6) < 0.01
                                    for c in ev["chapters"]) or (ev["title"] and (
                        abs(v["start"] - ev["title"]["end"]) < 0.01 or abs(v["end"] - ev["title"]["start"] - 0.6) < 0.01))
                    if w < 1 and (near_card or t < 2 or t > ev["total"] - 2):
                        out = cv2.convertScaleAbs(out, alpha=w)
        if not self.overlays:
            out = self.film.snow(out, t, self.snow_int(t))
            return self.film.finish(np.ascontiguousarray(out), fi, t, 1.0)
        # overlays
        dim = 1.0
        for q in ev["quotes"]:
            if q["start"] <= t < q["end"] + 0.6:
                dim = min(dim, 1 - 0.55 * min(ease((t - q["start"]) / 0.6), ease((q["end"] + 0.6 - t) / 0.6)))
        cn = ev.get("counter")
        if cn and cn["start"] <= t < cn["end"]:
            dim = min(dim, 1 - 0.6 * min(ease((t - cn["start"]) / 0.4), ease((cn["end"] - t) / 0.5)))
        en = ev.get("end")
        if en and t >= en["start"]:
            dim = min(dim, 1 - 0.45 * ease((t - en["start"]) / 2.0))
        if dim < 0.999:
            out = cv2.convertScaleAbs(out, alpha=dim)
        out = self.film.snow(out, t, self.snow_int(t))
        out = np.ascontiguousarray(out)
        for q in ev["quotes"]:
            if q["start"] <= t < q["end"] + 0.6:
                a = min(ease((t - q["start"] - 0.2) / 0.8), ease((q["end"] + 0.6 - t) / 0.6))
                blend(out, quote_layer(q["text"], q["source"]), a)
        for c in ev["captions"]:
            if c["start"] <= t < c["end"]:
                a = min(ease((t - c["start"]) / 0.7), ease((c["end"] - t) / 0.8))
                blend(out, caption_layer(c["text"]), a)
        if cn and cn["start"] <= t < cn["end"]:
            a = min(ease((t - cn["start"]) / 0.4), ease((cn["end"] - t) / 0.5))
            blend(out, counter_layer(cn["text"]), a)
        if en and t >= en["start"] + 1.0:
            blend(out, end_layer(), ease((t - en["start"] - 1.0) / 1.5))
        if self.cues:
            if not hasattr(self, "_grad"):
                g = np.ones((H, 1, 1), np.float32)
                g[H - 330:, 0, 0] = np.linspace(1.0, 0.5, 330) ** 1.3
                self._grad = (np.repeat(np.repeat(g, W, 1), 3, 2) * 255).astype(np.uint8)
            out[H - 330:] = cv2.multiply(out[H - 330:], self._grad[H - 330:], scale=1 / 255.0)
            in_quote = any(q["start"] <= t < q["end"] + 0.6 for q in ev["quotes"])
            in_counter = cn and cn["start"] <= t < cn["end"]
            if not in_quote and not in_counter:
                c = self.cue_at(t)
                if c is not None:
                    ws = tuple(w for _, _, w in c["words"])
                    active = -1
                    for k, (s0, e0, _) in enumerate(c["words"]):
                        if s0 - 0.02 <= t:
                            active = k
                    blend(out, subtitle_layer(ws, c["split"], active), 1.0)
        fade = min(1.0, ease(t / 1.2), ease((ev["total"] - t) / 2.5))
        return self.film.finish(out, fi, t, fade)


def render_range(args):
    f0, f1, out_path, crf, preset, scale = args
    ev = json.load(open(os.path.join(BUILD, "timeline.json")))
    comp = Composer(ev)
    vf = [] if scale == 1 else ["-vf", f"scale={int(W*scale)//2*2}:{int(H*scale)//2*2}"]
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", *vf, "-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-pix_fmt", "yuv420p",
           "-threads", "2", out_path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fi in range(f0, f1):
        p.stdin.write(comp.frame(fi).tobytes())
        if (fi - f0) % 600 == 0:
            print(f"[{os.path.basename(out_path)}] {fi - f0}/{f1 - f0}", flush=True)
    p.stdin.close()
    p.wait()
    return out_path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chunks", type=int, default=4)
    ap.add_argument("--start", type=float)
    ap.add_argument("--end", type=float)
    ap.add_argument("--out", default=os.path.join(BUILD, "video.mp4"))
    ap.add_argument("--crf", type=int, default=20)
    ap.add_argument("--preset", default="medium")
    ap.add_argument("--scale", type=float, default=1.0)
    ap.add_argument("--frame", type=float, help="write a single PNG still at this time")
    a = ap.parse_args()
    ev = json.load(open(os.path.join(BUILD, "timeline.json")))
    if a.frame is not None:
        comp = Composer(ev)
        fr = comp.frame(int(a.frame * FPS))
        cv2.imwrite(a.out, cv2.cvtColor(fr, cv2.COLOR_RGB2BGR))
        return
    f_start = int((a.start or 0) * FPS)
    f_end = int((a.end if a.end is not None else ev["total"]) * FPS)
    n = a.chunks
    bounds = np.linspace(f_start, f_end, n + 1).astype(int)
    parts = [(int(bounds[i]), int(bounds[i + 1]), os.path.join(BUILD, f"part_{i:02d}.mp4"), a.crf, a.preset, a.scale)
             for i in range(n)]
    with ProcessPoolExecutor(n) as ex:
        outs = list(ex.map(render_range, parts))
    lst = os.path.join(BUILD, "parts.txt")
    with open(lst, "w") as f:
        for o in outs:
            f.write(f"file '{o}'\n")
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                           "-c", "copy", a.out])
    print("wrote", a.out)


if __name__ == "__main__":
    main()
