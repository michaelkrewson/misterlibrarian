#!/usr/bin/env python3
"""Batches of German chapters.
  python3 tools/de_batch.py show matthew-1 matthew-2    each verse (Greek/Hebrew, English) and the English note headings
  python3 tools/de_batch.py make batch.txt              chapters from one file; each starts with "== <stem> | <desc>",
                                                        then one German verse per line (⟦…⟧ for the words of Jesus)"""
import html, os, re, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(ROOT, "tools", "de_chapter.py")
def warn(stem, german):
    """Names of tools/de_names.txt missing from their verse, and verses far shorter or longer than the English."""
    names = dict(l.strip().split("=", 1) for l in open(os.path.join(ROOT, "tools/de_names.txt"), encoding="utf-8") if "=" in l)
    out = subprocess.run([sys.executable, TOOL, "show", stem], capture_output=True, text=True, check=True).stdout
    english = [html.unescape(re.sub("[{}]", "", l.strip())) for l in out.splitlines() if l.startswith("  ")]
    for i, (e, g) in enumerate(zip(english, german), 1):
        miss = [d for n, d in names.items() if re.search(rf"\b{n}\b", e) and not re.search(rf"\b(?:{d})(?:s|’)?\b", g)]
        ratio = len(g) / max(len(e), 1)
        if miss or (len(e) > 30 and not 0.75 < ratio < 1.6):
            print(f"LOOK {stem} {i}: names {miss} length {ratio:.2f} | {g}")


if sys.argv[1] == "show":
    sys.path.insert(0, ROOT)
    import build as B
    en = open(os.path.join(ROOT, "source/mister_translation.html"), encoding="utf-8").read()
    for stem in sys.argv[2:]:
        slug = next(s for s, b, n, _ in B.CHAPTERS if B.chapter_filename(b, n)[:-5] == stem)
        body = re.search(rf'id="chapter-{slug}">(.*?)</div><!-- /chapter-{slug} -->', en, re.S)[1]
        print("=====", stem, flush=True)
        subprocess.run([sys.executable, TOOL, "show", stem], check=True)
        for nid, note in re.findall(r'<div class="note" id="(n[\d-]+)">(.*?)</div>\s*(?=<div class="note"|<div class="info-block"|$)', body, re.S):
            leads = [html.unescape(re.sub("<[^>]+>", "", x)) for x in re.findall(r"<strong>(.*?)</strong>", note, re.S)]
            print("NOTE", nid, "|", " | ".join(leads))
else:
    for block in re.split(r"^== ", open(sys.argv[2], encoding="utf-8").read(), flags=re.M)[1:]:
        head, verses = block.split("\n", 1)
        stem, desc = (x.strip() for x in head.split("|"))
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".txt") as f:
            f.write(verses)
            f.flush()
            warn(stem, [v.strip() for v in verses.splitlines() if v.strip()])
            subprocess.run([sys.executable, TOOL, "make", stem, f.name, desc], check=True)
