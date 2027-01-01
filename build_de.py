#!/usr/bin/env python3
"""The German edition: source/de/<chapter>.html -> <chapter>.de.html, and the front page, contents, search, about,
contact and privacy pages (de.html, toc.de.html, ...; their text is in source/de/pages/).

Run it alone: `python3 build_de.py`. It writes only German pages and verses-de/, and is run by build.py before the
sitemap. `python3 tools/check_de.py` checks the result. Choices and word list: GERMAN.md.

Chapters are verses only for now. Text is typed as it should appear („…“, ’, –): nothing is respaced."""
import html, json, os, re, sys
import build as B
import book_pages as BP

OUT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(OUT, "source", "de")
DE_BOOK = dict(zip([n for n, _ in B.BOOKS_OT + B.BOOKS_NT], """1. Mose|2. Mose|3. Mose|4. Mose|5. Mose|Josua|Richter|Ruth|1. Samuel|2. Samuel|1. Könige|2. Könige|1. Chronika|2. Chronika|Esra|Nehemia|Esther|Hiob|Psalmen|Sprüche|Prediger|Hoheslied|Jesaja|Jeremia|Klagelieder|Hesekiel|Daniel|Hosea|Joel|Amos|Obadja|Jona|Micha|Nahum|Habakuk|Zephanja|Haggai|Sacharja|Maleachi|Matthäus|Markus|Lukas|Johannes|Apostelgeschichte|Römer|1. Korinther|2. Korinther|Galater|Epheser|Philipper|Kolosser|1. Thessalonicher|2. Thessalonicher|1. Timotheus|2. Timotheus|Titus|Philemon|Hebräer|Jakobus|1. Petrus|2. Petrus|1. Johannes|2. Johannes|3. Johannes|Judas|Offenbarung""".split("|")))
assert len(DE_BOOK) == 66 and DE_BOOK["Revelation"] == "Offenbarung" and DE_BOOK["Matthew"] == "Matthäus"
# Bible book codes, in the same order as build.BOOKS_OT + BOOKS_NT.
USFM = dict(zip(DE_BOOK, """GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV""".split()))
assert len(USFM) == 66 and USFM["John"] == "JHN" and USFM["Matthew"] == "MAT"


def _chapters():
    """A chapter is published by adding source/de/<stem>.html; its first line is <!-- desc: the search description -->.
    Nothing to register here. Returns {stem: (book code, chapter, English slug, German title, tongue)} and the descriptions."""
    order, ot = list(DE_BOOK), {n for n, _ in B.BOOKS_OT}
    chapters, desc = {}, {}
    for slug, book, num, _ in sorted(B.CHAPTERS, key=lambda c: (order.index(c[1]), c[2])):
        stem = B.chapter_filename(book, num)[:-5]
        path = os.path.join(SRC, stem + ".html")
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as fh:
            m = re.match(r"<!-- desc: (.+?) -->\n", fh.read(600))
        if not m:
            raise SystemExit(f"source/de/{stem}.html: the first line must be <!-- desc: ... -->")
        name = "Psalm" if book == "Psalms" else DE_BOOK[book]
        chapters[stem] = (USFM[book], num, slug, f"{name} {num}", "Hebräisch" if book in ot else "Griechisch")
        desc[stem] = m[1]
    stray = {f[:-5] for f in os.listdir(SRC) if f.endswith(".html")} - set(chapters)
    if stray:
        raise SystemExit(f"source/de/ has files that are not a chapter's name: {sorted(stray)}")
    return chapters, desc


CHAPTERS, DESC = _chapters()
INTROS = BP.load("de")   # book introduction pages: source/de/books/
ART = {"genesis-1": dict(
    file="creation-of-light-dore-1866.jpg", title="Die Erschaffung des Lichts",
    alt="Stich von Gustave Doré: Strahlen brechen durch dunkle Wolken über einem Meer ohne Ufer.",
    line="Gustave Doré, gestochen von H. Pisan, 1866 · Holzstich für die von Doré illustrierte Bibel",
    note="Doré zeichnet nur Vers 3: Das Licht erscheint, und eine Sonne gibt es noch nicht; sie kommt erst am vierten Tag. "
         "Die Finsternis verschwindet nicht; sie wird vom Licht getrennt, wie in Vers 4. Die Wolken sind eine Zutat des Stechers.",
    src="https://commons.wikimedia.org/wiki/File:001.The_Creation_of_Light.jpg")}


