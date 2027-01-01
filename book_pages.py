"""Book introduction pages for the French and German editions: book-<slug>.fr.html / .de.html, the twins of
build.build_book_intros(). The text is source/<lang>/books/<slug>.txt; a book with no file gets no page.
The chapter buttons and rows come from the chapters that exist in that language, so a new chapter appears by itself.

A file is a list of sections, each headed by a line "@name": desc, names, tagline, canon, genre, author, date, place,
audience, structure ("1–2 | text" a line), themes (one a line), words, people (one chip a line), source, forward, debates.
desc, tagline and the prose sections may hold HTML. Only desc and tagline are required."""
import os, re
import build as B

ROOT = os.path.dirname(os.path.abspath(__file__))
FACTS = ("canon", "genre", "author", "date", "place", "audience")
FIELDS = ("desc", "names", "tagline", *FACTS, "structure", "themes", "words", "people", "source", "forward", "debates")
TEXT = {
    "fr": dict(title="{} — Introduction", toc="Index", chapters="Chapitres", bych="Chapitre par chapitre", about="Le livre",
               canon="Sa place", genre="Genre", author="Auteur", date="Date de rédaction", place="Lieu", audience="Destinataires",
               structure="Le plan", themes="De quoi il parle", wordsh="Mots et personnages clés",
               words="Les mots sur lesquels le livre tourne :", people="Personnes et lieux :", source="Le texte source",
               forward="Vers la suite", debates="Les points débattus",
               prog="<b>{}</b> chapitres sur {} en français", hint="Les chapitres en doré sont prêts ; les autres viendront."),
    "de": dict(title="{} — Einführung", toc="Inhalt", chapters="Kapitel", bych="Kapitel für Kapitel", about="Über das Buch",
               canon="Stellung", genre="Gattung", author="Verfasser", date="Entstehungszeit", place="Ort", audience="Empfänger",
               structure="Aufbau", themes="Worum es geht", wordsh="Schlüsselwörter und Personen",
               words="Wörter, um die sich das Buch dreht:", people="Personen und Orte:", source="Der Ausgangstext",
               forward="Ausblick", debates="Worüber gestritten wird",
               prog="<b>{}</b> von {} Kapiteln auf Deutsch", hint="Die goldenen Kapitel sind fertig; die anderen folgen."),
}


def path(lang, book):
    return os.path.join(ROOT, "source", lang, "books", B.book_slug(book) + ".txt")


def load(lang):
    """{English book name: {section: text}}, in canonical order."""
    out, names = {}, [n for n, _ in B.BOOKS_OT + B.BOOKS_NT]
    folder = os.path.join(ROOT, "source", lang, "books")
    have = {f for f in os.listdir(folder) if f.endswith(".txt")} if os.path.isdir(folder) else set()
    for book in names:
        f = B.book_slug(book) + ".txt"
        if f not in have:
            continue
        have.discard(f)
        with open(os.path.join(folder, f), encoding="utf-8") as fh:
            parts = re.split(r"^@(\w+)[ \t]*$", fh.read(), flags=re.M)
        info = {k: v.strip() for k, v in zip(parts[1::2], parts[2::2])}
        if parts[0].strip() or set(info) - set(FIELDS) or not info.get("desc") or not info.get("tagline"):
            raise SystemExit(f"source/{lang}/books/{f}: text before the first @, an unknown section, or no desc/tagline")
        if len(info["desc"]) > 160:
            raise SystemExit(f"source/{lang}/books/{f}: desc is {len(info['desc'])} characters, the limit is 160")
        out[book] = info
    if have:
        raise SystemExit(f"source/{lang}/books/ has files that are not a book's name: {sorted(have)}")
    return out


def row_text(desc, one, n):
    """A chapter's own line: its search description without the opening every one of them shares."""
    m = re.match(r".*? ?: ", desc) if re.match(r".*?(traduit|übersetzt)", desc.split(":")[0]) else None
    if not m and re.search(r"verset par verset", desc):
        return ""
    text = desc[m.end():] if m else desc
    text = re.sub(rf"^{re.escape(one)} {n} ?: ", "", text).rstrip(". ")
    if text.startswith("texte français et méthode"):
        return ""
    return text[:1].upper() + text[1:] + "."


