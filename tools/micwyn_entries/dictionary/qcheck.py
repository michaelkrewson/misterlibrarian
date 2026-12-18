import re,subprocess,glob,sys,functools
W="/Users/michaelkrewson/projects/misterlibrarian/.claude/worktrees/dict-queue-1217b"
def norm(t): 
    t=t.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace(' ',' ')
    t=re.sub(r'\s+([,.;:!?])',r'\1',t); t=re.sub(r'\s+',' ',t); return t.lower()
@functools.lru_cache(None)
def verse(book,cv):
    sl=book.lower().replace(' ','-')
    r=subprocess.run(['python3',W+'/tools/micwyn_entries/verses.py',sl,cv],capture_output=True,text=True,cwd=W)
    return norm(r.stdout)
bad=0;n=0
for f in sorted(glob.glob('b5_g*_build.py')):
    s=open(f).read()
    for m in re.finditer(r'"([^"\n]{3,}?)"([.,;:!?]*)((?:«[a-z]+»)*)«mt:([^»]+)»',s):
        q,_,_,ref=m.groups(); mm=re.match(r'(.+) (\d+:\d+)$',ref); book,cv=mm.groups()
        v=verse(book,cv)
        parts=[p.strip(' ,.;:!?"') for p in re.split(r'…',q)]
        for p in parts:
            n+=1
            if norm(p).strip(' ,.;:!?') not in v:
                bad+=1; print('MISMATCH',f,ref,'|',p)
print('checked',n,'bad',bad)
