"""Prepare a chunked download bundle for a single documentary's page (videos go to the artifact asset store).

    python3 tools/doc_bundle.py PROJ OUTDIR

The film is re-encoded (2-pass; the bitrate is chosen so the file stays under ~190 MiB, because the
Claude Android app refuses saves over 200 MiB) and split into parts that fit the asset store (20 MiB per
file). Every Short is re-encoded, split the same way and gets a poster frame. The thumbnail and the
YouTube texts are copied next to them. Writes OUTDIR/manifest.json (part paths are local; the page maps
them to uploaded asset URLs).
"""
import json, os, shutil, subprocess, sys

PROJ, OUT = sys.argv[1], sys.argv[2]
os.environ["DOC_PROJECT"] = PROJ
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from project import ROOT, cfg  # noqa: E402

CHUNK = 19_000_000          # < 20 MiB asset cap
CAP_MIB = 190               # whole film, audio included
os.makedirs(f"{OUT}/parts", exist_ok=True)


def run(*a):
    subprocess.run(a, check=True)


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def split(src, key, filename):
    # A part whose first byte is "<" (or whitespace) is sniffed as markup and refused by the asset store,
    # so each cut moves forward past such bytes; the parts still concatenate to the exact original file.
    data, parts, start, k = open(src, "rb").read(), [], 0, 1
    size = len(data)
    while start < size:
        cut = min(start + CHUNK, size)
        while cut < size and data[cut:cut + 1] in (b"<", b" ", b"\t", b"\n", b"\r", b"\x0c"):
            cut += 1
        path = f"parts/{key}_{k:02d}.mp4"
        open(f"{OUT}/{path}", "wb").write(data[start:cut])
        parts.append({"path": path, "size": cut - start})
        start, k = cut, k + 1
    d = dur(src)
    return {"filename": filename, "size": size, "parts": parts, "duration": "%d:%02d" % (d // 60, d % 60)}


Y, T = cfg("YOUTUBE"), cfg("TITLE")
b = f"{ROOT}/build"
film = f"{OUT}/film.mp4"
if not os.path.exists(film):
    kbps = min(2600, int(CAP_MIB * 1048576 * 8 / 1000 / dur(f"{b}/video.mp4") - 160 - 40))
    log = f"{OUT}/x264"
    run("ffmpeg", "-y", "-loglevel", "error", "-i", f"{b}/video.mp4", "-c:v", "libx264", "-preset", "medium",
        "-b:v", f"{kbps}k", "-pass", "1", "-passlogfile", log, "-an", "-f", "null", "/dev/null")
    run("ffmpeg", "-y", "-loglevel", "error", "-i", f"{b}/video.mp4", "-i", f"{b}/mix.wav", "-map", "0:v", "-map", "1:a",
        "-c:v", "libx264", "-preset", "medium", "-b:v", f"{kbps}k", "-maxrate", f"{2 * kbps}k", "-bufsize", f"{4 * kbps}k",
        "-pass", "2", "-passlogfile", log, "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
        "-movflags", "+faststart", film)
    for f in os.listdir(OUT):
        if f.startswith("x264"):
            os.remove(f"{OUT}/{f}")
video = split(film, "main", Y["file"] + "_belgesel.mp4")
video.update({"title": T["name"].title(), "subtitle": T.get("subtitle", ""), "years": T.get("years", ""),
              "resolution": "1080p"})

shorts = []
for sh in cfg("SHORTS", []):
    small = f"{OUT}/short_{sh['id']}.mp4"
    if not os.path.exists(small):
        run("ffmpeg", "-y", "-loglevel", "error", "-i", f"{ROOT}/output/shorts/{sh['id']}.mp4", "-c:v", "libx264",
            "-preset", "medium", "-b:v", "2800k", "-maxrate", "4500k", "-bufsize", "9000k", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", small)
    run("ffmpeg", "-y", "-loglevel", "error", "-ss", "1.2", "-i", small, "-frames:v", "1", "-vf", "scale=540:-2",
        "-q:v", "3", f"{OUT}/short_{sh['id']}.jpg")
    s = split(small, "s_" + sh["id"], f"{Y['file']}_short_{sh['id']}.mp4")
    s.update({"id": sh["id"], "label": sh["hook"].replace("*", ""), "title": sh["title"],
              "poster": f"short_{sh['id']}.jpg"})
    shorts.append(s)

shutil.copy(f"{ROOT}/output/thumbnail.jpg", f"{OUT}/thumbnail.jpg")
shutil.copy(f"{ROOT}/output/youtube_aciklama.txt", f"{OUT}/youtube_aciklama.txt")
shutil.copy(f"{ROOT}/output/shorts/shorts_basliklar.txt", f"{OUT}/shorts_basliklar.txt")
json.dump({"video": video, "shorts": shorts}, open(f"{OUT}/manifest.json", "w"), ensure_ascii=False, indent=1)
print("film", video["duration"], round(video["size"] / 1048576, 1), "MiB", len(video["parts"]), "parts;",
      "shorts", [(s["id"], s["duration"], round(s["size"] / 1048576, 1)) for s in shorts],
      "total", round((video["size"] + sum(s["size"] for s in shorts)) / 1048576, 1), "MiB")
