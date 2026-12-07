"""Mix narration, synthesised score and sound effects into the final soundtrack.

Also writes Turkish subtitles (SRT) from the TTS word timings.
"""
import json, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import soundfile as sf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from project import ROOT, cfg  # noqa: E402
import synth  # noqa: E402
from tts import pronounce_map, to_display  # noqa: E402

SR = synth.SR
BUILD = os.path.join(ROOT, "build")
TTS = os.path.join(BUILD, "tts")
OUT = os.path.join(ROOT, "output")


def decode(path):
    raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "f32le", "-ac", "1",
                                   "-ar", str(SR), "-"])
    return np.frombuffer(raw, np.float32).copy()


def db(x):
    return 10 ** (x / 20)


def rms(x):
    return float(np.sqrt(np.mean(x.astype(np.float64) ** 2)) + 1e-9)


def _cue_job(args):
    name, dur, seed = args
    return synth.render_cue(name, dur, seed)


def narration_track(ev, n):
    track = np.zeros((n, 2), np.float32)
    letter = np.zeros((n, 2), np.float32)
    for ln in ev["lines"]:
        x = decode(os.path.join(TTS, ln["cid"] + ".mp3"))
        s = int(ln["clip_start"] * SR)
        x = x[s:s + int(ln["dur"] * SR)]
        f = int(0.012 * SR)
        x[:f] *= np.linspace(0, 1, f)
        x[-f:] *= np.linspace(1, 0, f)
        if ln["voice"] == "anna":
            x = x * db(-0.5)
        dest = letter if ln["voice"] in ("letter", "anna", "narrator_slow") else track
        synth.add(dest, synth.stereo(x), ln["t"])
    # light room on the narrator, a larger, softer space for letters / quotes
    track = synth.reverb(track, 0.9, 0.07, seed=21)[:n]
    letter = synth.reverb(letter, 2.2, 0.20, seed=22)[:n]
    return track + letter


def duck_envelope(ev, n):
    fr = 100
    m = int(n / SR * fr) + 1
    act = np.zeros(m, np.float32)
    for ln in ev["lines"]:
        a, b = int((ln["t"] - 0.15) * fr), int((ln["t"] + ln["dur"] + 0.1) * fr)
        act[max(a, 0):min(b, m)] = 1.0
    # asymmetric smoothing: duck fast, recover slowly
    env = np.zeros(m, np.float32)
    v = 0.0
    up, down = 1 - np.exp(-1 / (0.25 * fr)), 1 - np.exp(-1 / (0.9 * fr))
    for i in range(m):
        tgt = act[i]
        v += (tgt - v) * (up if tgt > v else down)
        env[i] = v
    t = np.arange(n) / SR
    return np.interp(t, np.arange(m) / fr, env).astype(np.float32)


def music_track(ev, n):
    jobs = []
    for i, m in enumerate(ev["music"]):
        dur = (m["end"] - m["t"]) + 2.5
        jobs.append((m["name"], dur, i))
    with ProcessPoolExecutor(4) as ex:
        cues = list(ex.map(_cue_job, jobs))
    track = np.zeros((n, 2), np.float32)
    target = db(-21)
    for m, x in zip(ev["music"], cues):
        g = target / rms(x[int(1.5 * SR):-int(2.5 * SR)] if len(x) > 5 * SR else x) * m.get("gain", 1.0)
        synth.add(track, x * g, m["t"] - 1.0)
    return track


def sfx_track(ev, n):
    track = np.zeros((n, 2), np.float32)
    snow_off = sorted(f["t"] for f in ev["fx"] if f["name"] == "snow" and not f["on"])
    cache = {}
    for s in ev["sfx"]:
        name = s["name"]
        if name == "wind":
            end = next((t for t in snow_off if t > s["t"]), s["t"] + 40)
            x = synth.sfx_wind(min(end - s["t"] + 3, 160), seed=int(s["t"]))
        else:
            if name not in cache:
                cache[name] = synth.SFX[name]()
            x = cache[name]
        synth.add(track, x * s["gain"] * db(-3), s["t"])
    return track


def with_punct(text, words):
    """TTS word events drop punctuation; re-attach it from the spoken sentence.

    Returns [offset, duration, start, end] with character spans in `text`."""
    pos, out = 0, []
    for off, du, w in words:
        i = text.find(w, pos)
        if i < 0:
            i = pos
            j = text.find(" ", pos + 1)
            j = len(text) if j < 0 else j
        else:
            j = i + len(w)
            while j < len(text) and not text[j].isspace():
                j += 1
            lead = text[pos:i]
            if lead.strip() and not any(c.isalnum() for c in lead):
                i = pos + (len(lead) - len(lead.lstrip()))
        out.append([off, du, i, j])
        pos = j
    if out and pos < len(text) and text[pos:].strip() and not any(c.isalnum() for c in text[pos:]):
        out[-1][3] = len(text)
    return out



def ends_sentence(w):
    """True if a subtitle may break after word w. An initial ("T." in "T. S. Eliot") does not end a sentence."""
    if not w.endswith((".", "?", "!", ":", "...", "…")):
        return False
    core = w.rstrip(".")
    return not (w.endswith(".") and not w.endswith("..") and len(core) == 1 and core.isalpha() and core.isupper())


