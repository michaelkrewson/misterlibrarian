#!/usr/bin/env python3
"""Print Mister Translation's own English for verses, to quote in an entry (never quote from memory or another Bible).

usage: verses.py <book-slug> <ch:v[-v2]> ...      e.g.  verses.py genesis 25:23 27:30-41
Reads the built chapter pages in this repo (Hebrew numbering). A verse prints MISSING if MT has not translated it:
do not quote it, and do not link it. New Testament verses print the Greek then the English; take the English after it.
"""
import html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def clean(s):
    s = re.sub(r'<span class="vnum">.*?</span>', '', s, flags=re.S)
    s = re.sub(r'<(sup|button)[^>]*>.*?</\1>', '', s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s); s = html.unescape(s); return re.sub(r'\s+', ' ', s).strip()
if len(sys.argv) < 3: sys.exit(__doc__)
book = sys.argv[1]
for ref in sys.argv[2:]:
    ch, vv = ref.split(':'); a, _, b = vv.partition('-'); b = b or a
    t = open(os.path.join(ROOT, f'{book}-{ch}.html'), encoding='utf-8').read()
    for v in range(int(a), int(b) + 1):
        m = re.search(rf'<div class="vrs" id="v{ch}-{v}">(.*?)(?=<div class="vrs" id=|<div class="(?:notes|chapter-notes)|</main>)', t, re.S)
        print(f'{book} {ch}:{v}', clean(m.group(1))[:700] if m else 'MISSING')
