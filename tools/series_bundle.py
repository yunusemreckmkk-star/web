"""Prepare a chunked download bundle for a multi-episode series page.

    python3 tools/series_bundle.py OUTDIR PROJ1 PROJ2 ...

For every project: the episode is re-encoded (2-pass 2600k, so each file stays under the
Android app's 200 MiB save limit), split into parts that fit the artifact asset store
(20 MiB per file), and its Short, thumbnail and YouTube texts are copied next to it.
Writes OUTDIR/manifest.json describing everything (part paths are local; the page maps
them to uploaded asset URLs).
"""
import json, os, shutil, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1]
PROJS = sys.argv[2:]
CHUNK = 19_000_000          # < 20 MiB asset cap
os.makedirs(f"{OUT}/parts", exist_ok=True)


def run(*a):
    subprocess.run(a, check=True)


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def split(src, key, filename):
    size, parts = os.path.getsize(src), []
    with open(src, "rb") as f:
        k = 0
        while True:
            b = f.read(CHUNK)
            if not b:
                break
            k += 1
            path = f"parts/{key}_{k:02d}.mp4"
            open(f"{OUT}/{path}", "wb").write(b)
            parts.append({"path": path, "size": len(b)})
    d = dur(src)
    return {"filename": filename, "size": size, "parts": parts, "duration": "%d:%02d" % (d // 60, d % 60)}


def encode_episode(root, dst, log):
    b = f"{root}/build"
    run("ffmpeg", "-y", "-loglevel", "error", "-i", f"{b}/video.mp4", "-c:v", "libx264", "-preset", "medium",
        "-b:v", "2600k", "-pass", "1", "-passlogfile", log, "-an", "-f", "null", "/dev/null")
    run("ffmpeg", "-y", "-loglevel", "error", "-i", f"{b}/video.mp4", "-i", f"{b}/mix.wav", "-map", "0:v", "-map", "1:a",
        "-c:v", "libx264", "-preset", "medium", "-b:v", "2600k", "-maxrate", "5000k", "-bufsize", "10000k",
        "-pass", "2", "-passlogfile", log, "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
        "-movflags", "+faststart", dst)


episodes, shorts = [], []
for n, proj in enumerate(PROJS, 1):
    root = f"/home/user/web/projects/{proj}"
    os.environ["DOC_PROJECT"] = proj
    ns = {}
    exec(compile(open(f"{root}/script.py", encoding="utf-8").read(), "script.py", "exec"),
         {"__builtins__": __builtins__, **__import__("beats").__dict__}, ns)
    Y, T = ns["YOUTUBE"], ns["TITLE"]
    full = f"{OUT}/ep{n}.mp4"
    if not os.path.exists(full):
        encode_episode(root, full, f"{OUT}/x264_{n}")
    ep = split(full, f"e{n}", Y["file"] + ".mp4")
    ep.update({"no": n, "title": T["subtitle"].split("·", 1)[1].strip(), "years": T["years"],
               "thumb": f"thumb{n}.jpg", "desc": f"aciklama{n}.txt", "resolution": "1080p"})
    shutil.copy(f"{root}/output/thumbnail.jpg", f"{OUT}/thumb{n}.jpg")
    shutil.copy(f"{root}/output/youtube_aciklama.txt", f"{OUT}/aciklama{n}.txt")
    episodes.append(ep)
    for sh in ns.get("SHORTS", []):
        small = f"{OUT}/short_{sh['id']}.mp4"
        if not os.path.exists(small):
            run("ffmpeg", "-y", "-loglevel", "error", "-i", f"{root}/output/shorts/{sh['id']}.mp4", "-c:v", "libx264",
                "-preset", "medium", "-b:v", "2800k", "-maxrate", "4500k", "-bufsize", "9000k", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", small)
        s = split(small, f"s{n}", f"{Y['file']}_short.mp4")
        s.update({"no": n, "label": sh["hook"].replace("*", ""), "title": sh["title"]})
        shorts.append(s)

with open(f"{OUT}/shorts_basliklar.txt", "w", encoding="utf-8") as f:
    for n, proj in enumerate(PROJS, 1):
        f.write(open(f"/home/user/web/projects/{proj}/output/shorts/shorts_basliklar.txt", encoding="utf-8").read().strip() + "\n\n")
json.dump({"episodes": episodes, "shorts": shorts}, open(f"{OUT}/manifest.json", "w"), ensure_ascii=False, indent=1)
for e in episodes:
    print("ep", e["no"], e["duration"], round(e["size"] / 1048576, 1), "MiB", len(e["parts"]), "parts")
print("shorts", [round(s["size"] / 1048576, 1) for s in shorts])
print("total", round((sum(e["size"] for e in episodes) + sum(s["size"] for s in shorts)) / 1048576, 1), "MiB")
