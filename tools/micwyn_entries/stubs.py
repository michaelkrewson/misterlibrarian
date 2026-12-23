#!/usr/bin/env python3
"""Send the English ency/<slug>.html page of every subject that has a Micwyn entry to that entry.
Step 1 (2026-12-07) cut these pages to a summary + button; step 2 (Michael, 2026-12-22) redirects them:
a 301 at the edge (cf/mt-redirects.js reads the "ency" map this script writes into
cf/agorai-redirects.json) and a meta-refresh page from build.py as the fallback.
Run from the repo root after mapping new entries, then deploy the Worker:

    python3 tools/micwyn_entries/stubs.py            # refresh micwyn_stubs.json, the map and those pages
    python3 tools/micwyn_entries/stubs.py --offline  # re-render the map and pages from the file as it is
    npx wrangler deploy -c cf/mt-redirects.wrangler.jsonc

To restore a page, delete its slug from micwyn_stubs.json, add it to KEEP_FULL, and run
--offline (or the full build). Spanish pages are not touched."""
import html, json, os, re, subprocess, sys, time, urllib.parse, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
OUT = os.path.join(ROOT, "micwyn_stubs.json")
REDIRECTS = os.path.join(ROOT, "cf", "agorai-redirects.json")
AGORAI = os.path.expanduser("~/projects/agorai")
KEEP_FULL = set()
# Openings that run long or talk about the Micwyn article's own sources.
OVERRIDE = {
    "jesus": "Jesus of Nazareth (died about 30 CE) was a Jewish teacher and healer from Galilee whom Christianity honours as its founder and as the Messiah and Son of God.",
    "peter": "Peter, born Simon, a fisherman of Galilee, was the first-named of the twelve disciples of Jesus and a leader of the early church in Jerusalem.",
    "saul-king": "Saul, son of Kish of the tribe of Benjamin, was the first king of Israel.",
    "solomon": "Solomon, son of David and Bathsheba, was the third king of Israel; the Bible credits him with building the Temple in Jerusalem and with unmatched wisdom.",
    "hittites": "\"Hittites\" names two things that should be kept apart: an ancient people of Anatolia, who built an empire in the second millennium BCE, and a people the Bible places among the inhabitants of Canaan.",
}
OVERRIDE["simon-peter"] = OVERRIDE["peter"]


def summary(body):
    p = re.search(r"<p>(.*?)</p>", body, re.S).group(1)
    p = re.sub(r"<sup.*?</sup>", "", p, flags=re.S)
    p = html.unescape(re.sub(r"<[^>]+>", "", p))
    p = re.sub(r"\[\d+\]", "", p).strip()
    if len(p) > 250 and "; " in p:
        p = p.split("; ")[0].rstrip(".") + "."
    out = ""
    for s in re.split(r"(?<=[.!?\"”])\s+(?=[A-Z\"“])", p):
        if out and len(out) + len(s) > 260:
            break
        out = (out + " " + s).strip()
    return out


def refresh():
    from library_data import ENCYCLOPEDIA
    have = {e["slug"] for e in ENCYCLOPEDIA}
    subprocess.run(["git", "-C", AGORAI, "fetch", "-q", "origin"], check=True)
    js = subprocess.run(["git", "-C", AGORAI, "show", "origin/main:functions/_lib/mt_entries.js"],
                        capture_output=True, text=True, check=True).stdout
    js = js[js.find("ency:"):js.find("dict:")]
    slugs = [a or b for a, b in re.findall(r'(?:["\']([a-z0-9-]+)["\']|\b([a-z0-9]+)):\s*\d+', js)]
    out = {}
    for slug in slugs:
        if slug not in have or slug in KEEP_FULL:
            continue
        req = urllib.request.Request(f"https://micwyn.com/api/ref-entry?kind=ency&slug={slug}&lang=en",
                                     headers={"User-Agent": "stub-builder"})
        for attempt in range(6):  # Micwyn answers 503/429 under a burst of ~1,100 requests: back off and retry
            try:
                d = json.loads(urllib.request.urlopen(req, timeout=30).read(), strict=False)
                break
            except urllib.error.HTTPError as e:
                if e.code not in (429, 502, 503, 504) or attempt == 5:
                    raise  # any other failure stops the run
                time.sleep(3 * (attempt + 1))
        url = d["url"] if d["url"].startswith("http") else "https://micwyn.com" + d["url"]
        out[slug] = {"url": url, "title": d["title"], "summary": OVERRIDE.get(slug) or summary(d["html"])}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1, sort_keys=True)
        fh.write("\n")


def write_redirects():
    """The Worker's map: "/<slug>.html" -> the Micwyn entry's path."""
    with open(OUT, encoding="utf-8") as fh:
        stubs = json.load(fh)
    with open(REDIRECTS, encoding="utf-8") as fh:
        moved = json.load(fh)
    moved["ency"] = {f"/{slug}.html": urllib.parse.urlsplit(v["url"]).path for slug, v in sorted(stubs.items())
                     if v["url"].startswith("https://micwyn.com/t/")}
    with open(REDIRECTS, "w", encoding="utf-8") as fh:
        json.dump(moved, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    return len(moved["ency"])


if __name__ == "__main__":
    if "--offline" not in sys.argv:
        refresh()
    print("redirects:", write_redirects())
    import build
    # Without this, verse links into bare-id chapters (e.g. Galatians 3) point at anchors that do not exist.
    build.detect_bare_verse_ids(build.extract_source(build.DEFAULT_SOURCE))
    build.ENCYCLOPEDIA = [e for e in build.ENCYCLOPEDIA if e["slug"] in build.MICWYN_STUBS]
    print("stub pages:", build.build_encyclopedia_entry_pages())
