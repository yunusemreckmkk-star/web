"""Generate narration clips.

Engines (project TTS_ENGINE, or the TTS_ENGINE environment variable):
  edge        Microsoft Edge neural voices via edge-tts (default, free)
  azure       Azure AI Speech (same neural voices as edge, official licence; free tier F0 ~0.5M chars/month).
              Key injected by the network proxy for <region>.tts.speech.microsoft.com (or AZURE_SPEECH_KEY).
  elevenlabs  ElevenLabs API (/with-timestamps). The API key is injected by the network proxy
              (or read from ELEVENLABS_API_KEY); voices/models come from the project's ELEVEN settings.

For every line / quote beat in script.py an mp3 + word timing json is written to
build/tts/<hash>.mp3|json. Clips are cached by text + engine + voice settings.

    python3 tools/tts.py                     generate all clips
    python3 tools/tts.py --list-voices       ElevenLabs: your voices + Turkish library voices
    python3 tools/tts.py --sample VOICE_ID   ElevenLabs: render the opening lines with a voice
"""
import asyncio, base64, hashlib, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor

import edge_tts

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from project import ROOT, script, cfg  # noqa: E402

OUT = os.path.join(ROOT, "build", "tts")
PROXY = os.environ.get("HTTPS_PROXY") or None

# Narrator voice per project (NARRATOR_VOICE). Turkish: tr-TR-AhmetNeural / tr-TR-EmelNeural.
# Multilingual voices (e.g. en-US-BrianMultilingualNeural) also read Turkish and say foreign names natively,
# but the Edge service rejects rate/pitch changes for them, so they run at their natural speed.
NARRATOR = os.environ.get("NARRATOR_VOICE") or cfg("NARRATOR_VOICE", "en-AU-WilliamMultilingualNeural")
SECOND = cfg("SECOND_VOICE", "tr-TR-EmelNeural")
MULTI = "Multilingual" in NARRATOR


def _v(voice, rate, pitch):
    if "Multilingual" in voice:
        return dict(voice=voice, rate="+0%", pitch="+0Hz")
    return dict(voice=voice, rate=rate, pitch=pitch)


VOICES = {
    "narrator":      _v(NARRATOR, cfg("NARRATOR_RATE", "-3%"), "-2Hz"),
    "narrator_slow": _v(NARRATOR, "-12%", "-4Hz"),
    "letter":        _v(NARRATOR, "-13%", "-5Hz"),
    "anna":          _v(SECOND, "-10%", "-1Hz"),
    # the author's own words (Q beats with voice="author"): a native Turkish voice, so quotes never drift
    "author":        _v(cfg("AUTHOR_VOICE", "tr-TR-AhmetNeural"), "-8%", "-3Hz"),
}


_PRON = (cfg("PRONOUNCE", {}) or {}) if (not MULTI or cfg("PRONOUNCE_WITH_MULTILINGUAL", False)) else {}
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


ENGINE = os.environ.get("TTS_ENGINE") or cfg("TTS_ENGINE", "edge")
ELEVEN_API = "https://api.elevenlabs.io/v1"
ELEVEN_DEFAULT = {
    "model": "eleven_multilingual_v2",
    "voices": {
        # voice ids are filled in per project (ELEVEN["voices"]) or via ELEVEN_VOICE_ID
        "narrator":      {"voice_id": None, "stability": 0.5, "similarity_boost": 0.8, "style": 0.15, "speed": 1.0},
        "narrator_slow": {"voice_id": None, "stability": 0.6, "similarity_boost": 0.8, "style": 0.1, "speed": 0.9},
        "letter":        {"voice_id": None, "stability": 0.65, "similarity_boost": 0.8, "style": 0.1, "speed": 0.9},
        "anna":          {"voice_id": None, "stability": 0.5, "similarity_boost": 0.8, "style": 0.2, "speed": 0.95},
    },
}


def eleven_cfg():
    c = json.loads(json.dumps(ELEVEN_DEFAULT))
    pc = cfg("ELEVEN", {}) or {}
    c["model"] = pc.get("model", c["model"])
    for k, v in (pc.get("voices") or {}).items():
        c["voices"].setdefault(k, {}).update(v)
    env_voice = os.environ.get("ELEVEN_VOICE_ID")
    for k, v in c["voices"].items():
        if env_voice and k != "anna":
            v["voice_id"] = env_voice
        if not v.get("voice_id"):  # fall back to the narrator's voice
            v["voice_id"] = c["voices"]["narrator"].get("voice_id")
    return c