def render(src):
    # .eng carries the site's verse style (and the words of Jesus in red) in all three themes.
    return src.replace('<div class="deu">', '<div class="eng deu">')


def art(name):
    a = ART.get(name)
    if not a:
        return ""
    return f"""<figure class="chapter-art">
  <img src="img/art/{a['file']}" alt="{html.escape(a['alt'])}" loading="lazy"/>
  <figcaption><div class="art-title"><em>{a['title']}</em></div>
    <div class="art-meta">{a['line']}</div>
    <p class="art-note">{a['note']}</p>
    <div class="art-lic">Gemeinfrei · <a href="{a['src']}" rel="noopener">Original ansehen</a></div>
  </figcaption></figure>"""


def theme_js():
    """theme.js has English and Spanish labels; the German pages inline it with German ones."""
    s = open(os.path.join(OUT, "theme.js"), encoding="utf-8").read()
    new, n = re.subn(r"var L = es \?.*?;", 'var L = { label: "Design", classic: "Klassisch", light: "Hell", dark: "Dunkel" };', s, count=1, flags=re.S)
    if n != 1:
        raise SystemExit("theme.js changed: update theme_js()")
    return f"<script>{new}</script>"


CSS = """<style>
.de-nav{display:flex;justify-content:center;gap:20px;flex-wrap:wrap}
.de-chaps{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px}
.de-chaps a{min-width:44px;box-sizing:border-box;text-align:center;padding:10px 12px;border:1px solid var(--border);border-radius:10px;background:var(--bg1);text-decoration:none}
.bq{display:flex;gap:8px;margin:12px 0 18px}
.bq input{flex:1 1 0;min-width:0;box-sizing:border-box;font:inherit;font-size:16px;padding:10px 14px;color:var(--text);background:var(--bg1);border:1px solid var(--border);border-radius:10px}
.bq button,.bq-more{font:inherit;font-size:14px;font-weight:700;min-height:44px;padding:8px 18px;color:var(--gold);background:var(--bg1);border:1px solid var(--border);border-radius:10px;cursor:pointer}
.bq-go{display:block;margin:0 0 16px;padding:14px 18px;color:var(--text);background:var(--bg2);border:1px solid var(--gold);border-radius:12px;text-decoration:none}
.bq-go strong{color:var(--gold)}
.bq-go span{display:block;margin-top:6px}
.bq-n{margin:0 0 14px;font-weight:700}
.bq-list{list-style:none;margin:0;padding:0}
.bq-list li{padding:12px 0;border-top:1px solid var(--border)}
.bq-list p{margin:4px 0 0}
.bq-list mark{background:none;color:var(--gold);font-weight:700}
</style>"""

# The other pages: file stem -> (title, tab/menu key, description, English page)
NO_ADS = {"privacy", "librarian"}      # the privacy page promises no ads on these
PAGES = {
    "de": ("Die Mister-Übersetzung — Die Bibel auf Deutsch", "home", "Eine neue Übersetzung der Bibel in heutiges Deutsch, aus dem Hebräischen und Griechischen, Kapitel für Kapitel.", "./"),
    "toc": ("Inhalt", "toc", "Die 66 Bücher der Bibel in der Mister-Übersetzung und die schon ins Deutsche übersetzten Kapitel.", "toc.html"),
    "search": ("Suchen", "search", "Ein Wort oder eine Stelle in der Mister-Übersetzung suchen, der Bibel auf Deutsch.", "search.html"),
    "about": ("Über die Übersetzung", "about", "Wie die Mister-Übersetzung entsteht: aus dem Hebräischen und Griechischen, im Wesentlichen wörtlich.", "about.html"),
    "librarian": ("Kontakt", "contact", "Wer mistertranslation.com betreibt und wie man Mr. Librarian schreibt.", "librarian.html"),
    "privacy": ("Datenschutzerklärung", "privacy", "Was mistertranslation.com über seine Leser erfasst und was nicht.", "privacy.html"),
}
MENU = [("home", "de.html", "Start"), ("toc", "toc.de.html", "Inhalt"), ("about", "about.de.html", "Über die Übersetzung")]
VOTD = {("GEN", 1): "Der erste Satz. Hier beginnt die ganze Übersetzung.", ("GEN", 3): "Der erste Befehl der Bibel, und das Licht antwortet sofort.",
        ("GEN", 27): "Männlich und weiblich, beide im Bild Gottes.", ("GEN", 31): "Der Refrain, der die Schöpfung abschließt: sehr gut.",
        ("JHN", 1): "Der erste Satz bei Johannes reicht weiter zurück als 1. Mose 1:1.", ("JHN", 14): "Das Wort schlägt sein Zelt unter uns auf: Das Zeltheiligtum ist zurück.",
        ("JHN", 29): "Das Passahlamm und der Diener aus Jesaja in einem einzigen Titel."}


