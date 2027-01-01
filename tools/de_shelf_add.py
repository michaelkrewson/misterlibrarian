#!/usr/bin/env python3
"""Add whole chapters of German Bibles to the private shelf that check_de.py reads:
  python3 tools/de_shelf_add.py GEN 1 2        book codes are build_de.USFM's: GEN, PSA, MAT, JHN ...
The shelf lives outside the repository (~/.cache/de-shelf/, or DE_SHELF) and is never committed."""
import fcntl, html, json, os, re, sys, urllib.error, urllib.request, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import build_de as D

DIR = os.environ.get("DE_SHELF") or os.path.expanduser("~/.cache/de-shelf")
SHELF = os.path.join(DIR, "de_shelf.json")
code = sys.argv[1]
number = list(D.USFM.values()).index(code) + 1
chapters = [int(a) for a in sys.argv[2:]]
HELLOAO = {"L1912": "deu_l12", "ELO": "deu_elo", "SCH51": "deu_sch", "TKW": "deu_tkw"}
GETBIBLE = {"L1545": "luther1545", "ELB1905": "elberfelder1905"}
# The New World Translation, from JW's download service (saved in DIR/dl; see urls.txt there).
EPUBS = {"NWUE18": "dl/nwt_X.epub"}


def get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "curl/8"}), timeout=60))


new = {}
for c in chapters:
    for key, tr in HELLOAO.items():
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
    for key, tr in GETBIBLE.items():
        try:
            for v in get(f"https://api.getbible.net/v2/{tr}/{number}/{c}.json")["verses"]:
                new.setdefault(key, {})[f"{code} {c}:{v['verse']}"] = " ".join(v["text"].split())
        except urllib.error.HTTPError as e:
            if e.code != 404:
                raise
            print(f"WARNING: {key} has no {code} {c} at the source; not compared")

# Each chapter page of an edition is titled with the book's name and the chapter number.
TITLES = {"Psalms": ["Psalm"], "Song of Solomon": ["Hohes Lied", "Das Hohe Lied"], "Revelation": ["Offenbarung"]}
book = next(b for b, u in D.USFM.items() if u == code)
names = [D.DE_BOOK[book]] + TITLES.get(book, [])
names += [n.replace(". ", " ") for n in names]
want = {f"{n} {c}": c for n in names for c in chapters}
if code in ("OBA", "PHM", "2JN", "3JN", "JUD"):  # one-chapter books are titled without a number
    want.update({n: 1 for n in names})
for key, rel in EPUBS.items():
    path = os.path.join(DIR, rel)
    if not os.path.exists(path):
        print(f"WARNING: {key}: {rel} is not on hand; not compared")
        continue
    z = zipfile.ZipFile(path)
    for n in z.namelist():
        if not n.endswith(".xhtml") or "bibleversenav" in n:
            continue
        s = z.read(n).decode("utf-8", "replace")
        t = re.search(r"<title>([^<]*)", s)
        c = want.get(" ".join(html.unescape(t.group(1)).split()) if t else "")
        if c is None:
            continue
        x = re.sub(r'<a epub:type="noteref".*?</a>', "", s[s.find("<body"):], flags=re.S)
        x = re.sub(r"<sup>\s*(?:<[^>]+>\s*)*(\d+)\s*(?:<[^>]+>\s*)*</sup>", r" ⟨\1⟩ ", x, flags=re.S)
        x = " ".join(html.unescape(re.sub("<[^>]+>", "", x)).split()).replace("\u2060", "").replace("\u200b", "").replace("\u00ad", "")
        parts = re.split(r"⟨(\d+)⟩", x.split("^ ")[0])
        new.setdefault(key, {})[f"{code} {c}:1"] = re.sub(rf"^.*?\b{c} : 1 - \d+ {c} ", "", parts[0]).strip()
        for i in range(1, len(parts) - 1, 2):
            new[key][f"{code} {c}:{parts[i]}"] = parts[i + 1].strip()

for c in chapters:
    got = {k: sum(r.startswith(f"{code} {c}:") for r in d) for k, d in new.items()}
    print(code, c, got)
    for key in EPUBS:
        if got.get(key, 0) < 2:
            print(f"WARNING: {key} gave {got.get(key, 0)} verses for {code} {c}; not compared")

os.makedirs(DIR, exist_ok=True)
with open(SHELF + ".lock", "w") as lock:
    fcntl.flock(lock, fcntl.LOCK_EX)
    shelf = json.load(open(SHELF, encoding="utf-8")) if os.path.exists(SHELF) else {}
    for key, verses in new.items():
        shelf.setdefault(key, {}).update(verses)
    with open(SHELF + ".tmp", "w", encoding="utf-8") as fh:
        json.dump(shelf, fh, ensure_ascii=False, indent=0)
    os.replace(SHELF + ".tmp", SHELF)
