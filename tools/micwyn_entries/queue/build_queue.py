#!/usr/bin/env python3
"""Turn a queued word entry (queue/<slug>.md, format in README.md) into a publish.py payload. Publishes nothing.

usage: build_queue.py queue/<slug>.md OUTDIR [every-verse.md]
Writes OUTDIR/<slug>.json (payload) and OUTDIR/<slug>.md (the body to read over). Chapter sessions can run it to check a file.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from mk import build  # noqa: E402

FIELDS = ("slug", "english", "gloss", "hebrew", "strongs", "title", "subtitle")
CREDIT = "Bible quotations in this entry are from [Mister Translation](https://mistertranslation.com/)."


def main(path, outdir, verses_path=None):
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", open(path, encoding="utf-8").read(), re.S)
    assert m, "the file must start with a --- front block"
    meta = {k.strip(): re.sub(r"\s+#.*$", "", v).strip() for k, v in (l.split(":", 1) for l in m.group(1).splitlines() if ":" in l)}
    missing = [k for k in FIELDS if not meta.get(k)]
    assert not missing, f"front block lacks {missing}"
    assert meta["slug"] == os.path.basename(path)[:-3], "slug must match the file name"
    assert meta["english"] == meta["english"].lower() and len(meta["gloss"]) < 120, "english is lower case; gloss under 120 characters"
    body, sep, sources = m.group(2).partition("\n## Sources\n")
    assert sep, "no '## Sources' section"
    fixed = {}
    for line in filter(str.strip, sources.splitlines()):
        s = re.match(r"- ([\w-]+): (.+?) \| (https?://\S+)$", line.strip())
        assert s, f"source line is not '- key: title | url': {line}"
        fixed[s.group(1)] = f"{s.group(2)}: {s.group(3)}"
    assert "\n## At a glance" in body, "no '## At a glance' table"
    used = re.findall(r"«([^»]+)»", body)
    unknown = [k for k in used if k not in fixed and not k.startswith("src:") and not re.match(r"mt:.+? \d+:\d+$", k)]
    assert not unknown, f"cited but not listed under Sources: {unknown}"
    assert used, "no «key» citations"
    verses = open(verses_path, encoding="utf-8").read() if verses_path else ""
    cited = set(re.findall(r"«([^»]+)»", verses))
    assert not [k for k in cited if k == "oshb" and k not in fixed] or verses_path, "verses cite oshb"
    fixed.setdefault("oshb", "Open Scriptures Hebrew Bible (the Westminster Leningrad Codex tagged by dictionary form, CC BY 4.0): "
                             "https://github.com/openscriptures/morphhb")
    credit = f"\n\n{CREDIT}" if "mistertranslation.com" in body or "«mt:" in body else ""
    out = os.path.join(outdir, meta["slug"])
    build(body.strip(), fixed, verses + credit, meta["title"], meta["subtitle"], out)
    print(f"ok: {out}.json  ({len(used)} citations, {len(fixed) - 1} listed sources)")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(*sys.argv[1:4])
