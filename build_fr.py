#!/usr/bin/env python3
"""The French edition (pilot): source/fr/<chapter>.html -> <chapter>.fr.html.

Run it alone: `python3 build_fr.py`. It never writes an English or Spanish page and is not
called by build.py. `python3 tools/check_fr.py` checks the result.

Markup used only in source/fr/:
  [[LSG,DBY 3|texte]]            a quotation; "3" is a verse of the same chapter, "DEU 32:11" any other.
                                 Versions with different wording: [[OST,MAR 28|Béthabara|Bethabara]].
  {m}                            the "Mister" tag       {gen:1|Genèse 1:1}  link to a French chapter
  {moise} {jesus} ...            first mention, linked to a Micwyn entry that has a French copy
Text is typed with plain spaces and straight apostrophes; typo() sets the French ones."""
import html, json, os, re, sys
import build as B

OUT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(OUT, "source", "fr")
CHAPTERS = {"genesis-1": ("GEN", 1, "gen1", "Genèse 1", "hébreu"),
            "john-1": ("JHN", 1, "john1", "Jean 1", "grec")}
DESC = {"genesis-1": "Genèse 1 traduit de l'hébreu en français d'aujourd'hui, verset par verset, avec des notes qui comparent Segond, Darby, Ostervald et Martin.",
        "john-1": "Jean 1 traduit du grec en français d'aujourd'hui, verset par verset, avec des notes qui comparent Segond, Darby, Ostervald et Martin."}
# version: (label, full name, colour class already in style.css and themes.css)
SHELF = {"LSG": ("LSG", "Louis Segond, 1910", "t-kjv"), "DBY": ("DBY", "Darby, révision de 2024", "t-asv"),
         "OST": ("OST", "Ostervald", "t-gnv"), "MAR": ("MAR", "Martin, 1744", "t-drb"),
         "BDS": ("BDS", "Bible du Semeur", "t-tlb"), "CRA": ("CRA", "néo-Crampon Libre, 2022", "t-niv"),
         "TMN95": ("TMN 1995", "Traduction du monde nouveau, 1995", "t-nwt"),
         "TMN18": ("TMN 2018", "Traduction du monde nouveau, 2018", "t-nwt")}
ENTRY = {"jesus": ("Jésus", "4193/jesus-of-nazareth"), "philippe": ("Philippe", "4444/philip-the-apostle"),
         "nazareth": ("Nazareth", "5084/nazareth"), "moise": ("Moïse", "4166/moses")}
LINK = {"gen": "genesis-1.fr.html", "jean": "john-1.fr.html"}
ART = {"genesis-1": dict(
    file="creation-of-light-dore-1866.jpg", title="La Création de la lumière",
    alt="Gravure de Gustave Doré : des rayons percent des nuages sombres au-dessus d'une mer sans rivage.",
    line="Gustave Doré, gravé par H. Pisan, 1866 · gravure sur bois pour la Bible illustrée par Doré",
    note="Doré ne dessine que le verset 3 : la lumière paraît, et il n'y a pas encore de soleil, qui ne viendra qu'au "
         "quatrième jour. Les ténèbres ne disparaissent pas ; elles sont séparées de la lumière, comme au verset 4. "
         "Les nuages sont l'invention du graveur.",
    src="https://commons.wikimedia.org/wiki/File:001.The_Creation_of_Light.jpg")}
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
        t = re.sub(r"« ?", "«" + NNB, t)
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
    h = h.replace("{legende}", '<p class="muted fr-legend">' + " ".join(
        f'<span>{tag(v)} {SHELF[v][1]}</span>' for v in SHELF if v != "TMN18")
        .replace("Traduction du monde nouveau, 1995", "et " + tag("TMN18") + " Traduction du monde nouveau") + "</p>")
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
    a = ART.get(name)
    if not a:
        return ""
    return f"""<figure class="chapter-art">
  <img src="img/art/{a['file']}" alt="{html.escape(a['alt'])}" loading="lazy"/>
  <figcaption><div class="art-title"><em>{a['title']}</em></div>
    <div class="art-meta">{a['line']}</div>
    <p class="art-note">{a['note']}</p>
    <div class="art-lic">Domaine public · <a href="{a['src']}" rel="noopener">Voir l'original</a></div>
  </figcaption></figure>"""


