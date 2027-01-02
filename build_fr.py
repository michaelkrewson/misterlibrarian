#!/usr/bin/env python3
"""The French edition: source/fr/<chapter>.html -> <chapter>.fr.html, and the front page, contents, search and
introductions (fr.html, toc.fr.html, ...; their text is in source/fr/pages/).

Run it alone: `python3 build_fr.py`. It never writes an English or Spanish page and is run
by build.py before the sitemap. `python3 tools/check_fr.py` checks the result.

Markup used only in source/fr/:
  [[LSG,DBY 3|texte]]            a quotation; "3" is a verse of the same chapter, "DEU 32:11" any other.
                                 Versions with different wording: [[OST,MAR 28|Béthabara|Bethabara]].
  {m}                            the "Mister" tag       {gen:1|Genèse 1:1}  link to a French chapter
  {moise} {jesus} ...            first mention, linked to a Micwyn entry that has a French copy
Text is typed with plain spaces and straight apostrophes; typo() sets the French ones."""
import html, json, os, re, sys
import build as B
import book_pages as BP
import art_i18n

OUT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(OUT, "source", "fr")
FR_BOOK = dict(zip([n for n, _ in B.BOOKS_OT + B.BOOKS_NT], """Genèse|Exode|Lévitique|Nombres|Deutéronome|Josué|Juges|Ruth|1 Samuel|2 Samuel|1 Rois|2 Rois|1 Chroniques|2 Chroniques|Esdras|Néhémie|Esther|Job|Psaumes|Proverbes|Ecclésiaste|Cantique des cantiques|Ésaïe|Jérémie|Lamentations|Ézéchiel|Daniel|Osée|Joël|Amos|Abdias|Jonas|Michée|Nahum|Habacuc|Sophonie|Aggée|Zacharie|Malachie|Matthieu|Marc|Luc|Jean|Actes|Romains|1 Corinthiens|2 Corinthiens|Galates|Éphésiens|Philippiens|Colossiens|1 Thessaloniciens|2 Thessaloniciens|1 Timothée|2 Timothée|Tite|Philémon|Hébreux|Jacques|1 Pierre|2 Pierre|1 Jean|2 Jean|3 Jean|Jude|Apocalypse""".split("|")))
assert len(FR_BOOK) == 66 and FR_BOOK["Revelation"] == "Apocalypse" and FR_BOOK["Matthew"] == "Matthieu"
# Bible book codes, in the same order as build.BOOKS_OT + BOOKS_NT.
USFM = dict(zip(FR_BOOK, """GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV""".split()))
assert len(USFM) == 66 and USFM["John"] == "JHN" and USFM["Matthew"] == "MAT"


def _chapters():
    """A chapter is published by adding source/fr/<stem>.html; its first line is <!-- desc: the search description -->.
    Nothing to register here. Returns {stem: (book code, chapter, English slug, French title, tongue)} and the descriptions."""
    order, ot = list(FR_BOOK), {n for n, _ in B.BOOKS_OT}
    chapters, desc = {}, {}
    for slug, book, num, _ in sorted(B.CHAPTERS, key=lambda c: (order.index(c[1]), c[2])):
        stem = B.chapter_filename(book, num)[:-5]
        path = os.path.join(SRC, stem + ".html")
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as fh:
            m = re.match(r"<!-- desc: (.+?) -->\n", fh.read(600))
        if not m:
            raise SystemExit(f"source/fr/{stem}.html: the first line must be <!-- desc: ... -->")
        name = "Psaume" if book == "Psalms" else FR_BOOK[book]
        chapters[stem] = (USFM[book], num, slug, f"{name} {num}", "hébreu" if book in ot else "grec")
        desc[stem] = m[1]
    stray = {f[:-5] for f in os.listdir(SRC) if f.endswith(".html")} - set(chapters)
    if stray:
        raise SystemExit(f"source/fr/ has files that are not a chapter's name: {sorted(stray)}")
    return chapters, desc


