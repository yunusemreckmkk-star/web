"""10-second quote Shorts: a faded sepia portrait, the quote in dark ink on a soft light haze, the author under it.

    DOC_PROJECT=quotes python3 tools/quote_short.py                 # every quote in script.QUOTES
    DOC_PROJECT=quotes python3 tools/quote_short.py tolstoy_aile    # only these ids
    DOC_PROJECT=quotes python3 tools/quote_short.py --still         # one PNG per quote instead of a video

The video carries a silent stereo track so editors and YouTube's "add sound" treat it like any clip.
Output: output/<id>.mp4 and output/alinti_shorts_basliklar.txt
"""
import os, subprocess, sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from project import REPO, ROOT, cfg, script  # noqa: E402

W, H, FPS = 1080, 1920, 30
DUR = cfg("DURATION", 10.0)
OUT = os.path.join(ROOT, "output")

F_TEXT = "/usr/share/fonts/opentype/linux-libertine/LinLibertine_RZ.otf"     # semibold serif
F_ITAL = "/usr/share/fonts/opentype/linux-libertine/LinLibertine_RZI.otf"
F_CAPS = "/usr/share/fonts/opentype/linux-libertine/LinLibertine_R.otf"
INK = (43, 31, 20)
BRONZE = (122, 88, 44)
PAPER = (240, 228, 204)
DARK = (58, 42, 28)

TEXT_X0, TEXT_X1 = 86, 884          # clear of the Shorts buttons on the right
TEXT_CY = 1020                      # centre of the quote block
ZOOM = 1.07


def font(path, size):
    return ImageFont.truetype(path, size)


def tr_upper(s):
    return s.replace("i", "İ").replace("ı", "I").upper()


# ---------------------------------------------------------------- picture
def portrait(q):
    """The 9:16 window from the source image, toned sepia and faded, at ZOOM x the frame size."""
    im = Image.open(os.path.join(REPO, "projects", q["image"])).convert("L")
    iw, ih = im.size
    cx, cy, wf = q["crop"]
    cw = wf * iw
    ch = cw * H / W
    if ch > ih:
        ch = ih
        cw = ch * W / H
    x0 = min(max(cx * iw - cw / 2, 0), iw - cw)
    y0 = min(max(cy * ih - ch / 2, 0), ih - ch)
    bw, bh = int(W * ZOOM), int(H * ZOOM)
    g = np.asarray(im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((bw, bh), Image.LANCZOS),
                   np.float32) / 255.0
    lo, hi = np.percentile(g, 1), np.percentile(g, 99)
    g = np.clip((g - lo) / max(hi - lo, 1e-3), 0, 1)
    g = g ** 0.8                                                     # open the shadows a little
    dark, light = np.array(DARK, np.float32), np.array(PAPER, np.float32)
    rgb = dark + (light - dark) * g[..., None]
    rgb = rgb * (1 - q.get("fade", 0.42)) + light * q.get("fade", 0.42)    # the washed-out photo look
    yy, xx = np.mgrid[0:bh, 0:bw].astype(np.float32)
    r = np.sqrt(((xx - bw / 2) / (bw * 0.62)) ** 2 + ((yy - bh / 2) / (bh * 0.6)) ** 2)
    rgb *= (1 - 0.22 * np.clip(r - 0.55, 0, 1) ** 1.5)[..., None]   # soft vignette
    return np.clip(rgb, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- text
def wrap(text, f, width):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if f.getlength(t) <= width or not cur:
                cur = t
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def layout(q):
    """Lines of the quote with their boxes, plus the author block and the haze rectangle."""
    width = TEXT_X1 - TEXT_X0
    poem = "\n" in q["text"]
    for size in range(66, 40, -2):
        f = font(F_ITAL if poem else F_TEXT, size)
        lines = wrap(q["text"], f, width)
        if len(lines) <= 7 and max(f.getlength(l) for l in lines) <= width:
            break
    lh = int(size * 1.36)
    block_h = lh * len(lines)
    y = TEXT_CY - block_h // 2
    items = []
    for k, l in enumerate(lines):
        items.append(dict(kind="line", text=l, font=f, xy=(TEXT_X0, y + k * lh), fill=INK, k=k))
    ya = y + block_h + int(size * 0.75)
    fa = font(F_ITAL, 50)
    fs = font(F_CAPS, 28)
    name = "— " + q["author"]
    items.append(dict(kind="author", text=name, font=fa, xy=(TEXT_X1 - fa.getlength(name), ya), fill=INK))
    src = tr_upper(q["source"])
    sw = fs.getlength(src) + 2.2 * (len(src) - 1)
    items.append(dict(kind="source", text=src, font=fs, xy=(TEXT_X1 - sw, ya + 66), fill=BRONZE, track=2.2))
    brand = "YAZARIM KİMDİR"
    items.append(dict(kind="brand", text=brand, font=font(F_CAPS, 24), xy=(TEXT_X0, ya + 68), fill=BRONZE, track=3.0))
    box = (TEXT_X0 - 60, y - 70, TEXT_X1 + 60, ya + 66 + 30 + 60)
    return items, box


def draw_item(d, it, alpha=255):
    fill = it["fill"] + (alpha,)
    if it.get("track"):
        x, y = it["xy"]
        for ch in it["text"]:
            d.text((x, y), ch, font=it["font"], fill=fill)
            x += it["font"].getlength(ch) + it["track"]
    else:
        d.text(it["xy"], it["text"], font=it["font"], fill=fill)


def haze(box):
    """A soft, light patch behind the words so dark ink reads on any part of the photo."""
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).rounded_rectangle(box, radius=90, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(70))
    return np.asarray(m, np.float32)[..., None] / 255.0


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def text_layer(items, t):
    """RGBA layer at time t: lines fade in one after another, then the author and the source."""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    n = sum(1 for it in items if it["kind"] == "line")
    for it in items:
        if it["kind"] == "line":
            start = 0.25 + it["k"] * 0.16
        else:
            start = 0.35 + n * 0.16 + (0.15 if it["kind"] != "author" else 0)
        a = ease((t - start) / 0.55)
        if a > 0:
            draw_item(d, it, int(255 * a))
    return lay


