import re,glob,os,unicodedata
Q="/Users/michaelkrewson/projects/misterlibrarian/.claude/worktrees/dict-queue-1217/tools/micwyn_entries/queue/"
def norm(t):
    t=unicodedata.normalize("NFKD",t); t=''.join(c for c in t if not unicodedata.combining(c))
    t=t.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"')
    t=re.sub(r"[^\w' ]+"," ",t.lower()); return re.sub(r"\s+"," ",t).strip()
bad=n=0
for f in sorted(glob.glob(Q+"*.md")):
    if f.endswith("README.md"): continue
    s=os.path.basename(f)[:-3]; src=norm(open(f"w_{s}.txt").read())
    body=open(f).read().split("\n---\n",1)[1].split("\n## Sources")[0]
    for para in body.split("\n"):
        for sent in re.split(r"(?<=») ",para):
            cites=re.findall(r"«([a-z0-9]+)»",sent)
            if not cites or any(c.startswith("mt") for c in re.findall(r"«([^»]+)»",sent)): continue
            for q in re.findall(r'"([^"]{3,})"',sent)+re.findall(r'“([^”]{3,})”',sent):
                n+=1
                if norm(q) not in src: bad+=1; print(f"{s:10} [{','.join(cites)}] {q}")
print("checked",n,"bad",bad)
