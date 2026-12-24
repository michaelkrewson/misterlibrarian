import re,glob
t=bad=0
for f in sorted(glob.glob('b*_g*_build.py')):
    txt=open(f).read()
    for blk in re.split(r'\n(?=# [a-z-]+\n)',txt)[1:]:
        s=blk.split('\n')[0][2:].strip()
        body=blk.split("body=f",1)[1][3:].split('## Every')[0]
        raw=re.sub(r'== MT ENTRY.*?(?=\n== |\Z)','',open('w_'+s+'.txt').read(),flags=re.S); src=re.sub(r'\s+',' ',raw.lower().replace('’',"'"))
        pos=0
        for m in re.finditer(r'(?:«[^»]+»)+',body):
            chunk=body[pos:m.start()]; pos=m.end()
            if 'mt:' in m.group(0) or not re.search('bdb|klein|jastrow',m.group(0)): continue
            # only the last sentence-ish part: quotes after the last cite cluster boundary
            for q in re.findall(r'"([^"]{2,})"',chunk):
                t+=1
                if re.sub(r'\s+',' ',q.lower().rstrip('.,;').replace('’',"'")) not in src: bad+=1;print('BAD',s,'|',q)
print('checked',t,'bad',bad)
