import json,re,html,sys,urllib.request,urllib.parse
def strip(x): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x)))
def walk(s,out):
    if isinstance(s,dict):
        if s.get('morphology'): out.append('['+str(s['morphology'])+']')
        if s.get('definition'): out.append((str(s.get('number',''))+' ' if s.get('number') else '')+strip(str(s['definition'])))
        for k in ('senses','content'):
            if k in s: walk(s[k],out)
    elif isinstance(s,list):
        for y in s: walk(y,out)
for name,word in [a.split(':') for a in sys.argv[1:]]:
    d=json.load(urllib.request.urlopen(urllib.request.Request("https://www.sefaria.org/api/words/"+urllib.parse.quote(word),headers={"User-Agent":"curl/8"}),timeout=60))
    for e in d:
        lx=e.get('parent_lexicon',''); key={'BDB Dictionary':'bdb','Klein Dictionary':'klein','Jastrow Dictionary':'jastrow','BDB Augmented Strong':'strong'}.get(lx)
        if not key or key=='strong': continue
        o=[]; walk(e.get('content',{}),o)
        for k in ('language_reference','notes','derivatives','plural_form'):
            if e.get(k): o.append(k+': '+strip(str(e[k])))
        open(f"{key}_{name}.txt","a").write(e.get('headword','')+' '+' | '.join(o)+'\n')
    print(name,{k:len(open(f"{k}_{name}.txt").read()) for k in ('bdb','klein','jastrow') if __import__('os').path.exists(f"{k}_{name}.txt")})
