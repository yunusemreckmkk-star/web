"""Generate narration clips with Microsoft Edge neural voices (edge-tts).

For every line / quote beat in script.py an mp3 + word timing json is written to
build/tts/<hash>.mp3|json. Clips are cached by text + voice settings.
"""
import asyncio, hashlib, json, os, re, sys

import edge_tts

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from project import ROOT, script, cfg  # noqa: E402

OUT = os.path.join(ROOT, "build", "tts")
PROXY = os.environ.get("HTTPS_PROXY") or None

VOICES = {
    "narrator":      dict(voice="tr-TR-AhmetNeural", rate=cfg("NARRATOR_RATE", "-3%"), pitch="-2Hz"),
    "narrator_slow": dict(voice="tr-TR-AhmetNeural", rate="-12%", pitch="-4Hz"),
    "letter":        dict(voice="tr-TR-AhmetNeural", rate="-13%", pitch="-5Hz"),
    "anna":          dict(voice="tr-TR-EmelNeural", rate="-10%", pitch="-1Hz"),
}


_PRON = cfg("PRONOUNCE", {}) or {}
_PRON_RE = re.compile("|".join(r"(?<!\w)" + re.escape(k) + r"(?!\w)" for k in sorted(_PRON, key=len, reverse=True))) if _PRON else None


def pronounce_map(text):
    """Apply the project's PRONOUNCE table. Returns (text_for_tts, segments).

    segments: (tts_start, tts_end, disp_start, disp_end, replaced) so positions in the spoken text can be
    mapped back to the on-screen spelling (used for subtitles)."""
    if not _PRON_RE:
        return text, [(0, len(text), 0, len(text), False)]
    out, segs, i, ti = [], [], 0, 0
    for m in _PRON_RE.finditer(text):
        if m.start() > i:
            out.append(text[i:m.start()])
            segs.append((ti, ti + m.start() - i, i, m.start(), False))
            ti += m.start() - i
        rep = _PRON[m.group(0)]
        out.append(rep)
        segs.append((ti, ti + len(rep), m.start(), m.end(), True))
        ti += len(rep)
        i = m.end()
    if i < len(text):
        out.append(text[i:])
        segs.append((ti, ti + len(text) - i, i, len(text), False))
    return "".join(out), segs


def to_display(p, segs, end=False):
    for ts, te, ds, de, rep in segs:
        if (ts <= p < te) if not end else (ts < p <= te):
            if rep:
                return de if end else ds
            return ds + (p - ts)
    return segs[-1][3] if segs else p


def say_text(text):
    return pronounce_map(text)[0]


def clip_id(text, voice):
    v = VOICES[voice]
    key = json.dumps([say_text(text), v], ensure_ascii=False)
    return hashlib.sha1(key.encode()).hexdigest()[:16]


async def synth(text, voice, sem):
    cid = clip_id(text, voice)
    mp3 = os.path.join(OUT, cid + ".mp3")
    js = os.path.join(OUT, cid + ".json")
    if os.path.exists(mp3) and os.path.exists(js):
        return
    v = VOICES[voice]
    async with sem:
        for attempt in range(5):
            try:
                c = edge_tts.Communicate(say_text(text), v["voice"], rate=v["rate"], pitch=v["pitch"],
                                         proxy=PROXY, boundary="WordBoundary")
                words, audio = [], bytearray()
                async for ch in c.stream():
                    if ch["type"] == "audio":
                        audio += ch["data"]
                    elif ch["type"] == "WordBoundary":
                        words.append([ch["offset"] / 1e7, ch["duration"] / 1e7, ch["text"]])
                open(mp3, "wb").write(audio)
                json.dump({"text": text, "voice": voice, "words": words},
                          open(js, "w"), ensure_ascii=False)
                print("ok", cid, text[:50], flush=True)
                return
            except Exception as e:  # network hiccup: retry
                print("retry", attempt, e, flush=True)
                await asyncio.sleep(2 + attempt * 3)
        raise RuntimeError("tts failed: " + text)


async def main():
    os.makedirs(OUT, exist_ok=True)
    sem = asyncio.Semaphore(4)
    jobs = [synth(b["text"], b["voice"], sem) for b in script.BEATS if b["kind"] in ("line", "quote")]
    await asyncio.gather(*jobs)


if __name__ == "__main__":
    asyncio.run(main())
