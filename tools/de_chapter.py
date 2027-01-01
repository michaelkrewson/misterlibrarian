#!/usr/bin/env python3
"""Start a German chapter from the English one. <stem> is the English page's name without .html: genesis-2, john-13.
  python3 tools/de_chapter.py show <stem>                        each verse: number, Hebrew/Greek, English;
                                                                 {…} marks the words of Jesus
  python3 tools/de_chapter.py make <stem> <verses.txt> "<desc>"  writes source/de/<stem>.html (verses only)
<verses.txt>: one German verse per line, in the order `show` prints them, with ⟦…⟧ where `show` has {…}.
<desc>: completes "Johannes 13 aus dem Griechischen neu ins Deutsche übersetzt: <desc>." """
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import build as B
import build_de as D

en = open(os.path.join(ROOT, "source/mister_translation.html"), encoding="utf-8").read()
cmd, stem = sys.argv[1:3]
found = [(s, b, n) for s, b, n, _ in B.CHAPTERS if B.chapter_filename(b, n)[:-5] == stem]
if not found:
    raise SystemExit(f"no English chapter is called {stem}")
slug, book, num = found[0]
body = re.search(rf'id="chapter-{slug}">(.*?)</div><!-- /chapter-{slug} -->', en, re.S).group(1)
verses = re.findall(r'<div class="vrs" id="(v[\d-]+)">.*?<a href="#[\w-]+">(\d+)</a>.*?<div class="(grk|heb)">(.*?)</div>\s*<div class="eng">(.*?)</div>', body, re.S)
total = body.count('class="vrs"')
if len(verses) != total or not total:
    raise SystemExit(f"{stem}: read {len(verses)} of {total} verses; this chapter has markup the script doesn't know")

if cmd == "show":
    for _, n, _, orig, eng in verses:
        eng = re.sub(r'<a class="notelink".*?</a>', "", eng)
        eng = re.sub(r"<(?!/?span)[^>]+>", "", eng).replace('<span class="rl">', "{").replace("</span>", "}")
        print(n, orig, "\n ", eng)
    raise SystemExit

txt, desc = sys.argv[3:5]
de = [l.strip() for l in open(txt, encoding="utf-8") if l.strip()]
if len(de) != len(verses):
    raise SystemExit(f"{len(de)} German verses for {len(verses)} English ones")
ot = book in {n for n, _ in B.BOOKS_OT}
name = "Psalm" if book == "Psalms" else D.DE_BOOK[book]
rows = []
for (vid, n, cls, orig, eng), t in zip(verses, de):
    if not t.count("⟦") == t.count("⟧") == eng.count('<span class="rl">'):
        raise SystemExit(f"verse {n}: the ⟦…⟧ marks don't match the English words of Jesus")
    t = t.replace("⟦", '<span class="rl">').replace("⟧", "</span>")
    rows.append(f'''    <div class="vrs" id="{vid}"><span class="vnum"><a href="#{vid}">{n}</a></span><div class="vbody">
      <div class="{cls}">{orig}</div>
      <div class="deu">{t}</div>
    </div></div>''')
full = f"{name} {num} neu aus dem {'Hebräischen' if ot else 'Griechischen'} ins Deutsche übersetzt: {desc}."
if len(full) > 160:
    raise SystemExit(f"page description is {len(full)} characters; the limit is 160: shorten <desc>")
out = f'''<!-- desc: {full} -->
<div class="chapter-panel" id="chapter-{slug}">
  <h2 id="text">{name} {num} — Die Mister-Übersetzung</h2>
  <p class="muted">Die Anmerkungen zu diesem Kapitel sind noch nicht ins Deutsche übersetzt; sie kommen später.</p>
  <div class="panel" style="padding:6px 10px">

''' + "\n\n".join(rows) + f'''

  </div>
</div><!-- /chapter-{slug} -->
'''
path = os.path.join(ROOT, "source/de", stem + ".html")
if os.path.exists(path):
    raise SystemExit(f"{path} exists; edit it directly")
open(path, "w", encoding="utf-8").write(out)
print(path, len(rows), "verses")
