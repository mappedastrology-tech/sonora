"""Render every <section class="cv"> in an HTML file to JPGs, plus a contact sheet.

    python3 render.py slides.html out/

Needs: pip install playwright pillow && python3 -m playwright install chromium
"""
import sys, os
from playwright.sync_api import sync_playwright
from PIL import Image

src, out = os.path.abspath(sys.argv[1]), sys.argv[2]
os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 1400})
    pg.goto("file://" + src); pg.wait_for_timeout(1500)
    ids = pg.eval_on_selector_all("section.cv", "els => els.map(e => e.id)")
    for i in ids:
        pg.locator("#" + i).screenshot(path=f"{out}/{i}.jpg", type="jpeg", quality=90)
    b.close()
ims = [Image.open(f"{out}/{i}.jpg").resize((432, 540)) for i in ids]
cols = 4; rows = (len(ims) + cols - 1) // cols
sheet = Image.new("RGB", (cols * 442 + 10, rows * 550 + 10), "#eee")
for k, im in enumerate(ims): sheet.paste(im, (10 + (k % cols) * 442, 10 + (k // cols) * 550))
sheet.save(f"{out}/contact-sheet.jpg", quality=88)
print(len(ids), "slides ->", out)
