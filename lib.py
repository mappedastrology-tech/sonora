"""Sonora carousel kit: the object look for B2C and B2B carousels.

Every slide is a 1080x1350 <section class="cv">. Build slides as HTML strings
with these helpers, pass them to page(), and render with render.py.
Paths are relative to this folder, so the HTML file must be written here.
"""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))

# Topic palettes (Taylor's pick, Dec 9 2026)
CREAM = "#f3eee6"; OX = "#5e1a1a"; BLUE = "#a9c2dc"; INKD = "#3a1414"
TOPICS = {
    "b2c": dict(bg=OX, ink=CREAM, label="#e9c9c0", sub="#f1d9d4", logo="#e9c9c0", first="THE B2C EDIT"),
    "b2b": dict(bg=BLUE, ink=INKD, label="#3b4a5c", sub="#2c3a4a", logo=INKD, first="THE B2B EDIT"),
}

CSS = """
@font-face{font-family:IS;src:url(fonts/instrument-serif-latin-400-normal.woff2)}
@font-face{font-family:IS;font-style:italic;src:url(fonts/instrument-serif-latin-400-italic.woff2)}
@font-face{font-family:CV;font-weight:500;src:url(fonts/caveat-latin-500-normal.woff2)}
@font-face{font-family:CV;font-weight:700;src:url(fonts/caveat-latin-700-normal.woff2)}
@font-face{font-family:TW;src:url(fonts/special-elite-latin-400-normal.woff2)}
@font-face{font-family:PC;src:url(fonts/pacifico-latin-400-normal.woff2)}
@font-face{font-family:IN;font-weight:400;src:url(fonts/Inter-Regular.otf)}
@font-face{font-family:IN;font-weight:600;src:url(fonts/Inter-SemiBold.otf)}
*{margin:0;padding:0;box-sizing:border-box}
body{background:#ccc}
.cv{position:relative;width:1080px;height:1350px;overflow:hidden;margin:0 0 20px}
.a{position:absolute}
.sh{filter:drop-shadow(0 16px 22px rgba(0,0,0,.28)) drop-shadow(0 3px 5px rgba(0,0,0,.18))}
.grain::after{content:"";position:absolute;inset:0;opacity:.18;mix-blend-mode:multiply;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='200' height='200' filter='url(%23n)'/%3E%3C/svg%3E")}
"""

# ---- layout grid (keep every slide on it) ----
# labels y 60 · headline y 130 · object in the middle · small line ~1050-1120 · logo y 1232
LABEL_Y, HEAD_Y, LOGO_Y = 60, 130, 1232

def bg(c): return f'<div class="a grain" style="inset:0;background:{c}"></div>'

def labels(items, color, y=LABEL_Y):
    n = len(items)
    cells = "".join(f'<span style="flex:1;text-align:{"left" if i==0 else "right" if i==n-1 else "center"}">{t}</span>' for i, t in enumerate(items))
    return f'<div class="a" style="left:70px;right:70px;top:{y}px;display:flex;font-family:IN;font-size:20px;letter-spacing:.24em;color:{color}">{cells}</div>'

def head(txt, color, size=112, x=20, y=HEAD_Y, w=1040, align="center", lh=.92):
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;text-align:{align};font-family:IS;font-size:{size}px;line-height:{lh};color:{color}">{txt}</div>'

def caps(txt, color, y, size=24, x=60, w=960, align="center"):
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;text-align:{align};font-family:IN;font-size:{size}px;line-height:1.6;letter-spacing:.22em;color:{color}">{txt}</div>'

def hand(txt, x, y, size=48, rot=-3, color="#24407a", w=600, weight=500):
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;font-family:CV;font-weight:{weight};font-size:{size}px;line-height:1.05;color:{color};transform:rotate({rot}deg)">{txt}</div>'

def obj(name, x, y, w, rot=0, extra=""):
    """A cut-out object from objects/<name>_cut.png. Check its aspect with size()."""
    return f'<img class="a sh" src="objects/{name}_cut.png" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);{extra}">'

def size(name):
    return Image.open(os.path.join(HERE, "objects", f"{name}_cut.png")).size

def logo(color, y=LOGO_Y, h=36):
    """Taylor's real Sonora wordmark, recolored. Never type 'sonora' instead."""
    fn = f"objects/wm_{color.strip('#')}.png"
    p = os.path.join(HERE, fn)
    if not os.path.exists(p):
        im = Image.open(os.path.join(HERE, "objects/sonora-wordmark.png")).convert("RGBA")
        hx = color.strip('#'); rgb = tuple(int(hx[i:i+2], 16) for i in (0, 2, 4))
        out = Image.new("RGBA", im.size, rgb + (0,)); out.putalpha(im.split()[3]); out.save(p)
    return f'<img class="a" src="{fn}" style="left:0;right:0;margin:auto;top:{y}px;height:{h}px">'

def slide(sid, html): return f'<section class="cv" id="{sid}">{html}</section>'

def page(slides, out="slides.html"):
    html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(slides)}</body></html>'
    p = os.path.join(HERE, out); open(p, "w").write(html); return p
