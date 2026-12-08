# -*- coding: utf-8 -*-
"""After tools/ustedes_convert.py has rewritten a book's verse lines (working tree vs HEAD), find the
places OUTSIDE those verse lines that quote the OLD wording, so the quotes can follow the verse.

    python3 tools/ustedes_quotes.py list [--book numbers]     # show candidates; applies nothing
    python3 tools/ustedes_quotes.py apply [--book numbers]    # apply the ones that are not shelf quotations

Shelf quotations (RV 1909, RV60, TNM, NVI print what they print) are never changed: a match is skipped when
the nearest version tag before it (within the same paragraph) is a Spanish-shelf tag.
"""
import difflib
import glob
import html
import re
import subprocess
import sys

ESP = re.compile(r'<div class="esp">(.*?)<a class="notelink"', re.S)
SHELF = re.compile(r'class="tag t-(?:rv|rv60|tnm|nvi|lbla|dhh|rvr1995)\b')
ANYTAG = re.compile(r'<span class="tag t-[a-z0-9]+">')


def unesc(s):
    return re.sub(r"&([aeiouAEIOUnN])(acute|tilde|uml);", lambda m: html.unescape(m.group(0)), s)


ACC = {"á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u", "ñ": "n", "ü": "u", "Á": "A", "É": "E", "Í": "I", "Ó": "O", "Ú": "U", "Ñ": "N"}
ENTN = {"a": "acute", "e": "acute", "i": "acute", "o": "acute", "u": "acute"}


def _rx(phrase):
    """regex for a phrase that also matches its accented letters written as &aacute; &ntilde; ..."""
    out = []
    for ch in phrase:
        if ch in ACC:
            base = ACC[ch]
            ent = "&%s%s;" % (base if ch.islower() else base.lower(), "tilde" if base in "nN" else ("uml" if ch in "üÜ" else "acute"))
            if ch.isupper():
                ent = "&%s%s;" % (base, "tilde" if base == "N" else "acute")
            out.append("(?:%s|%s)" % (re.escape(ch), re.escape(ent)))
        elif ch == " ":
            out.append(r"\s+")
        else:
            out.append(re.escape(ch))
    return "".join(out)


def phrases(ctx=2):
    files = subprocess.run(["git", "diff", "--name-only"], capture_output=True, text=True).stdout.split()
    out = set()
    for f in files:
        if not f.startswith("source/es/"):
            continue
        old = subprocess.run(["git", "show", "HEAD:" + f], capture_output=True, text=True).stdout
        new = open(f, encoding="utf-8").read()
        for a, b in zip(ESP.findall(old), ESP.findall(new)):
            if a == b:
                continue
            A = re.sub(r"<[^>]+>", "", unesc(a)).split()
            B = re.sub(r"<[^>]+>", "", unesc(b)).split()
            sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
            ops = [o for o in sm.get_opcodes() if o[0] != "equal"]
            # merge hunks that sit within `ctx` words of each other so a quote spanning two changes matches as one
            merged = []
            for tag, i1, i2, j1, j2 in ops:
                if merged and i1 - merged[-1][1] <= ctx * 2:
                    merged[-1][1] = i2
                    merged[-1][3] = j2
                else:
                    merged.append([i1, i2, j1, j2])
            for i1, i2, j1, j2 in merged:
                lo, hi = max(0, i1 - ctx), min(len(A), i2 + ctx)
                nlo = lo + (j1 - i1)
                nhi = hi + (j2 - i2)
                o = " ".join(A[lo:hi])
                n = " ".join(B[max(0, j1 - (i1 - lo)):j2 + (hi - i2)])
                if o != n and len(o.split()) >= 2:
                    out.add((o.strip("«»“”\".,;:¡!¿?()"), n.strip("«»“”\".,;:¡!¿?()"), f.split("/")[-1][:-5]))
    return out


def targets(book):
    fs = [f for f in glob.glob("source/es/*.html")] + ["library_data.py", "build.py"]
    return fs


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "list"
    ph = phrases()
    hits = []
    for f in targets(None):
        t = open(f, encoding="utf-8").read()
        # blank out the verse lines so we only look at notes/library/etc.
        masked = ESP.sub(lambda m: "\0" * len(m.group(0)), t)
        for o, n, src in ph:
            for m in re.finditer(_rx(o), masked):
                pre = masked[max(0, m.start() - 400):m.start()]
                # shelf attribution: last version tag in this paragraph before the match
                para = pre.rsplit("</p>", 1)[-1].rsplit("<p", 1)[-1]
                tags = list(ANYTAG.finditer(para))
                shelf = bool(tags) and bool(SHELF.search(tags[-1].group(0))) and (len(para) - tags[-1].end()) < 260
                hits.append((f, m.start(), m.end(), o, n, src, shelf))
    seen = set()
    applied = {}
    for f, s, e, o, n, src, shelf in sorted(hits):
        key = (f, s)
        if key in seen:
            continue
        seen.add(key)
        t = open(f, encoding="utf-8").read()
        print("%s %s%s | %s  ->  %s" % ("SKIP(shelf)" if shelf else "APPLY", f.split("/")[-1], "", o[:70], n[:70]))
        if cmd == "apply" and not shelf:
            applied.setdefault(f, []).append((s, e, n))
    if cmd == "apply":
        for f, lst in applied.items():
            t = open(f, encoding="utf-8").read()
            for s, e, n in sorted(lst, reverse=True):
                t = t[:s] + n + t[e:]
            open(f, "w", encoding="utf-8").write(t)
        print("applied in", len(applied), "file(s)")


if __name__ == "__main__":
    main()