def ready():
    """English book name -> the chapters that exist in French."""
    have = {}
    for slug, book, num, _ in B.CHAPTERS:
        if B.chapter_filename(book, num)[:-5] in CHAPTERS:
            have.setdefault(book, []).append(num)
    return {b: sorted(v) for b, v in have.items()}


def verses(name):
    """[(verse, plain text)] of a built German chapter."""
    src = render(open(os.path.join(SRC, name + ".html"), encoding="utf-8").read())
    out = []
    for v, t in re.findall(r'<div class="vrs" id="v(?:\d+-)?(\d+)">.*?<div class="eng deu">(.*?)</div>', src, re.S):
        t = re.sub(r"\s*<br\s*/?>\s*", " ", t)   # poetry: a line break is a word break
        out.append((int(v), html.unescape(re.sub(r"<[^>]+>", "", t)).strip()))
    return out


def books_panel():
    have = ready()

    def chip(name, total):
        n, slug, de = have.get(name, []), B.book_slug(name), DE_BOOK[name]
        count = f" <b>{len(n)}/{total}</b>" if n and len(n) < total else ""
        if name in INTROS:
            return f'<a class="book{" book-active" if n else ""}" href="book-{slug}.de.html">{de}{count}</a>'
        if not n:
            return f'<span class="book">{de}</span>'
        href = B.chapter_filename(name, n[0])[:-5] + ".de.html" if len(n) == 1 else f"toc.de.html#buch-{slug}"
        return f'<a class="book book-active" href="{href}" title="{total} Kapitel">{de}{count}</a>'
    head = 'class="testament" style="font-size:13.5px;letter-spacing:.05em;margin-bottom:12px"'
    return f"""<div class="panel">
  <div {head}>\U0001F4DC Altes Testament · 39 Bücher</div>
  <div class="bookgrid">{"".join(chip(*b) for b in B.BOOKS_OT)}</div>
  <div {head}>\U0001F4DC Neues Testament · 27 Bücher</div>
  <div class="bookgrid">{"".join(chip(*b) for b in B.BOOKS_NT)}</div>
</div>"""


def soon():
    n = len(CHAPTERS)
    return (f"Die deutsche Ausgabe hat gerade begonnen: {n} von 1189 Kapiteln sind fertig. Die anderen Bücher folgen nach und nach."
            if n < 1189 else "Alle Bücher der Bibel.")