CHAPTERS, DESC = _chapters()
INTROS = BP.load("fr")   # book introduction pages: source/fr/books/
# version: (label, full name, colour class already in style.css and themes.css)
SHELF = {"LSG": ("LSG", "Louis Segond, 1910", "t-kjv"), "DBY": ("DBY", "Darby, révision de 2024", "t-asv"),
         "OST": ("OST", "Ostervald", "t-gnv"), "MAR": ("MAR", "Martin, 1744", "t-drb"),
         "BDS": ("BDS", "Bible du Semeur", "t-tlb"), "CRA": ("CRA", "néo-Crampon Libre, 2022", "t-niv"),
         "TMN95": ("TMN 1995", "Traduction du monde nouveau, 1995", "t-nwt"),
         "TMN18": ("TMN 2018", "Traduction du monde nouveau, 2018", "t-nwt")}
ENTRY = {"jesus": ("Jésus", "4193/jesus-of-nazareth"), "philippe": ("Philippe", "4444/philip-the-apostle"),
         "nazareth": ("Nazareth", "5084/nazareth"), "moise": ("Moïse", "4166/moses")}
LINK = {"gen": "genesis-1.fr.html", "jean": "john-1.fr.html"}
QUOTE = re.compile(r"\[\[([A-Z0-9,]+) ([^|\]]+)\|((?:[^\]]|\](?!\]))+\]?)\]\]")
NB, NNB = "\u00a0", "\u202f"


def quotes(src, book, ch):
    """Yield (version, "GEN 1:2", text) for every quotation in a source file."""
    for m in QUOTE.finditer(src):
        vers, ref, texts = m.group(1).split(","), m.group(2), m.group(3).split("|")
        texts = [" ".join(t.split()) for t in texts]
        if len(texts) == 1:
            texts *= len(vers)
        if len(texts) != len(vers):
            raise SystemExit(f"quotation {m.group(0)!r}: {len(vers)} versions, {len(texts)} texts")
        ref = ref if " " in ref else f"{book} {ch}:{ref}"
        yield m, [(v, ref, t) for v, t in zip(vers, texts)]


def tag(v):
    label, name, cls = SHELF[v]
    return f'<span class="tag {cls}" title="{name}">{label}</span>'


def typo(h):
    """French spacing and apostrophes, in text only: never inside a tag, a script or the Hebrew/Greek."""
    def fix(t):
        t = t.replace("'", "’")
        t = re.sub(r"«[ \u202f]?", "«" + NNB, t)
        t = t.replace("J.-C.", "J.\u2011C.").replace("À propos", "À" + NB + "propos")
        t = re.sub(r"(?<=\d) (?=\d{3}\b)", NNB, t)                       # 1 189
        t = re.sub(r"\b([IVX]+)e(?= |\b)(?=[ \n]+(?:siècle|et|au))", r"\1<sup>e</sup>", t)
        t = re.sub(r"[ \n]+([;!?»])", NNB + r"\1", t)
        t = re.sub(r"[ \n]+:(?=\s|$)", NB + ":", t)
        return re.sub(r"[ \n]+—", NB + "—", t)
    parts = re.split(r'(<script.*?</script>|<div class="(?:heb|grk)">.*?</div>|<[^>]+>)', h, flags=re.S)
    return "".join(p if p.startswith("<") else fix(p) for p in parts)


