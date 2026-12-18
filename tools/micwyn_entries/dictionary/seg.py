import re,glob,sys
sys.path.insert(0,'.')
import vv_local as vv
def norm(t):
    t=t.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"')
    t=re.sub(r'\s+([,.;:!?])',r'\1',t); t=re.sub(r'\s+',' ',t); return t.lower()
import functools
@functools.lru_cache(None)
def verse(b,cv): return norm(vv.verse(b,cv) or 'MISSING')
n=0
for f in sorted(glob.glob('b5_g*_build.py')):
    s=open(f).read(); pos=0
    for m in re.finditer(r'«mt:([^»]+)»',s):
        seg=s[pos:m.start()]; pos=m.end(); n+=1
        tail=re.split(r'»',seg)[-1]; ref=m.group(1); mm=re.match(r'(.+) (\d+:\d+)$',ref)
        v=verse(*mm.groups())
        if v=='missing': print("MISSINGVERSE",f,ref)
        for q in re.findall(r'"([^"\n]{3,}?)"',tail):
            for p in q.split('…'):
                if norm(p).strip(' ,.;:!?').replace('*','') not in v: print("MISS",f,ref,'|',p[:90])
print("cites",n)
