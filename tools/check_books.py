#!/usr/bin/env python3
"""Checks the French and German book introductions: every quotation in « » or „ “ is looked up in that edition's
verses (titles and glosses will be listed too: read the list), and structure lines have their "|". Run after a build.
Usage: python3 tools/check_books.py [fr|de] [Book ...]"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import book_pages as BP

norm = lambda t: " ".join(re.sub(r"[^\w]+", " ", t.replace("’", "'")).lower().split())
langs = [a for a in sys.argv[1:] if a in ("fr", "de")] or ["fr", "de"]
only = [a for a in sys.argv[1:] if a not in ("fr", "de")]
bad = 0
for lang in langs:
    folder = os.path.join(ROOT, f"verses-{lang}")
    text = {f[:-5]: norm(" ".join(t for c in json.load(open(os.path.join(folder, f))).values() for _, t in c))
            for f in os.listdir(folder)}
    every = " | ".join(text.values())
    for book, info in BP.load(lang).items():
        if only and book not in only:
            continue
        for s in BP.lines(info.get("structure", "")):
            if "|" not in s:
                bad += 1
                print(f"STRUCTURE {lang} {book}: {s}")
        whole = "\n".join(info.values())
        quoted = re.findall(r"«\s*([^»]+?)\s*»" if lang == "fr" else r"„([^“]+)“", whole)
        miss = [q for q in quoted if not all(norm(p) in every for p in q.split("…") if norm(p))]
        print(f"{lang} {book}: {len(quoted) - len(miss)} of {len(quoted)} quotations found" + "".join(f"\n    ? {q}" for q in miss))
print("FAILED" if bad else "DONE")
sys.exit(bool(bad))
