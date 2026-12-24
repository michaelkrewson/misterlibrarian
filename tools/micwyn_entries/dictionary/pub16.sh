#!/bin/zsh
# pub16.sh slug... : create each payload once; log the thread id; stop at the first failure
P=/Users/michaelkrewson/projects/misterlibrarian/.claude/worktrees/dict-batch-6/tools/micwyn_entries/publish.py
cd ~/.cache/micwyn_entries/d6
for s in "$@"; do
  grep -q "^$s " created.log 2>/dev/null && { echo "skip $s (already created)"; continue; }
  out=$(python3 $P create $s.json) || { echo "FAIL $s: $out"; exit 1; }
  id=$(echo "$out" | python3 -c "import json,sys;print(json.load(sys.stdin)['thread_id'])") || { echo "BAD $s: $out"; exit 1; }
  echo "$s $id" >> created.log; echo "$s $id"
  sleep 2
done
