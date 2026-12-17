import re,glob,os,json,html,time,urllib.request,urllib.parse
Q="/Users/michaelkrewson/projects/misterlibrarian/.claude/worktrees/dict-queue-1217/tools/micwyn_entries/queue/"
def strip(x): return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",x))).strip()
def flat(o,out):
    if isinstance(o,dict):
        for k,v in o.items(): flat(v,out)
    elif isinstance(o,list):
        for v in o: flat(v,out)
    elif isinstance(o,str): out.append(strip(o))
cache={}
def get(u):
    if u in cache: return cache[u]
    for _ in range(3):
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"curl/8.7.1"}),timeout=60).read().decode(); cache[u]=r; return r
        except Exception as e: err=e; time.sleep(3)
    cache[u]=""; print("FAIL",u,err); return ""
for f in sorted(glob.glob(Q+"*.md")):
    if f.endswith("README.md"): continue
    s=os.path.basename(f)[:-3]; t=open(f).read()
    heb=re.search(r"^hebrew: *(\S+)",t,re.M).group(1); cons=re.sub(r"[^א-ת]","",heb)
    urls=set(re.findall(r"\| (https?://\S+)$",t,re.M))
    urls.add("https://www.sefaria.org/api/words/"+urllib.parse.quote(cons))
    out=[]
    for u in urls:
        r=get(u)
        if "sefaria.org/api/words" in u:
            try: flat(json.loads(r),out)
            except Exception: out.append(strip(r))
        else: out.append(strip(r))
    open(f"w_{s}.txt","w").write("\n".join(out))
    print(s,len(urls),sum(len(x) for x in out))
