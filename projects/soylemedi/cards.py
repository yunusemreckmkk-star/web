"""Quote cards for the "Bu Sözü O Söylemedi" Shorts.

Fake card: the version that went viral, with a red stamp (SAHTE / YANLIŞ İSİM).
Real card: what the author (or the true author) actually wrote, with a green GERÇEK stamp.

    python3 projects/soylemedi/cards.py      # writes assets/img/card_*.jpg and real_*.jpg

Cards are 1920x1080, but everything sits in the centre square that a Short shows (x 480-1440)
and above its caption band (y < 830).
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "assets", "img")
W, H = 1920, 1080
MONT = "/usr/share/fonts/opentype/montserrat/Montserrat-{}.otf"
GARA = "/usr/share/fonts/opentype/ebgaramond/EBGaramond12-{}.otf"
BOX = (490, 64, 1430, 826)
RED = (214, 34, 44)
GREEN = (28, 120, 70)

# avatar crops: centre x, centre y (fractions of width / height) and side (fraction of height)
AVATAR = {
    "chekhov": (0.585, 0.285, 0.27),
    "goethe": (0.51, 0.245, 0.27),
    "wilde": (0.455, 0.38, 0.34),
    "shakespeare": (0.47, 0.345, 0.30),
    "aristoteles": (0.465, 0.30, 0.36),
}


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, f, maxw):
    out = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if cur and f.getlength(t) > maxw:
                out.append(cur)
                cur = w
            else:
                cur = t
        if cur:
            out.append(cur)
    return out


def fit_text(path, text, maxw, maxh, big, small, lead=1.3):
    for size in range(big, small - 1, -2):
        f = font(path, size)
        lines = wrap(text, f, maxw)
        lh = int(size * lead)
        if lh * len(lines) <= maxh:
            return f, lines, lh
    return f, lines, lh


def fit_font(path, text, size, maxw):
    while size > 24 and font(path, size).getlength(text) > maxw:
        size -= 2
    return font(path, size)


def background(base, glow, seed):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W * 0.40)) ** 2 + ((yy - H / 2) / (H * 0.66)) ** 2)
    k = (np.clip(1 - r, 0, 1) ** 1.4)[..., None]
    arr = np.array(base, np.float32) * (1 - k) + np.array(glow, np.float32) * k
    arr += np.random.default_rng(seed).normal(0, 2.6, (H, W, 1))
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")


def card_box(img, fill):
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).rounded_rectangle((BOX[0] + 8, BOX[1] + 18, BOX[2] + 8, BOX[3] + 18), 30, fill=190)
    sh = sh.filter(ImageFilter.GaussianBlur(24))
    img.paste((0, 0, 0), (0, 0), sh)
    ImageDraw.Draw(img).rounded_rectangle(BOX, 30, fill=fill)


def avatar(img, who, x, y, d, ring):
    im = Image.open(os.path.join(IMG, who + ".jpg")).convert("RGB")
    w, h = im.size
    cx, cy, s = AVATAR[who]
    side = s * h
    box = (cx * w - side / 2, cy * h - side / 2, cx * w + side / 2, cy * h + side / 2)
    im = im.crop(tuple(int(round(v)) for v in box)).resize((d, d), Image.LANCZOS)
    mask = Image.new("L", (d * 4, d * 4), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, d * 4 - 1, d * 4 - 1), fill=255)
    img.paste(im, (x, y), mask.resize((d, d), Image.LANCZOS))
    ImageDraw.Draw(img).ellipse((x - 3, y - 3, x + d + 2, y + d + 2), outline=ring, width=4)


def stamp(img, lines, color, center, angle, size, seed):
    """A rubber stamp: double border, heavy capitals, uneven ink, rotated."""
    f = font(MONT.format("Black"), size)
    track = size * 0.06
    widths = [sum(f.getlength(c) for c in ln) + track * (len(ln) - 1) for ln in lines]
    cap = f.getbbox("H")[3] - f.getbbox("H")[1]
    gap = int(size * 0.28)
    pad_x, pad_y = int(size * 0.34), int(size * 0.30)
    tw = max(widths)
    th = cap * len(lines) + gap * (len(lines) - 1)
    bw, bh = int(tw + 2 * pad_x), int(th + 2 * pad_y)
    m = 24
    L = Image.new("L", (bw + 2 * m, bh + 2 * m), 0)
    d = ImageDraw.Draw(L)
    d.rounded_rectangle((m, m, m + bw, m + bh), 10, outline=255, width=max(8, size // 12))
    inset = max(8, size // 12) + 8
    d.rounded_rectangle((m + inset, m + inset, m + bw - inset, m + bh - inset), 6, outline=255, width=max(3, size // 36))
    y = m + pad_y
    top = f.getbbox("H")[1]
    for ln, w in zip(lines, widths):
        x = m + (bw - w) / 2
        for c in ln:
            d.text((x, y - top), c, font=f, fill=255)
            x += f.getlength(c) + track
        y += cap + gap
    # uneven ink: soft blotches plus fine speckle
    rng = np.random.default_rng(seed)
    a = np.asarray(L, np.float32) / 255
    hh, ww = a.shape
    coarse = Image.fromarray((rng.random((hh // 14 + 1, ww // 14 + 1)) * 255).astype(np.uint8))
    coarse = np.asarray(coarse.resize((ww, hh), Image.BICUBIC).filter(ImageFilter.GaussianBlur(3)), np.float32) / 255
    fine = rng.random((hh, ww)).astype(np.float32)
    ink = np.clip((coarse - 0.18) * 2.2, 0.35, 1.0) * np.where(fine < 0.10, 0.25, 1.0)
    L = Image.fromarray((np.clip(a * ink * 0.93, 0, 1) * 255).astype(np.uint8))
    L = L.rotate(angle, resample=Image.BICUBIC, expand=True)
    col = Image.new("RGB", L.size, color)
    img.paste(col, (int(center[0] - L.size[0] / 2), int(center[1] - L.size[1] / 2)), L)


def fake_card(key, who, name, years, quote, stamp_lines, tags="#sözler   #edebiyat   #keşfet"):
    img = background((13, 13, 15), (36, 36, 40), seed=len(key))
    card_box(img, (250, 247, 240))
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = BOX
    D = 132
    ax, ay = x0 + 46, y0 + 42
    avatar(img, who, ax, ay, D, (222, 214, 198))
    nx = ax + D + 32
    fn = fit_font(MONT.format("ExtraBold"), name, 54, x1 - nx - 46)
    d.text((nx, ay + 18), name, font=fn, fill=(20, 20, 20))
    nb = d.textbbox((nx, ay + 18), name, font=fn)
    ym = (nb[1] + nb[3]) / 2 + 3
    d.line((nb[0] - 10, ym + 4, nb[2] + 10, ym - 4), fill=RED, width=9)
    d.text((nx, nb[3] + 16), years, font=font(MONT.format("SemiBold"), 30), fill=(126, 122, 114))
    dv = ay + D + 30
    d.line((x0 + 46, dv, x1 - 46, dv), fill=(226, 219, 205), width=2)
    qtop, qbot = dv + 30, y1 - 100
    f, lines, lh = fit_text(GARA.format("Italic"), "“" + quote + "”", x1 - x0 - 104, qbot - qtop, 60, 36)
    y = qtop
    for ln in lines:
        d.text((x0 + 52, y), ln, font=f, fill=(28, 26, 24))
        y += lh
    d.text((x0 + 52, y1 - 70), tags, font=font(MONT.format("SemiBold"), 26), fill=(80, 116, 168))
    size = 140 if len(stamp_lines) == 1 else 108
    stamp(img, stamp_lines, RED, center=(x1 - 262, y1 - 214), angle=11, size=size, seed=len(key) + 7)
    img.save(os.path.join(IMG, f"card_{key}.jpg"), quality=93)


def real_card(key, who, name, label, text, source, orig=None):
    img = background((17, 14, 10), (46, 38, 27), seed=len(key) + 3)
    card_box(img, (242, 234, 216))
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = BOX
    D = 112
    ax, ay = x0 + 46, y0 + 40
    avatar(img, who, ax, ay, D, (212, 198, 168))
    nx = ax + D + 30
    fl = font(MONT.format("ExtraBold"), 25)
    x = nx
    for c in "✓ " + label:
        d.text((x, ay + 10), c, font=fl if c != "✓" else font("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 25), fill=GREEN)
        x += (fl if c != "✓" else font("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 25)).getlength(c) + 2.2
    fn = fit_font(MONT.format("ExtraBold"), name, 48, x1 - nx - 46)
    d.text((nx, ay + 46), name, font=fn, fill=(22, 20, 18))
    dv = ay + D + 26
    d.line((x0 + 46, dv, x1 - 46, dv), fill=(214, 202, 178), width=2)
    y = dv + 26
    if orig:
        fo = font(GARA.format("Italic"), 35)
        for part in orig.split(" / "):
            for ln in wrap(part, fo, x1 - x0 - 110):
                d.text((x0 + 54, y), ln, font=fo, fill=(124, 106, 76))
                y += 44
        y += 16
    f, lines, lh = fit_text(GARA.format("Italic"), "“" + text + "”", x1 - x0 - 104, (y1 - 140) - y, 64, 36)
    for ln in lines:
        d.text((x0 + 52, y), ln, font=f, fill=(26, 24, 20))
        y += lh
    fs = font(MONT.format("SemiBold"), 27)
    sy = y1 - 104
    for ln in wrap(source, fs, 470)[:2]:
        d.text((x0 + 54, sy), ln, font=fs, fill=(112, 96, 68))
        sy += 36
    stamp(img, ["GERÇEK"], GREEN, center=(x1 - 215, y1 - 90), angle=-8, size=74, seed=len(key) + 11)
    img.save(os.path.join(IMG, f"real_{key}.jpg"), quality=93)


def main():
    fake_card("cehov", "chekhov", "Anton Çehov", "1860 – 1904",
              "Evlenmek için vakit hiçbir zaman geç değildir. Ben kırk sekiz yaşında evlendim. Geç kaldığımı "
              "söylüyorlardı; ama sonra anlaşıldı gerçek: Ne geç kalmıştım ne acele etmiştim; hiç evlenmemem gerekirmiş.",
              ["SAHTE"])
    fake_card("goethe", "goethe", "Goethe", "1749 – 1832",
              "Eskiden derdim ki, bir insanın başına gelebilecek en kötü şey, bir gün yapayalnız kalmasıdır. "
              "Öğrendim ki, hayatta insanın başına gelebilecek en kötü şey, yapayalnız hissetmesine neden olan "
              "insanlarla yaşamasıdır.", ["YANLIŞ", "İSİM"])
    fake_card("wilde", "wilde", "Oscar Wilde", "1854 – 1900",
              "Ne borç verin, ne de borç alın. Çünkü borç veren çoğu zaman parasını ve arkadaşını kaybeder.",
              ["YANLIŞ", "İSİM"])
    fake_card("shakespeare", "shakespeare", "William Shakespeare", "1564 – 1616",
              "Ben hep mutluyum, neden biliyor musun? Çünkü hiç kimseden bir şey beklemiyorum. Beklentiler hep "
              "incitir. Hayat kısa… Hayatını sev, mutlu ol ve gülümsemeye devam et.", ["SAHTE"])
    fake_card("aristo", "aristoteles", "Aristoteles", "MÖ 384 – 322",
              "Biz, tekrar tekrar yaptığımız şeyiz. O hâlde mükemmellik bir eylem değil, bir alışkanlıktır.",
              ["YANLIŞ", "İSİM"])

    real_card("cehov", "chekhov", "Anton Çehov", "GERÇEKTE YAZDIĞI",
              "Size harika bir koca olacağıma söz veriyorum; ama bana öyle bir eş verin ki, ay gibi, gökyüzümde "
              "her gün görünmesin.", "Suvorin'e mektup, 23 Mart 1895")
    real_card("goethe", "goethe", "Goethe", "GERÇEKTE YAZDIĞI",
              "Kendini yalnızlığa veren, ah, çok geçmeden yapayalnız kalır. Herkes yaşar, herkes sever; onu "
              "acısıyla baş başa bırakır.", "Wilhelm Meister, 1795",
              orig="Wer sich der Einsamkeit ergibt, / ach! der ist bald allein; / ein jeder lebt, ein jeder liebt "
                   "/ und läßt ihn seiner Pein.")
    real_card("wilde", "shakespeare", "William Shakespeare", "ASIL KAYNAK",
              "Ne borç alan ol ne borç veren; çünkü verilen borç çoğu zaman hem kendini hem dostu kaybettirir.",
              "Hamlet, 1. Perde, 3. Sahne",
              orig="Neither a borrower nor a lender be; / For loan oft loses both itself and friend")
    real_card("shakespeare", "shakespeare", "William Shakespeare", "GERÇEKTE YAZDIĞI",
              "Beklenti çoğu zaman boşa çıkar; en çok da en çok vaat ettiği yerde. Ve çoğu zaman, umudun en "
              "soğuk, umutsuzluğun en haklı göründüğü yerde gerçekleşir.",
              "Sonu İyi Biten İyidir, 2. Perde",
              orig="Oft expectation fails, and most oft there / Where most it promises; and oft it hits / "
                   "Where hope is coldest and despair most fits.")
    real_card("aristo", "aristoteles", "Aristoteles", "GERÇEKTE YAZDIĞI",
              "İnsanlar ev yaparak yapı ustası, lir çalarak lir çalgıcısı olur. Biz de adil davranarak adil, ölçülü "
              "davranarak ölçülü, cesur davranarak cesur oluruz.",
              "Nikomakhos'a Etik, 2. Kitap")


if __name__ == "__main__":
    main()
