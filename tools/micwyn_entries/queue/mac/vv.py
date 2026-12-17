import re,html,os,sys
R="/Users/michaelkrewson/projects/misterlibrarian/.claude/worktrees/dict-queue-1217/"
def clean(s):
    s=re.sub(r'<span class="vnum">.*?</span>','',s,flags=re.S); s=re.sub(r'<(sup|button)[^>]*>.*?</\1>','',s,flags=re.S)
    s=re.sub(r'<[^>]+>',' ',s); s=html.unescape(s); return re.sub(r'\s+',' ',s).strip()
def verse(book,cv):
    ch,v=cv.split(':'); sl=book.lower().replace(' ','-'); f=f"{R}{sl}-{ch}.html"
    if not os.path.exists(f): return None
    t=open(f,encoding='utf-8').read()
    for i in (f"v{ch}-{v}",f"v{v}"):
        m=re.search(rf'<div class="vrs" id="{i}">(.*?)(?=<div class="vrs" id=|<div class="(?:notes|chapter-notes)|</main>)',t,re.S)
        if m: return clean(m.group(1))
    return None
if __name__=="__main__":
    for a in sys.argv[2:]: print(sys.argv[1],a,"|",verse(sys.argv[1],a))
