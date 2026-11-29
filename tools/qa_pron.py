"""Pronunciation check for multilingual narrators.

Cuts every narration clip into phrases (at the pauses the voice makes for punctuation) and runs Whisper's
language detection on each one. A multilingual voice sometimes switches to English or French in the middle
of a Turkish sentence; those phrases come out as non-Turkish here.

    DOC_PROJECT=tolstoy python3 tools/qa_pron.py            # list the bad phrases
    DOC_PROJECT=tolstoy python3 tools/qa_pron.py --text     # also compare a forced-Turkish transcript
    (results are cached per clip in build/qa_cache.json, so only new or changed lines are checked; --force redoes all)

Writes build/qa_pron.json: [{i, text, bad: [[t0, t1, words, lang, p_tr, heard, similarity]]}]
"""
import difflib, json, os, re, subprocess, sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from project import ROOT, script  # noqa: E402
import tts  # noqa: E402

SR = 16000
MIN_TR = 0.30        # below this Whisper hears the phrase as another language
_model = None


def model(size="small"):
    global _model
    if _model is None:
        from faster_whisper import WhisperModel
        _model = WhisperModel(size, device="cpu", compute_type="int8")
    return _model


def load(mp3):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", mp3, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def phrases(words, total):
    """Group word boundaries into windows of at least ~1.2 s, cut at the pauses the voice makes."""
    groups, cur = [], []
    for k, (off, du, w) in enumerate(words):
        cur.append((off, du, w))
        nxt = words[k + 1][0] if k + 1 < len(words) else None
        if nxt is None or nxt - (off + du) > 0.22:
            groups.append(cur)
            cur = []
    span = lambda g: g[-1][0] + g[-1][1] - g[0][0]
    out, cur = [], []
    for g in groups:
        cur = cur + g
        if span(cur) >= 1.2:
            out.append(cur)
            cur = []
    if cur:
        if out and span(cur) < 1.0:
            out[-1] = out[-1] + cur
        else:
            out.append(cur)
    res = []
    for g in out:
        t0 = max(0.0, g[0][0] - 0.06)
        t1 = min(total, g[-1][0] + g[-1][1] + 0.12)
        res.append((t0, t1, " ".join(w for _, _, w in g)))
    return res


def lang_of(seg):
    pad = np.zeros(SR // 2, np.float32)
    lang, p, allp = model().detect_language(np.concatenate([pad, seg, pad]))
    d = dict(allp)
    return lang, d.get("tr", 0.0)


def check_clip(mp3, words):
    au = load(mp3)
    total = len(au) / SR
    bad = []
    for t0, t1, txt in phrases(words, total):
        seg = au[int(t0 * SR):int(t1 * SR)]
        lang, ptr = lang_of(seg)
        pad = np.zeros(SR // 2, np.float32)
        heard = " ".join(s.text for s in model().transcribe(np.concatenate([pad, seg, pad]), language="tr",
                                                             beam_size=5)[0]).strip()
        sim = difflib.SequenceMatcher(None, " ".join(norm(w) for w in txt.split()),
                                      " ".join(norm(w) for w in heard.split())).ratio()
        if ptr < MIN_TR or sim < 0.6:
            bad.append([round(t0, 2), round(t1, 2), txt, lang, round(ptr, 2), heard, round(sim, 2)])
    return bad


def norm(w):
    w = w.translate(str.maketrans("âîûÂÎÛ", "aiuAIU")).replace("İ", "i").replace("I", "ı").lower()
    return re.sub(r"[^\wçğıöşü]", "", re.sub(r"['’].*$", "", w))


def main():
    beats = [b for b in script.BEATS if b["kind"] in ("line", "quote")]
    cache_path = os.path.join(ROOT, "build", "qa_cache.json")   # clip id -> bad phrases (clips are immutable)
    cache = {} if "--force" in sys.argv or not os.path.exists(cache_path) else json.load(open(cache_path))
    report, nbad = [], 0
    for i, b in enumerate(beats):
        cid = tts.clip_id(b["text"], b["voice"])
        mp3, js = (os.path.join(tts.OUT, cid + e) for e in (".mp3", ".json"))
        if not os.path.exists(mp3):
            print("eksik klip", i, b["text"][:40])
            continue
        if cid in cache and "--text" not in sys.argv:
            bad = cache[cid]
        else:
            bad = check_clip(mp3, json.load(open(js))["words"])
            cache[cid] = bad
            json.dump(cache, open(cache_path, "w"), ensure_ascii=False)
        entry = {"i": i, "text": b["text"], "bad": bad}
        if "--text" in sys.argv:
            segs, _ = model().transcribe(load(mp3), language="tr", beam_size=5)
            heard = " ".join(s.text for s in segs).strip()
            a = [norm(w) for w in b["text"].split() if norm(w)]
            h = [norm(w) for w in heard.split() if norm(w)]
            diffs = [(" ".join(a[i1:i2]), " ".join(h[j1:j2]))
                     for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, h, autojunk=False).get_opcodes()
                     if op != "equal"]
            entry["heard"], entry["diffs"] = heard, diffs
        if bad:
            nbad += 1
            print(f"[{i}] {b['text']}")
            for t0, t1, txt, lang, ptr, heard, sim in bad:
                print(f"     {t0:5.2f}-{t1:5.2f}  {lang} (tr {ptr:.2f}, benzerlik {sim:.2f})  {txt}  →  {heard}")
        report.append(entry)
    json.dump(report, open(os.path.join(ROOT, "build", "qa_pron.json"), "w"), ensure_ascii=False, indent=1)
    print(f"{nbad}/{len(beats)} satırda Türkçe olmayan okuma var")
    return nbad


if __name__ == "__main__":
    main()
