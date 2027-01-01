"""Chapter pictures on the French and German pages (2027-01-01).

The picture, its source link and its width come from library_data.CHAPTER_ART, as on the
English page. Only the words are here: source/<lang>/art/<book>.json =
    {"<english chapter slug>": {"<image file>": [title, "artist, year · kind", alt, note]}}
and source/<lang>/art/_licences.json = {"<English licence line>": "<translated>"}.
A picture with no words yet is left off the page; it never stops a build.

    python3 art_i18n.py --check fr      # what is missing or malformed
"""
import glob, html, json, os, re, sys

from library_data import CHAPTER_ART

ROOT = os.path.dirname(os.path.abspath(__file__))
UI = {"fr": ("Domaine public", "Voir l'original"), "de": ("Gemeinfrei", "Original ansehen")}
_cache = {}

# Pictures written straight into an English page, so not in CHAPTER_ART.
EXTRA = {"rev9": [{
    "file": "girona-beatus-angel-abyss-locusts.jpg",
    "license": "Public domain",
    "source_url": "https://commons.wikimedia.org/wiki/File:Girona_Beatus,_folio_156v_-_angel_of_the_abyss_and_the_infernal_locusts.jpg",
}]}


def _records(slug):
    return (CHAPTER_ART.get(slug) or []) + EXTRA.get(slug, [])


def _load(lang):
    if lang not in _cache:
        words, lic = {}, {}
        for path in sorted(glob.glob(os.path.join(ROOT, "source", lang, "art", "*.json"))):
            with open(path, encoding="utf-8") as fh:
                data = json.load(fh)
            if os.path.basename(path) == "_licences.json":
                lic = data
            else:
                words.update(data)
        _cache[lang] = words, lic
    return _cache[lang]


def items(lang, slug):
    """[(English art record, [title, line, alt, note])] for the pictures that have words."""
    words = _load(lang)[0].get(slug, {})
    return [(a, words[a["file"]]) for a in _records(slug) if a["file"] in words]


def image(lang, slug):
    found = items(lang, slug)
    return found[0][0]["file"] if found else None


def figures(lang, slug):
    public, see = UI[lang]
    table = _load(lang)[1]
    plain = lambda s: html.escape(html.unescape(s))
    out = []
    for a, (title, line, alt, note) in items(lang, slug):
        english = a["license"]
        lic = table.get(english) or (public if english.startswith("Public domain") else english)
        width = f' style="max-width:{int(a["max_width"])}px"' if a.get("max_width") else ""
        notep = f'\n    <p class="art-note">{note}</p>' if note else ""
        out.append(f"""<figure class="chapter-art">
  <img src="img/art/{a['file']}" alt="{plain(alt)}" loading="lazy"{width}/>
  <figcaption><div class="art-title"><em>{plain(title)}</em></div>
    <div class="art-meta">{plain(line)}</div>{notep}
    <div class="art-lic">{plain(lic)} · <a href="{html.escape(a['source_url'], quote=True)}" rel="noopener">{see}</a></div>
  </figcaption></figure>""")
    return "".join(out)


def check(lang):
    import importlib
    chapters = importlib.import_module("build_" + lang).CHAPTERS
    words, table = _load(lang)
    missing, bad, want = [], [], 0
    for name, c in chapters.items():
        slug = c[2]
        for a in _records(slug):
            want += 1
            w = words.get(slug, {}).get(a["file"])
            if not w:
                missing.append(f"{slug} {a['file']}")
                continue
            if len(w) != 4 or not all(w[:3]) or (a["file"] not in {x["file"] for x in EXTRA.get(slug, [])} and bool(a.get("note")) != bool(w[3])):
                bad.append(f"{slug}: needs [title, line, alt, note]")
                continue
            for tag in ("em", "strong", "a"):
                if len(re.findall(rf"<{tag}[ >]", w[3])) != w[3].count(f"</{tag}>"):
                    bad.append(f"{slug}: unbalanced <{tag}>")
            if w[3] == a.get("note"):
                bad.append(f"{slug}: note still in English")
            if not a["license"].startswith("Public domain") and a["license"] not in table and not a["license"].startswith("CC0"):
                bad.append(f"licence not translated: {a['license']}")
    known = {(s, a["file"]) for s in [*CHAPTER_ART, *EXTRA] for a in _records(s)}
    bad += [f"{s}: no such picture {f}" for s, v in words.items() for f in v if (s, f) not in known]
    return want, missing, sorted(set(bad))


if __name__ == "__main__":
    lang = sys.argv[sys.argv.index("--check") + 1]
    want, missing, bad = check(lang)
    print(f"{lang}: {want - len(missing)} of {want} pictures have words")
    print("\n".join(missing[:20] + bad))
    sys.exit(bool(bad))
