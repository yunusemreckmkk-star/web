"""List files (and subcategories) in a Wikimedia Commons category."""
import sys, time, requests
UA = {"User-Agent": "DocVideoBuilder/1.0 (educational documentary tool)"}
API = "https://commons.wikimedia.org/w/api.php"

def get(params):
    for _ in range(5):
        r = requests.get(API, headers=UA, params=params, timeout=30)
        try:
            return r.json()
        except Exception:
            time.sleep(3)
    return {}

def cat(c, n=60):
    d = get({"action": "query", "format": "json", "list": "categorymembers",
             "cmtitle": c, "cmlimit": n, "cmtype": "subcat"})
    for m in d.get("query", {}).get("categorymembers", []):
        print("  [cat]", m["title"])
    d = get({"action": "query", "format": "json", "generator": "categorymembers",
             "gcmtitle": c, "gcmlimit": n, "gcmtype": "file",
             "prop": "imageinfo", "iiprop": "size|extmetadata"})
    for p in d.get("query", {}).get("pages", {}).values():
        ii = p["imageinfo"][0]
        md = ii.get("extmetadata", {})
        lic = md.get("LicenseShortName", {}).get("value", "?")
        date = md.get("DateTimeOriginal", {}).get("value", "")[:40]
        print(f"  {p['title']} | {ii['width']}x{ii['height']} | {lic} | {date}")

for c in sys.argv[1:]:
    print("==", c); cat(c); time.sleep(1)
