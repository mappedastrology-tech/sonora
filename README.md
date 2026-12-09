# Sonora carousel kit (object look)

This branch holds everything a Sonora agent needs to build B2C and B2B carousels in the object look Taylor chose on Dec 9, 2026. It is not part of the website: never merge this branch into main.

Rules live in the Sonora Social Playbook in Notion, section 8. Read that first. Only B2C (weekly, oxblood) and B2B (monthly, powder blue) use this look. Grow your business, Viral, Funnies and AI in marketing keep their own looks.

## Setup (once per run)

    git clone --depth 1 -b carousel-kit https://github.com/mappedastrology-tech/sonora kit && cd kit
    pip install --break-system-packages playwright pillow rembg onnxruntime opencv-python-headless
    python3 -m playwright install chromium

## Build a carousel

1. Plan first. For every slide, write down the idea, the object that carries it, and how the words sit on that object (printed, stamped, chalked, handwritten, typed). Words only go where words really appear on that object. No text on bread. Change the objects from post to post.
2. For a real campaign item, the object is that campaign's actual product or piece, cut out. Concept objects are only for the cover, the recap, and items with nothing physical.
3. Find photos. Unsplash works: download from `https://images.unsplash.com/photo-<id>?w=1400&q=85` with curl. Pick a straight-on shot of the whole object on a plain background so nothing gets cut off.
4. Cut them out: `python3 cut.py objects/<name>` turns `objects/<name>.jpg` into `objects/<name>_cut.png` (the isnet model downloads on first use). Look at every cutout with your eyes before using it: whole object, clean edges, no leftover background, any brand logo painted out.
5. Words on a surface at an angle (a box lid, a sign): render the words as a transparent PNG and warp them on with
   `python3 warp_ink.py base_cut.png words.png out_cut.png "[(TLx,TLy),(TRx,TRy),(BRx,BRy),(BLx,BLy)]"`.
   Flat, straight-on objects can take HTML text on top with `mix-blend-mode:multiply`.
6. Copy `examples/b2c_example.py`, change the words and objects, and use `TOPICS["b2b"]` for B2B. Keep the grid in `lib.py`: labels at the top, headline, object in the middle, one small capital line under it, the real logo at the bottom (`logo()`, never typed text).
7. Render: `python3 render.py my-post.html out/my-post`. Then open `out/my-post/contact-sheet.jpg` and check every slide: nothing cut off, nothing overlapping, all text readable, the object centered between the headline and the small line. Fix and re-render before showing Taylor.

## What is here

- `lib.py`: palettes, fonts, the grid and helpers (`bg`, `labels`, `head`, `caps`, `hand`, `obj`, `logo`, `slide`, `page`).
- `render.py`: HTML to 1080x1350 JPGs plus a contact sheet.
- `cut.py`, `warp_ink.py`: cutouts and warped printing.
- `objects/`: Taylor's wordmark and every cutout used so far. Reuse them only when they truly fit a new post.
- `fonts/`: Instrument Serif, Inter, Caveat, Special Elite, Pacifico.
- `examples/b2c_example.py`: the approved B2C reference carousel.
