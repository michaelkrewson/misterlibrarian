"""fixlinks2.py slug... : wrap common nouns Micwyn autolinks, inside quoted verse text, with a link to that verse (static word list); rewrites <slug>.json."""
import json,re,sys
words=['earth','soul','wine','bread','silver','gold','iron','sun','moon']
for slug in sys.argv[1:]:
    J=json.load(open(f"{slug}.json",encoding='utf-8')); b=J['body']
    body,_,src=b.partition('\n## Sources\n')
    urls={m.group(1):m.group(2) for m in re.finditer(r'^(\d+)\. .*?Mister Translation: (https://\S+)$',src,re.M)}
    ch=[0]
    def fix(m):
        q,p,n=m.group(1),m.group(2),m.group(3); u=urls.get(n)
        if not u: return m.group(0)
        for w in words:
            q2=re.sub(rf'(?<![\w\[/])({w})(?![\w\]])',lambda x:f'[{x.group(1)}]({u})',q); ch[0]+=(q2!=q); q=q2
        return f'"{q}"{p}[{n}]'
    body=re.sub(r'"([^"\n]{3,}?)"([.,;:!?]*)\[(\d+)\]',fix,body)
    J['body']=body+'\n## Sources\n'+src
    json.dump(J,open(f"{slug}.json","w",encoding='utf-8'),ensure_ascii=False); print(slug,'wrapped',ch[0])
