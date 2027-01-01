#!/usr/bin/env python3
"""Print a built English page's note ids and note text: python3 tools/fr_note_en.py james-1.html
Run from the repo root."""
import re,sys,html
def txt(s): return html.unescape(re.sub(r'<[^>]+>','',s)).strip()
s=open(sys.argv[1]).read()
ids=re.findall(r'class="note" id="([^"]*)"',s)
print(ids)
a=s.find('class="note" id="%s"'%ids[0])
body=s[a-5:]
end=re.search(r'</div><!--|<div class="chapnav|<footer',body)
body=body[:end.start()] if end else body[:60000]
for line in body.split('\n'):
    t=txt(line)
    if t: print(t)
