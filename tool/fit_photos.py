"""Resize downloaded StockSnap originals for tests 3 to 5 to 960 px wide.

Usage: python3 tool/fit_photos.py ~/Downloads
Originals that are missing are listed and skipped.
"""
import pathlib, sys
from PIL import Image, ImageOps

OUT = pathlib.Path(__file__).parent.parent / "assets/photos"
PHOTOS = dict(pilots="X6HYI3RVXT", guitar="R0RXYU2TVV", stall="TADXW1KLGW", mural="GWDEXDGSE6", pots="NPPTA6CQTM",
              truck="CJTDD4VWOX", terminal="4LNIPV0W8H", baker="T08IOI7P1E", hiker="Z9PC4ER5NO", laundry="2SINLH6BNW",
              garden="LGNABNUOFF", airplane="DDSTKU4W97", clothes="JN0TSD4UG5", walkers="B5TSAOJN9V",
              barber="O6KYUCUFY4", booth="7FLAARLMPI", stairs="5CWZWJJNUT", bench="KIUM38C5VI")
# Portrait photos are cut to 800 px high; the share of the surplus taken off the top.
CROP = dict(barber=.55, stairs=.2, bench=.3)

for name, code in PHOTOS.items():
    src, out = pathlib.Path(sys.argv[1]) / f"StockSnap_{code}.jpg", OUT / f"{name}.jpg"
    if out.exists():
        continue
    if not src.exists():
        print("missing", name, code)
        continue
    im = Image.open(src)
    im.draft("RGB", (2000, 2000))
    im = ImageOps.exif_transpose(im).convert("RGB")
    im = im.resize((960, round(im.height * 960 / im.width)), Image.LANCZOS)
    if name in CROP:
        top = round((im.height - 800) * CROP[name])
        im = im.crop((0, top, 960, top + 800))
    im.save(out, quality=82, optimize=True)
    print(name, im.size)
