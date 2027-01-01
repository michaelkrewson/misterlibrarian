#!/usr/bin/env python3
"""Check links to French pages and verse anchors: python3 tools/fr_anchors.py source/fr/james-1.html
Run from the repo root."""
import re,sys,glob
bad=[]
for f in sys.argv[1:]:
    s=open(f).read()
    for t,v in re.findall(r'href="([a-z0-9-]*?)(?:\.fr\.html)?#(v[0-9-]+)"',s):
        g='source/fr/%s.html'%t if t else f
        try: d=open(g).read()
        except OSError: bad.append((f,t,v,'nofile')); continue
        if 'id="%s"'%v not in d: bad.append((f,t,v))
    for t in set(re.findall(r'href="([a-z0-9-]+)\.fr\.html',s)):
        if not glob.glob('source/fr/%s.html'%t): bad.append((f,t,'nofile'))
print('anchors bad:',bad)
