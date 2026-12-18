import re,sys
bad=0
for s in "amal batach shochad shofar gillulim mizbeach qadash qahal baar chelek".split():
    md=open(s+'.md').read().split('## Every verse')[0]
    src=open('w_'+s+'.txt').read().lower().replace('’',"'")
    for m in re.finditer(r'"([^"]{3,})"((?:«[a-z]+(?::[^»]*)?»)+)',md):
        cites=re.findall(r'«([a-z]+)',m.group(2))
        if 'mt' in cites: continue
        q=m.group(1).lower().replace('’',"'").rstrip('.,')
        if q not in src: bad+=1; print(s,'|',m.group(1))
print('bad',bad)
