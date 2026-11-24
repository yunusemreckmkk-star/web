"""YouTube thumbnail (1280x720) + description with chapter timestamps."""
import json, os, sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import render  # noqa: E402

OUT = os.path.join(ROOT, "output")
TW, TH = 1280, 720


def thumbnail():
    img = render.grade(render.load_img("perov"))
    h, w = img.shape[:2]
    # crop around the face: upper-middle part of the portrait
    side = int(w * 0.80)
    x0 = int(w * 0.10)
    y0 = int(h * 0.04)
    face = img[y0:y0 + int(side * 1.0), x0:x0 + side]
    face = cv2.resize(face, (760, 760), interpolation=cv2.INTER_AREA)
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
    f1 = render.font(render.F_CAPS_B, 112)
    t1 = "DOSTOYEVSKİ"
    render.draw_tracked(d, (58, 190), t1, f1, (245, 238, 222, 255), 6)
    d.rectangle([62, 330, 140, 338], fill=(190, 40, 35, 255))
    f2 = render.font(render.F_CAPS_B, 62)
    render.draw_tracked(d, (60, 360), "ÖLÜMDEN", f2, (226, 186, 104, 255), 4)
    render.draw_tracked(d, (60, 432), "DÖNEN DÂHİ", f2, (226, 186, 104, 255), 4)
    f3 = render.font(render.F_ITAL, 40)
    d.text((62, 530), "İdam sehpasından edebiyatın zirvesine", font=f3, fill=(220, 210, 190, 255))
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
    ev = json.load(open(os.path.join(ROOT, "build", "timeline.json")))
    credits = json.load(open(os.path.join(ROOT, "assets", "credits.json")))
    used = sorted({v["img"] for v in ev["visuals"] if v["img"] != "__map__"} | {"perov"})
    lines = []
    lines.append("1849'un dondurucu bir aralık sabahı, 28 yaşındaki bir yazar idam mangasının karşısına dikildi. "
                 "Davullar çaldı... ve son anda gelen bir fermanla hayatı bağışlandı. O adam Fyodor Mihayloviç "
                 "Dostoyevski'ydi.")
    lines.append("")
    lines.append("Sibirya'da geçen kürek yılları, kumar tutkusu, borçlar, kayıplar ve 26 günde yazılan bir roman... "
                 "Suç ve Ceza'nın, Budala'nın ve Karamazov Kardeşler'in yazarının inanılmaz hayat hikâyesi.")
    lines.append("")
    lines.append("BÖLÜMLER")
    lines.append("0:00 Giriş: Semyonovski Meydanı, 1849")
    for c in ev["chapters"]:
        lines.append(f"{ts(c['start'])} Bölüm {c['no']}: {c['title']} ({c['years']})")
    fin = next(m["t"] for m in ev["music"] if m["name"] == "finale")
    lines.append(f"{ts(fin)} Kapanış: Dostoyevski'nin mirası")
    lines.append("")
    lines.append("Hangi Dostoyevski romanı sizi en çok etkiledi? Yorumlarda paylaşın.")
    lines.append("")
    lines.append("— GÖRSEL KAYNAKLARI —")
    lines.append("Kullanılan tablo, fotoğraf ve el yazmaları Wikimedia Commons üzerinden alınmıştır. Aksi belirtilmedikçe "
                 "kamu malıdır (public domain).")
    for k in used:
        c = credits.get(k)
        if not c:
            continue
        lic = c["license"]
        if "public domain" not in lic.lower() and lic.upper() not in ("CC0", "PD"):
            artist = c["artist"] or "bilinmiyor"
            lines.append(f"• {c['title'].replace('File:', '')} — {artist} — {lic} — {c['source']}")
    lines.append("")
    lines.append("Müzik ve ses efektleri bu video için özgün olarak üretilmiştir.")
    lines.append("")
    lines.append("#Dostoyevski #Belgesel #SuçVeCeza #KaramazovKardeşler #RusEdebiyatı #Edebiyat #Biyografi")
    txt = "\n".join(lines)
    title = "Dostoyevski'nin Hayatı: Ölümün Eşiğinden Dönen Dâhi | Belgesel"
    tags = ["Dostoyevski", "Fyodor Dostoyevski", "Dostoyevski hayatı", "Dostoyevski belgesel", "Suç ve Ceza",
            "Karamazov Kardeşler", "Budala", "Yeraltından Notlar", "Rus edebiyatı", "edebiyat belgeseli",
            "biyografi", "Dostoyevski kimdir", "Sibirya", "sahte idam"]
    with open(os.path.join(OUT, "youtube_aciklama.txt"), "w", encoding="utf-8") as f:
        f.write("BAŞLIK:\n" + title + "\n\nAÇIKLAMA:\n" + txt + "\n\nETİKETLER:\n" + ", ".join(tags) + "\n")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    thumbnail()
    description()
    print("ok")
