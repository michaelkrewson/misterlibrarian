#!/usr/bin/env python3
"""What a translator of a book introduction needs: the English entry, and the French (and German, if there) text of
every verse it cites. Usage: python3 tools/book_src.py Genesis [Exodus ...]"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import build as B
from library_data import BOOK_INTROS

for book in sys.argv[1:]:
    e, slug = BOOK_INTROS[book], B.book_slug(book)
    print(f"##### {book} -> {slug}.txt")
    for k, v in e.items():
        if k == "structure":
            print(k + ":", " / ".join(f"{r} | {t}" for r, t in v))
        elif k in ("themes", "key_words", "key_people"):
            print(k + ":", " // ".join(v))
        else:
            print(f"{k}: {v}")
    refs = sorted({(int(c), int(v)) for c, v in re.findall(r"(?<![\d:])(\d{1,3}):(\d{1,3})", " ".join(map(str, e.values())))})
    for lang in ("fr", "de"):
        p = os.path.join(ROOT, f"verses-{lang}", slug + ".json")
        if os.path.exists(p):
            chs = json.load(open(p))
            for c, v in refs:
                t = dict(chs.get(str(c), [])).get(v)
                if t:
                    print(f"  {lang} {c}:{v} {t}")
