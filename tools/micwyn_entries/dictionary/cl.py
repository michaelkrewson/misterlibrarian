import re,glob
out=0
for f in sorted(glob.glob('b*_g*_build.py')):
    txt=open(f).read()
    for blk in re.split(r'\n(?=# [a-z-]+\n)',txt)[1:]:
        s=blk.split('\n')[0][2:].strip()
        body=blk.split("body=f",1)[1][3:].split('## Every')[0]
        md=open(s+'.md').read().split('## Every verse')[1]
        have=set()
        for m in re.finditer(r'^- \*\*\[?([^\]*]+?)\]?(?:\([^)]*\))?\*\* \((\d+)\): (.*)$',md,re.M):
            book=m.group(1).strip()
            for r in re.findall(r'\[?(\d+:\d+)',m.group(3)): have.add((book,r))
        for ref in sorted(set(re.findall(r'«mt:([^»]+)»',body))):
            mm=re.match(r'(.+) (\d+:\d+)$',ref)
            if (mm.group(1),mm.group(2)) not in have: out+=1;print('NOTIN',s,ref)
print('flagged',out)