# ---------------------------------------------------------------- render
def render(q, still=False):
    base = portrait(q)
    items, box = layout(q)
    hz = haze(box)
    paper = np.array(PAPER, np.float32)
    bh, bw = base.shape[:2]
    os.makedirs(OUT, exist_ok=True)
    if still:
        frame = base[(bh - H) // 2:(bh - H) // 2 + H, (bw - W) // 2:(bw - W) // 2 + W].astype(np.float32)
        frame = frame * (1 - 0.62 * hz) + paper * 0.62 * hz
        img = Image.fromarray(frame.astype(np.uint8)).convert("RGBA")
        img.alpha_composite(text_layer(items, 99))
        path = os.path.join(OUT, q["id"] + ".png")
        img.convert("RGB").save(path)
        return path
    path = os.path.join(OUT, q["id"] + ".mp4")
    ff = subprocess.Popen(
        ["ffmpeg", "-loglevel", "error", "-y",
         "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-f", "lavfi", "-t", str(DUR), "-i", "anullsrc=r=48000:cl=stereo",
         "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "21", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-shortest", path],
        stdin=subprocess.PIPE)
    rng = np.random.default_rng(7)
    full = text_layer(items, 99)
    frames = int(round(DUR * FPS))
    for i in range(frames):
        t = i / FPS
        z = ZOOM - (ZOOM - 1.0) * (1 - t / DUR)          # 1.0 -> ZOOM, slow push in
        sw, sh = int(bw / z), int(bh / z)
        x0, y0 = (bw - sw) // 2, int((bh - sh) * 0.45)
        frame = cv2.resize(base[y0:y0 + sh, x0:x0 + sw], (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)
        frame = frame * (1 - 0.62 * hz) + paper * 0.62 * hz
        frame += rng.normal(0, 2.4, (H // 2, W // 2, 1)).repeat(2, 0).repeat(2, 1)
        img = Image.fromarray(np.clip(frame, 0, 255).astype(np.uint8)).convert("RGBA")
        img.alpha_composite(full if t > 3 else text_layer(items, t))
        ff.stdin.write(np.asarray(img.convert("RGB")).tobytes())
    ff.stdin.close()
    if ff.wait():
        raise SystemExit("ffmpeg failed: " + q["id"])
    return path


def meta(quotes):
    lines = []
    for q in quotes:
        flat = q["text"].replace("\n", " / ")
        tag = "#" + q["author"].replace(" ", "")
        lines += [f"=== {q['id']}.mp4",
                  f"BAŞLIK: {q['author']} – {q['source']} | {flat[:60] + ('…' if len(flat) > 60 else '')}",
                  "AÇIKLAMA:",
                  f"“{q['text']}”",
                  f"— {q['author']}, {q['source']}",
                  "",
                  ("Çeviri: Yazarım Kimdir (özgün metinden). " if q.get("original") else "")
                  + "Portre: Wikimedia Commons, kamu malı.",
                  f"{tag} #edebiyat #alıntı #kitap #anlamlısözler #shorts",
                  ""]
    path = os.path.join(OUT, "alinti_shorts_basliklar.txt")
    open(path, "w").write("\n".join(lines))
    return path


def main():
    ids = [a for a in sys.argv[1:] if not a.startswith("--")]
    quotes = [q for q in script.QUOTES if not ids or q["id"] in ids]
    for q in quotes:
        if not os.path.exists(os.path.join(REPO, "projects", q["image"])):
            print("görsel yok, atlandı:", q["id"], q["image"])
            continue
        print("ok", render(q, still="--still" in sys.argv), flush=True)
    if "--still" not in sys.argv:
        print(meta(script.QUOTES))


if __name__ == "__main__":
    main()
