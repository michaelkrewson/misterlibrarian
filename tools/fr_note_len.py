#!/usr/bin/env python3
"""French to English length, note by note, then the total: python3 tools/fr_note_len.py james-1
The last figure in the list is the closing block. Keep the total at 0.90 or more and no note under 0.85.
Run from the repo root."""
import re,sys,html
def notes(f):
    s=open(f).read()
    parts=re.split(r'(?=<div class="note" id=|<div class="info-block")',s)[1:]
    out=[]
    for p in parts:
        p=re.split(r'</div><!--|<div class="chapnav|<footer|\n  </div>\n',p)[0]
        p=re.sub(r'<div class="nhead">.*?</div>','',p,flags=re.S)
        out.append(len(html.unescape(re.sub(r'<[^>]+>|\[\[\w+ \d+\||\]\]',' ',p)).split()))
    return out
for stem in sys.argv[1:]:
    e=notes(stem+'.html'); f=notes('source/fr/'+stem+'.html')
    print(stem,len(e),len(f),[round(y/x,2) for x,y in zip(e,f)],round(sum(f)/sum(e),2))
