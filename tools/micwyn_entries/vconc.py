#!/usr/bin/env python3
"""Concordance of a Hebrew word by its VOCALIZED form (needs `build_cache.py voc` first).

usage: vconc.py forms CONSREGEX [VOCALREGEX|-] [NOT,tok,..]            -> distinct forms matching, with counts
       vconc.py list  CONSREGEX [VOCALREGEX|-] [NOT,tok,..] [--only tok,tok]
                                                                      -> markdown verse list grouped by book

CONSREGEX matches a whole token written in consonants (e.g. 'ו?[בלכמה]?ברית(ו|ם|ך)?'). VOCALREGEX is then tested against the
token WITH its vowels (dagesh removed first) so homographs drop out: consonants alone catch other words (emet also hits amah
"maidservant/cubit"; tamim also hits tummim; ed also hits mo'ed/ad). NOT drops listed consonant tokens; --only keeps only them.
`list` links a verse only when mistertranslation.com has translated it (the chapter file exists and has that verse id); the
rest print as plain numbers. Verse numbers are MT's (Hebrew) numbering. Reading the forms list is NOT checking every verse:
say in the entry what you checked.
"""
import collections, json, os, re, sys
if len(sys.argv) < 3:
    sys.exit(__doc__)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CACHE = os.path.expanduser("~/.cache/micwyn_entries/bible_voc.json")
if not os.path.exists(CACHE):
    sys.exit("No cache yet: run  python3 tools/micwyn_entries/build_cache.py voc")
D = json.load(open(CACHE))
def slug(b): return re.sub(r"[^a-z0-9]+", "-", b.lower()).strip("-")
cmd = sys.argv[1]; rx = re.compile(sys.argv[2])
vrx = re.compile(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3] not in ("", "-") and not sys.argv[3].startswith("--") else None
nots = set((sys.argv[4] if len(sys.argv) > 4 and not sys.argv[4].startswith("--") else "").split(",")) - {""}
only = set(sys.argv[sys.argv.index("--only") + 1].split(",")) if "--only" in sys.argv else None
toks = collections.Counter(); refs = collections.defaultdict(set); hits = []
for b, c, v, t in D:
    found = False
    for w0 in re.split(r"[^א-ת֑-ֽֿ-ׇ]+", t):
        if not w0: continue
        w = re.sub(r"[֑-ׇ]", "", w0)
        if vrx and not vrx.search(w0.replace("ּ", "")): continue
        if rx.fullmatch(w) and w not in nots and (only is None or w in only):
            toks[w] += 1; refs[w].add((b, c, v)); found = True
    if found: hits.append((b, c, v))
if cmd == "forms":
    for w, n in toks.most_common():
        print(w, n, "|", "; ".join(f"{b} {c}:{v}" for b, c, v in sorted(refs[w])[:2]))
    print("verses:", len(set(hits)), "tokens:", sum(toks.values()))
else:
    seen = []; [seen.append(h) for h in hits if h not in seen]
    by = collections.OrderedDict()
    for b, c, v in seen: by.setdefault(b, []).append((c, v))
    linked = 0; out = []
    for b, lst in by.items():
        items = []
        for c, v in lst:
            f = os.path.join(ROOT, f"{slug(b)}-{c}.html")
            if os.path.exists(f) and f'id="v{c}-{v}"' in open(f).read():
                linked += 1; items.append(f"[{c}:{v}](https://mistertranslation.com/{slug(b)}-{c}.html#v{c}-{v})")
            else: items.append(f"{c}:{v}")
        out.append(f"- **{b}** ({len(lst)}): " + ", ".join(items))
    print("\n".join(out)); print(f"TOTAL {len(seen)} verses; {linked} linked", file=sys.stderr)