def render(src, book, ch):
    pos, out = 0, []
    for m, qs in quotes(src, book, ch):
        groups = {}
        for v, _, t in qs:
            groups.setdefault(t, []).append(v)
        out += [src[pos:m.start()],
                ", ".join(" ".join(map(tag, vs)) + f" « {t} »" for t, vs in groups.items())]
        pos = m.end()
    h = "".join(out) + src[pos:]
    h = h.replace("{m}", '<span class="tag t-mine">Mister</span>')
    used = {v for _, qs in quotes(src, book, ch) for v, _, _ in qs}
    tmn = "TMN" in src   # a page whose own text never mentions the TMN does not list it (or a Semeur it never quotes) in its key
    h = h.replace("{legende}", '<p class="muted fr-legend">' + " ".join(
        f'<span>{tag(v)} {SHELF[v][1]}</span>' for v in SHELF if not v.startswith("TMN") and (tmn or v != "BDS" or v in used))
        + (f' <span>{tag("TMN95")} et {tag("TMN18")} Traduction du monde nouveau</span>' if tmn else "") + '</p>')
    h = re.sub(r"\{(gen|jean):(\d+)\|([^}]+)\}", lambda m: f'<a href="{LINK[m[1]]}#v{m[2]}">{m[3]}</a>', h)
    for k, (name, path) in ENTRY.items():
        h = h.replace("{" + k + "}", f'<a href="https://micwyn.com/t/{path}?lang=fr">{name}</a>')
    # .eng carries the site's verse style (and the words of Jesus in red) in all three themes.
    h = h.replace('<div class="fra">', '<div class="eng fra">')
    left = re.search(r"\{[a-z]+[:}]|\[\[|\]\]|\[/?rl\]", h)
    if left:
        raise SystemExit(f"unresolved markup: {h[left.start():left.start()+60]!r}")
    return h


def art(name):
    return art_i18n.figures("fr", CHAPTERS[name][2])


def theme_js():
    """theme.js has English and Spanish labels; the French pages inline it with French ones."""
    s = open(os.path.join(OUT, "theme.js"), encoding="utf-8").read()
    new, n = re.subn(r"var L = es \?.*?;", 'var L = { label: "Thème", classic: "Classique", light: "Clair", dark: "Sombre" };', s, count=1, flags=re.S)
    if n != 1:
        raise SystemExit("theme.js changed: update theme_js()")
    return f"<script>{new}</script>"


