#!/usr/bin/env python3
"""Build the Hebrew Bible text cache the concordance tool searches (Mechon Mamre, via tools/heb_search.py).

usage: build_cache.py bare   -> consonants only      (~/.cache/micwyn_entries/bible_bare.json)
       build_cache.py voc    -> with vowel points    (~/.cache/micwyn_entries/bible_voc.json)
Takes a few minutes (one fetch per chapter, cached by heb_search). Each row: [book, chapter, verse, text].
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from heb_search import chapter_verses, bare
from archive_sources import MECHON_BOOKS

mode = sys.argv[1] if len(sys.argv) > 1 else ""
if mode not in ("bare", "voc"):
    sys.exit(__doc__)
cache = os.path.expanduser("~/.cache/micwyn_entries")
os.makedirs(cache, exist_ok=True)
out = []
for _c, (name, n) in MECHON_BOOKS.items():
    for ch in range(1, n + 1):
        try:
            vv = chapter_verses(name, ch)
        except BaseException as e:
            print("skip", name, ch, type(e).__name__)
            continue
        for v, t in vv:
            out.append([name, ch, v, bare(t) if mode == "bare" else t])
path = os.path.join(cache, f"bible_{mode}.json")
json.dump(out, open(path, "w"), ensure_ascii=False)
print(len(out), "verses ->", path)
