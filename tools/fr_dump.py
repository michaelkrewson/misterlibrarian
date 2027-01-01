#!/usr/bin/env python3
"""Our French verses beside Segond, Darby and TMN 1995 from the private shelf: python3 tools/fr_dump.py james JAS 1
Run from the repo root."""
import os,re,sys,json,html
stem,code,ch=sys.argv[1],sys.argv[2],int(sys.argv[3])
sh=json.load(open(os.path.expanduser('~/projects/misterlibrarian/source/shelf/fr/fr_shelf.json')))
s=open('source/fr/%s-%d.html'%(stem,ch)).read()
v=re.findall(r'id="v(?:\d+-)?(\d+)".*?<div class="fra">(.*?)</div>',s,re.S)
for n,t in v:
    print(n,html.unescape(re.sub(r'<a class="notelink".*?</a>|<[^>]+>','',t)).strip())
    for k,l in (('LSG','S'),('DBY','D'),('TMN95','M')):
        print('  ',l,sh.get(k,{}).get('%s %d:%s'%(code,ch,n),'-'))
