#!/usr/bin/env python3
"""
Download every externally hosted case-study image (Wix CDN + the KOKO app icon)
into assets/images/<case>/, convert to WebP, and rewrite index.html to use the
local copies. Safe to re-run: files already present are not re-downloaded.

Usage (from the repo root):
    pip install pillow requests
    python3 scripts/localize_images.py            # download + rewrite
    python3 scripts/localize_images.py --dry-run  # show what would happen
"""
import json, os, re, sys, io, time
try:
    import requests
    from PIL import Image
except ImportError:
    sys.exit("Run: pip install pillow requests")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(ROOT, "scripts", "wix-images-manifest.json")
INDEX = os.path.join(ROOT, "index.html")
DRY = "--dry-run" in sys.argv
MAX_W = 1600          # case-study screenshots never need more than this
QUALITY = 82
UA = {"User-Agent": "Mozilla/5.0 (portfolio asset localiser)"}

manifest = json.load(open(MANIFEST, encoding="utf-8"))
html = open(INDEX, encoding="utf-8").read()
ok = skipped = failed = 0

for item in manifest:
    url, local = item["url"], item["local"]
    dest = os.path.join(ROOT, local)
    if os.path.exists(dest):
        skipped += 1
    elif DRY:
        print(f"would download  {url}\n           ->  {local}")
        continue
    else:
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        try:
            r = requests.get(url, headers=UA, timeout=30)
            r.raise_for_status()
            im = Image.open(io.BytesIO(r.content))
            if im.mode not in ("RGB", "RGBA"):
                im = im.convert("RGBA" if "A" in im.getbands() or im.mode == "P" else "RGB")
            if im.width > MAX_W:
                im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
            im.save(dest, "WEBP", quality=QUALITY, method=6)
            ok += 1
            print(f"saved  {local}  ({os.path.getsize(dest)//1024} KB)")
            time.sleep(0.2)   # be polite to the CDN
        except Exception as e:
            failed += 1
            print(f"FAILED {url}\n       {e}")
            continue
    if os.path.exists(dest):
        html = html.replace(f'src="{url}"', f'src="{local}"')

if not DRY:
    open(INDEX, "w", encoding="utf-8").write(html)
remaining = len(re.findall(r'src="https://(?:static\.wixstatic\.com|play-lh\.googleusercontent\.com)', html))
print(f"\n{ok} downloaded, {skipped} already present, {failed} failed. External image refs left in index.html: {remaining}")
if failed:
    sys.exit(1)