CSS = """<style>
.fr-legend{display:flex;flex-wrap:wrap;gap:4px 14px;margin:0 0 16px;font-size:11.5px}
.fr-nav{display:flex;justify-content:center;gap:20px;flex-wrap:wrap}
.fr-chaps{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px}
.fr-chaps a{min-width:44px;box-sizing:border-box;text-align:center;padding:10px 12px;border:1px solid var(--border);border-radius:10px;background:var(--bg1);text-decoration:none}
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
    "fr": ("La Traduction Mister — La Bible en français", "home", "Une nouvelle traduction de la Bible en français d'aujourd'hui, depuis l'hébreu et le grec, chapitre par chapitre, avec des notes.", "./"),
    "toc": ("Index", "toc", "Les 66 livres de la Bible dans La Traduction Mister, et les chapitres déjà traduits en français.", "toc.html"),
    "search": ("Chercher", "search", "Chercher un mot ou un passage dans La Traduction Mister, la Bible en français.", "search.html"),
    "old-testament": ("L'Ancien Testament", "ot", "Le Tanakh et son ordre, le texte massorétique, les témoins anciens, et pourquoi cette traduction écrit le nom divin Jéhovah.", "old-testament.html"),
    "new-testament": ("Le Nouveau Testament", "nt", "Le texte grec critique, les papyrus et les grands codex, et la façon dont on pèse des milliers de manuscrits.", "new-testament.html"),
    "about": ("À propos", "about", "Comment se fait La Traduction Mister : depuis l'hébreu et le grec, essentiellement littérale, comparée aux Bibles françaises.", "about.html"),
    "librarian": ("Contact", "contact", "Qui tient mistertranslation.com, et comment écrire à Mr. Librarian.", "librarian.html"),
    "privacy": ("Politique de confidentialité", "privacy", "Ce que mistertranslation.com recueille sur ses lecteurs, et ce qu'il ne recueille pas.", "privacy.html"),
}
MENU = [("home", "fr.html", "Accueil"), ("toc", "toc.fr.html", "Index"), ("ot", "old-testament.fr.html", "Ancien Testament"),
        ("nt", "new-testament.fr.html", "Nouveau Testament"), ("about", "about.fr.html", "À propos")]
VOTD = {("GEN", 1): "La première phrase. Toute la traduction commence ici.", ("GEN", 3): "Le premier ordre de la Bible, et la lumière lui répond aussitôt.",
        ("GEN", 27): "Homme et femme, tous deux à l'image de Dieu.", ("GEN", 31): "Le refrain qui achève la création : très bon.",
        ("JHN", 1): "La première phrase de Jean remonte plus haut que Genèse 1:1.", ("JHN", 14): "La Parole plante sa tente parmi nous : le Tabernacle est de retour.",
        ("JHN", 29): "L'agneau de la Pâque et le serviteur d'Ésaïe, réunis en un seul titre."}


def ready():
    """English book name -> the chapters that exist in French."""
    have = {}
    for slug, book, num, _ in B.CHAPTERS:
        if B.chapter_filename(book, num)[:-5] in CHAPTERS:
            have.setdefault(book, []).append(num)
    return {b: sorted(v) for b, v in have.items()}


def verses(name):
    """[(verse, plain text)] of a built French chapter."""
    book, ch = CHAPTERS[name][:2]
    src = render(open(os.path.join(SRC, name + ".html"), encoding="utf-8").read(), book, ch)
    out = []
    for v, t in re.findall(r'<div class="vrs" id="v(?:\d+-)?(\d+)">.*?<div class="eng fra">(.*?)</div>', src, re.S):
        t = re.sub(r'<a class="notelink".*?</a>', "", t)
        t = re.sub(r"\s*<br\s*/?>\s*", " ", t)   # poetry: a line break is a word break
        out.append((int(v), typo(html.unescape(re.sub(r"<[^>]+>", "", t))).strip()))
    return out


def books_panel():
    have = ready()

    def chip(name, total):
        n, slug, fr = have.get(name, []), B.book_slug(name), FR_BOOK[name]
        count = f" <b>{len(n)}/{total}</b>" if n and len(n) < total else ""
        if name in INTROS:
            return f'<a class="book{" book-active" if n else ""}" href="book-{slug}.fr.html">{fr}{count}</a>'
        if not n:
            return f'<span class="book">{fr}</span>'
        href = B.chapter_filename(name, n[0])[:-5] + ".fr.html" if len(n) == 1 else f"toc.fr.html#livre-{slug}"
        return f'<a class="book book-active" href="{href}" title="{total} chapitre{"s" if total > 1 else ""}">{fr}{count}</a>'
    head = 'class="testament" style="font-size:13.5px;letter-spacing:.05em;margin-bottom:12px"'
    a = 'style="color:inherit;text-decoration:none"'
    return f"""<div class="panel">
  <div {head}><a href="old-testament.fr.html" {a}>\U0001F4DC Ancien Testament · 39 livres →</a></div>
  <div class="bookgrid">{"".join(chip(*b) for b in B.BOOKS_OT)}</div>
  <div {head}><a href="new-testament.fr.html" {a}>\U0001F4DC Nouveau Testament · 27 livres →</a></div>
  <div class="bookgrid">{"".join(chip(*b) for b in B.BOOKS_NT)}</div>
