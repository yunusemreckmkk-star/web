# -*- coding: utf-8 -*-
"""Typographic cards for the Markopaşa section of episode 4 (no photo of the paper is available).

    DOC_PROJECT=sadizi4 python3 projects/sadizi4/make_cards.py

Writes projects/sadizi_img/markopasa1.jpg and markopasa2.jpg at 2100x1080, a little wider than
the frame, so V(..., "pan") drifts slowly across them instead of being cut into zoomed framings.
Everything sits in the middle 1500 px and above the subtitle band.
"""
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
import render as R  # noqa: E402

CW, CH = 2100, 1080
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sadizi_img")
MUTED = (214, 200, 172, 255)


def paper(seed):
    """The chapter cards' dark paper, at card width."""
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:CH, 0:CW].astype(np.float32)
    r = np.sqrt(((xx - CW / 2) / (CW * 0.62)) ** 2 + ((yy - CH / 2) / (CH * 0.62)) ** 2)
    base = np.clip(1.0 - r * 0.75, 0.15, 1)[..., None] * np.array([34, 27, 21], np.float32)
    n = cv2.GaussianBlur(rng.standard_normal((CH, CW)).astype(np.float32), (0, 0), 2.5)[..., None] * 3.5
    n2 = cv2.GaussianBlur(rng.standard_normal((CH // 8, CW // 8)).astype(np.float32), (0, 0), 3)
    n2 = cv2.resize(n2, (CW, CH))[..., None] * 6
    return Image.fromarray(np.clip(base + n + n2, 0, 255).astype(np.uint8)).convert("RGBA")


def centred(d, y, txt, f, fill, tracking=0):
    w = R.text_width(txt, f, tracking)
    R.draw_tracked(d, ((CW - w) / 2, y), txt, f, fill, tracking)
    return w


def double_rule(d, y, half):
    d.line([(CW / 2 - half, y), (CW / 2 + half, y)], fill=R.GOLD + (255,), width=3)
    d.line([(CW / 2 - half, y + 9), (CW / 2 + half, y + 9)], fill=R.GOLD + (150,), width=1)


def finish(L, bg, name):
    out = Image.alpha_composite(bg, R.with_shadow(L, 10, 200)).convert("RGB")
    out.save(os.path.join(OUT, name), quality=93)
    print("wrote", name)


def card_masthead():
    L = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    centred(d, 150, "HAFTALIK MİZAH GAZETESİ", R.font(R.F_CAPS, 38), R.GOLD + (255,), 12)
    double_rule(d, 232, 640)
    centred(d, 268, "MARKOPAŞA", R.font(R.F_CAPS_B, 176), R.CREAM + (255,), 16)
    double_rule(d, 482, 640)
    fi = R.font(R.F_ITAL, 56)
    t = "İlk sayı · 25 Kasım 1946"
    d.text(((CW - fi.getlength(t)) / 2, 512), t, font=fi, fill=MUTED)
    R.ornament(d, CW // 2, 634, 200)
    centred(d, 672, "BAŞYAZAR  SABAHATTİN ALİ", R.font(R.F_CAPS, 36), R.GOLD + (255,), 6)
    fs = R.font(R.F_ITAL, 46)
    t = "Aziz Nesin · Rıfat Ilgaz · Esat Adil · Mim Uykusuz"
    d.text(((CW - fs.getlength(t)) / 2, 730), t, font=fs, fill=R.CREAM + (255,))
    finish(L, paper(41), "markopasa1.jpg")


def card_renamed():
    L = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    centred(d, 170, "KAPATILDIKÇA YENİ BİR ADLA", R.font(R.F_CAPS, 38), R.GOLD + (255,), 12)
    R.ornament(d, CW // 2, 252, 200)
    f = R.font(R.F_CAPS_B, 150)
    w = centred(d, 300, "MARKOPAŞA", f, (226, 214, 190, 255), 14)
    y = 300 + 150 * 0.42
    d.line([((CW - w) / 2 - 24, y), ((CW + w) / 2 + 24, y)], fill=R.GOLD + (255,), width=7)
    fi = R.font(R.F_ITAL, 70)
    t = "Merhumpaşa · Malumpaşa · Ali Baba …"
    d.text(((CW - fi.getlength(t)) / 2, 560), t, font=fi, fill=R.CREAM + (255,))
    finish(L, paper(42), "markopasa2.jpg")


if __name__ == "__main__":
    card_masthead()
    card_renamed()
