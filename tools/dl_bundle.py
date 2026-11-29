"""Prepare a chunked download bundle for the artifact page: dl/<files>, manifest.json."""
import json, os, subprocess, sys, shutil
PROJ = sys.argv[1]               # e.g. yasarkemal
NAME = sys.argv[2]               # output filename base, e.g. yasar_kemal_belgesel
ROOT = f"/home/user/web/projects/{PROJ}"
DL = "/tmp/claude-0/-home-user-web/5f0f3fc5-8ff4-5878-9c8f-a6a7ac335b60/scratchpad/dl"
CHUNK = 14_000_000
os.makedirs(f"{DL}/v", exist_ok=True)
for f in os.listdir(f"{DL}/v"):
    os.remove(f"{DL}/v/{f}")

def run(*a):
    subprocess.run(a, check=True)

def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)

def split(src, key, filename, label=None):
    size = os.path.getsize(src)
    parts = []
    with open(src, "rb") as f:
        k = 0
        while True:
            b = f.read(CHUNK)
            if not b:
                break
            k += 1
            path = f"v/{key}_{k:02d}.mp4"
            open(f"{DL}/{path}", "wb").write(b)
            parts.append({"path": path, "size": len(b)})
    d = dur(src)
    item = {"filename": filename, "size": size, "parts": parts, "duration": "%d:%02d" % (d // 60, d % 60)}
    if label:
        item["label"] = label
    return item

# main video: 2-pass 2600k so the file stays under the Android app's 200 MiB save limit
main = f"{DL}/main.mp4"
b = f"{ROOT}/build"
run("ffmpeg", "-y", "-loglevel", "error", "-i", f"{b}/video.mp4", "-c:v", "libx264", "-preset", "medium", "-b:v", "2600k",
    "-pass", "1", "-passlogfile", f"{DL}/x264dl", "-an", "-f", "null", "/dev/null")
run("ffmpeg", "-y", "-loglevel", "error", "-i", f"{b}/video.mp4", "-i", f"{b}/mix.wav", "-map", "0:v", "-map", "1:a",
    "-c:v", "libx264", "-preset", "medium", "-b:v", "2600k", "-maxrate", "5000k", "-bufsize", "10000k", "-pass", "2",
    "-passlogfile", f"{DL}/x264dl", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", main)
video = split(main, "main", NAME + ".mp4")
video["resolution"] = "1080p"

sys.path.insert(0, "/home/user/web/tools")
os.environ["DOC_PROJECT"] = PROJ
from project import cfg  # noqa: E402
shorts = []
for sh in cfg("SHORTS"):
    src = f"{ROOT}/output/shorts/{sh['id']}.mp4"
    small = f"{DL}/short_{sh['id']}.mp4"
    run("ffmpeg", "-y", "-loglevel", "error", "-i", src, "-c:v", "libx264", "-preset", "medium", "-b:v", "2800k",
        "-maxrate", "4500k", "-bufsize", "9000k", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", small)
    label = sh["hook"].replace("*", "")
    shorts.append(split(small, "s_" + sh["id"], f"{NAME}_short_{sh['id']}.mp4", label))

for f in ("thumbnail.jpg", "youtube_aciklama.txt"):
    shutil.copy(f"{ROOT}/output/{f}", f"{DL}/{f}")
shutil.copy(f"{ROOT}/output/shorts/shorts_basliklar.txt", f"{DL}/shorts_basliklar.txt")
json.dump({"video": video, "shorts": shorts}, open(f"{DL}/manifest.json", "w"), ensure_ascii=False, indent=1)
tot = video["size"] + sum(s["size"] for s in shorts)
print("main", round(video["size"] / 1048576, 1), "MiB,", len(video["parts"]), "parts; shorts", [round(s["size"] / 1048576, 1) for s in shorts],
      "total", round(tot / 1048576, 1), "MiB")