AZURE_REGION = os.environ.get("AZURE_SPEECH_REGION") or (cfg("AZURE", {}) or {}).get("region", "westeurope")


def voice_params(voice):
    if ENGINE == "azure":
        return {"engine": "azure", **VOICES[voice]}
    if ENGINE == "elevenlabs":
        c = eleven_cfg()
        return {"engine": "elevenlabs", "model": c["model"], **c["voices"][voice]}
    return VOICES[voice]


def clip_id(text, voice):
    v = voice_params(voice)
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
        for attempt in range(8):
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
                await asyncio.sleep(3 + attempt * 6)
        raise RuntimeError("tts failed: " + text)


async def main():
    os.makedirs(OUT, exist_ok=True)
    beats = [b for b in script.BEATS if b["kind"] in ("line", "quote")]
    if ENGINE == "elevenlabs":
        eleven_all(beats)
        return
    if ENGINE == "azure":
        azure_all(beats)
        return
    sem = asyncio.Semaphore(1 if MULTI else 4)  # the service throttles multilingual voices hard
    jobs = [synth(b["text"], b["voice"], sem) for b in beats]
    await asyncio.gather(*jobs)


# ------------------------------------------------------------------ Azure AI Speech
def _ssml(text, v):
    from xml.sax.saxutils import escape
    return ('<speak version="1.0" xml:lang="tr-TR" xmlns="http://www.w3.org/2001/10/synthesis">'
            f'<voice name="{v["voice"]}"><prosody rate="{v["rate"]}" pitch="{v["pitch"]}">'
            f'{escape(say_text(text))}</prosody></voice></speak>')


def _azure_sdk(ssml):
    """Speech SDK: audio + real word boundaries. Returns (mp3_bytes, words) or raises."""
    import urllib.parse
    import azure.cognitiveservices.speech as sdk
    cfg_ = sdk.SpeechConfig(subscription=os.environ.get("AZURE_SPEECH_KEY", "proxy-injected"), region=AZURE_REGION)
    proxy = os.environ.get("HTTPS_PROXY")
    if proxy:
        u = urllib.parse.urlparse(proxy)
        cfg_.set_proxy(u.hostname, u.port)
    cfg_.set_speech_synthesis_output_format(sdk.SpeechSynthesisOutputFormat.Audio24Khz160KBitRateMonoMp3)
    syn = sdk.SpeechSynthesizer(speech_config=cfg_, audio_config=None)
    words = []

    def on_word(evt):
        if str(evt.boundary_type).endswith("Word"):
            words.append([evt.audio_offset / 1e7, evt.duration.total_seconds(), evt.text])
    syn.synthesis_word_boundary.connect(on_word)
    res = syn.speak_ssml_async(ssml).get()
    if res.reason != sdk.ResultReason.SynthesizingAudioCompleted:
        det = res.cancellation_details
        raise RuntimeError(f"azure sdk: {res.reason} {getattr(det, 'error_details', '')}")
    return bytes(res.audio_data), words


def _azure_rest(ssml):
    """REST fallback: audio only; word timings are estimated from the waveform (see _estimate_words)."""
    import requests
    h = {"Content-Type": "application/ssml+xml", "X-Microsoft-OutputFormat": "audio-24khz-160kbitrate-mono-mp3",
         "User-Agent": "doc-video-builder"}
    if os.environ.get("AZURE_SPEECH_KEY"):
        h["Ocp-Apim-Subscription-Key"] = os.environ["AZURE_SPEECH_KEY"]
    r = requests.post(f"https://{AZURE_REGION}.tts.speech.microsoft.com/cognitiveservices/v1",
                      data=ssml.encode("utf-8"), headers=h, timeout=120)
    if r.status_code != 200:
        raise RuntimeError(f"azure rest {r.status_code}: {r.text[:300]}")
    return r.content


