#!/bin/zsh
cd ~/.cache/micwyn_entries/d6
W=$HOME/projects/misterlibrarian/.claude/worktrees/dict-batch-6; export PYTHONPATH=$PWD:$W/tools/micwyn_entries/dictionary:$W/tools/micwyn_entries:$HOME/.cache/micwyn_entries/q1
python3 -c "exec(compile(open('b7_g1_build.py',encoding='utf-8').read(),'b7','exec'))" >/dev/null || exit 1
for c in qcheck seg lq3 cl; do echo "== $c"; python3 $c.py 2>&1 | tail -${1:-4}; done
