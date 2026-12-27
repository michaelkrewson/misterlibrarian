#!/usr/bin/env python3
"""Add whole chapters of the public-domain French Bibles (and CRA) to the private shelf that check_fr.py reads:
  python3 tools/fr_shelf_add.py GEN 2 3        book codes are build_fr.USFM's: GEN, PSA, MAT, JHN ...
The shelf is never committed. Safe to run from two sessions at once."""
import fcntl, html, json, os, re, sys, urllib.error, urllib.request, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import build_fr as F

SHELF = os.path.expanduser("~/projects/misterlibrarian/source/shelf/fr/fr_shelf.json")
code = sys.argv[1]
number = list(F.USFM.values()).index(code) + 1
# --tmn-only: fill just the two New World Translations from the downloaded editions (no network).
tmn_only = "--tmn-only" in sys.argv
chapters = [int(a) for a in sys.argv[2:] if a != "--tmn-only"]
# The editions' own book titles where they differ from build_fr.FR_BOOK (2018, then 1995).
TITLES = {"Psalms": ["Psaume"], "Isaiah": ["Isaïe"], "Song of Solomon": ["Chant de Salomon"], "Ezra": ["Ezra"],
          "Nehemiah": ["Nehémia"], "Ezekiel": ["Ézékiel"], "Hosea": ["Hoshéa"], "Joel": ["Yoël"], "Obadiah": ["Obadia"],
          "Jonah": ["Yona"], "Micah": ["Mika"], "Nahum": ["Nahoum"], "Habakkuk": ["Habaqouq"], "Zephaniah": ["Tsephania"],
          "Haggai": ["Haggaï"], "Zechariah": ["Zekaria"], "Malachi": ["Malaki"], "Revelation": ["Révélation"]}
ONE_CHAPTER = {"OBA", "PHM", "2JN", "3JN", "JUD"}


def get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "curl/8"}), timeout=60))


new = {}
for c in [] if tmn_only else chapters:
    for key, tr in {"LSG": "fra_lsg", "DBY": "fra_jnd", "OST": "fra_ost", "CRA": "fra_ncl"}.items():
        try:
            content = get(f"https://bible.helloao.org/api/{tr}/{code}/{c}.json")["chapter"]["content"]
        except urllib.error.HTTPError as e:
            if e.code != 404:
                raise
            print(f"WARNING: {key} has no {code} {c} at the source; not compared")
            continue
        for x in content:
            if x["type"] == "verse":
                parts = [y if isinstance(y, str) else y.get("text", "") for y in x["content"] if isinstance(y, str) or "text" in y]
                new.setdefault(key, {})[f"{code} {c}:{x['number']}"] = " ".join(" ".join(parts).split())
    for v in get(f"https://api.getbible.net/v2/martin/{number}/{c}.json")["verses"]:
        new.setdefault("MAR", {})[f"{code} {c}:{v['verse']}"] = " ".join(v["text"].split())
    print(code, c, {k: sum(r.startswith(f"{code} {c}:") for r in d) for k, d in new.items()})

# The two French New World Translations, from the downloaded editions beside the shelf, where they are on hand.
names = [n for book, b in F.USFM.items() if b == code for n in [F.FR_BOOK[book]] + TITLES.get(book, [])]
want = {f"{n} {c}": c for n in names for c in chapters}
if code in ONE_CHAPTER:  # their pages are titled with the book name alone
    want.update({n: 1 for n in names})
for key, rel in {"TMN95": "dl/b/bi12_F.epub", "TMN18": "dl/a/nwt_F.epub"}.items():
    path = os.path.join(os.path.dirname(SHELF), rel)
    if not os.path.exists(path):
        continue
    z = zipfile.ZipFile(path)
    for n in z.namelist():
        if not n.endswith(".xhtml") or "bibleversenav" in n:
            continue
        s = z.read(n).decode("utf-8", "replace")
        t = re.search(r"<title>([^<]*)", s)
        c = want.get(html.unescape(t.group(1)) if t else "")
        if c is None:
            continue
        x = re.sub(r'<a epub:type="noteref".*?</a>', "", s[s.find("<body"):], flags=re.S)
        x = re.sub(r"<sup>\s*(?:<[^>]+>\s*)*(\d+)\s*(?:<[^>]+>\s*)*</sup>", r" ⟨\1⟩ ", x, flags=re.S)
        x = " ".join(html.unescape(re.sub("<[^>]+>", "", x)).split()).replace("\u2060", "").replace("\u200b", "")
        parts = re.split(r"⟨(\d+)⟩", x.split("^ ")[0])
        new.setdefault(key, {})[f"{code} {c}:1"] = re.sub(rf"^.*?\b{c} : 1 - \d+ {c} ", "", parts[0]).strip()
        for i in range(1, len(parts) - 1, 2):
            new[key][f"{code} {c}:{parts[i]}"] = parts[i + 1].strip()

for key in ("TMN95", "TMN18"):
    for c in chapters:
        got = sum(r.startswith(f"{code} {c}:") for r in new.get(key, {}))
        if got < 2:
            print(f"WARNING: {key} gave {got} verses for {code} {c}; not compared")

with open(SHELF + ".lock", "w") as lock:
    fcntl.flock(lock, fcntl.LOCK_EX)
    shelf = json.load(open(SHELF, encoding="utf-8"))
    for key, verses in new.items():
        shelf.setdefault(key, {}).update(verses)
    with open(SHELF + ".tmp", "w", encoding="utf-8") as fh:
        json.dump(shelf, fh, ensure_ascii=False, indent=0)
    os.replace(SHELF + ".tmp", SHELF)
