"""Turn script.BEATS + narration clip lengths into an absolute timeline."""
import json, os, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from project import ROOT, script, cfg  # noqa: E402
from tts import clip_id  # noqa: E402

TTS = os.path.join(ROOT, "build", "tts")
CHAPTER_SEC = cfg("CHAPTER_SEC", 5.2)
TITLE_SEC = cfg("TITLE_SEC", 6.5)
PAUSE_SCALE = cfg("PAUSE_SCALE", 1.0)  # <1 tightens the gaps between sentences
CLIP_TAIL = cfg("CLIP_TAIL", 0.18)


def pause_of(b):
    """Long pauses (>= 2.5 s) are deliberate sound-effect moments and are kept as written."""
    p = b["pause"]
    return p if p >= 2.5 else max(0.12, p * PAUSE_SCALE)
END_HOLD = 14.0  # quiet tail for YouTube end-screen elements
XFADE = 0.9


def clip_info(text, voice):
    cid = clip_id(text, voice)
    meta = json.load(open(os.path.join(TTS, cid + ".json")))
    words = meta["words"]
    start = max(0.0, words[0][0] - 0.06)
    end = words[-1][0] + words[-1][1] + CLIP_TAIL
    return cid, start, end, words


def build():
    t = 0.0
    ev = {"lines": [], "visuals": [], "captions": [], "music": [], "sfx": [], "fx": [],
          "chapters": [], "quotes": [], "title": None, "end": None, "map": None, "counter": None}
    pending_visual = None
    cur_visual = None

    def flush_visual(at):
        nonlocal pending_visual, cur_visual
        if pending_visual is not None:
            if cur_visual is not None:
                cur_visual["end"] = at
            pending_visual["start"] = at
            ev["visuals"].append(pending_visual)
            cur_visual = pending_visual
            pending_visual = None

    def close_visual(at):
        nonlocal cur_visual
        if cur_visual is not None:
            cur_visual["end"] = at
            cur_visual = None

    for b in script.BEATS:
        k = b["kind"]
        if k == "visual":
            pending_visual = dict(b)
        elif k == "map":
            pending_visual = {"kind": "visual", "img": "__map__", "move": "none", "focus": None, "mode": "map", "zoom": None}
        elif k in ("line", "quote"):
            flush_visual(t)
            cid, s, e, words = clip_info(b["text"], b["voice"])
            dur = e - s
            item = {"t": t, "dur": dur, "cid": cid, "clip_start": s, "text": b["text"], "voice": b["voice"],
                    "words": [[w[0] - s, w[1], w[2]] for w in words]}
            ev["lines"].append(item)
            if k == "quote":
                ev["quotes"].append({"start": t - 0.4, "end": t + dur + pause_of(b) + 0.2, "text": b["show"] or b["text"],
                                     "source": b["source"]})
            t += dur + pause_of(b)
        elif k == "silence":
            flush_visual(t)
            t += b["sec"]
        elif k == "caption":
            ev["captions"].append({"start": t + 0.3, "end": t + 5.0, "text": b["text"]})
        elif k == "music":
            ev["music"].append({"t": t, "name": b["name"], "gain": b["gain"]})
        elif k == "sfx":
            ev["sfx"].append({"t": t + b["offset"], "name": b["name"], "gain": b["gain"]})
        elif k == "fx":
            ev["fx"].append({"t": t, "name": b["name"], "on": b["on"]})
        elif k == "counter":
            ev["counter"] = {"start": t, "end": t + 3.6, "text": b["text"]}
        elif k == "chapter":
            close_visual(t + 0.6)
            ev["chapters"].append({"start": t, "end": t + CHAPTER_SEC, **{x: b[x] for x in ("no", "title", "years")}})
            ev["sfx"].append({"t": t - 0.3, "name": "chapter", "gain": 0.9})
            t += CHAPTER_SEC
        elif k == "title":
            close_visual(t + 0.6)
            ev["title"] = {"start": t, "end": t + TITLE_SEC}
            ev["sfx"].append({"t": t, "name": "boom", "gain": 1.0})
            t += TITLE_SEC
        elif k == "end":
            flush_visual(t)
            ev["end"] = {"start": t}
    close_visual(t + END_HOLD)
    ev["end"]["end"] = t + END_HOLD
    ev["total"] = t + END_HOLD
    # music segments get explicit end times
    for i, m in enumerate(ev["music"]):
        m["end"] = ev["music"][i + 1]["t"] if i + 1 < len(ev["music"]) else ev["total"]
    return ev


if __name__ == "__main__":
    ev = build()
    print("total %.1f s = %.2f min" % (ev["total"], ev["total"] / 60))
    for c in ev["chapters"]:
        print("chapter", c["no"], "%.1f" % c["start"])
    os.makedirs(os.path.join(ROOT, "build"), exist_ok=True)
    json.dump(ev, open(os.path.join(ROOT, "build", "timeline.json"), "w"), ensure_ascii=False, indent=0)
