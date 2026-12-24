#!/usr/bin/env python3
"""Write themes.css: the Light and Dark looks of Mister Translation (Michael, 2026-12-24).

The site's own look is "Classic": style.css, untouched, and the default. A reader who picks Light or
Dark (theme.js) gets data-mt="light|dark" on <html> and this second stylesheet on top. It is GENERATED:
every rule in style.css, and in the book pages' own <style>, that names a fixed color gets a twin here
with the color moved to Micwyn's palette. After editing style.css run:

    python3 tools/build_themes.py            # rewrites themes.css; no page needs a new stamp
    python3 tools/build_themes.py --check    # exit 1 if themes.css is out of date

Things the rules can't get right (maps, the verse bar drawn by agorai-verses.js) are in HAND below.
"""
import colorsys
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLASSIC = ("--b:#22d3ee;--blue:#4a9fd4;--purple:#a78bfa;--gold:#e8c968;--bg:#060b14;--bg1:#0a0f1a;"
           "--bg2:#0d1520;--text:#e2e8f0;--muted:#94a3b8;--dim:#94a3b8;--border:rgba(255,255,255,0.08)")
T = {
    "light": dict(vars="--b:#b33e1a;--blue:#1f648f;--purple:#6a46b5;--gold:#7d5a00;--bg:#fbf7f3;--bg1:#ffffff;"
                       "--bg2:#f6f0ea;--text:#2a2140;--muted:#5f5573;--dim:#6a6080;--border:#e8ded5",
                  fill="#c4461f", fill2="#a93a18", on="#ffffff", strong="#1b1033", text="#2a2140", muted="#5f5573",
                  panel="#ffffff", panel2="#f6f0ea", gold="138,100,0", hl="27,16,51"),
    "dark": dict(vars="--b:#ffab8a;--blue:#9ccaff;--purple:#c3aefc;--gold:#e8c968;--bg:#150d26;--bg1:#1b1033;"
                      "--bg2:#201339;--text:#ece6f3;--muted:#b5a9c6;--dim:#a597b9;--border:#2f2249",
                 fill="#ff6a3d", fill2="#ff855f", on="#1b1033", strong="#fbf8fd", text="#ece6f3", muted="#b5a9c6",
                 panel="#1b1033", panel2="#201339", gold="232,201,104", hl="255,255,255"),
}
# Left as they are in every theme: marks on photos and videos, the highlighter swatches, the drawn maps, the m8k mark.
KEEP = re.compile(r"vlink|\.v-sw|\.rg-|\.reg-|\.region-map|\.route-map svg|\.route-inset svg|m8k|\.hub")

HAND = """
/* The drawn maps are gold on dark parchment in every theme. */
:root[data-mt] :is(.region-map,.route-map,.route-inset) svg{%s}
/* Drawn by agorai-verses.js, reader-notes.js and micwyn-sync.js. */
:root[data-mt] .agv-bar{background:var(--bg1);color:var(--text);border-color:var(--border)}
:root[data-mt] .agv-bar .agv-x{color:var(--text)}
:root[data-mt] :is(.agv-bookm a,.agv-ment a,.agv-bub,.agv-ai){color:var(--b)}
:root[data-mt] .agv-bub{border-color:currentColor}
:root[data-mt="light"] .agv-ai{background:#fbe9e1}
:root[data-mt="light"] :is(.agv-go,.agv-post){background:#c4461f;color:#fff}
:root[data-mt="dark"] :is(.agv-go,.agv-post){background:#ff6a3d;color:#1b1033}
:root[data-mt="light"] .v-pop-dock .v-mi{background:rgba(27,16,51,.05)}
/* Rules and boxes written into a few pages by hand. */
:root[data-mt] [style*="rgba(255,255,255,.1"]{border-color:var(--border)!important}
:root[data-mt="light"] .cs-era:not(.cs-on){background:#fff;color:#5f5573;border-color:#dccfc3}
:root[data-mt="light"] .t-mine{color:#6a4c00}
""" % CLASSIC


def _rgb(h):
    h = h.lstrip("#")
    h = "".join(c * 2 for c in h) if len(h) == 3 else h[:6]
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _lum(c):
    f = lambda v: v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    r, g, b = (f(x / 255) for x in c)
    return .2126 * r + .7152 * g + .0722 * b


def _darken(c, want=5.6):
    """The same hue, dark enough to read as text on white."""
    h, l, s = colorsys.rgb_to_hls(*(x / 255 for x in c))
    while True:
        o = tuple(round(x * 255) for x in colorsys.hls_to_rgb(h, max(l, 0), min(s, .85)))
        if 1.05 / (_lum(o) + .05) >= want:
            return "#%02x%02x%02x" % o
        l -= .02


