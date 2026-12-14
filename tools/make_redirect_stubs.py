#!/usr/bin/env python3
"""Leave a redirect stub where the Coldcard entry used to live.

GitHub Pages serves static files and cannot issue a 301, so this is the only
redirect available. Written once, by hand, rather than taught to build_travel.py:
this is a single historical move, not an ongoing feature, and giving the travel
builder a redirects subsystem for one entry would be machinery nobody maintains.

If entries move between publications often enough that this becomes a chore,
THAT is the moment to build it into blogkit — not before.
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)          # blogkit lives at the repo root, not in tools/

import blogkit  # noqa: E402

OUT = os.path.join(ROOT, "travel")

# Keep this list. It is the record of what moved and where — the only place a
# future reader can find out why /travel/coldcard-bitkey-security.html is a stub.
MOVED = [
    {
        "old": "coldcard-bitkey-security.html",
        "to": "https://mistertranslation.com/finance/coldcard-bitkey-security.html",
        "title": "A Twenty-Five-Minute Window, and Why I Split the Key",
        "note": "It now lives on The Librarian's Ledger, where the money writing is.",
    },
]


# Dictionary entries merged into an older entry for the same Hebrew word (2026-11-15, Habakkuk 2: the build
# caught them only after their pages were committed). build.py no longer writes these files, so without a stub
# they stand frozen forever; a stub's canonical also keeps them out of the sitemap. Paths from the repo root.
MERGED = [
    {"old": "dict/ofal.html", "to": "https://mistertranslation.com/dict/aphal.html",
     "title": "aphal / vaya'pilu", "note": "Ofal is the same Hebrew word as aphal, and its entry was folded into that one."},
    {"old": "dict/ofal.es.html", "to": "https://mistertranslation.com/dict/aphal.es.html",
     "title": "aphal / vaya'pilu", "note": "Ofal es la misma palabra hebrea que aphal, y su entrada se unió a esa."},
    {"old": "dict/heikhal.html", "to": "https://mistertranslation.com/dict/hekhal.html",
     "title": "hekhal", "note": "Heikhal is the same Hebrew word as hekhal, and its entry was folded into that one."},
    {"old": "dict/heikhal.es.html", "to": "https://mistertranslation.com/dict/hekhal.es.html",
     "title": "hekhal", "note": "Heikhal es la misma palabra hebrea que hekhal, y su entrada se unió a esa."},
    # 2026-12-03 (0e101afc64) deleted yeleq's pages outright as a duplicate of the combined Joel 1:4 entry,
    # with no stub; Search Console then reported them as 404s from the sitemap (2026-12-13). The combined
    # entry has no Spanish page yet, so the Spanish stub points at the English one and says so.
    {"old": "dict/yeleq.html", "to": "https://mistertranslation.com/dict/gazam.html",
     "title": "gazam / yeleq / chasil", "note": "Yeleq is one of the three locust words of Joel 1:4, and its entry was folded into the one for all three."},
    {"old": "dict/yeleq.es.html", "to": "https://mistertranslation.com/dict/gazam.html",
     "title": "gazam / yeleq / chasil", "note": "Yeleq es una de las tres palabras para la langosta de Joel 1:4, y su entrada se unió a la de las tres, por ahora solo en inglés."},
]


def main():
    for m in MOVED:
        path = os.path.join(OUT, m["old"])
        html = blogkit.redirect_stub(m["to"], title=m["title"], note=m["note"])
        io.open(path, "w", encoding="utf-8").write(html)
        print("stub: travel/%s -> %s" % (m["old"], m["to"]))
    for m in MERGED:
        html = blogkit.redirect_stub(m["to"], title=m["title"], note=m["note"])
        io.open(os.path.join(ROOT, m["old"]), "w", encoding="utf-8").write(html)
        print("stub: %s -> %s" % (m["old"], m["to"]))


if __name__ == "__main__":
    main()