</div>"""


def soon():
    n = len(CHAPTERS)
    return (f"L'édition française vient de commencer : {n} chapitres sur 1 189 sont prêts. Les autres livres s'ouvriront à mesure."
            if n < 1189 else "Tous les livres de la Bible.")


def home():
    v = []
    for name, (book, ch, _, title, _) in CHAPTERS.items():
        for num, t in verses(name):
            if ch == 1 and (book, num) in VOTD:
                t += "»" * (t.count("«") - t.count("»"))
                v.append({"ref": f"{title}:{num}", "text": t if t.startswith("«") else f"« {t} »" if "«" not in t else t,
                          "blurb": VOTD[book, num], "href": f"{name}.fr.html#v{num}"})
    data = typo(json.dumps(v, ensure_ascii=False)).replace("</", "<\\/")
    return f"""<figure class="fronthero">
    <img src="img/great-isaiah-scroll.jpg" width="1040" height="639" loading="eager"
      alt="Deux colonnes du Grand Rouleau d'Isaïe, de Qumrân : un hébreu serré, écrit à la main sur parchemin"/>
    <figcaption>
      <span class="ms-credit" style="margin:-4px 0 10px;text-align:center;font-size:8.5px;line-height:1.3">Photographie : Ardon Bar Hama, via
      <a href="https://commons.wikimedia.org/wiki/File:Great_Isaiah_Scroll.jpg" rel="noopener">Wikimedia Commons</a> · domaine public (détail)</span>
      <span class="ms-name">Le Grand Rouleau d'Isaïe — Qumrân, IIe siècle av. J.-C.</span>
      Deux colonnes du <em>Grand Rouleau d'Isaïe</em> (1QIsa<sup>a</sup>), de la grotte 1 de Qumrân : la plus ancienne copie complète d'un livre de la
      Bible, pour laquelle on a construit le Sanctuaire du Livre à Jérusalem.
    </figcaption>
  </figure>
<h1 style="position:absolute;width:1px;height:1px;margin:-1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap">Une nouvelle traduction de la Bible, chapitre par chapitre.</h1>
<p class="muted" style="text-align:center;margin:20px 0 12px">{soon()}</p>
{books_panel()}

<div class="panel votd" id="votd">
  <div class="votd-label">Verset du jour · de cette traduction</div>
  <div class="votd-q" id="votdText">—</div>
  <div class="votd-ref" id="votdRef"></div>
  <div class="votd-blurb" id="votdBlurb"></div>
  <a class="votd-link" id="votdLink" href="#">Le lire dans son contexte →</a>
</div>

<h2>Du bureau du bibliothécaire</h2>
<div class="cardgrid">
  <a class="card" href="old-testament.fr.html"><div class="card-t">\U0001F4DC L'Ancien Testament</div>
  <div class="card-d">Le Tanakh et son ordre, le texte massorétique et les marques des scribes, les témoins plus anciens, et pourquoi le Nom s'écrit Jéhovah.</div></a>
  <a class="card" href="new-testament.fr.html"><div class="card-t">\U0001F4DC Le Nouveau Testament</div>
  <div class="card-d">De l'hébreu au grec : le texte critique, les manuscrits, et la méthode.</div></a>
  <a class="card" href="about.fr.html"><div class="card-t">ℹ️ À propos</div>
  <div class="card-d">Le principe, les Bibles comparées, et ce que veut dire ici « essentiellement littérale ».</div></a>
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
        return FR_BOOK[b]
    return f'<a href="book-{B.book_slug(b)}.fr.html">{FR_BOOK[b]}</a>'


def book_page(book):
    """book-<slug>.fr.html: (title, description, body, English page)."""
    slug, ns = B.book_slug(book), ready().get(book, [])
    one = "Psaume" if book == "Psalms" else FR_BOOK[book]
    rows = {n: html.escape(BP.row_text(DESC[B.chapter_filename(book, n)[:-5]], one, n), quote=False) for n in ns}
    body = BP.body("fr", book, INTROS[book], FR_BOOK[book], one, ns, rows)
    for k, (name, path) in ENTRY.items():     # {moise}, {jesus}: first mention, linked to Micwyn
        body = body.replace("{" + k + "}", f'<a href="https://micwyn.com/t/{path}?lang=fr">{name}</a>')
    return BP.TEXT["fr"]["title"].format(FR_BOOK[book]), INTROS[book]["desc"], body, f"book-{slug}.html"


