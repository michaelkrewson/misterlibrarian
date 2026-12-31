#!/usr/bin/env python3
"""Find the written lines on each column image, as sloping centre lines.

    python3 lines.py 34 35 [--check DIR]

Writes tools/manuscript/lines.json: {column: {w, h, half, lines: [[x0, y0, x1, y1], ...]}}, line 1 first.
--check DIR also saves each column with its lines drawn and numbered, to be looked at.
Hand corrections go in lines_fix.json: {column: {line number: [x0, y0, x1, y1], "drop": [y, ...],
"add": [[x0, y0, x1, y1], ...], "blank": [line numbers]}}.
"""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HALF = 40        # half the height of the marked band, in published pixels
SLICES = 10


def ink_of(im):
    g = im.convert("L")
    a = np.asarray(g, dtype=float)
    bg = np.asarray(g.filter(ImageFilter.GaussianBlur(14)), dtype=float)
    return ((bg - a) > 22) & (a < 170)


def smooth(p, k):
    return np.convolve(p, np.ones(k) / k, "same")


def peaks(p, gap=55, floor=0.035):
    order = np.argsort(p)[::-1]
    got = []
    for y in order:
        if p[y] < floor:
            break
        if all(abs(y - g) >= gap for g in got):
            got.append(int(y))
    return sorted(got)


def find(ink):
    h, w = ink.shape
    edges = np.linspace(int(w * .04), int(w * .96), SLICES + 1).astype(int)
    prof = [smooth(ink[:, a:b].mean(1), 31) for a, b in zip(edges, edges[1:])]
    mids = (edges[:-1] + edges[1:]) / 2
    chains = []
    for i, p in enumerate(prof):
        for y in peaks(p):
            best = None
            for c in chains:
                j, x, yy = c[-1]
                slope = (c[-1][2] - c[0][2]) / (c[-1][1] - c[0][1]) if len(c) > 2 else 0
                d = abs(y - (yy + slope * (mids[i] - x)))
                if j < i and i - j <= 3 and d < 34 and (best is None or d < best[0]):
                    best = (d, c)
            if best:
                best[1].append((i, mids[i], y))
            else:
                chains.append([(i, mids[i], y)])
    out = []
    for c in chains:
        if len(c) < 2:
            continue
        xs, ys = np.array([q[1] for q in c]), np.array([q[2] for q in c])
        m, b = np.polyfit(xs, ys, 1)
        # how far the writing reaches along the line
        cols = np.arange(w)
        cy = np.clip((m * cols + b).astype(int), HALF, h - HALF - 1)
        on = np.array([ink[cy[x] - 28:cy[x] + 28, x].any() for x in cols])
        lo, hi = edges[c[0][0]], edges[c[-1][0] + 1]
        x0, x1 = lo, hi
        while x0 > 8 and on[max(0, x0 - 45):x0].mean() > .25:
            x0 -= 10
        while x1 < w - 8 and on[x1:x1 + 45].mean() > .25:
            x1 += 10
        out.append([int(x0), int(round(m * x0 + b)), int(x1), int(round(m * x1 + b))])
    return sorted(out, key=lambda l: (l[1] + l[3]) / 2)


def main(args):
    check = None
    if "--check" in args:
        i = args.index("--check")
        check = args[i + 1]
        del args[i:i + 2]
    path = os.path.join(HERE, "lines.json")
    fixes = os.path.join(HERE, "lines_fix.json")
    fix = json.load(open(fixes)) if os.path.exists(fixes) else {}
    data = json.load(open(path)) if os.path.exists(path) else {}
    for c in args:
        im = Image.open(os.path.join(ROOT, "img", "art", f"isaiah-scroll-col{c}.jpg")).convert("RGB")
        found = find(ink_of(im))
        f = fix.get(c, {})
        found = [l for l in found if not any(abs((l[1] + l[3]) / 2 - y) < 30 for y in f.get("drop", []))]
        found = sorted(found + f.get("add", []), key=lambda l: (l[1] + l[3]) / 2)
        for n, v in f.items():
            if n.isdigit():
                found[int(n) - 1] = v
        print(c, len(found), "lines; mid-heights", [(l[1] + l[3]) // 2 for l in found])
        for n in f.get("blank", []):      # a ruled line the scribe left empty keeps its number
            found.insert(n - 1, None)
        data[c] = {"w": im.width, "h": im.height, "half": HALF, "lines": found}
        if check:
            d = ImageDraw.Draw(im)
            for n, line in enumerate(found, 1):
                if not line:
                    continue
                x0, y0, x1, y1 = line
                d.line([(x0, y0), (x1, y1)], fill=(220, 0, 0), width=4)
                for x, y in ((x0, y0), (x1, y1)):
                    d.line([(x, y - HALF), (x, y + HALF)], fill=(220, 0, 0), width=4)
                d.text((x1 + 6, y1 - 14), str(n), fill=(0, 0, 220), font_size=30)
            im.resize((im.width // 2, im.height // 2)).save(os.path.join(check, f"lines{c}.jpg"), quality=88)
    with open(path, "w") as out:
        json.dump(data, out, separators=(",", ":"))


if __name__ == "__main__":
    main(sys.argv[1:])
