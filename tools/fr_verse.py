#!/usr/bin/env python3
"""Print our French wording of single verses, to check a cross-reference: python3 tools/fr_verse.py romans-16:7 john-1:1
Run from the repo root."""
import re,sys,html
for a in sys.argv[1:]:
    st,v=a.split(':'); ch=st.rsplit('-',1)[1]
    try: s=open('source/fr/%s.html'%st).read()
    except OSError: print(a,'NOFILE'); continue
    m=re.search(r'id="v(?:%s-)?%s".*?<div class="fra">(.*?)</div>'%(ch,v),s,re.S)
    print(a,html.unescape(re.sub(r'<a class="notelink".*?</a>|<[^>]+>','',m.group(1))).strip() if m else 'NOVERSE')