def toc():
    chaps = "".join(
        f'<h3 id="livre-{B.book_slug(b)}">{book_link(b)}</h3>\n<div class="fr-chaps">'
        + "".join(f'<a href="{B.chapter_filename(b, n)[:-5]}.fr.html" aria-label="{FR_BOOK[b]} {n}">{n}</a>' for n in ns) + "</div>\n"
        for b, ns in ready().items())
    return f"""<h1 class="pagetitle">\U0001F4DC Index</h1>
<p class="lede">{soon()}</p>
{books_panel()}
<h2>Les chapitres en français</h2>
{chaps}"""


def search():
    have = ready()
    data = json.dumps([[B.book_slug(n), FR_BOOK[n], c, have.get(n, [])] for n, c in B.BOOKS_OT + B.BOOKS_NT],
                      ensure_ascii=False, separators=(",", ":"))
    return f"""<h1 class="pagetitle">\U0001F50E Chercher</h1>
<p class="lede">Écrivez un ou plusieurs mots pour voir les versets qui les contiennent, ou un passage comme <strong>Jean 1:14</strong>.
La recherche porte sur les chapitres déjà traduits en français.</p>
<form class="bq" action="search.fr.html" method="get" role="search">
  <input type="search" name="q" id="chercheQ" placeholder="Un mot, ou Jean 1:14" aria-label="Chercher dans la Bible ou aller à un verset"/>
  <button type="submit">Chercher</button>
</form>
<div id="cherche" data-livres="{html.escape(data, quote=True)}"></div>
<noscript><p>La recherche a besoin de JavaScript. Sans lui, passez par l'<a href="toc.fr.html">index</a>.</p></noscript>
<script src="search-fr.js?v={B._asset_ver("search-fr.js")}"></script>"""


def static(stem):
    s = open(os.path.join(SRC, "pages", stem + ".html"), encoding="utf-8").read()
    return s.replace("{form}", B.FORM_ENDPOINT).replace("{site}", B.SITE_URL)


