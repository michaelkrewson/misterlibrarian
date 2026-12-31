#!/usr/bin/env python3
"""A checking aid for whoever writes a chapter's matches: nothing it prints is published.

    python3 worksheet.py 41 --etcbc DIR --macula FILE [--verses 1-10]

DIR holds the ETCBC/dss Text-Fabric features (CC BY-NC: research and checking only; keep it outside this
repository, none of its text or files may be committed). FILE is MACULA Hebrew's macula-hebrew.tsv (CC BY 4.0).
For each verse it lists our Hebrew words (numbered, with a gloss), where the scroll's words sit
(column:line), which ones seem to differ, and the three translations' words. Every difference that gets
published must then be read off the photograph.
"""
import argparse, csv, difflib, os, pickle, re
from common import verses, letters

TR = dict(zip(">BGDHWZXVJKkLMmNnS<PpYyQR#FCT", "אבגדהוזחטיככלממננסעפפצצקרשששת"))


def tf(d, name, keep=None):
    out, cur = {}, 0
    with open(os.path.join(d, name + ".tf"), encoding="utf-8") as f:
        for l in f:
            if l == "\n":
                break
        for l in f:
            l = l.rstrip("\n")
            spec, v = l.split("\t", 1) if "\t" in l else (None, l)
            ns = rng(spec) if spec else [cur + 1]
            cur = ns[-1]
            for n in ns:
                if keep is None or n in keep:
                    out[n] = v
    return out


def rng(s):
    out = []
    for p in s.split(","):
        a, _, b = p.partition("-")
        out.extend(range(int(a), int(b or a) + 1))
    return out


def scroll_words(d):
    cache = os.path.join(d, "isaa.cache")
    if os.path.exists(cache):
        return pickle.load(open(cache, "rb"))
    types = {}
    with open(os.path.join(d, "otype.tf")) as f:
        for l in f:
            m = re.match(r"(\d+)-?(\d*)\t(\w+)", l)
            if m:
                types[m[3]] = (int(m[1]), int(m[2] or m[1]))
    slots, cur, started = {}, types["sign"][1], False
    with open(os.path.join(d, "oslots.tf")) as f:
        for l in f:
            if not started:
                started = l == "\n"
                continue
            l = l.rstrip("\n")
            if "\t" in l:
                n, v = l.split("\t")
                cur = int(n)
            else:
                cur, v = cur + 1, l
            slots[cur] = v
    first = lambda n: int(re.match(r"\d+", slots[n])[0])
    scroll = tf(d, "scroll")
    isa = [n for n in range(types["scroll"][0], types["scroll"][1] + 1) if scroll.get(n) == "1Qisaa"][0]
    mine = rng(slots[isa])
    lo, hi = min(mine), max(mine)
    inside = lambda t: [n for n in range(types[t][0], types[t][1] + 1) if lo <= first(n) <= hi]
    ws, ls, fs = inside("word"), inside("line"), inside("fragment")
    glyph, after = tf(d, "glyphe"), tf(d, "after", set(ws))
    ch, vs = tf(d, "chapter", set(ws)), tf(d, "verse", set(ws))
    line, frag = tf(d, "line", set(ls)), tf(d, "fragment", set(fs))
    rec, unc, cor = tf(d, "rec"), tf(d, "unc"), tf(d, "cor")
    at = {}
    for i, group, feat in ((0, fs, frag), (1, ls, line)):
        for n in group:
            for s in rng(slots[n]):
                at.setdefault(s, [None, None])[i] = feat.get(n)
    out, glue = [], False
    for n in ws:
        sg = rng(slots[n])
        t = "".join(TR.get(c, "") for c in glyph.get(n, ""))
        flag = ("R" if any(s in rec for s in sg) else "") + ("?" if any(s in unc for s in sg) else "") + \
               ("C" if any(s in cor for s in sg) else "")
        if glue and out:
            out[-1]["t"] += t
            out[-1]["flag"] = "".join(sorted(set(out[-1]["flag"] + flag)))
        elif t:
            out.append(dict(ch=ch.get(n), vs=vs.get(n), col=at[sg[0]][0], line=at[sg[0]][1], t=t, flag=flag))
        glue = after.get(n, "") == "" and bool(t)
    pickle.dump(out, open(cache, "wb"))
    return out


def macula(path, chapter):
    got = {}
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            m = re.match(rf"ISA {chapter}:(\d+)!(\d+)", r["ref"])
            if m:
                w = got.setdefault(m[1], {}).setdefault(int(m[2]), ["", []])
                w[0] += r["text"]
                w[1].append(r.get("english") or r.get("gloss") or "")
    return {v: [(letters(w[0]), " ".join(x for x in w[1] if x)) for _, w in sorted(d.items())] for v, d in got.items()}


def plene(a, b):
    """Differ only by vowel letters (the scroll's fuller spelling): a hint, not a verdict."""
    strip = lambda s: s[:1] + re.sub("[ויאה]", "", s[1:])
    return strip(a) == strip(b)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chapter")
    ap.add_argument("--etcbc", required=True)
    ap.add_argument("--macula", required=True)
    ap.add_argument("--verses")
    a = ap.parse_args()
    ours = {k: verses(a.chapter, k) for k in "hesf"}
    sw = scroll_words(a.etcbc)
    gl = macula(a.macula, a.chapter)
    lo, hi = map(int, a.verses.split("-")) if a.verses else (1, 999)
    for v in sorted(ours["h"], key=int):
        if not lo <= int(v) <= hi:
            continue
        h = ours["h"][v]
        s = [w for w in sw if w["ch"] == a.chapter and w["vs"] == v]
        g = gl.get(v, [])
        gm = difflib.SequenceMatcher(None, [letters(x) for x in h], [x[0] for x in g], autojunk=False)
        gloss = {}
        for tag, i1, i2, j1, j2 in gm.get_opcodes():
            for i, j in zip(range(i1, i2), range(j1, j2)):
                gloss[i] = g[j][1]
        print(f"\n== {v}  lines " + " ".join(sorted({f"{w['col']}:{w['line']}" for w in s}, key=lambda t: tuple(map(int, t.split(':'))))))
        print("H " + "  ".join(f"{i}.{x.strip('.,;:')}[{gloss.get(i, '?')}]" for i, x in enumerate(h)))
        sm = difflib.SequenceMatcher(None, [letters(x) for x in h], [letters(w["t"]) for w in s], autojunk=False)
        notes = []
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            flagged = [f"{w['t']}@{w['col']}:{w['line']}({w['flag']})" for w in s[j1:j2] if w["flag"]]
            if tag == "equal":
                notes += [f"  flag {x}" for x in flagged]
                continue
            left = " ".join(f"{i}.{h[i].strip('.,;:')}" for i in range(i1, i2)) or "-"
            right = " ".join(f"{w['t']}@{w['col']}:{w['line']}" + (f"({w['flag']})" if w["flag"] else "") for w in s[j1:j2]) or "-"
            same = i2 - i1 == j2 - j1 and all(plene(letters(h[i1 + n]), letters(s[j1 + n]["t"])) for n in range(i2 - i1))
            notes.append(("  sp   " if same else "  DIFF ") + f"{left}  ->  {right}")
        print("\n".join(notes))
        for k in "esf":
            print(k.upper() + " " + " ".join(f"{i}.{x}" for i, x in enumerate(ours[k][v])))


if __name__ == "__main__":
    main()
