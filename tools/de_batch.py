#!/usr/bin/env python3
"""Batches of German chapters.
  python3 tools/de_batch.py show matthew-1 matthew-2    each verse (Greek/Hebrew, English) and the English note headings
  python3 tools/de_batch.py make batch.txt              chapters from one file; each starts with "== <stem> | <desc>",
                                                        then one German verse per line (⟦…⟧ for the words of Jesus)"""
import html, os, re, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(ROOT, "tools", "de_chapter.py")
def chapter(stem):
    """(the chapter's source body, [(number, Hebrew/Greek, English with {…} around the words of Jesus)])"""
    slug = next(s for s, b, n, _ in B.CHAPTERS if B.chapter_filename(b, n)[:-5] == stem)
    body = re.search(rf'id="chapter-{slug}">(.*?)</div><!-- /chapter-{slug} -->', EN, re.S)[1]
    found = re.findall(r'<div class="vrs" id="v[\d-]+">.*?<a href="#[\w-]+">(\d+)</a>.*?<div class="(?:grk|heb)">(.*?)</div>\s*<div class="eng">(.*?)</div>', body, re.S)
    verses = []
    for n, orig, eng in found:
        eng = re.sub(r'<a class="notelink".*?</a>', "", eng)
        eng = re.sub(r"<(?!/?span)[^>]+>", "", eng).replace('<span class="rl">', "{").replace("</span>", "}")
        verses.append((n, orig.strip(), html.unescape(eng)))
    assert len(verses) == body.count('class="vrs"'), f"{stem}: markup this script doesn't know"
    return body, verses


def warn(stem, german):
    """Names of tools/de_names.txt missing from their verse, and verses far shorter or longer than the English."""
    names = dict(l.strip().split("=", 1) for l in open(os.path.join(ROOT, "tools/de_names.txt"), encoding="utf-8") if "=" in l and l[0] != "#")
    for (n, _, e), g in zip(chapter(stem)[1], german):
        e = re.sub("[{}]", "", e)
        miss = [d for en, d in names.items() if re.search(rf"\b{en}\b", e) and not re.search(rf"\b(?:{d})(?:s|’)?\b", g)]
        ratio = len(g) / max(len(e), 1)
        if miss or (len(e) > 30 and not 0.75 < ratio < 1.6):
            print(f"LOOK {stem} {n}: names {miss} length {ratio:.2f} | {g}")


sys.path.insert(0, ROOT)
import build as B
EN = open(os.path.join(ROOT, "source/mister_translation.html"), encoding="utf-8").read()
if sys.argv[1] == "show":
    for stem in sys.argv[2:]:
        body, verses = chapter(stem)
        print("=====", stem)
        for n, orig, eng in verses:
            print(n, orig, "\n ", eng)
        for m in re.finditer(r'<div id="(v[\d-]+)" class="panel"', body):
            print("NOTICE", m[1], "has no verse: add a line \"! <why, in German>\" in its place")
        for nid, note in re.findall(r'<div class="note" id="(n[\d-]+)">(.*?)</div>\s*(?=<div class="note"|<div class="info-block"|$)', body, re.S):
            leads = [" ".join(html.unescape(re.sub("<[^>]+>", "", x)).split()) for x in re.findall(r"<strong>(.*?)</strong>", note, re.S)]
            if not "".join(leads):
                leads = [" ".join(html.unescape(re.sub("<[^>]+>", "", note)).split())[:700]]
            print("NOTE", nid, "|", " | ".join(leads))
else:
    for block in re.split(r"^== ", open(sys.argv[2], encoding="utf-8").read(), flags=re.M)[1:]:
        head, verses = block.split("\n", 1)
        stem, desc = (x.strip() for x in head.split("|"))
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".txt") as f:
            f.write(verses)
            f.flush()
            warn(stem, [v.strip() for v in verses.splitlines() if v.strip() and not v.startswith("!")])
            subprocess.run([sys.executable, TOOL, "make", stem, f.name, desc], check=True)