def home():
    v = []
    for name, (book, ch, _, title, _) in CHAPTERS.items():
        for num, t in verses(name):
            if ch == 1 and (book, num) in VOTD:
                v.append({"ref": f"{title}:{num}", "text": t if "„" in t else f"„{t}“", "blurb": VOTD[book, num], "href": f"{name}.de.html#v{num}"})
    data = json.dumps(v, ensure_ascii=False).replace("</", "<\\/")
    return f"""<figure class="fronthero">
    <img src="img/great-isaiah-scroll.jpg" width="1040" height="639" loading="eager"
      alt="Zwei Spalten der Großen Jesajarolle aus Qumran: dichtes Hebräisch, von Hand auf Pergament geschrieben"/>
    <figcaption>
      <span class="ms-credit" style="margin:-4px 0 10px;text-align:center;font-size:8.5px;line-height:1.3">Foto: Ardon Bar Hama, über
      <a href="https://commons.wikimedia.org/wiki/File:Great_Isaiah_Scroll.jpg" rel="noopener">Wikimedia Commons</a> · gemeinfrei (Ausschnitt)</span>
      <span class="ms-name">Die Große Jesajarolle — Qumran, 2. Jahrhundert v. Chr.</span>
      Zwei Spalten der <em>Großen Jesajarolle</em> (1QIsa<sup>a</sup>) aus Höhle 1 von Qumran: die älteste vollständige Abschrift eines biblischen
      Buches. Für sie wurde der Schrein des Buches in Jerusalem gebaut.
    </figcaption>
  </figure>
<h1 style="position:absolute;width:1px;height:1px;margin:-1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap">Eine neue Übersetzung der Bibel, Kapitel für Kapitel.</h1>
<p class="muted" style="text-align:center;margin:20px 0 12px">{soon()}</p>
{books_panel()}

<div class="panel votd" id="votd">
  <div class="votd-label">Vers des Tages · aus dieser Übersetzung</div>
  <div class="votd-q" id="votdText">—</div>
  <div class="votd-ref" id="votdRef"></div>
  <div class="votd-blurb" id="votdBlurb"></div>
  <a class="votd-link" id="votdLink" href="#">Im Zusammenhang lesen →</a>
</div>

<h2>Vom Schreibtisch des Bibliothekars</h2>
<div class="cardgrid">
  <a class="card" href="about.de.html"><div class="card-t">ℹ️ Über die Übersetzung</div>
  <div class="card-d">Der Grundsatz, die Quellen und was hier „im Wesentlichen wörtlich“ heißt.</div></a>
</div>
<script>
(function(){{
  var all = {data}, now = new Date();
  var v = all[Math.floor((now - new Date(now.getFullYear(), 0, 0)) / 86400000) % all.length];
  document.getElementById("votdText").textContent = v.text;
  document.getElementById("votdRef").textContent = "— " + v.ref;
  document.getElementById("votdBlurb").textContent = v.blurb;
  document.getElementById("votdLink").href = v.href;
}})();
</script>"""


def book_link(b):
    if b not in INTROS:
        return DE_BOOK[b]
    return f'<a href="book-{B.book_slug(b)}.de.html">{DE_BOOK[b]}</a>'


def book_page(book):
    """book-<slug>.de.html: (title, description, body, English page)."""
    slug, ns = B.book_slug(book), ready().get(book, [])
    one = "Psalm" if book == "Psalms" else DE_BOOK[book]
    rows = {n: html.escape(BP.row_text(DESC[B.chapter_filename(book, n)[:-5]], one, n), quote=False) for n in ns}
    body = BP.body("de", book, INTROS[book], DE_BOOK[book], one, ns, rows)
    return BP.TEXT["de"]["title"].format(DE_BOOK[book]), INTROS[book]["desc"], body, f"book-{slug}.html"


def toc():
    chaps = "".join(
        f'<h3 id="buch-{B.book_slug(b)}">{book_link(b)}</h3>\n<div class="de-chaps">'
        + "".join(f'<a href="{B.chapter_filename(b, n)[:-5]}.de.html" aria-label="{DE_BOOK[b]} {n}">{n}</a>' for n in ns) + "</div>\n"
        for b, ns in ready().items())
    return f"""<h1 class="pagetitle">\U0001F4DC Inhalt</h1>
<p class="lede">{soon()}</p>
{books_panel()}
<h2>Die Kapitel auf Deutsch</h2>
{chaps}"""


def search():
    have = ready()
    data = json.dumps([[B.book_slug(n), DE_BOOK[n], c, have.get(n, [])] for n, c in B.BOOKS_OT + B.BOOKS_NT],
                      ensure_ascii=False, separators=(",", ":"))
    return f"""<h1 class="pagetitle">\U0001F50E Suchen</h1>
<p class="lede">Gib ein oder mehrere Wörter ein, um die Verse zu sehen, die sie enthalten, oder eine Stelle wie <strong>Johannes 1:14</strong>.
Gesucht wird in den schon ins Deutsche übersetzten Kapiteln.</p>
<form class="bq" action="search.de.html" method="get" role="search">
  <input type="search" name="q" id="sucheQ" placeholder="Ein Wort oder Johannes 1:14" aria-label="In der Bibel suchen oder zu einem Vers springen"/>
  <button type="submit">Suchen</button>
</form>
<div id="suche" data-buecher="{html.escape(data, quote=True)}"></div>
<noscript><p>Die Suche braucht JavaScript. Ohne JavaScript hilft das <a href="toc.de.html">Inhaltsverzeichnis</a>.</p></noscript>
<script src="search-de.js?v={B._asset_ver("search-de.js")}"></script>"""


def static(stem):
    s = open(os.path.join(SRC, "pages", stem + ".html"), encoding="utf-8").read()
    return s.replace("{form}", B.FORM_ENDPOINT).replace("{site}", B.SITE_URL)


