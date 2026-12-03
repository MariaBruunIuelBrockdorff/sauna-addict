"""Download the images listed in src/lib.py IMAGES from the Squarespace CDN to assets/img/.
Runs in GitHub Actions (see .github/workflows/fetch-images.yml). Skips images already downloaded."""
import os, sys, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from lib import IMAGES, CDN, ROOT

EXT = {"image/jpeg": "jpg", "image/png": "png", "image/webp": "webp"}
out = os.path.join(ROOT, "assets", "img")
os.makedirs(out, exist_ok=True)
ok = fail = 0
for key, path in IMAGES.items():
    if any(os.path.exists(os.path.join(out, f"{key}.{x}")) for x in EXT.values()):
        continue
    req = urllib.request.Request(f"{CDN}{path}?format=2500w", headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            ext = EXT.get(r.headers.get_content_type(), "jpg")
            data = r.read()
        with open(os.path.join(out, f"{key}.{ext}"), "wb") as f:
            f.write(data)
        ok += 1
        print(f"ok   {key}.{ext} {len(data)//1024} KB")
    except Exception as ex:
        fail += 1
        print(f"FAIL {key}: {ex}")
print(f"downloaded {ok}, failed {fail}")
