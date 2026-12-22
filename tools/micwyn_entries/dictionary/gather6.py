"""Gather the sources for each word of batch d3 into w_<slug>.txt: MT's own entry, BDB, Klein, Jastrow (Sefaria API)."""
import html, json, re, sys, time, urllib.parse, urllib.request

sys.path.insert(0, "/Users/michaelkrewson/projects/misterlibrarian/.claude/worktrees/dict-batch-6")
import library_data as L

D = {e[0]: e for e in L.DICTIONARY}
WORDS = {'kanaf': ['כנף'], 'shaddai': ['שדי'], 'niddah': ['נדה'], 'naar': ['נער'], 'shachat': ['שחת'], 'shamar': ['שמר'], 'qalal': ['קלל', 'קללה'], 'evyon': ['אביון'], 'kinnor': ['כנור'], 'pala': ['פלא'], 'chasid': ['חסיד'], 'chanan': ['חנן'], 'bor': ['בור'], 'kisse': ['כסא'], 'gibbor': ['גבור'], 'tannin': ['תנין'], 'naqam': ['נקם'], 'qesem': ['קסם'], 'tohu': ['תהו']}


def strip(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).strip()


def walk(s, out):
    if isinstance(s, dict):
        if s.get("morphology"):
            out.append("[" + str(s["morphology"]) + "]")
        if s.get("definition"):
            out.append((str(s.get("number", "")) + " " if s.get("number") else "") + strip(str(s["definition"])))
        for k in ("senses", "content"):
            if k in s:
                walk(s[k], out)
    elif isinstance(s, list):
        for y in s:
            walk(y, out)


def fetch(word):
    for _ in range(3):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(
                "https://www.sefaria.org/api/words/" + urllib.parse.quote(word), headers={"User-Agent": "curl/8"}), timeout=60))
        except Exception:
            time.sleep(3)
    return []


for slug, heads in WORDS.items():
    out = []
    e = D[slug]
    out.append("== MT ENTRY " + " | ".join(str(x) for x in e)[:3500])
    seen = set()
    for w in heads:
        for ent in fetch(w):
            lx = ent.get("parent_lexicon", "")
            key = {"BDB Dictionary": "BDB", "Klein Dictionary": "KLEIN", "Jastrow Dictionary": "JASTROW"}.get(lx)
            if not key or (key, ent.get("rid")) in seen:
                continue
            seen.add((key, ent.get("rid")))
            o = []
            walk(ent.get("content", {}), o)
            for k in ("language_reference", "notes", "derivatives"):
                if ent.get(k):
                    o.append(k + ": " + strip(str(ent[k])))
            meta = f"strong={ent.get('strong_numbers')} occ={ent.get('occurrences')}" if key == "BDB" else ""
            out.append(f"== {key} {ent.get('headword')} {meta}\n" + " | ".join(o)[:12000])
    open(f"w_{slug}.txt", "w", encoding="utf-8").write("\n".join(out))
    print(slug, sum(len(x) for x in out))
