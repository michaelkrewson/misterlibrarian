"""Build publish payloads for queued Micwyn word entries: body + Every verse (OSHB) + nolink. Publishes nothing."""
import os,re,sys,json,glob
from dhead import nolink, CREDIT
from mk import build
import lemma, vmap
Q="/Users/michaelkrewson/projects/misterlibrarian/.claude/worktrees/dict-queue-1217b/tools/micwyn_entries/queue/"
KEYS={"marzeach":["4797","4798"],"chamutz":["2556b"],"nabel":["5034b"],"baqaq":["1238b"],"tsavvar":["6677a"]}
OSHB="Open Scriptures Hebrew Bible (the Westminster Leningrad Codex with each word tagged by dictionary form, CC BY 4.0): https://github.com/openscriptures/morphhb"
NUM="zero one two three four five six seven eight nine ten eleven twelve".split()
def words(n): return NUM[n] if n<len(NUM) else f"{n:,}"
def parse(path):
    m=re.match(r"---\n(.*?)\n---\n(.*)\Z",open(path,encoding="utf-8").read(),re.S)
    meta={k.strip():re.sub(r"\s+#.*$","",v).strip() for k,v in (l.split(":",1) for l in m.group(1).splitlines() if ":" in l)}
    body,_,sources=m.group(2).partition("\n## Sources\n")
    fixed={}
    for line in filter(str.strip,sources.splitlines()):
        s=re.match(r"- ([\w-]+): (.+?) \| (https?://\S+)$",line.strip()); assert s,line
        fixed[s.group(1)]=f"{s.group(2)}: {s.group(3)}"
    return meta,body.strip(),fixed
def run(slug):
    meta,body,fixed=parse(Q+slug+".md")
    keys=KEYS.get(slug,[meta["strongs"]])
    H,_,weak=lemma.hits(keys)
    md,linked,un=vmap.render(H)
    n=len(H)
    if slug=="ezrah":
        assert weak==["Psalms 70:2 (0.45)"],weak
        md=re.sub(r"- \*\*Psalms\*\* \((\d+)\): ",lambda m:f"- **Psalms** ({int(m.group(1))+1}): [70:1](https://mistertranslation.com/psalms-70.html#v70-1), ",md)
        n+=1
    else: assert not weak,(slug,weak)
    shown=sum(int(x) for x in re.findall(r"\*\* \((\d+)\):",md))
    extra=""
    if shown<n: extra="Where one verse of the translation holds two Hebrew verses, it is listed once. "
    assert n-shown<=3,(slug,n,shown)
    w=f"*{meta['english']}*"
    VERB={"mevin":"bin","meshomem":"shamem"}
    stands=f"is found in one verse of the Hebrew Bible." if n==1 else f"is found in {words(n)} verses of the Hebrew Bible."
    if slug in VERB: w=f"*{VERB[slug]}*"; stands=f"(of which *{meta['english']}* is the participle) is found in {words(n)} verses of the Hebrew Bible."
    intro=(f"\n\n## Every verse\n\nThe {'verb' if slug in VERB else 'word'} {w} {stands} {extra}"
           "The list follows the Open Scriptures Hebrew Bible, which tags every word of the Hebrew text with its dictionary form.«oshb» "
           "A linked reference opens that verse on Mister Translation and follows its numbering. A reference without a link is to a chapter not yet translated there, and follows the Hebrew numbering.\n")
    fixed["oshb"]=OSHB
    os.makedirs("out",exist_ok=True)
    build(body+intro,fixed,md+"\n"+CREDIT,meta["title"],meta["subtitle"],"out/"+slug)
    j=json.load(open(f"out/{slug}.json")); j["body"]=nolink(j["body"])
    j["link_skip"]=j["link_skip"]; j.pop("pictures",None) if False else None
    json.dump(j,open(f"out/{slug}.json","w"),ensure_ascii=False); open(f"out/{slug}.md","w").write(j["body"])
    b=j["body"]; assert "«" not in b and "»" not in b,slug; assert "## At a glance" in b; assert len(b)<100000
    print(f"{slug:10} verses={n:3} linked={linked:3} unlinked={len(un):2} len={len(b)}")
if __name__=="__main__":
    for s in (sys.argv[1:] or sorted(os.path.basename(f)[:-3] for f in glob.glob(Q+"*.md") if not f.endswith("README.md"))): run(s)
