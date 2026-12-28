#!/usr/bin/env python3
"""Point French pages' "(en anglais)" links at the French page, where it now exists.

    python3 tools/fr_links.py                 # dry run: list what would change
    python3 tools/fr_links.py --write         # edit source/fr/, then run build_fr.py
    python3 tools/fr_links.py acts-1 mark-10  # only these pages
    python3 tools/fr_links.py --nt            # Genesis 1 and the New Testament pages

A link changes only when the French page exists and, if it has a #anchor, that anchor
exists on it. A link whose words or lead-in speak of a note stays on the English page
when the French page has no notes yet.
"""
import collections
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINK = r'<a href="(?!https?:)([0-9a-z-]+)\.html(#[\w-]+)?">((?:(?!</a>).)*?)</a>'
MARK = r'(?:\s|&nbsp;)*\(en anglais\)'
# one link, or a run such as 6:9–10, followed by a single mark
RUN = re.compile(rf'{LINK}(?:(?:&ndash;|–|-){LINK})*{MARK}', re.S)
ONE = re.compile(LINK, re.S)

cache = {}


def french(page):
    """(ids on the French page, whether it has notes), or None if there is no French page."""
    if page not in cache:
        path = os.path.join(ROOT, page + ".fr.html")
        if os.path.exists(path):
            html = open(path, encoding="utf-8").read()
            cache[page] = set(re.findall(r'\bid="([^"]+)"', html)), 'class="note"' in html
        else:
            cache[page] = None
    return cache[page]


def usable(link, lead):
    page, anchor, words = link[1], (link[2] or "")[1:], link[3]
    target = french(page)
    if not target:
        return False
    ids, has_notes = target
    if anchor and anchor not in ids:
        return False
    return has_notes or not re.search(r"\bnotes?\b", lead + " " + words, re.I)


def convert(src, changes):
    def run(m):
        links = list(ONE.finditer(m[0]))
        # the words of the same sentence that come before the link
        lead = re.split(r"[.!?](?:\s|$)", re.sub(r"<[^>]*>", "", src[max(0, m.start() - 600):m.start()]))[-1]
        if not all(usable(x, lead) for x in links):
            return m[0]
        out = re.sub(MARK + r"\Z", "", m[0])
        for x in links:
            old, new = f'href="{x[1]}.html{x[2] or ""}"', f'href="{x[1]}.fr.html{x[2] or ""}"'
            out = out.replace(old, new)
            changes.append(f'{x[1]}.html{x[2] or ""}')
        return out

    return RUN.sub(run, src)


def nt_stems():
    sys.path.insert(0, ROOT)
    import build as B

    books = {slug for name, slug in ((n, n.lower().replace(" ", "-")) for n, _ in B.BOOKS_NT)}
    return lambda stem: stem == "genesis-1" or stem.rsplit("-", 1)[0] in books


def main():
    args = sys.argv[1:]
    write = "--write" in args
    wanted = [a for a in args if not a.startswith("--")]
    keep = nt_stems() if "--nt" in args else (lambda stem: True)
    total, pages = 0, collections.Counter()
    for path in sorted(glob.glob(os.path.join(ROOT, "source/fr/*.html"))):
        stem = os.path.basename(path)[:-5]
        if (wanted and stem not in wanted) or not keep(stem):
            continue
        src = open(path, encoding="utf-8").read()
        changes = []
        new = convert(src, changes)
        if changes:
            total += len(changes)
            pages[stem] = len(changes)
            print(f"{stem}: {len(changes)}  {', '.join(changes)}")
            if write:
                open(path, "w", encoding="utf-8").write(new)
    print(f"{total} links on {len(pages)} pages {'changed' if write else 'would change (dry run)'}")


main()
