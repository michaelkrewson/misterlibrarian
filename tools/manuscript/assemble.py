#!/usr/bin/env python3
"""Turn a chapter's hand-written matches (isaiah-NN.txt) into manuscript/isaiah-NN.json.

    python3 assemble.py 41 [--show] [--crops OUT.png]
    python3 assemble.py john-1 ...      (a Greek codex: john-1.txt, john-1.lines.json -> manuscript/john-1.json)

The verse words come from the built pages, so the JSON fits them by construction.
--show prints each match in words, to be read over. --crops draws every word box, to be looked at.

The source file, verse by verse:

    == 2 34:5-6                  verse, then its column:line or column:line-line (more than one if needed)
    head: English | Español | Français        what differs, biggest first (needed when there is a card)
    minor: ... | ... | ...                    (optional; a default line is added)
    damage: ... | ... | ...                   the photo is torn or stained on this verse (optional)
    0 who?|¿quién?|qui ? = 0 | 0 | 0          one line per Hebrew word: glosses = the positions of its
    1 ... = 1-2,5 | - | 3                     words in English, Spanish and French; '!' marks a doubtful match
    * 4 ויקראהו 34:5 700-860 +and            a card: our word's number ('-' = the scroll adds it; 4+5 = two),
                                             the scroll's Hebrew read off the photo ('-' = it lacks the word),
                                             the box (^-30 lifts it, for writing above the line)
    sg: ... | ... | ...                      what the scroll's word means (not needed with +and / -and)
    og: ... | ... | ...                      ours (default: the gloss)
    why: ... | ... | ...                     why it matters or does not
    ?                                        under a card: the reading itself is disputed or unclear

A word broken over two lines has a second box after the first: ~col:line:x0-x1 (^22 lowers it).
A verse the manuscript does not have: "== 1 1:11-12 absent", the lines where its text passes over it.
"manuscript" and "Greek" stand where the lines above say "scroll" and "Hebrew".
"""
import json, os, re, sys
from common import HERE, ROOT, greek as is_greek, page, verses

GAP = "https://commons.wikimedia.org/wiki/File:The_Great_Isaiah_Scroll_MS_A_(1QIsa)_-_Google_Art_Project-x{}-y0.jpg"
SAME = ["The scroll has the same words as our Hebrew", "El rollo tiene las mismas palabras que nuestro hebreo",
        "Le rouleau a les mêmes mots que notre hébreu"]
SPELL = ["Only the spelling differs: the scroll writes some words another way, often with more letters.",
         "Solo cambia la ortografía: el rollo escribe algunas palabras de otro modo, a menudo con más letras.",
         "Seule l’orthographe change : le rouleau écrit certains mots autrement, souvent avec plus de lettres."]
EXACT = ["Letter for letter the same.", "Igual letra por letra.", "Identique lettre pour lettre."]
ALSO = ["Any other differences in this verse are only spelling.", "Las demás diferencias del versículo son solo de ortografía.",
        "Les autres différences du verset ne sont que d’orthographe."]
AND = ["and", "y", "et"]
PLUS = ["Only an added ‘and’; the sense is the same.", "Solo una «y» añadida; el sentido es el mismo.",
        "Seulement un « et » de plus ; le sens est le même."]
MINUS = ["The scroll lacks this ‘and’; the sense is the same.", "El rollo no tiene esta «y»; el sentido es el mismo.",
         "Le rouleau n’a pas ce « et » ; le sens est le même."]


# The same lines for a Greek codex.
CODEX = {
    "SAME": ["The manuscript has the same words as our Greek", "El manuscrito tiene las mismas palabras que nuestro griego",
             "Le manuscrit a les mêmes mots que notre grec"],
    "SPELL": ["No difference beyond spelling or short forms of sacred names.",
              "Ninguna diferencia aparte de la ortografía o las abreviaturas de los nombres sagrados.",
              "Aucune différence hormis l’orthographe ou les abréviations des noms sacrés."],
    "ALSO": ["Any other differences in this verse are only spelling or short forms of sacred names.",
             "Las demás diferencias del versículo son solo de ortografía o abreviaturas de nombres sagrados.",
             "Les autres différences du verset ne sont que d’orthographe ou des abréviations de noms sacrés."],
    "MINUS": ["The manuscript lacks this ‘and’; the sense is the same.", "El manuscrito no tiene esta «y»; el sentido es el mismo.",
              "Le manuscrit n’a pas ce « et » ; le sens est le même."],
}
RECORD = "https://archiv.ub.uni-marburg.de/ubfind/Record/urn:nbn:de:hebis:04-eb2025-0383"
# The Madrid Hebrew Bible of 1280 (BH MSS 1). Nothing is claimed by default about a verse: each one without
# "eq" (read letter for letter) needs its own minor: line.
MADRID = {
    "SAME": ["The manuscript has the same words as our Hebrew", "El manuscrito tiene las mismas palabras que nuestro hebreo",
             "Le manuscrit a les mêmes mots que notre hébreu"],
    "EXACT": ["The same letters as ours. The vowel points and accents were not compared one by one.",
              "Las mismas letras que el nuestro. Los puntos vocálicos y los acentos no se han comparado uno por uno.",
              "Les mêmes lettres que le nôtre. Les points-voyelles et les accents n’ont pas été comparés un à un."],
}
MADRID_RECORD = "https://patrimoniodigital.ucm.es/s/patrimonio/item/22"
MADRID_LABEL = {1: ["right column", "columna derecha", "colonne de droite"],
                2: ["middle column", "columna central", "colonne du milieu"],
                3: ["left column", "columna izquierda", "colonne de gauche"]}
