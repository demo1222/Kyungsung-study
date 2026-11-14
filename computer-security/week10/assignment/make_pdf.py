"""Combine Burp Suite screenshots into one PDF.

Put screenshots in ./screenshots (named 01_..., 02_... so they sort in order), then run:
    pip install pillow
    python make_pdf.py
Output: week10_burp_suite_screenshots.pdf
"""
from pathlib import Path
from PIL import Image

here = Path(__file__).parent
src = here / "screenshots" if (here / "screenshots").is_dir() else here
imgs = sorted(p for p in src.iterdir()
              if p.suffix.lower() in {".png", ".jpg", ".jpeg"})
if not imgs:
    raise SystemExit("No images found in ./screenshots")
pages = [Image.open(p).convert("RGB") for p in imgs]
out = here / "week10_burp_suite_screenshots.pdf"
pages[0].save(out, save_all=True, append_images=pages[1:], resolution=150)
print(f"Saved {out} ({len(pages)} pages)")