def lines(text):
    return [s.strip() for s in text.split("\n") if s.strip()]


def body(lang, book, info, name, chapter_name, have, rows):
    """name: the book's name in this language; have: its chapter numbers that exist; rows: {number: one-line summary}."""
    t, slug = TEXT[lang], B.book_slug(book)
    total = dict(B.BOOKS_OT + B.BOOKS_NT)[book]
    href = lambda n: f"{B.chapter_filename(book, n)[:-5]}.{lang}.html"
    chips = "".join(f'<a class="chch chch-done" href="{href(n)}">{n}</a>' if n in have else f'<span class="chch">{n}</span>'
                    for n in range(1, total + 1))
    progress = ""
    if len(have) < total:
        progress = (f'<div class="bi-prog">{t["prog"].format(len(have), total)}</div>'
                    f'<div class="bar"><div class="bar-fill" style="width:{len(have) * 100 / total:.1f}%"></div></div>'
                    + (f'<p class="muted" style="margin:12px 0 8px">{t["hint"]}</p>' if have else '<p></p>'))
    chapter_list = "".join(f'<a class="chrow" href="{href(n)}"><span class="chrow-n">{chapter_name} {n}</span>'
                           f'<span class="chrow-t">{rows[n]}</span></a>' for n in have)
    h2 = '<h2 style="margin-top:2px">{}</h2>'.format
    prose = lambda key, extra="": (f'<div class="panel prose{extra}">{h2(t[key])}<p>{info[key]}</p></div>' if info.get(key) else "")
    facts = "".join(f'<div class="bi-row"><div class="bi-k">{t[k]}</div><div class="bi-v">{info[k]}</div></div>'
                    for k in FACTS if info.get(k))
    blocks = [f'<div class="panel"><div class="bi-facts">{facts}</div></div>' if facts else ""]
    if info.get("structure"):
        cells = (s.split("|", 1) for s in lines(info["structure"]))
        blocks.append(f'<h2>{t["structure"]}</h2>\n<div class="panel">' + "".join(
            f'<div class="bi-struct"><span class="bi-struct-r">{r.strip()}</span><span>{x.strip()}</span></div>' for r, x in cells) + "</div>")
    if info.get("themes"):
        blocks.append(f'<h2>{t["themes"]}</h2>\n<div class="panel prose"><ul style="margin:2px 0 0;padding-left:20px;line-height:1.6">'
                      + "".join(f"<li>{x}</li>" for x in lines(info["themes"])) + "</ul></div>")
    if info.get("words") or info.get("people"):
        chunk = "".join(f'<p class="muted" style="margin:10px 0 4px">{t[k]}</p><div class="bi-chips">'
                        + "".join(f'<span class="bi-chip">{x}</span>' for x in lines(info[k])) + "</div>"
                        for k in ("words", "people") if info.get(k))
        blocks.append(f'<div class="panel prose">{h2(t["wordsh"])}{chunk}</div>')
    blocks += [prose("source"), prose("forward"), prose("debates", " bi-debates")]
    names = f'<p class="bi-names">{"<br>".join(lines(info["names"]))}</p>' if info.get("names") else ""
    return "\n".join(x for x in [
        B._BOOK_INTRO_CSS,
        f'<p class="muted" style="margin:0 0 6px"><a href="toc.{lang}.html">\U0001F4DC {t["toc"]}</a> › {name}</p>',
        f'<h1 class="pagetitle bi-head">\U0001F4D6 {name}</h1>', names, f'<p class="lede">{info["tagline"]}</p>',
        f'<h2>{t["chapters"]}</h2>\n<div class="panel">{progress}<div class="chgrid">{chips}</div></div>',
        f'<h2>{t["bych"]}</h2>\n<div class="panel chlist">{chapter_list}</div>' if have else "",
        f'<h2>{t["about"]}</h2>', *blocks] if x)
