"""Builder for lemma-listed dictionary entries (batch d2 on). Homograph keys matter: '5387a' is chief, '5387b' is vapour."""
import re
from dhead import *
import lemma, vmap

OSHB = 'Open Scriptures Hebrew Bible (the Westminster Leningrad Codex with each word tagged by dictionary form, CC BY 4.0): https://github.com/openscriptures/morphhb'

def every(word_md, keys, stands, extra=''):
    H, _, weak = lemma.hits(keys)
    assert H and not [w for w in weak if float(w.split('(')[1][:-1]) < 0.8], weak
    md, linked, un = vmap.render(H)
    places = {(b,) + (lambda m: (m[0], m[1]) if m else (c, str(v)))(vmap.locate(b, c, v, t)) for b, c, v, t in H}
    shown = sum(int(x) for x in re.findall(r'\*\* \((\d+)\):', md))
    assert shown == len(places) and len(H) - shown <= 3, (len(H), len(places), shown)
    if shown < len(H):
        extra += 'Where one verse of the translation holds two Hebrew verses, it is listed once. '
    assert not [u for u in un if vmap.page(u.rsplit(' ', 1)[0], int(u.rsplit(' ', 1)[1].split(':')[0]))], un
    intro = (f"\n## Every verse\n\n{word_md} {stands} {len(H):,} verses of the Hebrew Bible. {extra}"
             "The list follows the Open Scriptures Hebrew Bible, which tags every word of the Hebrew text with its dictionary form.«oshb» "
             "A linked reference opens that verse on Mister Translation and follows its numbering. A reference without a link is to a chapter not yet translated there, and follows the Hebrew numbering.\n")
    return intro, md, len(H)

def pub(slug, title, sub, body, word, intro, md, cites=None):
    fixed = dict(lex(word), oshb=OSHB, **(cites or {}))
    pubd(slug, title, sub, body, fixed, intro, md)
    n = len(open(slug + '.md').read())
    assert n < 100000, (slug, n)
    assert '## At a glance' in body