def _estimate_words(mp3_path, text):
    """Spread the words over the voiced part of the clip, weighting by length and pausing at punctuation."""
    import subprocess
    import numpy as np
    raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", mp3_path, "-f", "s16le", "-ac", "1",
                                   "-ar", "16000", "-"])
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    fr = 160
    e = np.sqrt(np.convolve(x ** 2, np.ones(fr) / fr, "same"))[::fr]
    voiced = np.nonzero(e > max(e.max() * 0.04, 1e-4))[0]
    a, b = (voiced[0] / 100, voiced[-1] / 100) if len(voiced) else (0.05, len(x) / 16000)
    toks = text.split()
    w = [len(t.strip(".,;:!?…\"'")) + 1.5 + (4 if t.endswith((".", "!", "?", ":", "…")) else 2 if t.endswith((",", ";")) else 0)
         for t in toks]
    scale = (b - a) / sum(w)
    out, t = [], a
    for tok, ww in zip(toks, w):
        speak = (len(tok) + 1.5) * scale
        out.append([t, speak, tok])
        t += ww * scale
    return out


def azure_synth(text, voice):
    cid = clip_id(text, voice)
    mp3, js = os.path.join(OUT, cid + ".mp3"), os.path.join(OUT, cid + ".json")
    if os.path.exists(mp3) and os.path.exists(js):
        return cid
    v = VOICES[voice]
    ssml = _ssml(text, v)
    try:
        audio, words = _azure_sdk(ssml)
        source = "sdk"
    except Exception as e:  # SDK not usable through this network: REST + estimated timings
        print("sdk unavailable, using REST:", str(e)[:160], flush=True)
        audio, words, source = _azure_rest(ssml), None, "rest"
    open(mp3, "wb").write(audio)
    if not words:
        words = _estimate_words(mp3, say_text(text))
    json.dump({"text": text, "voice": voice, "engine": "azure", "timing": source, "words": words},
              open(js, "w"), ensure_ascii=False)
    print("ok", cid, source, text[:50], flush=True)
    return cid


def azure_all(beats):
    need = sum(len(say_text(b["text"])) for b in beats
               if not os.path.exists(os.path.join(OUT, clip_id(b["text"], b["voice"]) + ".mp3")))
    print(f"Azure ({AZURE_REGION}): {need} characters to synthesise", flush=True)
    with ThreadPoolExecutor(3) as ex:
        for f in [ex.submit(azure_synth, b["text"], b["voice"]) for b in beats]:
            f.result()


# ------------------------------------------------------------------ ElevenLabs
def _eleven_session():
    import requests
    sess = requests.Session()
    # the proxy injects the real key; a placeholder keeps clients that insist on a header happy
    key = os.environ.get("ELEVENLABS_API_KEY")
    if key:
        sess.headers["xi-api-key"] = key
    sess.headers["Content-Type"] = "application/json"
    return sess


def _words_from_alignment(al):
    """Character timings -> [[start, duration, word], ...] like edge-tts WordBoundary events."""
    chars, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    words, cur, s0, e0 = [], "", None, None
    for ch, a, b in zip(chars, st, en):
        if ch.isspace():
            if cur:
                words.append([s0, e0 - s0, cur])
            cur, s0 = "", None
            continue
        if s0 is None:
            s0 = a
        cur += ch
        e0 = b
    if cur:
        words.append([s0, e0 - s0, cur])
    return words


def eleven_synth(sess, text, voice, prev_text=None, next_text=None):
    cid = clip_id(text, voice)
    mp3, js = os.path.join(OUT, cid + ".mp3"), os.path.join(OUT, cid + ".json")
    if os.path.exists(mp3) and os.path.exists(js):
        return cid
    v = voice_params(voice)
    if not v.get("voice_id"):
        raise SystemExit("ElevenLabs: no voice id. Set ELEVEN['voices']['narrator']['voice_id'] in script.py "
                         "or the ELEVEN_VOICE_ID environment variable (see --list-voices).")
    body = {
        "text": say_text(text),
        "model_id": v["model"],
        "voice_settings": {"stability": v["stability"], "similarity_boost": v["similarity_boost"],
                           "style": v.get("style", 0.0), "use_speaker_boost": True, "speed": v.get("speed", 1.0)},
    }
    if prev_text:
        body["previous_text"] = say_text(prev_text)
    if next_text:
        body["next_text"] = say_text(next_text)
    url = f"{ELEVEN_API}/text-to-speech/{v['voice_id']}/with-timestamps?output_format=mp3_44100_128"
    import time
    for attempt in range(6):
        r = sess.post(url, json=body, timeout=180)
        if r.status_code == 200:
            d = r.json()
            open(mp3, "wb").write(base64.b64decode(d["audio_base64"]))
            words = _words_from_alignment(d.get("normalized_alignment") or d["alignment"])
            json.dump({"text": text, "voice": voice, "engine": "elevenlabs", "words": words},
                      open(js, "w"), ensure_ascii=False)
            print("ok", cid, text[:50], flush=True)
            return cid
        if r.status_code in (429, 500, 502, 503):
            time.sleep(4 + attempt * 6)
            continue
        raise SystemExit(f"ElevenLabs error {r.status_code}: {r.text[:400]}")
    raise SystemExit("ElevenLabs: too many retries")


