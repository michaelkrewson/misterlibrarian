import re,glob,functools
from qq import norm
import vv
@functools.lru_cache(None)
def verse(b,cv): return norm(vv.verse(b,cv) or 'MISSING')
Q="/Users/michaelkrewson/projects/misterlibrarian/.claude/worktrees/dict-queue-1217b/tools/micwyn_entries/queue/"
n=0
for f in sorted(glob.glob(Q+"*.md")):
    if f.endswith("README.md"): continue
    s=open(f,encoding="utf-8").read().split("\n---\n",1)[1].split("\n## Sources")[0]
    pos=0
    for m in re.finditer(r'«mt:([^»]+)»',s):
        seg=s[pos:m.start()]; pos=m.end(); n+=1
        tail=re.split(r'»',seg)[-1]
        ref=m.group(1); mm=re.match(r'(.+) (\d+:\d+)$',ref)
        if not mm: print("BADREF",f[-14:],ref); continue
        v=verse(*mm.groups())
        if v=='missing': print("MISSINGVERSE",f.split('/')[-1],ref)
        for q in re.findall(r'"([^"\n]{3,}?)"',tail):
            for p in q.split('…'):
                if norm(p).strip(' ,.;:!?').replace('*','') not in v: print("MISS",f.split('/')[-1],ref,'|',p[:80])
print("cites",n)
