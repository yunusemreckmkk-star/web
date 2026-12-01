"""YouTube Shorts üretici: kitap alıntıları ve şiirler.

Kullanım:
    python3 make_shorts.py                # tüm videolar
    python3 make_shorts.py anlatamiyorum  # tek video
    python3 make_shorts.py --preview      # sadece önizleme kareleri (PNG)
    python3 make_shorts.py --set=alintilar  # alintilar.py içindeki seti üret
"""
import math
import subprocess
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

import importlib

import synth

SET = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--set=")), "videos")
VIDEOS = importlib.import_module(SET).VIDEOS

W, H, FPS = 1080, 1920, 30
ROOT = Path(__file__).parent
FONT_DIR = ROOT / "fonts"
OUT = ROOT / "output" / ("" if SET == "videos" else SET)
TEXT_CENTER_Y = 860       # Shorts arayüzünün altta kapladığı alanın üstünde kal
MAX_TEXT_W = 800

FONT_FILES = {
    "lora": "Lora.ttf", "lora-i": "LoraItalic.ttf",
    "cormorant": "Cormorant.ttf", "cormorant-i": "CormorantItalic.ttf",
    "playfair": "Playfair.ttf", "playfair-i": "PlayfairItalic.ttf",
    "garamond": "EBGaramond.ttf", "garamond-i": "EBGaramondItalic.ttf",
    "montserrat": "Montserrat.ttf",
}
_font_cache = {}


def font(name, size, weight=400):
    key = (name, size, weight)
    if key not in _font_cache:
        f = ImageFont.truetype(str(FONT_DIR / FONT_FILES[name]), size)
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
        _font_cache[key] = f
    return _font_cache[key]


def tr_upper(s):
    return s.replace("i", "İ").replace("ı", "I").upper()


def ease(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def ease_io(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


# ====================================================================== metin
def parse_markup(s):
    """'Dünya *kimseye kalmaz*' -> [('Dünya ', False), ('kimseye kalmaz', True)]"""
    parts = s.split("*")
    return [(p, i % 2 == 1) for i, p in enumerate(parts) if p]


def plain(s):
    return s.replace("*", "")


def text_image(segments, fnt, color, accent, shadow, pad=40, tracking=0):
    """Renkli segmentlerden gölgeli RGBA görsel üretir. (img, pad) döner."""
    asc, desc = fnt.getmetrics()
    if tracking:
        width = sum(fnt.getlength(c) + tracking for seg, _ in segments for c in seg) - tracking
    else:
        width = sum(fnt.getlength(seg) for seg, _ in segments)
    w, h = int(width + 2 * pad), int(asc + desc + 2 * pad)
    mask = Image.new("L", (w, h), 0)
    col = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dm, dc = ImageDraw.Draw(mask), ImageDraw.Draw(col)
    x = pad
    for seg, acc in segments:
        fill = accent if acc else color
        chars = seg if tracking else [seg]
        for c in chars:
            dm.text((x, pad), c, font=fnt, fill=255)
            dc.text((x, pad), c, font=fnt, fill=fill)
            x += fnt.getlength(c) + (tracking if tracking else 0)
    if shadow is None:
        return col, pad
    sh_color, blur, alpha = shadow
    sh = mask.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * alpha))
    base = Image.new("RGBA", (w, h), sh_color + (0,))
    base.putalpha(sh)
    base.alpha_composite(col)
    return base, pad


class El:
    """Zamanlamalı ekran öğesi."""

    def __init__(self, img, x, y, t_in, fade_in=0.8, dy=0, t_out=1e9, fade_out=0.7):
        self.img, self.x, self.y = img, int(x), int(y)
        self.t_in, self.fade_in, self.dy = t_in, fade_in, dy
        self.t_out, self.fade_out = t_out, fade_out
        self.alpha_ch = img.getchannel("A")

    def draw(self, frame, t):
        a_in = ease((t - self.t_in) / self.fade_in) if t >= self.t_in else 0.0
        a_out = 1 - ease_io((t - self.t_out) / self.fade_out) if t > self.t_out else 1.0
        a = a_in * a_out
        if a <= 0.003:
            return
        y = self.y + self.dy * (1 - a_in)
        img = self.img
        if a < 0.997:
            img = img.copy()
            img.putalpha(self.alpha_ch.point([int(v * a) for v in range(256)]))
        frame.alpha_composite(img, (self.x, int(round(y))))