# Columns 4-6 are the same three places on the following page (a chapter that runs over).
MADRID_LABEL.update({c + 3: [f"{a} {b}" for a, b in zip(MADRID_LABEL[c], ["of the next page", "de la página siguiente", "de la page suivante"])]
                     for c in (1, 2, 3)})
# column number on our pictures -> where it is on the leaf
SIDE = [["front of the leaf", "anverso de la hoja", "recto du feuillet"], ["back of the leaf", "reverso de la hoja", "verso du feuillet"],
        ["front of the next leaf", "anverso de la hoja siguiente", "recto du feuillet suivant"],
        ["back of the leaf before", "reverso de la hoja anterior", "verso du feuillet précédent"]]
WORD = ["column", "columna", "colonne"]


def label(c, nxt=False, prev=False):
    side, n = (2 if nxt else 0, c) if c <= 4 else (3 if prev else 1, c - 4)
    return [f"{SIDE[side][l]}, {WORD[l]} {n}" for l in range(3)]


def three(s):
    parts = [p.strip().replace("'", "’") for p in s.split("|")]
    assert len(parts) == 3, s
    # French spacing: no line may break before ; : ! ? or inside the quotation marks
    fr = re.sub(r" ([;!?])", "\u202f\\1", parts[2]).replace(" :", "\u00a0:").replace("« ", "«\u00a0").replace(" »", "\u00a0»")
    return parts[:2] + [fr]


def positions(s):
    out = []
    for p in s.strip().split(","):
        if p not in ("", "-"):
            a, _, b = p.partition("-")
            out += range(int(a), int(b or a) + 1)
    return out


def parse(path):
    got, v, card = {}, None, None
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        line = line.strip()
        try:
            if not line or line.startswith("#"):
                continue
            if line.startswith("=="):
                _, num, *spans = line.split()
                exact = "eq" in spans
                absent = "absent" in spans   # the manuscript does not have the verse: its lines show the gap
                lines = []
                for s in spans:
                    if s not in ("eq", "absent"):
                        col, r = s.split(":")
                        a, _, b = r.partition("-")
                        lines += [[int(col), i] for i in range(int(a), int(b or a) + 1)]
                v = got[num] = {"lines": lines, "w": {}, "diffs": [], "head": None, "minor": None, "eq": exact, "absent": absent}
                card = None
            elif line.startswith(("head:", "minor:", "damage:")):
                k, s = line.split(":", 1)
                v[k] = three(s)
            elif line.startswith("*"):
                _, o, sh, at, x, *rest = line.split()
                col, ln = map(int, at.split(":"))
                x0, x1 = map(int, x.split("-"))
                box = [col, ln, x0, x1] + [int(r[1:]) for r in rest if r.startswith("^")]
                more = []
                for r in rest:
                    if r.startswith("~"):
                        c2, l2, span = r[1:].split(":")
                        span, _, dy2 = span.partition("^")
                        a2, b2 = span.split("-")
                        more = [int(c2), int(l2), int(a2), int(b2)] + ([int(dy2)] if dy2 else [])
                card = {"o": None if o == "-" else [int(i) for i in o.split("+")], "sh": None if sh == "-" else sh.replace("_", " "),
                        "box": box, "more": more, "kind": next((r for r in rest if r in ("+and", "-and")), None), "q": 0}
                v["diffs"].append(card)
            elif line.startswith(("sg:", "og:", "why:")):
                k, s = line.split(":", 1)
                card["n" if k == "why" else k] = three(s)
            elif line == "?":
                card["q"] = 1
            else:
                i, rest = line.split(" ", 1)
                gloss, spots = rest.split("=")
                gloss = gloss.strip()
                assert "!" not in gloss.rstrip("! "), "the doubt mark goes at the end of the glosses"
                unsure = gloss.endswith("!")
                v["w"][int(i)] = (three(gloss.rstrip("! ")), [positions(s) for s in spots.split("|")], unsure)
        except Exception as e:
            raise SystemExit(f"{path}:{n}: {line!r}: {e!r}")
    return got