def shell(stem, title, desc, body, active, en):
    """One German page: head, header, menus, body, footer and phone tab bar."""
    out = "de.html" if stem == "de" else f"{stem}.de.html"
    es = "es.html" if stem == "de" else f"{stem}.es.html"
    fr = "fr.html" if stem == "de" else f"{stem}.fr.html"
    langs = "\n".join([f'<a href="{en}">English</a>']
                      + [f'<a href="{h}">{t}</a>' for h, t in ((es, "Español"), (fr, "Français")) if os.path.exists(os.path.join(OUT, h))]
                      + [f'<a href="{out}" class="cur">Deutsch</a>'])
    nav = "".join(f'<a href="{h}"{" class=on" if k == active else ""}>{t}</a>\n' for k, h, t in MENU)
    theme_head = re.sub(r'<script[^>]*src="[^"]*theme\.js[^"]*"[^>]*></script>', "", B.THEME_HEAD)
    first = next(iter(CHAPTERS))
    image = f"{B.SITE_URL}/img/" + ("art/" + ART[stem]["file"] if stem in ART else "great-isaiah-scroll.jpg")
    og = B._og_tags(title, desc, out, image, "article" if stem in CHAPTERS else "website").replace(
        'content="Mister Translation"', 'content="Die Mister-Übersetzung"')
    og += '\n<meta property="og:locale" content="de_DE"/>'
    box = lambda i: (f'<form class="headersearch" action="search.de.html" method="get" role="search"><input type="search" name="q" id="{i}" '
                     'placeholder="Suchen" aria-label="In der Bibel suchen oder zu einem Vers springen"/></form>')
    tabs = "".join(
        f'<a class="mt-tab{" on" if k == active else ""}" href="{h}"{" data-de-continue" if i == "continue" else ""}{" aria-current=page" if k == active else ""}>'
        f'<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="{B._TAB_ICONS[i]}" fill="none" stroke="currentColor" '
        f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg><span>{t}</span></a>'
        for k, i, h, t in (("home", "home", "de.html", "Start"), ("toc", "books", "toc.de.html", "Bücher"),
                           ("-", "continue", f"{first}.de.html", "Weiter"), ("search", "search", "search.de.html", "Suchen")))
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}"/>{og}
<link rel="icon" href="{B.FAVICON}"/>
{theme_head}
<link rel="stylesheet" href="style.css?v={B.CSS_VER}"/>{B._goatcounter_script(ads=stem not in NO_ADS)}
{CSS}
</head>
<body>
<div class="wrap">
<header class="site-head">
  <div class="utilnav utilnav-right">
    {box("headerSearch")}
    <details class="langsel"><summary title="Sprache">\U0001F310 Deutsch</summary><div class="langlist">{langs}</div></details>
  </div>
  <a class="brand" href="de.html">{B.SCROLL_SVG}<span class="brand-name">Die <span class="lib">Mister</span>-Übersetzung</span></a>
  <div class="rule"></div>
  <div class="tag">Eine neue Übersetzung der Bibel aus dem Hebräischen und Griechischen</div>
  <details class="mobmenu"><summary>☰ Menü</summary><div class="mobmenu-panel">
{nav}<div class="mobmenu-sep"></div>
{box("headerSearchMob")}
<div class="mobmenu-sep"></div>
{langs}
  </div></details>
  <nav class="topnav">{nav}</nav>
