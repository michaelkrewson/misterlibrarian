#!/usr/bin/env python3
"""Fetch the two encyclopedia sources the Micwyn entries lean on, as plain text files in the current directory.

usage: fetch_sources.py je  <id-slug>     e.g. je 5846-esau      -> je_esau_5846.txt   (The Jewish Encyclopedia, 1906)
       fetch_sources.py ej  <slug>        e.g. ej esau           -> ej_esau.txt        (Encyclopaedia Judaica 2007, via encyclopedia.com)
       fetch_sources.py jefind <word>     -> lists JE article ids matching a word (the site's search is  /search?keywords=<word>)
Not every name has a JE article (Balak has none of its own: it appears inside Balaam, Moab, Zippor). The EJ text arrives with
garbled Hebrew letters shown as '?': read the meaning from context, and re-check any transliteration you quote against JE or Sefaria.
Read the WHOLE text before writing; every claim in the entry must be in a source you opened.
"""
import html, re, sys, urllib.request
UA = {"User-Agent": "curl/8.7.1"}
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers=UA)).read().decode()
def text(t):
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", t, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
if len(sys.argv) < 3: sys.exit(__doc__)
mode, arg = sys.argv[1], sys.argv[2]
if mode == "jefind":
    ids = sorted(set(re.findall(r'href="/articles/(\d+-[a-z0-9-]+)"', get("https://www.jewishencyclopedia.com/search?keywords=" + arg))))
    print("\n".join(ids) or "no articles")
elif mode == "je":
    t = get("https://www.jewishencyclopedia.com/articles/" + arg)
    m = re.search(r"<article.*?</article>", t, re.S) or re.search(r"<main.*?</main>", t, re.S)
    out = text(m.group(0) if m else t); fn = f"je_{arg.split('-', 1)[1]}_{arg.split('-')[0]}.txt"
    open(fn, "w").write(out); print(fn, len(out))
elif mode == "ej":
    d = sys.argv[3] if len(sys.argv) > 3 else "people/philosophy-and-religion/biblical-proper-names-biographies"
    t = text(get(f"https://www.encyclopedia.com/{d}/{arg}"))
    i = t.find(arg.split("-")[0].upper()); t = t[max(i, 0):]
    j = t.find("× Cite this article"); out = t[:j] if j > 0 else t
    open(f"ej_{arg}.txt", "w").write(out); print(f"ej_{arg}.txt", len(out))
else: sys.exit(__doc__)