# ====================================================================== düzen
def header_el(theme, label, t_end):
    f = font("montserrat", 30, 600)
    img, pad = text_image([(tr_upper(label), False)], f, theme["accent"], theme["accent"], None, pad=4, tracking=9)
    line_w, gap = 56, 26
    w = img.width + 2 * (line_w + gap)
    canvas = Image.new("RGBA", (w, img.height), (0, 0, 0, 0))
    canvas.alpha_composite(img, (line_w + gap, 0))
    d = ImageDraw.Draw(canvas)
    cy = img.height // 2 + 1
    lc = theme["accent"] + (170,)
    d.line([(0, cy), (line_w, cy)], fill=lc, width=2)
    d.line([(w - line_w, cy), (w, cy)], fill=lc, width=2)
    return El(canvas, (W - w) / 2, 300, 0.15, 1.0, dy=-10, t_out=t_end, fade_out=0.9)


def author_el(theme, author, work, y, t_in, t_end):
    fa = font(theme["author_font"], 46, theme.get("author_weight", 500))
    fw = font(theme["work_font"], 34, 400)
    shadow = theme["shadow"]
    ia, pa = text_image([("— " + author, False)], fa, theme["text"], theme["accent"], shadow)
    iw, pw = text_image([(work, False)], fw, theme["muted"], theme["accent"], shadow)
    w = max(ia.width, iw.width)
    gap = -2 * pw + 14
    canvas = Image.new("RGBA", (w, ia.height + iw.height + gap), (0, 0, 0, 0))
    canvas.alpha_composite(ia, ((w - ia.width) // 2, 0))
    canvas.alpha_composite(iw, ((w - iw.width) // 2, ia.height + gap))
    return El(canvas, (W - w) / 2, y - pa, t_in, 1.2, dy=14, t_out=t_end, fade_out=0.9)


def fit_font(theme, lines, start, stop=38, max_w=MAX_TEXT_W):
    for size in range(start, stop - 1, -2):
        f = font(theme["font"], size, theme.get("weight", 400))
        if all(f.getlength(plain(l)) <= max_w for l in lines):
            return f, size
    return font(theme["font"], stop, theme.get("weight", 400)), stop


def build_poem(v, theme):
    stanzas = v["stanzas"]
    f, size = fit_font(theme, [l for st in stanzas for l in st], v.get("size", 64), max_w=v.get("max_w", MAX_TEXT_W))
    lh = int(size * 1.52)
    max_h = max(len(st) for st in stanzas) * lh
    shadow = theme["shadow"]
    els = []
    t = 0.7
    pace = v.get("pace", 1.0)
    stanza_groups = []
    for si, st in enumerate(stanzas):
        y0 = TEXT_CENTER_Y - len(st) * lh / 2
        group = []
        for li, line in enumerate(st):
            img, pad = text_image(parse_markup(line), f, theme["text"], theme["accent"], shadow)
            x = (W - (img.width - 2 * pad)) / 2 - pad
            el = El(img, x, y0 + li * lh - pad, t, 1.0, dy=22)
            els.append(el)
            group.append(el)
            t += (0.75 + 0.052 * len(plain(line))) * pace
        last = si == len(stanzas) - 1
        hold = v.get("final_hold", 4.5) if last else v.get("hold", 2.4)
        stanza_groups.append((group, t + hold))
        t += hold + (0 if last else 1.0)
    total = t + 0.4
    for group, t_out in stanza_groups[:-1]:
        for el in group:
            el.t_out = t_out
    for el in stanza_groups[-1][0]:
        el.t_out = total - 1.2
    return els, total, TEXT_CENTER_Y + max_h / 2 + 70


def build_prose(v, theme):
    raw = v["text"]
    # kelimelere ayır (vurgu bilgisiyle), \n zorunlu satır sonu
    tokens = []
    for para in raw.split("\n"):
        for seg, acc in parse_markup(para):
            for w in seg.split():
                tokens.append((w, acc))
        tokens.append(("\n", False))
    tokens.pop()

    def layout(fnt):
        lines, cur, cur_w = [], [], 0
        sp = fnt.getlength(" ")
        for w, acc in tokens:
            if w == "\n":
                lines.append(cur)
                cur, cur_w = [], 0
                continue
            ww = fnt.getlength(w)
            if cur and cur_w + sp + ww > MAX_TEXT_W:
                lines.append(cur)
                cur, cur_w = [], 0
            cur.append((w, acc, ww))
            cur_w += (sp if len(cur) > 1 else 0) + ww
        lines.append(cur)
        return lines, sp

    hard_lines = raw.count("\n") + 1
    size = v.get("size", 76)
    while True:
        f = font(theme["font"], size, theme.get("weight", 400))
        lines, sp = layout(f)
        no_soft_wrap = "\n" not in raw or len(lines) == hard_lines
        if (len(lines) <= v.get("max_lines", 6) and no_soft_wrap) or size <= 48:
            break
        size -= 2
    lh = int(size * 1.42)
    block_h = len(lines) * lh
    y0 = TEXT_CENTER_Y - block_h / 2
    shadow = theme["shadow"]
    els = []
    t = 1.0
    per_word = v.get("per_word", 0.3)
    for li, line in enumerate(lines):
        lw = sum(w for _, _, w in line) + sp * (len(line) - 1)
        x = (W - lw) / 2
        for w, acc, ww in line:
            img, pad = text_image([(w, acc)], f, theme["text"], theme["accent"], shadow)
            els.append(El(img, x - pad, y0 + li * lh - pad, t, 0.7, dy=16))
            x += ww + sp
            t += per_word
            if w[-1] in ",;:":
                t += 0.3
            elif w[-1] in ".!?…":
                t += 0.6
    total = t + v.get("hold", 5.0)
    for el in els:
        el.t_out = total - 1.2
    # büyük dekoratif tırnak
    qf = font("playfair", 300, 700)
    q, qp = text_image([("“", False)], qf, theme["accent"], theme["accent"], None, pad=10)
    q.putalpha(q.getchannel("A").point(lambda a: int(a * theme.get("quote_alpha", 0.35))))
    els.insert(0, El(q, (W - q.width) / 2, y0 - 300, 0.3, 1.4, dy=-16, t_out=total - 1.2))
    return els, total, y0 + block_h + 60


# ====================================================================== arka planlar
def vertical_gradient(stops):
    """stops: [(pozisyon 0..1, (r,g,b)), ...]"""
    ys = np.linspace(0, 1, H)
    pos = [p for p, _ in stops]
    cols = np.array([c for _, c in stops], dtype=np.float32)
    g = np.stack([np.interp(ys, pos, cols[:, i]) for i in range(3)], axis=1)
    return np.repeat(g[:, None, :], W, axis=1)


def radial(cx, cy, radius, power=2.0):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / radius
    return np.clip(1 - d, 0, 1) ** power


def to_img(arr):
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")


def glow_sprite(r, color, alpha, core=0.6, blur_frac=0.5):
    s = int(r * 4 + 8)
    im = Image.new("RGBA", (s, s), color + (0,))
    m = Image.new("L", (s, s), 0)
    d = ImageDraw.Draw(m)
    c = s / 2
    d.ellipse([c - r, c - r, c + r, c + r], fill=int(255 * alpha))
    m = m.filter(ImageFilter.GaussianBlur(max(1, r * blur_frac)))
    if core:
        m2 = Image.new("L", (s, s), 0)
        rr = max(1, r * 0.35)
        ImageDraw.Draw(m2).ellipse([c - rr, c - rr, c + rr, c + rr], fill=int(255 * alpha * core))
        m = ImageChops.add(m, m2.filter(ImageFilter.GaussianBlur(max(0.6, rr * 0.4))))
    im.putalpha(m)
    return im


def bokeh_sprite(r, color, alpha):
    s = int(r * 2 + 24)
    m = Image.new("L", (s, s), 0)
    d = ImageDraw.Draw(m)
    c = s / 2
    d.ellipse([c - r, c - r, c + r, c + r], fill=int(255 * alpha * 0.55))
    d.ellipse([c - r, c - r, c + r, c + r], outline=int(255 * alpha), width=max(2, int(r * 0.06)))
    m = m.filter(ImageFilter.GaussianBlur(2 + r * 0.04))
    im = Image.new("RGBA", (s, s), color + (0,))
    im.putalpha(m)
    return im


def alpha_levels(sprite, n=5):
    a = sprite.getchannel("A")
    out = []
    for k in range(1, n + 1):
        s = sprite.copy()
        s.putalpha(a.point(lambda v, f=k / n: int(v * f)))
        out.append(s)
    return out


def paste(frame, sprite, x, y):
    x, y = int(x - sprite.width / 2), int(y - sprite.height / 2)
    if x >= W or y >= H or x + sprite.width <= 0 or y + sprite.height <= 0:
        return
    if x < 0 or y < 0 or x + sprite.width > W or y + sprite.height > H:
        l, t = max(0, -x), max(0, -y)
        r, b = min(sprite.width, W - x), min(sprite.height, H - y)
        sprite = sprite.crop((l, t, r, b))
        x, y = x + l, y + t
    frame.alpha_composite(sprite, (x, y))


def fractal_noise(w, h, rng, octaves=((6, 1.0), (14, 0.5), (34, 0.25), (80, 0.12))):
    acc = np.zeros((h, w), np.float32)
    for cells, amp in octaves:
        small = rng.random((max(2, int(cells * h / w)), cells)).astype(np.float32)
        im = Image.fromarray((small * 255).astype(np.uint8), "L").resize((w, h), Image.BICUBIC)
        acc += np.asarray(im, np.float32) / 255 * amp
    acc -= acc.min()
    return acc / acc.max()


class RainBG:
    def __init__(self, dur, rng):
        g = vertical_gradient([(0, (14, 22, 44)), (0.55, (8, 12, 26)), (1, (3, 4, 9))])
        g += radial(540, 820, 950, 1.8)[..., None] * np.array([30, 48, 82], np.float32)
        self.base = to_img(g)
        cols = [(255, 190, 120), (120, 200, 255), (255, 150, 110), (170, 220, 255), (255, 220, 160)]
        self.bokeh = []
        for _ in range(26):
            r = rng.uniform(30, 120)
            y = rng.uniform(1250, 1900) if rng.random() < 0.7 else rng.uniform(-80, 190)
            self.bokeh.append(dict(sp=bokeh_sprite(r, cols[rng.integers(len(cols))], rng.uniform(0.12, 0.32)),
                                   x=rng.uniform(-50, W + 50), y=y, ph=rng.uniform(0, 6.28),
                                   amp=rng.uniform(6, 22), vx=rng.uniform(-6, 6)))
        self.layers = []
        for n, (vmin, vmax), (lmin, lmax), a, wdt in [(140, (500, 800), (14, 26), 55, 1), (60, (900, 1300), (30, 55), 85, 2)]:
            self.layers.append(dict(x=rng.uniform(0, W / 2, n), y=rng.uniform(0, H / 2, n), v=rng.uniform(vmin, vmax, n),
                                    l=rng.uniform(lmin, lmax, n), a=a, w=wdt))

    def render(self, t, frame_idx):
        f = self.base.copy()
        for b in self.bokeh:
            paste(f, b["sp"], b["x"] + b["vx"] * t + math.sin(t * 0.25 + b["ph"]) * b["amp"],
                  b["y"] + math.cos(t * 0.2 + b["ph"]) * b["amp"] * 0.6)
        rain = Image.new("RGBA", (W // 2, H // 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(rain)
        for L in self.layers:
            ys = (L["y"] + L["v"] * t / 2) % (H / 2 + 60) - 30
            xs = (L["x"] + 0.12 * L["v"] * t / 2) % (W / 2 + 40) - 20
            for x, y, l in zip(xs, ys, L["l"]):
                d.line([(x, y), (x + 0.12 * l, y + l)], fill=(185, 205, 235, L["a"]), width=L["w"])
        f.alpha_composite(rain.resize((W, H), Image.BILINEAR))
        return f


class PaperBG:
    def __init__(self, dur, rng):
        self.dur = dur
        tw, th = int(W * 1.1), int(H * 1.1)
        n1 = fractal_noise(tw, th, rng)
        base = np.array([236, 224, 198], np.float32)
        arr = np.ones((th, tw, 3), np.float32) * base
        arr += (n1[..., None] - 0.5) * np.array([26, 24, 22], np.float32)
        arr += rng.normal(0, 3.2, (th, tw, 1)).astype(np.float32)
        yy, xx = np.mgrid[0:th, 0:tw].astype(np.float32)
        d = np.sqrt(((xx - tw / 2) / (tw / 2)) ** 2 + ((yy - th / 2) / (th / 2)) ** 2)
        burn = np.clip((d - 0.55) / 0.75, 0, 1) ** 1.6
        arr = arr * (1 - burn[..., None] * np.array([0.42, 0.48, 0.58], np.float32))
        img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
        # lifler ve kahve lekesi
        ov = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        for _ in range(500):
            x, y = rng.uniform(0, tw), rng.uniform(0, th)
            ang, ln = rng.uniform(0, 6.28), rng.uniform(8, 30)
            d.line([(x, y), (x + math.cos(ang) * ln, y + math.sin(ang) * ln)], fill=(120, 95, 60, int(rng.uniform(10, 28))), width=1)
        cx, cy, r = tw * 0.78, th * 0.86, 150
        d.ellipse([cx - r, cy - r, cx + r, cy + r * 0.95], outline=(140, 95, 50, 34), width=7)
        ov = ov.filter(ImageFilter.GaussianBlur(1.2))
        img.alpha_composite(ov)
        self.tex = img
        self.motes = [dict(sp=glow_sprite(rng.uniform(1.5, 3.5), (255, 245, 220), rng.uniform(0.4, 0.8), 0.5),
                           x=rng.uniform(0, W), y=rng.uniform(0, H), vx=rng.uniform(-8, 8), vy=rng.uniform(-14, -4),
                           ph=rng.uniform(0, 6.28)) for _ in range(40)]
        light = radial(0, 0, 1700, 2.2)[..., None] * np.array([40, 30, 12], np.float32)
        self.light = Image.fromarray(np.clip(light, 0, 255).astype(np.uint8), "RGB")

    def render(self, t, frame_idx):
        p = t / self.dur
        z = 1.0 + 0.055 * ease_io(p)
        tw, th = self.tex.size
        cw, ch = tw / z * (W / tw) * 1.1, th / z * (H / th) * 1.1
        cx, cy = tw / 2 + 20 * math.sin(p * 2), th / 2 - 25 * p
        f = self.tex.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((W, H), Image.BILINEAR)
        f = ImageChops.add(f.convert("RGB"), self.light).convert("RGBA")
        for m in self.motes:
            paste(f, m["sp"], (m["x"] + m["vx"] * t + 10 * math.sin(t * 0.7 + m["ph"])) % W, (m["y"] + m["vy"] * t) % H)
        return f


class GoldBG:
    def __init__(self, dur, rng):
        g = vertical_gradient([(0, (26, 14, 6)), (0.5, (16, 9, 5)), (1, (6, 4, 3))])
        g += radial(540, 760, 1050, 1.6)[..., None] * np.array([70, 40, 14], np.float32)
        self.base = to_img(g)
        rays = Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(rays)
        for x0, wdt, a in [(-200, 160, 60), (60, 90, 45), (260, 200, 38), (520, 110, 30)]:
            d.polygon([(x0, -100), (x0 + wdt, -100), (x0 + wdt + 1500, H + 100), (x0 + 900, H + 100)], fill=a)
        rays = rays.filter(ImageFilter.GaussianBlur(55))
        lit = np.asarray(self.base.convert("RGB"), np.float32) + (np.asarray(rays, np.float32) / 255)[..., None] * np.array([255, 196, 120], np.float32) * 0.55
        self.lit = to_img(lit)
        self.dust = []
        for _ in range(150):
            r = rng.uniform(1.2, 4.5) if rng.random() < 0.9 else rng.uniform(8, 18)
            sp = glow_sprite(r, (255, 210, 140), rng.uniform(0.5, 0.95) if r < 6 else rng.uniform(0.12, 0.22), 0.7 if r < 6 else 0)
            self.dust.append(dict(lv=alpha_levels(sp), x=rng.uniform(0, W), y=rng.uniform(0, H), vy=rng.uniform(-30, -8),
                                  sway=rng.uniform(8, 30), ph=rng.uniform(0, 6.28), tw=rng.uniform(0.6, 2.2)))

    def render(self, t, frame_idx):
        k = 0.55 + 0.45 * (0.5 + 0.5 * math.sin(t * 0.35))
        f = Image.blend(self.base, self.lit, k)
        for p in self.dust:
            lvl = int((0.5 + 0.5 * math.sin(t * p["tw"] + p["ph"])) * 4.99)
            paste(f, p["lv"][lvl], (p["x"] + math.sin(t * 0.5 + p["ph"]) * p["sway"]) % W, (p["y"] + p["vy"] * t) % (H + 40) - 20)
        return f


class WhiteNightBG:
    def __init__(self, dur, rng):
        self.dur = dur
        g = vertical_gradient([(0, (12, 16, 46)), (0.35, (36, 34, 86)), (0.62, (96, 74, 128)), (0.82, (196, 128, 142)), (1, (238, 176, 150))])
        self.base = to_img(g)
        self.stars = []
        for _ in range(170):
            y = rng.uniform(0, H * 0.55) * rng.uniform(0.3, 1)
            r = rng.uniform(0.8, 2.4)
            sp = glow_sprite(r, (255, 250, 240), rng.uniform(0.6, 1.0) * (1 - y / (H * 0.6)), 0.8)
            self.stars.append(dict(lv=alpha_levels(sp), x=rng.uniform(0, W), y=y, tw=rng.uniform(0.5, 2.5), ph=rng.uniform(0, 6.28)))
        cw, ch = W * 2, 760
        n = fractal_noise(cw, ch, rng, ((5, 1.0), (12, 0.5), (30, 0.25), (70, 0.12)))
        a = np.clip((n - 0.45) / 0.4, 0, 1) ** 1.5 * 70
        fade = np.sin(np.linspace(0, np.pi, ch))[:, None]
        cloud = np.zeros((ch, cw, 4), np.uint8)
        cloud[..., :3] = (255, 214, 224)
        cloud[..., 3] = (a * fade).astype(np.uint8)
        self.cloud = Image.fromarray(cloud, "RGBA")
        self.skyline = self._skyline(rng)
        self.meteor_t = dur * 0.42

    def _skyline(self, rng):
        im = Image.new("RGBA", (W, 420), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        col = (22, 18, 44, 255)
        x = -20
        while x < W:
            bw, bh = rng.uniform(50, 130), rng.uniform(90, 260)
            d.rectangle([x, 420 - bh, x + bw, 420], fill=col)
            for wy in np.arange(420 - bh + 18, 410, 28):
                for wx in np.arange(x + 10, x + bw - 14, 22):
                    if rng.random() < 0.22:
                        d.rectangle([wx, wy, wx + 8, wy + 12], fill=(255, 205, 140, int(rng.uniform(120, 230))))
            if rng.random() < 0.18:  # kubbe ve kule
                cx, top = x + bw / 2, 420 - bh
                d.ellipse([cx - bw * 0.32, top - bw * 0.42, cx + bw * 0.32, top + bw * 0.1], fill=col)
                d.line([(cx, top - bw * 0.42), (cx, top - bw * 0.42 - 70)], fill=col, width=4)
            x += bw - rng.uniform(0, 12)
        return im

    def render(self, t, frame_idx):
        f = self.base.copy()
        for s in self.stars:
            lvl = int((0.5 + 0.5 * math.sin(t * s["tw"] + s["ph"])) * 4.99)
            paste(f, s["lv"][lvl], s["x"], s["y"])
        off = int(t * 9) % W
        f.alpha_composite(self.cloud.crop((off, 0, off + W, self.cloud.height)), (0, 1080))
        mt = t - self.meteor_t
        if 0 <= mt <= 0.9:
            d = ImageDraw.Draw(f)
            hx, hy = 880 - mt * 900, 160 + mt * 380
            for k in range(14):
                a = int(230 * (1 - k / 14) * math.sin(math.pi * mt / 0.9))
                d.line([(hx + k * 18, hy - k * 7.6), (hx + (k + 1) * 18, hy - (k + 1) * 7.6)], fill=(255, 250, 235, a), width=3 if k < 3 else 2)
        f.alpha_composite(self.skyline, (0, H - self.skyline.height))
        return f


class PageBG:
    """Tek, sabit görsel: kitap sayfası (cilt gölgesi + sayfa kenarları)."""

    def __init__(self, dur, rng):
        paper = PaperBG(dur, rng)
        tw, th = paper.tex.size
        img = paper.tex.crop(((tw - W) // 2, (th - H) // 2, (tw - W) // 2 + W, (th - H) // 2 + H))
        img = ImageChops.add(img.convert("RGB"), paper.light).convert("RGBA")
        xs = np.arange(W, dtype=np.float32)
        spine = np.clip(1 - xs / 170, 0, 1) ** 2.2 * 120 + np.clip(1 - xs / 26, 0, 1) * 60
        sh = np.zeros((H, W, 4), np.uint8)
        sh[..., :3] = (60, 40, 22)
        sh[..., 3] = np.clip(spine, 0, 255).astype(np.uint8)[None, :]
        img.alpha_composite(Image.fromarray(sh, "RGBA"))
        d = ImageDraw.Draw(img)
        for k in range(7):  # sağ kenarda üst üste sayfa çizgileri
            x = W - 6 - k * 5
            d.line([(x, 0), (x, H)], fill=(150, 120, 85, 70 - k * 8), width=1)
        self.img = img

    def render(self, t, frame_idx):
        return self.img.copy()


BACKGROUNDS = {"rain": RainBG, "paper": PaperBG, "gold": GoldBG, "whitenight": WhiteNightBG, "page": PageBG}

THEMES = {
    "rain": dict(font="lora", weight=420, text=(238, 242, 250), accent=(150, 196, 255), muted=(170, 186, 210),
                 author_font="cormorant-i", author_weight=600, work_font="lora-i", shadow=((0, 0, 0), 10, 0.85),
                 vignette=0.55, grain=9),
    "paper": dict(font="playfair-i", weight=420, text=(40, 30, 22), accent=(138, 74, 34), muted=(96, 76, 58),
                  author_font="playfair", author_weight=600, work_font="garamond-i", shadow=((255, 248, 230), 6, 0.6),
                  vignette=0.25, grain=6, quote_alpha=0.30),
    "gold": dict(font="garamond", weight=500, text=(248, 234, 206), accent=(226, 176, 86), muted=(206, 178, 132),
                 author_font="garamond-i", author_weight=500, work_font="garamond-i", shadow=((0, 0, 0), 10, 0.8),
                 vignette=0.6, grain=8),
    "whitenight": dict(font="cormorant-i", weight=600, text=(255, 251, 255), accent=(255, 178, 198), muted=(236, 220, 238),
                       author_font="cormorant-i", author_weight=700, work_font="lora-i", shadow=((20, 10, 40), 12, 0.75),
                       vignette=0.4, grain=7, quote_alpha=0.45),
    "page": dict(font="playfair-i", weight=420, text=(38, 28, 20), accent=(138, 74, 34), muted=(96, 76, 58),
                 author_font="playfair", author_weight=600, work_font="garamond-i", shadow=((255, 248, 230), 6, 0.6),
                 vignette=0.22, grain=0, quote_alpha=0.30),
}


def vignette_layer(strength):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
    a = np.clip(d - 0.55, 0, 1) ** 1.4 * strength * 255
    arr = np.zeros((H, W, 4), np.uint8)
    arr[..., 3] = np.clip(a, 0, 255).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


def grain_frames(amount, rng, n=6):
    out = []
    for _ in range(n):
        g = rng.normal(0, amount / 2, (H // 2, W // 2)).astype(np.float32)
        gi = Image.fromarray(np.clip(np.abs(g), 0, 255).astype(np.uint8), "L").resize((W, H), Image.BILINEAR)
        sign = Image.fromarray(((g > 0) * 255).astype(np.uint8), "L").resize((W, H), Image.NEAREST)
        pos = Image.composite(gi, Image.new("L", (W, H), 0), sign).convert("RGB")
        neg = Image.composite(Image.new("L", (W, H), 0), gi, sign).convert("RGB")
        out.append((pos, neg))
    return out


# ====================================================================== üretim
class Short:
    def __init__(self, v):
        self.v = v
        self.theme = THEMES[v["theme"]]
        rng = np.random.default_rng(v.get("seed", 1))
        if "stanzas" in v:
            els, total, author_y = build_poem(v, self.theme)
        else:
            els, total, author_y = build_prose(v, self.theme)
        self.total = total
        self.els = [header_el(self.theme, v["label"], total - 1.2)] + els
        self.els.append(author_el(self.theme, v["author"], v["work"], author_y, v.get("author_at", 1.8), total - 1.2))
        self.bg = BACKGROUNDS[v["theme"]](total, rng)
        self.vig = vignette_layer(self.theme["vignette"])
        self.grain = grain_frames(self.theme["grain"], rng) if self.theme["grain"] else None

    def frame(self, i):
        t = i / FPS
        f = self.bg.render(t, i)
        f.alpha_composite(self.vig)
        for el in self.els:
            el.draw(f, t)
        rgb = f.convert("RGB")
        if not self.grain:
            return rgb
        pos, neg = self.grain[i % len(self.grain)]
        return ImageChops.subtract(ImageChops.add(rgb, pos), neg)


def render(slug):
    v = next(x for x in VIDEOS if x["slug"] == slug)
    s = Short(v)
    n = int(math.ceil(s.total * FPS))
    silent = v.get("music") is None
    wav = OUT / f"{slug}.wav"
    if not silent:
        synth.write_wav(wav, synth.TRACKS[v["music"]](n / FPS))
    mp4 = OUT / f"{slug}.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    cmd += ["-an"] if silent else ["-i", str(wav), "-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "10M", "-bufsize", "20M",
            "-pix_fmt", "yuv420p", "-threads", "2", "-movflags", "+faststart", str(mp4)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    still_i = int((s.total - 1.5) * FPS)  # tüm metnin göründüğü an
    for i in range(n):
        fr = s.frame(i)
        if i == still_i:
            fr.save(OUT / f"{slug}.png", optimize=True)
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    p.wait()
    if not silent:
        wav.unlink()
    print(f"{mp4.name}: {s.total:.1f} sn, {n} kare", flush=True)
    return mp4


def preview(slug, times=None):
    v = next(x for x in VIDEOS if x["slug"] == slug)
    s = Short(v)
    times = times or [0.5, s.total * 0.25, s.total * 0.5, s.total * 0.75, s.total - 1.5]
    thumbs = []
    for t in times:
        thumbs.append(s.frame(int(t * FPS)).resize((W // 3, H // 3), Image.LANCZOS))
    sheet = Image.new("RGB", (len(thumbs) * (W // 3 + 10) - 10, H // 3), (255, 255, 255))
    for k, th in enumerate(thumbs):
        sheet.paste(th, (k * (W // 3 + 10), 0))
    path = OUT / f"preview_{slug}.png"
    sheet.save(path)
    print(path, f"{s.total:.1f}s")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    slugs = args or [v["slug"] for v in VIDEOS]
    OUT.mkdir(parents=True, exist_ok=True)
    if "--preview" in sys.argv:
        for sl in slugs:
            preview(sl)
    else:
        with Pool(min(len(slugs), 4)) as pool:
            pool.map(render, slugs)