def theme_js():
    """theme.js knows English and Spanish only; the pilot inlines it with French labels so the shared file stays as it is."""
    s = open(os.path.join(OUT, "theme.js"), encoding="utf-8").read()
    new, n = re.subn(r"var L = es \?.*?;", 'var L = { label: "Thème", classic: "Classique", light: "Clair", dark: "Sombre" };', s, count=1, flags=re.S)
    if n != 1:
        raise SystemExit("theme.js changed: update theme_js()")
    return f"<script>{new}</script>"


CSS = """<style>
.fr-legend{display:flex;flex-wrap:wrap;gap:4px 14px;margin:0 0 16px;font-size:11.5px}
.fr-nav{display:flex;justify-content:center;gap:20px;flex-wrap:wrap}
</style>"""


def chapter(name):
    book, ch, slug, title, tongue = CHAPTERS[name]
    src = open(os.path.join(SRC, name + ".html"), encoding="utf-8").read()
    m = re.search(rf'<div class="chapter-panel" id="chapter-{slug}">(.*)</div><!-- /chapter-{slug} -->', src, re.S)
    body = render(m.group(1).strip(), book, ch)
    cut = body.index("</h2>") + 5                     # the picture goes under the title, as on the English page
    body = body[:cut] + "\n" + art(name) + body[cut:]
    en, es = f"{name}.html", f"{name}.es.html"
    other = "john-1" if name == "genesis-1" else "genesis-1"
    langs = f'<a href="{en}">English</a>\n<a href="{es}">Español</a>\n<a href="{name}.fr.html" class="cur">Français</a>'
    nav = "".join(f'<a href="{n}.fr.html"{" class=on" if n == name else ""}>{CHAPTERS[n][3]}</a>\n' for n in CHAPTERS)
    theme_head = re.sub(r'<script[^>]*src="[^"]*theme\.js[^"]*"[^>]*></script>', "", B.THEME_HEAD)
    full = f"{title} — La Traduction Mister"
    return typo(f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<meta name="robots" content="noindex,nofollow"/>
<title>{full}</title>
<meta name="description" content="{html.escape(DESC[name])}"/>
<link rel="icon" href="{B.FAVICON}"/>
{theme_head}
<link rel="stylesheet" href="style.css?v={B.CSS_VER}"/>
{CSS}
</head>
<body>
<div class="wrap">
<header class="site-head">
  <div class="utilnav utilnav-right">
    <details class="langsel"><summary title="Langue">\U0001F310 Français</summary><div class="langlist">{langs}</div></details>
  </div>
  <a class="brand" href="genesis-1.fr.html">{B.SCROLL_SVG}<span class="brand-name">La Traduction <span class="lib">Mister</span></span></a>
  <div class="rule"></div>
  <div class="tag">Une nouvelle traduction de la Bible, depuis l'hébreu et le grec</div>
  <details class="mobmenu"><summary>☰ Menu</summary><div class="mobmenu-panel">
{nav}<div class="mobmenu-sep"></div>
{langs}
  </div></details>
  <nav class="topnav">{nav}</nav>
</header>
<div class="togglebar"><div class="tgl-group"><button class="tgl" id="hebtgl">Masquer {'l’' if tongue == 'hébreu' else 'le '}{tongue}</button></div></div>
<article class="chapter fra-page">
{body}
</article>
<p class="fr-nav"><a href="{other}.fr.html">{CHAPTERS[other][3]} →</a><a href="{en}">Ce chapitre en anglais</a><a href="{es}">Ce chapitre en espagnol</a></p>
<footer class="site-foot"><p>La Traduction Mister : une nouvelle traduction de la Bible en français, faite depuis l'hébreu et le grec
(le texte massorétique et le texte grec critique), avec des notes qui comparent chaque choix aux Bibles françaises.</p></footer>
</div>
<script>
(function(){{
  var b = document.getElementById("hebtgl"), t = b.textContent.replace("Masquer ", "");
  function put(h){{ document.body.classList.toggle("hide-heb", h); b.textContent = (h ? "Afficher " : "Masquer ") + t; }}
  b.addEventListener("click", function(){{ var h = !document.body.classList.contains("hide-heb"); put(h);
    try{{ localStorage.setItem("mtlib_hideheb", h ? "1" : "0"); }}catch(e){{}} }});
  try{{ if(localStorage.getItem("mtlib_hideheb") === "1") put(true); }}catch(e){{}}
}})();
</script>
{theme_js()}
</body>
</html>
""")


if __name__ == "__main__":
    for name in CHAPTERS:
        with open(os.path.join(OUT, name + ".fr.html"), "w", encoding="utf-8") as f:
            f.write(chapter(name))
        print("wrote", name + ".fr.html")