def main():
    chapter = sys.argv[1]
    codex, greek = not chapter.isdigit(), is_greek(chapter)   # a codex page has its own pictures and lines
    madrid = codex and not greek
    name = page(chapter)
    text = dict(SAME=SAME, SPELL=SPELL, EXACT=EXACT, ALSO=ALSO, MINUS=MINUS)
    if greek:
        text.update(CODEX)
    if madrid:
        text = dict(MADRID)
    src = parse(os.path.join(HERE, f"{name}.txt"))
    pages = {k: verses(chapter, k) for k in "hesf"}
    lines = json.load(open(os.path.join(HERE, f"{name}.lines.json" if codex else "lines.json")))
    assert set(src) == set(pages["h"]), f"verses differ: {set(src) ^ set(pages['h'])}"
    images, out = {}, {}
    for num in sorted(src, key=int):
        v, h = src[num], pages["h"][num]
        assert sorted(v["w"]) == list(range(len(h))), f"v{num}: Hebrew words {sorted(v['w'])} of {len(h)}"
        words, used = [], {k: set() for k in "esf"}
        for i, heb in enumerate(h):
            gloss, spots, unsure = v["w"][i]
            item = {"h": heb, "g": gloss}
            for k, ix in zip("esf", spots):
                assert all(j < len(pages[k][num]) for j in ix), f"v{num} word {i}: {k} position past the end"
                # two Hebrew words may share one phrase ("because"), but only the whole of it
                assert not used[k] & set(ix) or any(w[k] == ix for w in words), f"v{num} word {i}: {k} word used twice {used[k] & set(ix)}"
                used[k] |= set(ix)
                item[k] = ix
            if unsure:
                item["u"] = 1
            words.append(item)
        diffs = []
        for d in v["diffs"]:
            d["o"] = sorted(d["o"]) if d["o"] else d["o"]          # "ours" reads in our order, not the manuscript's
            ours = [words[i] for i in (d["o"] or [])]
            gl = [" ".join(w["g"][lang] for w in ours) for lang in range(3)]
            if d["kind"] == "+and":
                d.setdefault("sg", [f"{AND[l]} {gl[l]}" for l in range(3)])
                d.setdefault("n", PLUS)
            elif d["kind"] == "-and":
                assert all(gl[l].startswith(AND[l] + " ") for l in range(3)), f"v{num}: -and needs glosses starting with and/y/et: {gl}"
                d.setdefault("sg", [gl[l][len(AND[l]) + 1:] for l in range(3)])
                d.setdefault("n", text["MINUS"])
            assert "n" in d and (d["sh"] is None or "sg" in d), f"v{num}: card needs why (and sg) {d}"
            assert [d["box"][0], d["box"][1]] in v["lines"], f"v{num}: box not on the verse's lines {d['box']}"
            item = {"sh": d["sh"], "box": d["box"], "n": d["n"], "q": d["q"]}
            if d["more"]:
                assert d["more"][:2] in v["lines"], f"v{num}: second box not on the verse's lines {d['more']}"
                item["more"] = d["more"]
            if d["sh"] is not None:
                item["sg"] = d["sg"]
            if d["o"]:
                item["o"] = d["o"]
                item["og"] = d.get("og", gl)
            diffs.append(item)
        assert not diffs or v["head"], f"v{num}: cards but no head"
        head = v["head"] or text["SAME"]
        assert not madrid or v["minor"] or (v["eq"] and not diffs), f"v{num}: say how it differs (minor:) or mark it eq"
        minor = v["minor"] or text["ALSO" if diffs else "EXACT" if v["eq"] else "SPELL"]
        for col, n in v["lines"]:
            c = str(col)
            key = f"{c}@{chapter}" if f"{c}@{chapter}" in lines else c   # a chapter may have its own picture
            assert lines[key]["lines"][n - 1], f"v{num}: {col}:{n} is an empty line"
            if madrid:
                images[c] = dict({"img": f"img/art/{name}-col{c}.jpg", "file": MADRID_RECORD, "label": MADRID_LABEL[col]}, **lines[c])
                continue
            if greek:
                images[c] = dict({"img": f"img/art/{name}-col{c}.jpg", "file": RECORD, "by": "Universitätsbibliothek Marburg",
                                  "label": label(col, column(name, c).get("next"), column(name, c).get("prev")), "scan": scan(name, c)}, **lines[c])
                continue
            images[c] = dict({"img": f"img/art/isaiah-scroll-col{c}.jpg", "file": GAP.format(json.load(open(os.path.join(HERE, "columns.json")))[c][0] if c in json.load(open(os.path.join(HERE, "columns.json"))) else ""), "by": "Google Art Project"}, **lines[key])
        out[num] = {"w": words, "en": " ".join(pages["e"][num]), "es": " ".join(pages["s"][num]), "fr": " ".join(pages["f"][num]),
                    "lines": v["lines"], "head": head, "minor": minor, "diffs": diffs}
        if v["absent"]:
            assert v["head"] and v["minor"] and not diffs, f"v{num}: an absent verse has its own head and minor, and no cards"
            out[num]["absent"] = 1
        if v.get("damage"):
            out[num]["damage"] = v["damage"]
        if "--show" in sys.argv:
            print(f"== {num}: {head[0]}")
            for i, w in enumerate(words):
                print(f"  {i}.{w['h'].strip('.,;:')} {w['g'][0]} = " + " | ".join(" ".join(pages[k][num][j] for j in w[k]) or "-" for k in "esf"))
            for k in "esf":
                free = [x for j, x in enumerate(pages[k][num]) if j not in used[k]]
                print(f"  no Hebrew ({k}): {' '.join(free)}")
    path = os.path.join(ROOT, "manuscript", f"{name}.json" if codex else f"scroll-{chapter}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(dict({"images": images, "verses": out}, **({"kind": "madrid" if madrid else "sinaiticus"} if codex else {})), f, ensure_ascii=False, separators=(",", ":"))
    print(path, os.path.getsize(path) // 1024, "KB,", len(out), "verses,", sum(len(v["diffs"]) for v in out.values()), "cards")
    if "--crops" in sys.argv:
        crops(out, images, sys.argv[sys.argv.index("--crops") + 1], greek)


def column(name, col):
    with open(os.path.join(HERE, name + ".columns.json"), encoding="utf-8") as f:
        return json.load(f)["columns"][col]


def scan(name, col):
    """The number of the Marburg scan a column was cut from; Micwyn's facsimile pages use the same number."""
    with open(os.path.join(HERE, name + ".columns.json"), encoding="utf-8") as f:
        return int(json.load(f)["columns"][col]["photo"].split(".")[0])


def crops(out, images, path, greek=False):
    from PIL import Image, ImageDraw, ImageFont
    hebrew = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Unicode.ttf" if greek else "/System/Library/Fonts/ArialHB.ttc", 40 if greek else 46)
    open_images, tiles = {}, []
    for num, v in out.items():
        for d, box in [(d, b) for d in v["diffs"] for b in (d["box"], d.get("more")) if b]:
            col, n, x0, x1, *dy = box
            im = images[str(col)]
            a = open_images.setdefault(col, Image.open(os.path.join(ROOT, im["img"])).convert("RGB"))
            l, half = im["lines"][n - 1], im["half"]
            y = lambda x: l[1] + (l[3] - l[1]) * (x - l[0]) / (l[2] - l[0]) + (dy[0] if dy else 0)
            top, bot = int(min(y(x0), y(x1))) - half, int(max(y(x0), y(x1))) + half
            piece = a.crop((x0 - 60, top - 6, x1 + 60, bot + 6))
            d2 = ImageDraw.Draw(piece)
            d2.polygon([(60, y(x0) - half - top + 6), (60 + x1 - x0, y(x1) - half - top + 6),
                        (60 + x1 - x0, y(x1) + half - top + 6), (60, y(x0) + half - top + 6)], outline=(200, 0, 0), width=2)
            tile = Image.new("RGB", (420, piece.height + 76), "white")
            tile.paste(piece, (0, 76))
            pen = ImageDraw.Draw(tile)
            pen.text((2, 2), f"v{num}  {col}:{n}", fill=(0, 0, 0), font_size=16)
            pen.text((140, 8), (d["sh"] or "—")[::1 if greek else -1], fill=(0, 0, 160), font=hebrew)
            tiles.append(tile)
    cols = 4
    h = max(t.height for t in tiles) + 4
    sheet = Image.new("RGB", (cols * 424, h * ((len(tiles) + cols - 1) // cols)), (120, 120, 120))
    for i, t in enumerate(tiles):
        sheet.paste(t, (i % cols * 424, i // cols * h))
    sheet.save(path)


if __name__ == "__main__":
    main()
