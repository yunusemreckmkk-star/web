"""YouTube thumbnail (1280x720) + description with chapter timestamps.

Texts come from the project's script.py (THUMB and YOUTUBE dictionaries).
"""
import json, os, sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from project import ROOT, cfg  # noqa: E402
import render  # noqa: E402

OUT = os.path.join(ROOT, "output")
TW, TH = 1280, 720


def thumbnail():
    T = cfg("THUMB")
    img = render.grade(render.load_img(T["image"]))
    h, w = img.shape[:2]
    fx, fy, fs = T.get("crop", (0.10, 0.04, 0.80))  # left, top, side as fractions of the image width
    side = int(w * fs)
    x0, y0 = int(w * fx), int(h * fy)
    face = img[y0:y0 + side, x0:x0 + side]
    face = cv2.resize(face, (760, 760), interpolation=cv2.INTER_AREA if face.shape[0] > 760 else cv2.INTER_CUBIC)
    canvas = np.zeros((TH, TW, 3), np.float32)
    canvas[:] = (14, 11, 9)
    canvas[:, TW - 760:] = face[20:20 + TH].astype(np.float32) * 1.08
    # left-to-right fade so the text sits on darkness
    grad = np.clip((np.arange(TW) - (TW - 760)) / 330.0, 0, 1) ** 1.2
    canvas = canvas * grad[None, :, None] + np.array([14, 11, 9], np.float32) * (1 - grad[None, :, None])
    yy, xx = np.mgrid[0:TH, 0:TW]
    vig = 1 - 0.45 * np.clip(np.sqrt(((xx - TW * 0.6) / TW) ** 2 + ((yy - TH / 2) / TH) ** 2) - 0.2, 0, 1)
    canvas = np.clip(canvas * vig[..., None], 0, 255).astype(np.uint8)
    im = Image.fromarray(canvas).convert("RGBA")
    L = Image.new("RGBA", (TW, TH), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    t1 = T["line1"]
    size = 112
    while render.text_width(t1, render.font(render.F_CAPS_B, size), 6) > T.get("max_w", 860):  # max_w: keep clear of the face
        size -= 4
    f1 = render.font(render.F_CAPS_B, size)
    render.draw_tracked(d, (58, 190 + (112 - size)), t1, f1, (245, 238, 222, 255), 6)
    d.rectangle([62, 330, 140, 338], fill=(190, 40, 35, 255))
    f2 = render.font(render.F_CAPS_B, 62)
    for i, ln in enumerate(T["line2"]):
        render.draw_tracked(d, (60, 360 + 72 * i), ln, f2, (226, 186, 104, 255), 4)
    f3 = render.font(render.F_ITAL, 40)
    d.text((62, 530), T["tagline"], font=f3, fill=(220, 210, 190, 255))
    a = L.split()[3]
    sh = Image.new("RGBA", L.size, (0, 0, 0, 0))
    sh.putalpha(a.filter(ImageFilter.GaussianBlur(7)).point(lambda v: min(255, v * 2)))
    im = Image.alpha_composite(im, sh)
    im = Image.alpha_composite(im, L)
    im.convert("RGB").save(os.path.join(OUT, "thumbnail.jpg"), quality=92)


def ts(t):
    t = int(t)
    return "%d:%02d" % (t // 60, t % 60) if t < 3600 else "%d:%02d:%02d" % (t // 3600, (t % 3600) // 60, t % 60)


def description():
    Y = cfg("YOUTUBE")
    ev = json.load(open(os.path.join(ROOT, "build", "timeline.json")))
    credits = json.load(open(os.path.join(ROOT, "assets", "credits.json")))
    used = sorted({v["img"] for v in ev["visuals"] if v["img"] != "__map__"} | {cfg("TITLE")["image"]})
    lines = []
    for para in Y["intro"]:
        lines += [para, ""]
    lines.append("📖 BÖLÜMLER")
    lines.append("0:00 " + Y["opening"])
    for c in ev["chapters"]:
        lines.append(f"{ts(c['start'])} Bölüm {c['no']}: {c['title']} ({c['years']})")
    # optional epilogue entry ("epilogue": (image key, label)), timed by that image's first use after the last chapter
    if Y.get("epilogue") and ev["chapters"]:
        img, label = Y["epilogue"]
        start = next((v["start"] for v in ev["visuals"]
                      if v["img"] == img and v["start"] >= ev["chapters"][-1]["start"]), None)
        if start is not None:
            lines.append(f"{ts(start)} {label}")
    # the closing cue may also open the episode (e.g. "tension"), so take its last use
    fin = next((m["t"] for m in reversed(ev["music"]) if m["name"] == Y.get("closing_cue", "finale")), None)
    if fin:
        lines.append(f"{ts(fin)} {Y['closing']}")
    lines += ["", "💬 " + Y["question"],
              "🔔 Edebiyat ve tarih belgesellerinin devamı için abone olmayı ve bildirimleri açmayı unutmayın.", ""]
    if Y.get("note"):   # optional line for sensitive topics, e.g. a support note
        lines += [Y["note"], ""]
    lines += ["━━━━━━━━━━━━━━━━━━━━", "🖼 GÖRSEL KAYNAKLARI",
              "Videoda kullanılan tablo, fotoğraf ve gravürler Wikimedia Commons'tan alınmıştır ve aksi "
              "belirtilmedikçe kamu malıdır (public domain)."]
    for k in used:
        c = credits.get(k)
        if not c:
            continue
        lic = c["license"]
        if "public domain" in lic.lower() or lic.upper() in ("CC0", "PD", "NO RESTRICTIONS"):
            continue
        artist = c["artist"] or ""
        if "Wellcome" in c["title"]:
            artist = "Wellcome Collection"
        elif not artist or artist.lower() in ("me", "own work", "unknown"):
            artist = "Wikimedia Commons kullanıcısı"
        lines.append(f"{c['title'].replace('File:', '').rsplit('.', 1)[0]}: {artist}, {lic}")
        lines.append(c["source"])
    lines += ["", "🎵 Müzik ve ses efektleri bu video için özgün olarak üretilmiştir.", "", Y["hashtags"]]
    txt = "\n".join(lines)
    with open(os.path.join(OUT, "youtube_aciklama.txt"), "w", encoding="utf-8") as f:
        f.write("BAŞLIK:\n" + Y["title"] + "\n\nAÇIKLAMA:\n" + txt + "\n\nETİKETLER:\n" + ", ".join(Y["tags"]) + "\n")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    thumbnail()
    description()
    print("ok")