def shell(stem, title, desc, body, active, en):
    """One French page: head, header, menus, body, footer and phone tab bar."""
    out = "fr.html" if stem == "fr" else f"{stem}.fr.html"
    es = "es.html" if stem == "fr" else f"{stem}.es.html"
    langs = f'<a href="{en}">English</a>\n<a href="{es}">Español</a>\n<a href="{out}" class="cur">Français</a>'
    de = f"{stem}.de.html" if stem != "fr" and (os.path.exists(os.path.join(OUT, f"{stem}.de.html")) or any(stem == "book-" + B.book_slug(b) for b in BP.load("de"))) else "de.html"
    langs += f'\n<a href="{de}">Deutsch</a>'
    nav = "".join(f'<a href="{h}"{" class=on" if k == active else ""}>{t}</a>\n' for k, h, t in MENU)
    theme_head = re.sub(r'<script[^>]*src="[^"]*theme\.js[^"]*"[^>]*></script>', "", B.THEME_HEAD)
    first = next(iter(CHAPTERS))
    pic = art_i18n.image("fr", CHAPTERS[stem][2]) if stem in CHAPTERS else None
    image = f"{B.SITE_URL}/img/" + (f"art/{pic}" if pic else "great-isaiah-scroll.jpg")
    og = B._og_tags(title, desc, out, image, "article" if stem in CHAPTERS else "website").replace(
        'content="Mister Translation"', 'content="La Traduction Mister"')
    og += '\n<meta property="og:locale" content="fr_FR"/>'
    box = lambda i: (f'<form class="headersearch" action="search.fr.html" method="get" role="search"><input type="search" name="q" id="{i}" '
                     'placeholder="Chercher" aria-label="Chercher dans la Bible ou aller à un verset"/></form>')
    tabs = "".join(
        f'<a class="mt-tab{" on" if k == active else ""}" href="{h}"{" data-fr-continue" if i == "continue" else ""}{" aria-current=page" if k == active else ""}>'
        f'<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="{B._TAB_ICONS[i]}" fill="none" stroke="currentColor" '
        f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg><span>{t}</span></a>'
        for k, i, h, t in (("home", "home", "fr.html", "Accueil"), ("toc", "books", "toc.fr.html", "Livres"),
                           ("-", "continue", f"{first}.fr.html", "Continuer"), ("search", "search", "search.fr.html", "Chercher")))
    return typo(f"""<!doctype html>
<html lang="fr">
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
    <details class="langsel"><summary title="Langue">\U0001F310 Français</summary><div class="langlist">{langs}</div></details>
  </div>
  <a class="brand" href="fr.html">{B.SCROLL_SVG}<span class="brand-name">La Traduction <span class="lib">Mister</span></span></a>
  <div class="rule"></div>
  <div class="tag">Une nouvelle traduction de la Bible, depuis l'hébreu et le grec</div>
  <details class="mobmenu"><summary>☰ Menu</summary><div class="mobmenu-panel">
{nav}<div class="mobmenu-sep"></div>
{box("headerSearchMob")}
<div class="mobmenu-sep"></div>
{langs}
  </div></details>
  <nav class="topnav">{nav}</nav>
</header>
{body}
<footer class="site-foot"><p>La Traduction Mister : une nouvelle traduction de la Bible en français, faite depuis l'hébreu et le grec
(le texte massorétique et le texte grec critique), avec des notes qui comparent chaque choix aux Bibles françaises.</p>
<p><a href="fr.html">Accueil</a> · <a href="toc.fr.html">Index</a> · <a href="old-testament.fr.html">Ancien Testament</a> · <a href="new-testament.fr.html">Nouveau Testament</a> · <a href="about.fr.html">À propos</a> · <a href="librarian.fr.html">Contact</a> · <a href="privacy.fr.html">Confidentialité</a></p>{B._FOOT_VIEWS_LINE}</footer>
</div>
{B._page_view_script("fr").replace(" views", " vues")}
<nav class="mt-tabbar" aria-label="Sections">{tabs}</nav>
<script>
(function(){{
  var KEY = "mt-fr-last", here = {json.dumps(stem if stem in CHAPTERS else "")};
  try{{
    if (here) localStorage.setItem(KEY, here);
    var last = localStorage.getItem(KEY), a = document.querySelector("[data-fr-continue]");
    if (last && /^[a-z0-9-]+$/.test(last)) a.href = last + ".fr.html";
  }}catch(e){{}}
}})();
</script>{B._manuscript_tag(out)}
{theme_js()}
</body>
</html>
""")


def chapter(name):
    book, ch, slug, title, tongue = CHAPTERS[name]
    src = open(os.path.join(SRC, name + ".html"), encoding="utf-8").read()
    m = re.search(rf'<div class="chapter-panel" id="chapter-{slug}">(.*)</div><!-- /chapter-{slug} -->', src, re.S)
    body = render(m.group(1).strip(), book, ch)
    cut = body.index("</h2>") + 5                     # the picture goes under the title, as on the English page
    body = body[:cut] + "\n" + art(name) + body[cut:]
    en_book = next(b for s, b, _, _ in B.CHAPTERS if s == slug)
    ns = ready()[en_book]
    i = ns.index(ch)
    near = lambda j, text: f'<a href="{B.chapter_filename(en_book, ns[j])[:-5]}.fr.html">{text}</a>'
    one = "Psaume" if en_book == "Psalms" else FR_BOOK[en_book]
    prev = near(i - 1, f"◄ {one} {ns[i - 1]}") if i else ""
    nxt = near(i + 1, f"{one} {ns[i + 1]} ►") if i + 1 < len(ns) else ""
    intro = (f'<a href="book-{B.book_slug(en_book)}.fr.html">\U0001F4D6 {FR_BOOK[en_book]}</a> · '
             if en_book in INTROS else "")
    strip = lambda pos: (f'<div class="chnav {pos}"><div class="side left">{prev}</div><div class="mid">{intro}<a href="toc.fr.html#livre-{B.book_slug(en_book)}">'
                         f'\U0001F4DC Index</a></div><div class="side right">{nxt}</div></div>')
    en, es = f"{name}.html", f"{name}.es.html"
    page = f"""<div class="togglebar"><div class="tgl-group"><button class="tgl" id="hebtgl">Masquer {'l’' if tongue == 'hébreu' else 'le '}{tongue}</button></div></div>
{strip("top")}
{B.chrono_strip(slug, "fr")}
<article class="chapter fra-page">
{body}
</article>
{strip("bottom")}
<p class="fr-nav"><a href="{en}">Ce chapitre en anglais</a><a href="{es}">Ce chapitre en espagnol</a></p>
<script>
(function(){{
  var b = document.getElementById("hebtgl"), t = b.textContent.replace("Masquer ", "");
  function put(h){{ document.body.classList.toggle("hide-heb", h); b.textContent = (h ? "Afficher " : "Masquer ") + t; }}
  b.addEventListener("click", function(){{ var h = !document.body.classList.contains("hide-heb"); put(h);
    try{{ localStorage.setItem("mtlib_hideheb", h ? "1" : "0"); }}catch(e){{}} }});
  try{{ if(localStorage.getItem("mtlib_hideheb") === "1") put(true); }}catch(e){{}}
}})();
</script>"""
    return shell(name, f"{title} — La Traduction Mister", DESC[name], page, "", en)


