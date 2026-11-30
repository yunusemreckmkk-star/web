"""Search Wikimedia Commons for files and print title, size and license."""
import sys, json, time, requests

UA = {"User-Agent": "DocVideoBuilder/1.0 (educational documentary tool)"}
API = "https://commons.wikimedia.org/w/api.php"

def search(q, n=8):
    r = requests.get(API, headers=UA, params={
        "action": "query", "format": "json", "generator": "search",
        "gsrsearch": q, "gsrnamespace": 6, "gsrlimit": n,
        "prop": "imageinfo", "iiprop": "size|extmetadata|mime",
    }, timeout=30)
    try:
        pages = r.json().get("query", {}).get("pages", {})
    except Exception:
        time.sleep(3); return search(q, n)
    for p in sorted(pages.values(), key=lambda x: x.get("index", 0)):
        ii = p["imageinfo"][0]
        md = ii.get("extmetadata", {})
        lic = md.get("LicenseShortName", {}).get("value", "?")
        print(f"  {p['title']} | {ii['width']}x{ii['height']} | {lic}")

for q in sys.argv[1:]:
    print("==", q)
    search(q); time.sleep(2.5)
