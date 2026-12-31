#!/usr/bin/env python3
"""Cut columns of the Great Isaiah Scroll out of the public-domain Google Art Project tiles.

Source (Wikimedia Commons, tagged public domain): "The Great Isaiah Scroll MS A (1QIsa) - Google Art
Project-x0-y0.jpg" ... "-x4-y0.jpg", each 29696 x 5013. The scroll reads right to left, so tile x0 holds
its end (column 54). Download the tiles into one folder as x0.jpg, x1.jpg, ... and run:

    python3 columns.py TILE_DIR 34 35

Each column is written to img/art/isaiah-scroll-colNN.jpg at one common scale.
"""
import json, os, sys
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SCALE = 0.69   # published pixels per tile pixel: a line is about 85 px apart, a column about 1,900 wide


def main(tiles, wanted):
    cols = json.load(open(os.path.join(HERE, "columns.json")))
    open_tiles = {}
    for c in wanted:
        tile, x0, y0, x1, y1 = cols[c]
        if tile not in open_tiles:
            open_tiles.clear()                       # one decoded tile is about 450 MB
            open_tiles[tile] = Image.open(os.path.join(tiles, f"x{tile}.jpg")).convert("RGB")
        im = open_tiles[tile].crop((x0, y0, x1, y1))
        im = im.resize((round(im.width * SCALE), round(im.height * SCALE)), Image.LANCZOS)
        out = os.path.join(ROOT, "img", "art", f"isaiah-scroll-col{c}.jpg")
        im.save(out, quality=68, optimize=True, progressive=True)
        print(out, im.size, os.path.getsize(out) // 1024, "KB")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