def check_chron():
    """French timeline strips (chron_chapters_fr.py). A chapter with no entry yet simply has no strip; a wrong entry
    stops the build. Prints how many have one and which were written from English text that has since changed."""
    bad, stale = [], []
    for slug, e in B.CHRON_CHAPTERS_FR.items():
        en = B.CHRON_CHAPTERS.get(slug)
        if not en:
            bad.append(f"{slug}: no English CHRON_CHAPTERS entry"); continue
        if not e.get("when") or not e.get("src") or bool(e.get("clock")) != bool(en.get("clock")):
            bad.append(f"{slug}: needs src, when, and a clock exactly when the English has one")
            continue
        if e["src"] != B.strip_src(slug):
            stale.append(slug)
        for h in re.findall(r'href="([^"]*)"', e["when"] + e.get("clock", "")):
            f = h.split("#")[0]
            if not f.endswith(".fr.html") or f[:-8] not in CHAPTERS:
                bad.append(f"{slug}: link {h} is not a French chapter")
    if bad:
        raise SystemExit("FRENCH TIMELINE-STRIP CHECK FAILED:\n" + "\n".join("  " + b for b in bad))
    print(f"   timeline strips fr: {len(B.CHRON_CHAPTERS_FR)}/{len(B.CHRON_CHAPTERS)}"
          + (f"; written from older English (redo): {', '.join(sorted(stale))}" if stale else ""))


def write(rel, text):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", rel)


if __name__ == "__main__":
    check_chron()
    for name in CHAPTERS:
        write(name + ".fr.html", chapter(name))
    for stem, (title, active, desc, en) in PAGES.items():
        body = {"fr": home, "toc": toc, "search": search}.get(stem, lambda: static(stem))()
        write("fr.html" if stem == "fr" else stem + ".fr.html",
              shell(stem, title if stem == "fr" else f"{title} — La Traduction Mister", desc, body, active, en))
    for book in INTROS:
        title, desc, body, en = book_page(book)
        stem = en[:-5]
        write(stem + ".fr.html", shell(stem, f"{title} — La Traduction Mister", desc, body, "toc", en))
    # What the search reads: one small file per book, {chapter: [[verse, text], ...]}.
    books = {}
    for name in CHAPTERS:
        b, n = next((b, n) for _, b, n, _ in B.CHAPTERS if B.chapter_filename(b, n)[:-5] == name)
        books.setdefault(B.book_slug(b), {})[n] = verses(name)
    for slug, chs in books.items():
        write(f"verses-fr/{slug}.json", json.dumps(chs, ensure_ascii=False, separators=(",", ":")))
