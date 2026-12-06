"""Sade tasarım: siyah zemin, beyaz kalın yazı, sabit tek görsel, sessiz video.

Kullanım:  python3 sade.py           -> output/sade/<slug>.png ve .mp4
Yeni alıntı için QUOTES listesine ekleyin. Metindeki \\n yeni satır başlatır.
"""
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
ROOT = Path(__file__).parent
OUT = ROOT / "output" / "sade"
FONT = ROOT / "fonts" / "Oswald.ttf"
MAX_W = 860          # sağdaki Shorts butonlarına taşmasın
CENTER_Y = 880       # alttaki başlık/kanal alanının üstünde kalsın
SECONDS = 12

QUOTES = [
    {
        "slug": "zweig_kendini_bulmus",
        "text": "Bir kez kendini bulmuş olan kişinin bu yeryüzünde yitirecek bir şeyi yoktur artık.\n"
                "Ve bir kez kendi içindeki insanı anlamış olan bütün insanları anlar.",
        "author": "Stefan Zweig",
    },
]


def font(size, weight=500):
    f = ImageFont.truetype(str(FONT), size)
    f.set_variation_by_axes([weight])
    return f


def greedy(para, f, max_w):
    lines, cur = [], ""
    for word in para.split():
        trial = f"{cur} {word}".strip()
        if f.getlength(trial) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    return lines + [cur]


def wrap(text, f):
    """Satır sayısını artırmadan genişliği daraltır: satırlar dengeli olur, tek kelime sarkmaz."""
    lines = []
    for para in text.split("\n"):
        n, best = len(greedy(para, f, MAX_W)), MAX_W
        for w in range(MAX_W, 300, -10):
            if len(greedy(para, f, w)) > n:
                break
            best = w
        lines += greedy(para, f, best)
    return lines


def make_image(q, size=70):
    f = font(size)
    lines = wrap(q["text"], f)
    while len(lines) > 9 and size > 44:  # uzun metinlerde küçült
        size -= 2
        f = font(size)
        lines = wrap(q["text"], f)
    fa = font(size, 600)
    lh = int(size * 1.45)
    block_h = (len(lines) + 2) * lh   # metin + boş satır + yazar
    y = CENTER_Y - block_h / 2
    img = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(img)
    for line in lines:
        d.text((W / 2, y), line, font=f, fill=(255, 255, 255), anchor="mt")
        y += lh
    d.text((W / 2, y + lh), q["author"], font=fa, fill=(255, 255, 255), anchor="mt")
    return img


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for q in QUOTES:
        png, mp4 = OUT / f"{q['slug']}.png", OUT / f"{q['slug']}.mp4"
        make_image(q).save(png, optimize=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-i", str(png),
                        "-t", str(SECONDS), "-c:v", "libx264", "-tune", "stillimage", "-crf", "18",
                        "-pix_fmt", "yuv420p", "-an", "-movflags", "+faststart", str(mp4)], check=True)
        print(png.name, mp4.name)


if __name__ == "__main__":
    main()
