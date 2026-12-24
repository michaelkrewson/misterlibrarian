#!/bin/zsh
# show.sh book v v ... : MT English of verses (local reader), Hebrew stripped
b=$1; shift
for v in "$@"; do python3 vv_local.py $b $v | python3 -c "
import sys,re
l=sys.stdin.read().strip(); l=re.sub(r' note .*','',l)
m=re.match(r'(.*?\|) (.*)',l); t=m.group(2); t=re.sub(r'^[\u0590-\u05ff\s\-\.,:;׃־{}ספ]+','',t); print(m.group(1),t[:300])
"; done
