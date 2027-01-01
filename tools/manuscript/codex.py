#!/usr/bin/env python3
"""Cut the columns of a codex page out of a facsimile photograph, and rule their lines.

    python3 codex.py john-1 PHOTO_DIR [--check DIR]

Reads <name>.columns.json: source (the photos and where they come from) and, per column, the photo, the
crop box, and the centre of the first and last line at the left and right edge of the writing, in the
crop's own pixels. The lines between are expected evenly spaced; the spacing drifts a little, so each is
then moved onto the row with the most ink nearby, separately for the left and right half. A column's "extra" lists further lines
outside the ruling, numbered after the last one. Writes
img/art/<name>-col<N>.jpg and <name>.lines.json.
"""
import json, os, sys
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))


def snap(im, x0, x1, ta, tb, ba, bb, n):
    import numpy as np
    from PIL import ImageFilter
    g = im.convert("L")
    a = np.asarray(g, dtype=float)
    ink = ((np.asarray(g.filter(ImageFilter.GaussianBlur(14)), dtype=float) - a) > 18).astype(float)
    mid, sides = (x0 + x1) / 2, []
    for a0, a1, f in ((x0, mid, .25), (mid, x1, .75)):   # each half starts at its own centre on the ruling
        prof = np.convolve(ink[:, int(a0):int(a1)].mean(1), np.ones(23) / 23, "same")
        lo_t, lo_b = ta + (tb - ta) * f, ba + (bb - ba) * f
        pitch = (lo_b - lo_t) / (n - 1)
        ys, y = [], lo_t
        for i in range(n):
            reach = int(pitch * .3)
            c = int(round(y))
            window = prof[max(0, c - reach):c + reach + 1]
            if window.max() > .04:                       # a short or empty line keeps the expected place
                y = .7 * (max(0, c - reach) + int(window.argmax())) + .3 * y
            ys.append(y)
            y += pitch
        sides.append(ys)
    out = []
    for l, r in zip(*sides):
        lx, rx = (x0 + mid) / 2, (mid + x1) / 2
        m = (r - l) / (rx - lx)
        m = max(-.07, min(.07, m))
        c = (l + r) / 2
        out.append([x0, round(c - m * (mid - x0)), x1, round(c + m * (x1 - mid))])
    return out


def main(name, photos, check):
    spec = json.load(open(os.path.join(HERE, f"{name}.columns.json")))
    out = {}
    for c, col in spec["columns"].items():
        im = Image.open(os.path.join(photos, col["photo"])).convert("RGB").crop(col["crop"])
        path = os.path.join(ROOT, "img", "art", f"{name}-col{c}.jpg")
        im.save(path, quality=70, optimize=True, progressive=True)
        print(path, im.size, os.path.getsize(path) // 1024, "KB")
        if "ruling" not in col:
            continue
        x0, x1, ta, tb, ba, bb = col["ruling"]
        n = col.get("count", 48)
        lines = snap(im, x0, x1, ta, tb, ba, bb, n)
        for k, v in col.get("fix", {}).items():
            lines[int(k) - 1] = v
        lines += col.get("extra", [])                    # writing off the ruling, such as an addition at the foot
        out[c] = {"w": im.width, "h": im.height, "half": spec["half"], "lines": lines}
        if check:
            d = ImageDraw.Draw(im)
            for i, (a, b, e, f) in enumerate(lines, 1):
                d.line([(a, b), (e, f)], fill=(220, 0, 0), width=2)
                d.text((e + 4, f - 10), str(i), fill=(0, 0, 220), font_size=20)
            im.save(os.path.join(check, f"{name}-lines{c}.jpg"), quality=88)
    with open(os.path.join(HERE, f"{name}.lines.json"), "w") as f:
        json.dump(out, f, separators=(",", ":"))


if __name__ == "__main__":
    args, check = sys.argv[1:], None
    if "--check" in args:
        i = args.index("--check")
        check = args[i + 1]
        del args[i:i + 2]
    main(args[0], args[1], check)
