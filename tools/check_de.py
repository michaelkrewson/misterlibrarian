#!/usr/bin/env python3
"""Checks the German chapters: verse anchors, Hebrew/Greek and the words of Jesus match the English source, every built
page links only to files that exist, and which of our verses are word for word a German Bible's.
Needs the private shelf (tools/de_shelf_add.py). Exit 1 on any failure; identical verses are listed, not failed."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import build_de as D

path = os.environ.get("DE_SHELF") or os.path.expanduser("~/.cache/de-shelf")
shelf = json.load(open(os.path.join(path, "de_shelf.json")))
en = open(os.path.join(ROOT, "source/mister_translation.html"), encoding="utf-8").read()
REQUIRED = ("L1912", "ELO", "SCH51", "NWUE18")


def words(t):
    return re.findall(r"\w+", re.sub(r"<[^>]+>", "", re.sub(r"<br\s*/?>", " ", t)).lower().replace("ß", "ss"))


bad = 0
for name, (book, ch, slug, title, _) in D.CHAPTERS.items():
    src = open(os.path.join(ROOT, "source/de", name + ".html"), encoding="utf-8").read()
    e = re.search(rf'id="chapter-{slug}">(.*?)</div><!-- /chapter-{slug} -->', en, re.S).group(1)
    built = open(os.path.join(ROOT, name + ".de.html"), encoding="utf-8").read()
    for what, pat in (("anchors", r'id="(v[\d-]+)"'), ("Hebrew/Greek", r'<div class="(?:heb|grk)">(.*?)</div>'),
                      ("words of Jesus", r'<span class="(rl)">')):
        a, b = re.findall(pat, e, re.S), re.findall(pat, built, re.S)
        if a != b:
            bad += 1
            print(f"PARITY {name} {what}: English {len(a)}, German {len(b)}")
        else:
            print(f"{name}: {what} match ({len(a)})")
    vs = re.findall(r'<div class="vrs" id="v(?:\d+-)?(\d+)">.*?<div class="deu">(.*?)</div>', src, re.S)
    counts = {v: sum(f"{book} {ch}:{num}" in shelf.get(v, {}) for num, _ in vs) for v in shelf}
    print(f"{name}: verses compared, of {len(vs)}: " + ", ".join(f"{v} {c}" for v, c in counts.items()))
    for v in REQUIRED:
        if not counts.get(v):
            bad += 1
            print(f"NOTEXT {name}: {v} has no text for {book} {ch}; add it with tools/de_shelf_add.py {book} {ch}")
    same = []
    for num, t in vs:
        w = words(t)
        hits = [v for v in shelf if words(shelf[v].get(f"{book} {ch}:{num}", "")) == w]
        if hits:
            same.append(f"v{num} ({len(w)} words) = {','.join(hits)}")
    print(f"{name}: {len(same)} of {len(vs)} verses identical to a German Bible: {'; '.join(same) or 'none'}")

pages = [n + ".de.html" for n in D.CHAPTERS] + [("de" if s == "de" else s + ".de") + ".html" for s in D.PAGES]
pages += [f"book-{D.B.book_slug(b)}.de.html" for b in D.INTROS]
for f in pages:
    for h in re.findall(r'(?:href|src|action)="([^"#?]+\.(?:html|js|css|jpg|png))(?:[#?][^"]*)?"', open(os.path.join(ROOT, f), encoding="utf-8").read()):
        if not h.startswith(("http", "data:", "//", "/")) and not os.path.exists(os.path.join(ROOT, h)):
            bad += 1
            print(f"LINK {f}: {h} does not exist")
print("FAILED" if bad else "ALL OK", bad)
sys.exit(bool(bad))
