#!/usr/bin/env python3
"""Checks the French chapters: every quotation is really in that version at that verse; verses, notes, Hebrew/Greek
and the words of Jesus match the English source; and which of our verses are word for word a French Bible's.
Needs fr_shelf.json, which is private and never committed. From another worktree, pass its path as the first argument:
  python3 tools/check_fr.py ~/projects/misterlibrarian/source/shelf/fr/fr_shelf.json"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import build_fr as F

shelf = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "source/shelf/fr/fr_shelf.json")))
en = open(os.path.join(ROOT, "source/mister_translation.html"), encoding="utf-8").read()


def norm(t):
    t = t.replace("’", "'").replace("\u00a0", " ").replace("\u202f", " ").replace("✶", "").replace("\u2060", "")
    return " ".join(re.sub(r"\s+([;:!?.,)»\]])", r"\1", " ".join(t.split())).split())


def words(t):
    # A line break separates words: dropped with the other tags it would fuse them, and a poetry verse would never match.
    return re.findall(r"\w+", re.sub(r"<[^>]+>", "", re.sub(r"<br\s*/?>", " ", t)).lower())


# Every chapter must have text to compare against in each of these; a missing or differently titled book is a failure,
# never a clean result. (BDS is only on the shelf for a few books and is used for quotations.)
REQUIRED = ("LSG", "DBY", "OST", "MAR", "CRA", "TMN95", "TMN18")
# Chapters the source of that version really does not have (fr_shelf_add.py warns about them). Named one by one.
NOT_AT_SOURCE = {("CRA", c) for c in ("1SA 4", "1KI 9", "1KI 12", "2KI 10", "2KI 14", "2KI 22", "JOB 15")}
have_text = {v: {r.split(":")[0] for r in shelf.get(v, {})} for v in REQUIRED}


bad = 0
for name, (book, ch, slug, title, _) in F.CHAPTERS.items():
    src = open(os.path.join(ROOT, "source/fr", name + ".html"), encoding="utf-8").read()
    n = 0
    for _, qs in F.quotes(src, book, ch):
        for v, ref, t in qs:
            n += 1
            have = shelf[v].get(ref)
            # A quotation may open mid-sentence, so its first letter may differ in case; nothing else may.
            q = norm(t)
            if have is None or not any(x + q[1:] in norm(have) for x in (q[0].lower(), q[0].upper())):
                bad += 1
                print(f"QUOTE {v} {ref}: {t!r}\n      has {have!r}")
    e = re.search(rf'id="chapter-{slug}">(.*?)</div><!-- /chapter-{slug} -->', en, re.S).group(1)
    built = open(os.path.join(ROOT, name + ".fr.html"), encoding="utf-8").read()
    for t in re.findall(r'title="([^"]*<[^"]*)"', built):
        bad += 1
        print(f"TITLE {name}: a tag inside a title attribute: {t[:80]!r}")
    for what, pat in (("anchors", r'id="([vn][\d-]+)"'), ("Hebrew/Greek", r'<div class="(?:heb|grk)">(.*?)</div>'),
                      ("note links", r'class="notelink" href="([^"]+)"'), ("words of Jesus", r'<span class="(rl)">')):
        a, b = re.findall(pat, e, re.S), re.findall(pat, built, re.S)
        if 'class="note"' not in src:          # notes still to come: the verses keep their anchors, with no note links
            if what == "anchors":
                a = [x for x in a if x.startswith("v")]
            if what == "note links":
                a = []
        if a != b:
            bad += 1
            print(f"PARITY {name} {what}: English {len(a)}, French {len(b)}", sorted(set(a) ^ set(b))[:5])
        else:
            print(f"{name}: {what} match ({len(a)})")
    vs = re.findall(r'<div class="vrs" id="v(?:\d+-)?(\d+)">.*?<div class="fra">(.*?)</div>', src, re.S)
    counts = {v: sum(f"{book} {ch}:{num}" in shelf.get(v, {}) for num, _ in vs) for v in REQUIRED}
    print(f"{name}: verses compared, of {len(vs)}: " + ", ".join(f"{v} {c}" for v, c in counts.items()))
    for v in REQUIRED:
        if (v, f"{book} {ch}") not in NOT_AT_SOURCE and (f"{book} {ch}" not in have_text[v] or not counts[v]):
            bad += 1
            print(f"NOTEXT {name}: {v} has no text for {book} {ch}; add it with tools/fr_shelf_add.py {book} {ch}")
    same = []
    for num, t in vs:
        w = words(re.sub(r"<a class=\"notelink.*", "", re.sub(r"\{(\w+)\}", lambda m: F.ENTRY[m[1]][0], t)))
        hits = [v for v in shelf if words(shelf[v].get(f"{book} {ch}:{num}", "")) == w]
        if hits:
            same.append(f"v{num} = {','.join(hits)}")
    print(f"{name}: {n} quotations checked; {len(same)} of {len(vs)} verses identical to a French Bible: {'; '.join(same) or 'none'}")
print("FAILED" if bad else "ALL OK", bad)
sys.exit(bool(bad))
