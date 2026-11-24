"""Download the images listed in assets/images.json from Wikimedia Commons.

Writes assets/img/<id>.jpg and assets/credits.json (author / license / source).
"""
import json, os, re, sys, time, html
import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {"User-Agent": "DocVideoBuilder/1.0 (educational documentary tool)"}
API = "https://commons.wikimedia.org/w/api.php"
MAXW = 1920  # Wikimedia standard thumbnail step (non-standard sizes are throttled)
STEPS = [1920, 1280, 960, 500, 330]

def strip(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()

def api(params):
    for _ in range(30):
        try:
            r = requests.get(API, headers=UA, timeout=60, params=params)
            return r.json()["query"]
        except Exception:
            time.sleep(6)
    raise RuntimeError("api failed")


def pick_step(width):
    for st in STEPS:
        if st < width:
            return st
    return None


def download(url, dest):
    for attempt in range(6):
        try:
            r = requests.get(url, headers=UA, timeout=120)
        except requests.RequestException as e:
            print("neterr", e, flush=True); time.sleep(15); continue
        if r.status_code == 200:
            tmp = dest + ".src"
            open(tmp, "wb").write(r.content)
            os.system(f'convert "{tmp}[0]" -background white -flatten -colorspace sRGB -quality 93 "{dest}" && rm "{tmp}"')
            return True
        if r.status_code == 429 and "upload.wikimedia.org" in url:
            return False  # originals are throttled per IP; caller falls back to a thumbnail
        time.sleep(5 + attempt * 10)
    return False


def batch_info(titles, width=None):
    out = {}
    for i in range(0, len(titles), 40):
        params = {"action": "query", "format": "json", "titles": "|".join(titles[i:i + 40]),
                  "prop": "imageinfo", "iiprop": "url|size|extmetadata"}
        if width:
            params["iiurlwidth"] = width
        q = api(params)
        norm = {n["from"]: n["to"] for n in q.get("normalized", [])}
        back = {v: k for k, v in norm.items()}
        for p in q["pages"].values():
            if "imageinfo" in p:
                out[back.get(p["title"], p["title"])] = (p["title"], p["imageinfo"][0])
        time.sleep(3)
    return out


def main():
    manifest = json.load(open(os.path.join(ROOT, "assets/images.json")))
    outdir = os.path.join(ROOT, "assets/img"); os.makedirs(outdir, exist_ok=True)
    credits_path = os.path.join(ROOT, "assets/credits.json")
    credits = json.load(open(credits_path)) if os.path.exists(credits_path) else {}
    big = [b for b in os.environ.get("BIG", "").split(",") if b]
    todo = {k: t for k, t in manifest.items()
            if not os.path.exists(os.path.join(outdir, k + ".jpg")) or k in big}
    info = batch_info(list(manifest.values()))
    for k, t in manifest.items():
        if t in info:
            title, ii = info[t]
            md = ii.get("extmetadata", {})
            credits[k] = {"title": title, "artist": strip(md.get("Artist", {}).get("value")),
                          "license": strip(md.get("LicenseShortName", {}).get("value")),
                          "source": ii.get("descriptionurl"), "width": ii["width"], "height": ii["height"]}
        else:
            print("MISSING", k, t, flush=True)
    json.dump(credits, open(credits_path, "w"), ensure_ascii=False, indent=1)
    # group remaining downloads by thumbnail step
    groups = {}
    for k, t in todo.items():
        if t not in info:
            continue
        w = info[t][1]["width"]
        step = 3840 if k in big and w > 3840 else pick_step(w)
        groups.setdefault(step, []).append(k)
    for step, keys in groups.items():
        urls = batch_info([manifest[k] for k in keys], step) if step else {}
        for k in keys:
            dest = os.path.join(outdir, k + ".jpg")
            ii = info[manifest[k]][1]
            u = urls.get(manifest[k], (None, {}))[1].get("thumburl") if step else ii["url"]
            ok = bool(u) and download(u, dest)
            print("ok" if ok else "FAIL", k, step, ii["width"], "x", ii["height"], flush=True)
            time.sleep(1.5)


if __name__ == "__main__":
    main()