</header>
{body}
<footer class="site-foot"><p>Die Mister-Übersetzung: eine neue Übersetzung der Bibel ins Deutsche, aus dem Hebräischen und Griechischen
(dem masoretischen Text und dem kritischen griechischen Text), Kapitel für Kapitel.</p>
<p><a href="de.html">Start</a> · <a href="toc.de.html">Inhalt</a> · <a href="about.de.html">Über die Übersetzung</a> · <a href="librarian.de.html">Kontakt</a> · <a href="privacy.de.html">Datenschutz</a></p>{B._FOOT_VIEWS_LINE}</footer>
</div>
{B._page_view_script("de").replace(" views", " Aufrufe")}
<nav class="mt-tabbar" aria-label="Bereiche">{tabs}</nav>
<script>
(function(){{
  var KEY = "mt-de-last", here = {json.dumps(stem if stem in CHAPTERS else "")};
  try{{
    if (here) localStorage.setItem(KEY, here);
    var last = localStorage.getItem(KEY), a = document.querySelector("[data-de-continue]");
    if (last && /^[a-z0-9-]+$/.test(last)) a.href = last + ".de.html";
  }}catch(e){{}}
}})();
</script>
{theme_js()}
</body>
</html>
"""


def chapter(name):
    book, ch, slug, title, tongue = CHAPTERS[name]
    src = open(os.path.join(SRC, name + ".html"), encoding="utf-8").read()
    m = re.search(rf'<div class="chapter-panel" id="chapter-{slug}">(.*)</div><!-- /chapter-{slug} -->', src, re.S)
    body = render(m.group(1).strip())
    cut = body.index("</h2>") + 5                     # the picture goes under the title, as on the English page
    body = body[:cut] + "\n" + art(name) + body[cut:]
    en_book = next(b for s, b, _, _ in B.CHAPTERS if s == slug)
    ns = ready()[en_book]
    i = ns.index(ch)
    near = lambda j, text: f'<a href="{B.chapter_filename(en_book, ns[j])[:-5]}.de.html">{text}</a>'
    one = "Psalm" if en_book == "Psalms" else DE_BOOK[en_book]
    prev = near(i - 1, f"◄ {one} {ns[i - 1]}") if i else ""
    nxt = near(i + 1, f"{one} {ns[i + 1]} ►") if i + 1 < len(ns) else ""
    intro = (f'<a href="book-{B.book_slug(en_book)}.de.html">\U0001F4D6 {DE_BOOK[en_book]}</a> · '
             if en_book in INTROS else "")
    strip = lambda pos: (f'<div class="chnav {pos}"><div class="side left">{prev}</div><div class="mid">{intro}<a href="toc.de.html#buch-{B.book_slug(en_book)}">'
                         f'\U0001F4DC Inhalt</a></div><div class="side right">{nxt}</div></div>')
    others = "".join(f'<a href="{name}{x}.html">Dieses Kapitel auf {t}</a>' for x, t in (("", "Englisch"), (".es", "Spanisch"), (".fr", "Französisch"))
                     if os.path.exists(os.path.join(OUT, f"{name}{x}.html")))
    page = f"""<div class="togglebar"><div class="tgl-group"><button class="tgl" id="hebtgl">{tongue}</button></div></div>
{strip("top")}
<article class="chapter deu-page">
{body}
</article>
{strip("bottom")}
<p class="de-nav">{others}</p>
<script>
(function(){{
  var b = document.getElementById("hebtgl"), t = b.textContent;
  function put(h){{ document.body.classList.toggle("hide-heb", h); b.textContent = t + (h ? " anzeigen" : " ausblenden"); }}
  put(false);
  b.addEventListener("click", function(){{ var h = !document.body.classList.contains("hide-heb"); put(h);
    try{{ localStorage.setItem("mtlib_hideheb", h ? "1" : "0"); }}catch(e){{}} }});
  try{{ if(localStorage.getItem("mtlib_hideheb") === "1") put(true); }}catch(e){{}}
}})();
</script>"""
    return shell(name, f"{title} — Die Mister-Übersetzung", DESC[name], page, "", f"{name}.html")


def write(rel, text):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", rel)


if __name__ == "__main__":
    for name in CHAPTERS:
        write(name + ".de.html", chapter(name))
    for stem, (title, active, desc, en) in PAGES.items():
        body = {"de": home, "toc": toc, "search": search}.get(stem, lambda: static(stem))()
        write("de.html" if stem == "de" else stem + ".de.html",
              shell(stem, title if stem == "de" else f"{title} — Die Mister-Übersetzung", desc, body, active, en))
    for book in INTROS:
        title, desc, body, en = book_page(book)
        stem = en[:-5]
        write(stem + ".de.html", shell(stem, f"{title} — Die Mister-Übersetzung", desc, body, "toc", en))
    # What the search reads: one small file per book, {chapter: [[verse, text], ...]}.
    books = {}
    for name in CHAPTERS:
        b, n = next((b, n) for _, b, n, _ in B.CHAPTERS if B.chapter_filename(b, n)[:-5] == name)
        books.setdefault(B.book_slug(b), {})[n] = verses(name)
    for slug, chs in books.items():
        write(f"verses-de/{slug}.json", json.dumps(chs, ensure_ascii=False, separators=(",", ":")))
