#!/usr/bin/env python3
"""The script tag for the scroll view (manuscript.js): a chapter's pages carry it when
manuscript/scroll-NN.json exists. build.py and build_fr.py call tag(); run by hand,

    python3 tools/manuscript/scroll_tag.py 41 53 john-1 john-3 matthew-5

puts the same tag into the already-built pages without a full build.
"""
import hashlib, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _ver(name):
    with open(os.path.join(ROOT, name), "rb") as f:
        return hashlib.sha1(f.read()).hexdigest()[:10]


def tag(url):
    m = re.fullmatch(r"(?:isaiah-(\d+)|(john-1|john-3|john-8|john-14|john-17|genesis-1|genesis-2|genesis-3|genesis-6|exodus-3|psalms-23|psalms-51|psalms-91|psalms-139|psalms-121|proverbs-3|matthew-5|romans-12|hebrews-11|matthew-28|romans-8|1-corinthians-13|matthew-24|philippians-2|colossians-1|matthew-6|revelation-21|ephesians-6|titus-2))(\.es|\.fr)?\.html", url)
    if not m:
        return ""
    data = f"manuscript/scroll-{m[1]}.json" if m[1] else f"manuscript/{m[2]}.json"
    if not os.path.exists(os.path.join(ROOT, data)):
        return ""
    what = f'data-chapter="{m[1]}"' if m[1] else f'data-book="{m[2]}"'
    return (f'\n<script src="manuscript.js?v={_ver("manuscript.js")}" {what} '
            f'data-v="{_ver(data)}" defer></script>')


def put(url):
    path = os.path.join(ROOT, url)
    page = re.sub(r'\n<script src="manuscript\.js[^\n]*?</script>', "", open(path, encoding="utf-8").read())
    if url.endswith(".fr.html"):
        at = page.rindex("\n<script>")                                    # before the theme script
    else:
        at = page.index("</script>", page.index('<script src="agorai-verses.js')) + len("</script>")
    page = page[:at] + tag(url) + page[at:]
    page = re.sub(r'reading-bar\.js\?v=\w+', "reading-bar.js?v=" + _ver("reading-bar.js"), page)
    open(path, "w", encoding="utf-8").write(page)
    print("tagged", url)


if __name__ == "__main__":
    for chapter in sys.argv[1:]:
        for suffix in ("", ".es", ".fr"):
            put(f"{'isaiah-' if chapter.isdigit() else ''}{chapter}{suffix}.html")
