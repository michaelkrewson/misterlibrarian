"""Verse list for a Hebrew word with links matched by HEBREW TEXT to mistertranslation.com's own numbering.
usage: python3 vmap.py CONSREGEX [VOCALREGEX|-] [NOT,tok]   -> markdown list on stdout; counts and unmatched on stderr
"""
import json,re,os,sys,html,glob,collections
ROOT="/Users/michaelkrewson/projects/misterlibrarian/.claude/worktrees/mt-entries-b6"
D=json.load(open(os.path.expanduser("~/.cache/micwyn_entries/bible_voc.json")))
def cons(s):
    s=re.sub(r"\{[^}]*\}|\([^)]*\)|<[^>]+>","",s)
    return re.sub(r"[^א-ת]","",re.sub(r"[֑-ׇ]","",s))
def slug(b): return re.sub(r"[^a-z0-9]+","-",b.lower()).strip("-")
pages={}
def page(b,c):
    k=(b,c)
    if k not in pages:
        f=f"{ROOT}/{slug(b)}-{c}.html"; out=[]
        if os.path.exists(f):
            t=open(f).read()
            for blk in re.split(r'(?=<div class="vrs")',t)[1:]:
                i=re.match(r'<div class="vrs"[^>]*?id="v([0-9]+(?:-[0-9]+)?)"',blk); h=re.search(r'<div class="heb"[^>]*>(.*?)</div>',blk,re.S)
                if i and h: out.append((i.group(1),cons(html.unescape(h.group(1)))))
        pages[k]=out
    return pages[k]
def locate(b,c,v,heb):
    h=cons(heb)
    for cc in (c,c-1,c+1):
        best=[i for i,p in page(b,cc) if p and (h in p or (len(p)>12 and p in h))]
        if best:
            same=[i for i in best if i.split("-")[-1]==str(v)]
            return cc,(same or best)[0]
    import difflib
    for cc in (c,c-1,c+1):
        near=sorted(((difflib.SequenceMatcher(None,h,p).ratio(),i) for i,p in page(b,cc) if abs(int(i.split("-")[-1])-v)<=2),reverse=True)
        if near and near[0][0]>0.9: return cc,near[0][1]
    return None
def hits(rx,vrx=None,nots=()):
    out=[]; forms=collections.Counter()
    for b,c,v,t in D:
        found=False
        for w0 in re.split(r"[^א-ת֑-ֽֿ-ׇ]+",t):
            if not w0: continue
            w=re.sub(r"[֑-ׇ]","",w0)
            if vrx and not vrx.search(re.sub(r"[\u0591-\u05af\u05bc\u05bd\u05bf]","",w0)): continue
            if rx.fullmatch(w) and w not in nots: forms[w]+=1; found=True
        if found: out.append((b,c,v,t))
    return out,forms
def render(H):
    by=collections.OrderedDict(); un=[]; n=0
    for b,c,v,t in H:
        m=locate(b,c,v,t)
        if m:
            cc,i=m; num=i.split("-")[-1]; vid="v"+i
            item=f"[{cc}:{num}](https://mistertranslation.com/{slug(b)}-{cc}.html#{vid})"; n+=1
        else: item=f"{c}:{v}"; un.append(f"{b} {c}:{v}")
        by.setdefault(b,[])
        if item not in by[b]: by[b].append(item)
    return "\n".join(f"- **{b}** ({len(l)}): "+", ".join(l) for b,l in by.items()),n,un
if __name__=="__main__":
    a=sys.argv
    H,forms=hits(re.compile(a[1]),re.compile(a[2]) if len(a)>2 and a[2]!="-" else None,set(a[3].split(",")) if len(a)>3 else ())
    md,n,un=render(H); print(md)
    print("verses",len(H),"linked",n,"unmatched",len(un),un[:12],file=sys.stderr); print(forms.most_common(60),file=sys.stderr)
