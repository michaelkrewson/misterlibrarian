"""Verse lists by dictionary form (lemma), from the Open Scriptures Hebrew Bible (morphhb, CC BY 4.0).
hits({'5315'}) -> (H, forms, unmatched): H is [(book, ch, v, text)] in Mechon Mamre order and numbering (from bible_voc.json),
so vmap.render(H) links them to mistertranslation.com. Lemma keys are Strong's numbers; '2763a' picks one homograph only.
usage: python3 -I lemma.py NUM [NUM...]   -> counts and the commonest written forms
"""
import collections, json, os, re, sys, xml.etree.ElementTree as ET
C = os.path.expanduser("~/.cache/micwyn_entries")
BOOKS = dict(zip("Gen Exod Lev Num Deut Josh Judg 1Sam 2Sam 1Kgs 2Kgs Isa Jer Ezek Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal 1Chr 2Chr Ps Job Prov Ruth Song Eccl Lam Esth Dan Ezra Neh".split(),
                 ["Genesis", "Exodus", "Leviticus", "Numbers", "Deuteronomy", "Joshua", "Judges", "1 Samuel", "2 Samuel", "1 Kings", "2 Kings",
                  "Isaiah", "Jeremiah", "Ezekiel", "Hosea", "Joel", "Amos", "Obadiah", "Jonah", "Micah", "Nahum", "Habakkuk", "Zephaniah", "Haggai",
                  "Zechariah", "Malachi", "1 Chronicles", "2 Chronicles", "Psalms", "Job", "Proverbs", "Ruth", "Song of Solomon",
                  "Ecclesiastes", "Lamentations", "Esther", "Daniel", "Ezra", "Nehemiah"]))
NS = "{http://www.bibletechnologies.net/2003/OSIS/namespace}"


def cons(s):
    s = re.sub(r"\{[^}]*\}|\([^)]*\)|<[^>]+>", "", s)
    return re.sub(r"[^א-ת]", "", s)


D = json.load(open(C + "/bible_voc.json"))
TEXT = {(b, c, v): (i, t) for i, (b, c, v, t) in enumerate(D)}


def scan(keys):
    for code, book in BOOKS.items():
        for verse in ET.parse(f"{C}/oshb/{code}.xml").getroot().iter(NS + "verse"):
            found = []
            for w in verse.iter(NS + "w"):          # includes the read (qere) words inside notes
                for part in w.get("lemma", "").split("/"):
                    m = re.match(r"(\d+)(?: ([a-z]))?", part.strip())
                    if m and (m.group(1) in keys or m.group(1) + (m.group(2) or "") in keys):
                        found.append("".join(w.itertext()))
            if found:
                _, c, v = verse.get("osisID").split(".")
                words = "".join(cons("".join(w.itertext())) for w in verse.findall(NS + "w"))
                yield book, int(c), int(v), words, found


def place(b, c, v, words):
    """The same verse in the Mechon text: same number first, then the neighbours (the Ten Commandments are numbered differently)."""
    import difflib
    best = (0, None)
    for dc in (0, -1, 1):
        for dv in (0, -1, 1, -2, 2, -3, 3, -4, 4):
            hit = TEXT.get((b, c + dc, v + dv))
            if not hit:
                continue
            r = difflib.SequenceMatcher(None, words, cons(hit[1]), autojunk=False).ratio()
            if r > best[0]:
                best = (r, (b, c + dc, v + dv))
            if r > 0.9:
                return best
    return best


def hits(keys):
    out, forms, weak, seen = [], collections.Counter(), [], set()
    for b, c, v, words, found in scan(set(keys)):
        for f in found:
            forms[re.sub(r"[֑-ֽ֯/]", "", f)] += 1
        r, k = place(b, c, v, words)
        if r < 0.6 or k is None:
            weak.append(f"{b} {c}:{v} ({r:.2f})")
            continue
        if k not in seen:
            seen.add(k)
            out.append((TEXT[k][0], (k[0], k[1], k[2], TEXT[k][1])))
    return [x for _, x in sorted(out)], forms, weak


if __name__ == "__main__":
    H, forms, weak = hits(sys.argv[1:])
    print("verses", len(H), "unplaced", len(weak), weak[:10])
    print(forms.most_common(14))