def display_tokens(ln):
    """[(abs_start, abs_end, word_as_shown_on_screen), ...] for one narration line.

    A name respelled for the voice can be spoken as several words ("Agatha Christie" -> "Egıta Kristi");
    those spoken words all map onto the same on-screen span, so they are merged into one token."""
    say, segs = pronounce_map(ln["text"])
    out, span = [], None
    for off, du, i, j in with_punct(say, ln["words"]):
        a, b = to_display(i, segs), to_display(j, segs, end=True)
        if span and a < span[1] and out:
            b = max(b, span[1])
            out[-1] = (out[-1][0], ln["t"] + off + du, ln["text"][span[0]:b].strip())
            span = (span[0], b)
            continue
        w = ln["text"][a:b].strip()
        if w:
            out.append((ln["t"] + off, ln["t"] + off + du, w))
            span = (a, b)
    return out


def build_cues(ev):
    """Subtitle cues with word timings: [{"a", "b", "words": [(start, end, word)], "split": k}].

    Same grouping rules as the SRT file; `split` is the word index where the second line starts (0 = one line)."""
    cues = []
    for ln in ev["lines"]:
        toks = display_tokens(ln)
        group = []
        for k, tok in enumerate(toks):
            group.append(tok)
            txt = " ".join(w for _, _, w in group)
            w = tok[2]
            end_sentence = ends_sentence(w) and len(txt) > 18
            if len(txt) > 70 or end_sentence or k == len(toks) - 1 or (w.endswith(",") and len(txt) > 45):
                cues.append({"a": group[0][0] - 0.05, "b": group[-1][1] + 0.25, "words": list(group)})
                group = []
    for i, c in enumerate(cues):
        if i + 1 < len(cues):
            c["b"] = min(c["b"], cues[i + 1]["a"] - 0.01)
        ws = [w for _, _, w in c["words"]]
        txt = " ".join(ws)
        c["split"] = 0
        if len(txt) > 42 and len(ws) > 1:
            c["split"] = min(range(1, len(ws)), key=lambda k: abs(len(" ".join(ws[:k])) - len(txt) / 2))
    return cues


def write_srt(ev, path):
    def ts(t):
        t = max(t, 0)
        h, r = divmod(t, 3600)
        m, s = divmod(r, 60)
        return "%02d:%02d:%02d,%03d" % (h, m, int(s), int(round((s - int(s)) * 1000)) % 1000)

    cues = []
    for ln in ev["lines"]:
        say, segs = pronounce_map(ln["text"])  # subtitles show the on-screen spelling, timings come from speech
        toks = with_punct(say, ln["words"])
        disp = ln["text"]
        group = []
        for k, (off, du, i, j) in enumerate(toks):
            group.append((off, du, i, j))
            a0 = to_display(group[0][2], segs)
            a1 = to_display(j, segs, end=True)
            txt = disp[a0:a1].strip()
            w = disp[to_display(i, segs):a1].strip()
            end_sentence = ends_sentence(w) and len(txt) > 18
            last = k == len(toks) - 1
            if len(txt) > 70 or end_sentence or last or (w.endswith(",") and len(txt) > 45):
                if last:
                    txt = disp[a0:].strip()
                cues.append([ln["t"] + group[0][0], ln["t"] + off + du + 0.15, txt])
                group = []
    # split long cues into two lines
    with open(path, "w", encoding="utf-8") as f:
        for i, (a, b, txt) in enumerate(cues, 1):
            if i < len(cues):
                b = min(b, cues[i][0] - 0.02)
            if len(txt) > 42:
                ws = txt.split()
                best = min(range(1, len(ws)), key=lambda k: abs(len(" ".join(ws[:k])) - len(txt) / 2))
                txt = " ".join(ws[:best]) + "\n" + " ".join(ws[best:])
            f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{txt}\n\n")


def main():
    ev = json.load(open(os.path.join(BUILD, "timeline.json")))
    os.makedirs(OUT, exist_ok=True)
    n = int(ev["total"] * SR)
    print("narration...", flush=True)
    voice = narration_track(ev, n)
    print("music...", flush=True)
    music = music_track(ev, n)
    print("sfx...", flush=True)
    fx = sfx_track(ev, n)
    duck = duck_envelope(ev, n)
    music *= (1 - duck * (1 - db(-11)))[:, None]
    music = synth.highpass(music, 32)  # remove sub-bass rumble (drones, booms)
    fx = synth.highpass(fx, 32)
    mix = voice * db(-1) + music + fx * db(-2)
    sf.write(os.path.join(BUILD, "stem_voice.wav"), voice, SR, subtype="FLOAT")
    sf.write(os.path.join(BUILD, "stem_music_fx.wav"), music + fx * db(-2), SR, subtype="FLOAT")
    sf.write(os.path.join(BUILD, "mix_raw.wav"), mix, SR, subtype="FLOAT")
    # voice polish + loudness normalisation (YouTube: -14 LUFS)
    print("loudnorm...", flush=True)
    meas = subprocess.run(["ffmpeg", "-hide_banner", "-i", os.path.join(BUILD, "mix_raw.wav"), "-af",
                           "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                          capture_output=True, text=True).stderr
    js = json.loads(meas[meas.rindex("{"):meas.rindex("}") + 1])
    af = ("loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={input_i}:measured_TP={input_tp}:measured_LRA={input_lra}:"
          "measured_thresh={input_thresh}:offset={target_offset}:linear=true").format(**js)
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(BUILD, "mix_raw.wav"),
                           "-af", af, "-ar", str(SR), "-c:a", "pcm_s16le", os.path.join(BUILD, "mix.wav")])
    write_srt(ev, os.path.join(OUT, cfg("YOUTUBE")["file"] + ".tr.srt"))
    print("done", flush=True)


if __name__ == "__main__":
    main()
