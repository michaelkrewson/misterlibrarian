#!/usr/bin/env python3
"""Start a French chapter from the English one. <stem> is the English page's name without .html: genesis-2, john-13.
  python3 tools/fr_chapter.py show <stem>                          each verse: number, Hebrew/Greek, English;
                                                                   {…} marks the words of Jesus
  python3 tools/fr_chapter.py make <stem> <verses.txt> "<desc>"    writes source/fr/<stem>.html (verses only)
  python3 tools/fr_chapter.py notes <stem> <notes.html>            adds the translator's notes to a verses-only chapter
<notes.html>: the <div class="note" id="..."> blocks (the English ids) and the closing <div class="info-block">.
<verses.txt>: one French verse per line, in the order `show` prints them, with ⟦…⟧ where `show` has {…}.
<desc>: completes "Jean 13 traduit du grec en français d'aujourd'hui, verset par verset : <desc>." """
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import build as B
import build_fr as F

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

if cmd == "notes":
    path = os.path.join(ROOT, "source/fr", stem + ".html")
    src = open(path, encoding="utf-8").read()
    notes = open(sys.argv[3], encoding="utf-8").read().strip("\n")
    want, got = (re.findall(r'<div class="note" id="(n[\d-]+)">', x) for x in (body, notes))
    if want != got or 'class="note"' in src:
        raise SystemExit(f"note ids differ (English {want}, yours {got}), or the chapter already has notes")
    for m in re.finditer(r'<div class="vrs" id="(v[\d-]+)">.*?</div></div>', body, re.S):
        vid = m[1]
        num_link = re.search(r'class="vnum"><a href="#([\w-]+)"', m[0])[1]
        link = re.search(r'<a class="notelink" href="#([\w-]+)"', m[0])
        v = re.search(rf'<div class="vrs" id="{vid}">.*?</div></div>', src, re.S)[0]
        new = v.replace(f'href="#{vid}">', f'href="#{num_link}">', 1)
        if link:
            new = new.replace("</div>\n    </div></div>", f'<a class="notelink" href="#{link[1]}">note</a></div>\n    </div></div>')
        src = src.replace(v, new)
    src = src.replace('  <p class="muted">Les notes de ce chapitre ne sont pas encore traduites ; elles arriveront bientôt.</p>\n', "")
    end = f"\n  </div>\n</div><!-- /chapter-{slug} -->"
    assert end in src
    intro = '''  <h2 id="notes">Notes du traducteur, verset par verset</h2>
  <p class="muted" style="margin-bottom:16px">Chaque note explique un choix de cette traduction, à partir du __LANG__, et le compare aux Bibles françaises :
  Segond (1910), Darby, Ostervald et Martin (1744), qui sont dans le domaine public ; et, par courtes citations seulement,
  la Sainte Bible néo-Crampon Libre (2022) et la Traduction du monde nouveau (TMN, éditions de 1995 et de 2018).__TEXT__</p>
  {legende}'''
    ot = book in {n for n, _ in B.BOOKS_OT}
    intro = intro.replace("__LANG__", "texte hébreu" if ot else "grec").replace("__TEXT__", "" if ot else ''' Le texte grec est celui du <strong>SBL Greek New
  Testament</strong> (éd. Michael W. Holmes, Society of Biblical Literature, 2010), un texte critique moderne.''')
    src = src.replace(end, f"\n  </div>\n\n{intro}\n\n{notes}\n</div><!-- /chapter-{slug} -->")
    open(path, "w", encoding="utf-8").write(src)
    print(path, len(got), "notes")
    raise SystemExit
txt, desc = sys.argv[3:5]
fr = [l.strip() for l in open(txt, encoding="utf-8") if l.strip()]
if len(fr) != len(verses):
    raise SystemExit(f"{len(fr)} French verses for {len(verses)} English ones")
ot = book in {n for n, _ in B.BOOKS_OT}
name = "Psaume" if book == "Psalms" else F.FR_BOOK[book]
rows = []
for (vid, n, cls, orig, eng), t in zip(verses, fr):
    if not t.count("⟦") == t.count("⟧") == eng.count('<span class="rl">'):
        raise SystemExit(f"verse {n}: the ⟦…⟧ marks don't match the English words of Jesus")
    t = t.replace("⟦", '<span class="rl">').replace("⟧", "</span>")
    rows.append(f'''    <div class="vrs" id="{vid}"><span class="vnum"><a href="#{vid}">{n}</a></span><div class="vbody">
      <div class="{cls}">{orig}</div>
      <div class="fra">{t}</div>
    </div></div>''')
full = f"{name} {num} traduit {'de l’hébreu' if ot else 'du grec'} en français d'aujourd'hui, verset par verset : {desc}.".replace("’", "'")
if len(full) > 160:
    raise SystemExit(f"page description is {len(full)} characters; the limit is 160: shorten <desc>")
out = f'''<!-- desc: {full} -->
<div class="chapter-panel" id="chapter-{slug}">
  <h2 id="text">{name} {num} — La Traduction Mister</h2>
  <p class="muted">Les notes de ce chapitre ne sont pas encore traduites ; elles arriveront bientôt.</p>
  <div class="panel" style="padding:6px 10px">

''' + "\n\n".join(rows) + f'''

  </div>
</div><!-- /chapter-{slug} -->
'''
path = os.path.join(ROOT, "source/fr", stem + ".html")
if os.path.exists(path):
    raise SystemExit(f"{path} exists; edit it directly")
open(path, "w", encoding="utf-8").write(out)
print(path, len(rows), "verses")
