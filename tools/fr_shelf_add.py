#!/usr/bin/env python3
"""Add whole chapters of the public-domain French Bibles (and CRA) to the private shelf that check_fr.py reads:
  python3 tools/fr_shelf_add.py GEN 2 3        book codes are build_fr.USFM's: GEN, PSA, MAT, JHN ...
The shelf is never committed. Safe to run from two sessions at once."""
import fcntl, json, os, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import build_fr as F

SHELF = os.path.expanduser("~/projects/misterlibrarian/source/shelf/fr/fr_shelf.json")
code = sys.argv[1]
number = list(F.USFM.values()).index(code) + 1


def get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "curl/8"}), timeout=60))


new = {}
for c in map(int, sys.argv[2:]):
    for key, tr in {"LSG": "fra_lsg", "DBY": "fra_jnd", "OST": "fra_ost", "CRA": "fra_ncl"}.items():
        for x in get(f"https://bible.helloao.org/api/{tr}/{code}/{c}.json")["chapter"]["content"]:
            if x["type"] == "verse":
                parts = [y if isinstance(y, str) else y.get("text", "") for y in x["content"] if isinstance(y, str) or "text" in y]
                new.setdefault(key, {})[f"{code} {c}:{x['number']}"] = " ".join(" ".join(parts).split())
    for v in get(f"https://api.getbible.net/v2/martin/{number}/{c}.json")["verses"]:
        new.setdefault("MAR", {})[f"{code} {c}:{v['verse']}"] = " ".join(v["text"].split())
    print(code, c, {k: sum(r.startswith(f"{code} {c}:") for r in d) for k, d in new.items()})
with open(SHELF + ".lock", "w") as lock:
    fcntl.flock(lock, fcntl.LOCK_EX)
    shelf = json.load(open(SHELF, encoding="utf-8"))
    for key, verses in new.items():
        shelf.setdefault(key, {}).update(verses)
    with open(SHELF + ".tmp", "w", encoding="utf-8") as fh:
        json.dump(shelf, fh, ensure_ascii=False, indent=0)
    os.replace(SHELF + ".tmp", SHELF)