def _convert(prop, val, theme):
    k = T[theme]
    text = prop in ("color", "fill", "-webkit-text-fill-color")
    ground = prop.startswith("background")

    def hexa(m):
        c = _rgb(m[0])
        light = colorsys.rgb_to_hls(*(x / 255 for x in c))[1]
        spread = max(c) - min(c)
        if text and max(c) < 45:                    # near-black lettering on a gold button
            return k["on"]
        if c == (243, 217, 138) and ground:         # a gold button, hovered
            return k["fill2"]
        if text or prop.startswith(("border", "stroke", "outline")):
            if spread < 30 and light > .85:
                return k["strong"] if light > .95 or theme == "dark" else k["text"]
            if spread < 40 and light > .45:
                return k["muted"] if light < .72 else k["text"]
            if light < .45 and spread < 60:
                return k["muted"]
            return _darken(c) if theme == "light" else m[0]
        if ground and light < .2:
            return k["panel2"] if light > .07 else k["panel"]
        return m[0]

    def rgba(m):
        r, g, b, a = (x.strip() for x in m[1].split(","))
        c, alpha = (int(r), int(g), int(b)), float(a)
        if c in ((232, 201, 104), (201, 162, 39)):
            return f"rgba({k['gold']},{a})"
        if c == (255, 255, 255):
            return f"rgba({k['hl']},{a})"
        if c == (0, 0, 0):
            soft = "shadow" in prop or (ground and alpha <= .35)   # a shade on dark is a smudge on white
            return f"rgba(27,16,51,{alpha * .25:.2f})" if theme == "light" and soft else m[0]
        if max(c) < 30:
            return f"rgba({','.join(map(str, _rgb(k['panel'])))},{a})" if alpha > .9 else m[0]
        if theme == "light" and text and alpha >= .6:
            return _darken(c)
        return m[0]

    v = re.sub(r"rgba?\(([^(),]*,[^(),]*,[^(),]*,[^(),]*)\)", rgba, val)
    v = re.sub(r"#[0-9a-fA-F]{3,8}\b", hexa, v)
    return v.replace("var(--gold)", k["fill"]) if ground else v


def _walk(css, theme, scope):
    out, i = [], 0
    while (j := css.find("{", i)) >= 0:
        head, depth, e = css[i:j].strip(), 1, j + 1
        while depth:
            depth += {"{": 1, "}": -1}.get(css[e], 0)
            e += 1
        body, i = css[j + 1:e - 1], e
        if head.startswith(("@media", "@supports")):
            inner = "" if "print" in head else _walk(body, theme, scope)
            if inner:
                out.append(f"{head}{{{inner}}}")
            continue
        if head.startswith("@") or head == ":root":
            continue
        sels = [s.strip() for s in re.split(r",(?![^(]*\))", head) if not KEEP.search(s)]
        rules = []
        for d in re.split(r";(?![^(]*\))", body):
            if ":" not in d:
                continue
            p, v = (x.strip() for x in d.split(":", 1))
            n = _convert("color" if p.startswith("--") else p.lower(), v, theme)
            if n != v:
                rules.append(f"{p}:{n}")
        if sels and rules:
            # "html.x" and "body" sit at or above the scope's own element
            full = [re.sub(r"^html", scope, s) if s.startswith("html") else f"{scope} {s}" for s in sels]
            out.append(",".join(full) + "{" + ";".join(rules) + "}")
    return "\n".join(out)


def build():
    css = open(os.path.join(ROOT, "style.css"), encoding="utf-8").read()
    page = open(os.path.join(ROOT, "book-genesis.html"), encoding="utf-8").read()
    css += "\n".join(re.findall(r"<style>(.*?)</style>", page, flags=re.S))
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    out = ["/* GENERATED by tools/build_themes.py from style.css. Don't edit by hand: Light and Dark for readers who pick them. */"]
    for theme, k in T.items():
        scope = f':root[data-mt="{theme}"]'
        out += [f"{scope}{{{k['vars']};color-scheme:{theme}}}", _walk(css, theme, scope)]
    return "\n".join(out) + HAND


if __name__ == "__main__":
    dest, new = os.path.join(ROOT, "themes.css"), build()
    old = open(dest, encoding="utf-8").read() if os.path.exists(dest) else ""
    if "--check" in sys.argv:
        sys.exit("themes.css is out of date: run python3 tools/build_themes.py" if old != new else 0)
    open(dest, "w", encoding="utf-8").write(new)
    print(f"themes.css: {len(new):,} bytes")