def eleven_all(beats):
    sess = _eleven_session()
    texts = [b["text"] for b in beats]
    need = sum(len(say_text(b["text"])) for b in beats
               if not os.path.exists(os.path.join(OUT, clip_id(b["text"], b["voice"]) + ".mp3")))
    print(f"ElevenLabs: {need} characters to synthesise", flush=True)
    with ThreadPoolExecutor(3) as ex:
        futs = [ex.submit(eleven_synth, sess, b["text"], b["voice"],
                          texts[i - 1] if i > 0 else None, texts[i + 1] if i + 1 < len(texts) else None)
                for i, b in enumerate(beats)]
        for f in futs:
            f.result()


def eleven_list_voices():
    sess = _eleven_session()
    r = sess.get(f"{ELEVEN_API}/user/subscription", timeout=30)
    if r.status_code == 200:
        d = r.json()
        print(f"plan: {d.get('tier')}  characters: {d.get('character_count')}/{d.get('character_limit')}")
    else:
        raise SystemExit(f"ElevenLabs auth failed ({r.status_code}): {r.text[:300]}")
    r = sess.get(f"{ELEVEN_API}/voices", timeout=30)
    print("\n== your voices")
    for v in r.json().get("voices", []):
        lab = v.get("labels") or {}
        print(f"  {v['voice_id']}  {v['name']:<28} {lab.get('gender', ''):<7} {lab.get('accent', ''):<12} "
              f"{lab.get('description', '') or lab.get('descriptive', '')} {lab.get('use_case', '')}")
    print("\n== Turkish library voices (male, narration)")
    for q in ({"language": "tr", "gender": "male", "use_cases": "narrative_story"}, {"language": "tr", "gender": "male"}):
        r = sess.get(f"{ELEVEN_API}/shared-voices", params={"page_size": 25, **q}, timeout=30)
        for v in r.json().get("voices", []):
            print(f"  {v['voice_id']}  {v['name'][:28]:<28} {v.get('age', ''):<12} {v.get('descriptive', ''):<12} "
                  f"{v.get('use_case', ''):<16} owner={v.get('public_owner_id')} uses={v.get('cloned_by_count')}")


def eleven_sample(voice_id):
    os.environ["ELEVEN_VOICE_ID"] = voice_id
    sess = _eleven_session()
    lines = [b for b in script.BEATS if b["kind"] == "line"][:3]
    txt = " ".join(b["text"] for b in lines)
    out = os.path.join(OUT, f"sample_{voice_id}.mp3")
    v = voice_params("narrator")
    body = {"text": say_text(txt), "model_id": v["model"],
            "voice_settings": {"stability": v["stability"], "similarity_boost": v["similarity_boost"],
                               "style": v["style"], "use_speaker_boost": True, "speed": v["speed"]}}
    r = sess.post(f"{ELEVEN_API}/text-to-speech/{voice_id}?output_format=mp3_44100_128", json=body, timeout=180)
    if r.status_code != 200:
        raise SystemExit(f"ElevenLabs error {r.status_code}: {r.text[:400]}")
    open(out, "wb").write(r.content)
    print("wrote", out)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    if "--list-voices" in sys.argv:
        eleven_list_voices()
    elif "--sample" in sys.argv:
        eleven_sample(sys.argv[sys.argv.index("--sample") + 1])
    else:
        asyncio.run(main())
