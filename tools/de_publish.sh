#!/bin/bash
# Publish the German chapters now in source/de/ on the current branch: check, build, commit, merge by PR, new branch.
#   flock ~/.heavy-job.lock bash tools/de_publish.sh "Matthew 5-12"
set -e -o pipefail
cd "$(dirname "$0")/.."
# the slips log is appended to by other sessions too: on a conflict, keep both sides' rows
merge() {
  git merge --no-edit -q origin/main && return
  [ "$(git diff --name-only --diff-filter=U)" = research/english_slips.md ] || return 1
  sed -i '/^<<<<<<< /d;/^=======$/d;/^>>>>>>> /d' research/english_slips.md
  git add research/english_slips.md && git commit -q --no-edit
}
t="$1"; tail_msg="Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>"
python3 build_de.py > /dev/null
python3 tools/check_de.py > ~/.cache/de-work/check.txt || { tail -30 ~/.cache/de-work/check.txt; exit 1; }
tail -1 ~/.cache/de-work/check.txt; grep -q '^ALL OK 0' ~/.cache/de-work/check.txt
git add -A source/de tools/de_* GERMAN.md research/english_slips.md
git diff --cached --quiet || git commit -qm "German: $t (verses)

$tail_msg"
# generated pages are rebuilt after the merge; throw this build away so it can't block or conflict
git checkout -q -- . && git clean -qf -- '*.de.html' verses-de
git fetch -q && merge
python3 build_de.py > /dev/null && python3 build_fr.py > /dev/null
python3 -c "import build; build.build_sitemap(); build.check_canonicals()"
git add -A . && git commit -qm "German: $t built

$tail_msg"
git fetch -q && merge
git push -q -u origin HEAD
gh pr create --title "German: $t (verses)" --body "Verses only, translated from our text and the Greek or Hebrew. check_de: ALL OK.

🤖 Generated with [Claude Code](https://claude.com/claude-code)"
gh pr merge --merge
git fetch -q && git checkout -q -b "de-next-$(date +%m%d%H%M)" origin/main
echo PUBLISHED "$t"
