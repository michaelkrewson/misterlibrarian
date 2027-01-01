#!/usr/bin/env python3
"""Straighten scroll lines into ruled strips, to read them and to pick word boxes.

    python3 strips.py OUT.png 34:4-10 35:1

The numbers on the ruler are x positions on the column image, the ones a word box is given in.
"""
import json, math, os, sys
from PIL import Image, ImageDraw
from common import HERE, ROOT

out, specs = sys.argv[1], sys.argv[2:]
name = specs.pop(0) if "-" in specs[0] and ":" not in specs[0] else None      # a codex: "john-1" before the lines
data = json.load(open(os.path.join(HERE, f"{name}.lines.json" if name else "lines.json")))
rows = []
for spec in specs:
    col, r = spec.split(":")
    a, _, b = r.partition("-")
    im = Image.open(os.path.join(ROOT, "img", "art", f"{name or 'isaiah-scroll'}-col{col}.jpg")).convert("RGB")
    for n in range(int(a), int(b or a) + 1):
        line = data[col]["lines"][n - 1]
        if not line:
            continue
        x0, y0, x1, y1 = line
        angle = math.degrees(math.atan2(y1 - y0, x1 - x0))
        mid = ((x0 + x1) / 2, (y0 + y1) / 2)
        flat = im.rotate(angle, center=mid, resample=Image.BICUBIC, fillcolor=(255, 255, 255))
        strip = Image.new("RGB", (im.width, 124), "white")
        strip.paste(flat.crop((0, int(mid[1]) - 56, im.width, int(mid[1]) + 48)), (0, 20))
        d = ImageDraw.Draw(strip)
        for x in range(0, im.width, 100):
            d.line([(x, 0), (x, 9)], fill=(200, 0, 0), width=2)
            d.text((x + 3, 0), str(x), fill=(200, 0, 0), font_size=16)
        d.text((4, 40), f"{col}:{n}", fill=(0, 0, 220), font_size=26)
        rows.append(strip)
sheet = Image.new("RGB", (max(r.width for r in rows), sum(r.height + 4 for r in rows)), (120, 120, 120))
y = 0
for r in rows:
    sheet.paste(r, (0, y))
    y += r.height + 4
sheet.save(out)
