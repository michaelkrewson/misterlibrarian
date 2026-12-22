#!/bin/zsh
# scan.sh id : list autolinks in an entry body that are not MT/Sefaria links
curl -sL -A "Mozilla/5.0" "https://agorai.m8k.io/t/$1" | python3 -c "
import sys,re
h=sys.stdin.read()
i=h.find('At a glance'); j=h.find('Sources',i)
b=h[i:j] if i>0 else h
for m in re.finditer(r'<a [^>]*href=\"([^\"]+)\"[^>]*>([^<]+)</a>',b):
    u=m.group(1)
    if not re.search('mistertranslation|sefaria|github|mechon|^#',u): print(m.group(2)[:30],u[:70])
"
