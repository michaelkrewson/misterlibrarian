#!/usr/bin/env python3
"""Fail loudly if the Micwyn side panel has been rolled back (2026-12-06).

Twice in one day a stale-branch merge silently put the OLD ref-panel.js back on main
(Nahum 9f68f7beda, Proverbs 14 12dff013f0); the site then served a panel with no tracking and
no Discuss button, and nothing complained. This check pins what must survive:
  1. ref-panel.js still carries the GoatCounter events, the short card and its button to Micwyn;
  2. build.py still tags English chapter pages with the script;
  3. every built English chapter page references ref-panel.js (the page is the thing visitors get).
Run by build.py and by .github/workflows/ref-panel-guard.yml on every push and pull request.
Exit 1 on any failure; prints what is missing.
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARKERS = ["refpanel/", "function shortCard", "Read the full entry, ask or comment", "shown-micwyn", "to-micwyn", "short-entry", "shown-own-first"]


def problems():
    out = []
    js = open(os.path.join(ROOT, "ref-panel.js"), encoding="utf-8").read()
    out += [f"ref-panel.js lost {m!r} (old copy restored by a stale merge?)" for m in MARKERS if m not in js]
    build = open(os.path.join(ROOT, "build.py"), encoding="utf-8").read()
    if "_refpanel_tag(url, body, lang)" not in build:
        out.append("build.py no longer calls _refpanel_tag(url, body, lang): chapter pages would lose the panel")
    missing = []
    for f in glob.glob(os.path.join(ROOT, "*.html")):
        if f.endswith(".es.html"):
            continue
        t = open(f, encoding="utf-8").read()
        if '<article class="chapter' in t and not re.search(r'<script src="ref-panel\.js\?v=[0-9a-f]+2?" defer></script>', t):
            missing.append(os.path.basename(f))
    if missing:
        out.append(f"{len(missing)} English chapter page(s) lack the ref-panel.js tag, e.g. {', '.join(sorted(missing)[:5])}")
    return out


if __name__ == "__main__":
    p = problems()
    for line in p:
        print("REF-PANEL CHECK FAILED:", line)
    sys.exit(1 if p else 0)
