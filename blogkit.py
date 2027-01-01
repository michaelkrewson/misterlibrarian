#!/usr/bin/env python3
"""Publication machinery shared by build_travel.py, build_finance.py, and
(as of the X comment/note system below, 2026-09-09) build.py.

This domain now has two publications that both publish dated entries — The
Librarian Abroad at /travel/ and The Librarian's Ledger at /finance/. Everything
in here is the part of "being a blog" that has nothing to do with which blog it
is: parsing front matter, deriving a meta description, building an RSS feed,
measuring an image so the browser can reserve space for it. The Bible project
(build.py) is not a dated-entry blog and doesn't touch the front-matter/RSS
half of this module — it only calls the X comment/note functions, which is
why those are written to take their own title/url arguments rather than
reading a publication's entry shape.

WHY A SHARED MODULE RATHER THAN A SECOND COPY
The alternative was copying ~300 lines out of build_travel.py into
build_finance.py. Front-matter parsing and feed generation existing twice is
precisely the kind of duplication that drifts silently: someone fixes a
canonical-URL bug in one feed and not the other, and nobody notices for months
because both sites still build. One copy, two callers.

WHAT IS DELIBERATELY *NOT* HERE
Anything a publication should be free to disagree about: page chrome, nav,
colours, the rating scale, card layout, the drafts workflow. Those live in each
builder. This module holds only the things that would be a bug if they differed.

Every function takes its configuration as an argument. Nothing reads a global
from a caller — that is what keeps two publications from quietly sharing a
setting neither of them declared.

STANDARD LIBRARY ONLY, like both builders that import it.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import html
import json
import os
import re
import urllib.parse
import xml.sax.saxutils as sax

_TAG_RE = re.compile(r"<[^>]+>")
_WS_RE = re.compile(r"\s+")

_DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
_MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
           "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


# ---------------------------------------------------------- sitemap hints ---
# <changefreq> + <priority> for every sitemap on the domain, one rule table so
# the seven sitemaps can't drift apart (2026-10-07, Michael's call — reversing
# the earlier "Google ignores both, emitting them is noise" decision). Honest
# caveat kept on record: Google documents that it ignores BOTH fields and uses
# <lastmod>; Bing says the same. They are harmless, and other crawlers read
# them — but the signal that actually moves Google is an accurate lastmod.

_SITE_ROOT = "https://mistertranslation.com/"
_BLOGS = ("travel", "finance", "health", "notebook", "west", "ask")
_CHAPTER_RE = re.compile(r"^[a-z0-9-]+-\d+(\.(es|fr|de))?\.html$")
_BIBLE_HUBS = {"es.html", "toc.html", "old-testament.html",
               "new-testament.html", "library.html", "biblioteca.html"}
_URL_RE = re.compile(r"(<loc>([^<]+)</loc>)((\s*)<lastmod>[^<]*</lastmod>)?")


def sitemap_hint(loc, daily=()):
    """(changefreq, priority) for one sitemap URL. `daily` lets a builder flag
    its live-data pages (the Ledger's boards) that genuinely change every day."""
    if loc == _SITE_ROOT:
        return "daily", "1.0"                   # the front door
    if loc in daily:
        return "daily", "0.6"
    path = loc[len(_SITE_ROOT):] if loc.startswith(_SITE_ROOT) else loc
    parts = path.split("/")
    if parts[0] in _BLOGS and len(parts) == 2:
        page = parts[1]
        if page in ("", "es.html"):
            return "daily", "0.9"               # a blog's front page
        if page.startswith("tag-"):
            return "weekly", "0.3"
        if page in ("about.html", "about.es.html", "ask.html", "ask.es.html",
                    "write.html", "disclaimer.html", "disclaimer.es.html",
                    "tags.html"):
            return "monthly", "0.4"
        return "monthly", "0.7"                 # an entry / post / section page
    if parts[0] in ("dict", "ency", "atlas") and len(parts) == 2:
        return "monthly", "0.3"                 # a short reference entry
    if len(parts) == 1:
        if _CHAPTER_RE.match(path):
            return "weekly", "0.8"              # a Bible chapter (revised often)
        if path in _BIBLE_HUBS or path.startswith("book-"):
            return "weekly", "0.7"
    return "monthly", "0.5"


def add_sitemap_hints(xml, daily=()):
    """Insert <changefreq>/<priority> into every <url> of a built sitemap, after
    <lastmod> when present (the sitemap XSD is a sequence: loc, lastmod,
    changefreq, priority, then other-namespace elements like xhtml:link)."""
    daily = set(daily)

    def _sub(m):
        freq, prio = sitemap_hint(sax.unescape(m.group(2)), daily)
        sep = m.group(4) or ""
        return "%s%s<changefreq>%s</changefreq>%s<priority>%s</priority>" % (
            m.group(0), sep, freq, sep, prio)
    return _URL_RE.sub(_sub, xml)


# ------------------------------------------------------------- front matter ---

def parse_front_matter(text, where, known_keys, required_keys):
    """Split `key: value` front matter from the HTML body.

    Fails LOUDLY on an unknown or missing key — a post that silently loses its
    summary or date would quietly ship a broken card and a broken feed entry.

    `known_keys` / `required_keys` are passed in because the two publications
    genuinely differ: a Ledger entry has no `stars:` and a travel review has no
    `chart:`. Sharing the parser must not mean sharing the vocabulary.
    """
    if "\n---" not in text:
        raise ValueError(f"{where}: no `---` line ending the front matter")
    head, _, body = text.partition("\n---")
    meta = {}
    for i, line in enumerate(head.splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"{where}:{i}: front-matter line is not `key: value` -> {line!r}")
        k, _, v = line.partition(":")
        k = k.strip().lower()
        if k not in known_keys:
            raise ValueError(
                f"{where}:{i}: unknown front-matter key {k!r}. "
                f"Known keys: {', '.join(sorted(known_keys))}")
        meta[k] = v.strip()
    missing = set(required_keys) - set(meta)
    if missing:
        raise ValueError(f"{where}: missing required front matter: {', '.join(sorted(missing))}")
    return meta, body.lstrip("\n")


def ads_off(meta, where):
    """True when an entry's front matter says `ads: off`.

    The AdSense tag rides in every page's <head>, so a sensitive piece (war, a
    disaster, anything Google restricts ads on) can't be left ad-free without a
    switch. Absent = ads as usual. Anything but on/off fails LOUDLY: a typo like
    `ads: of` must not quietly leave the ad tag on a page meant to be clean.
    Only the AdSense tag is dropped; page-view counting is untouched.
    """
    raw = meta.get("ads", "").strip().lower()
    if raw in ("", "on", "yes", "true"):
        return False
    if raw in ("off", "no", "false"):
        return True
    raise ValueError(f"{where}: `ads: {raw}` must be `on` or `off`")


def plain_text(body_html):
    """Strip tags out of a post body for search indexing. Not a sanitizer —
    the input is our own post source, never reader-supplied — just enough to
    turn markup into words a search box can match against."""
    text = html.unescape(_TAG_RE.sub(" ", body_html))
    return _WS_RE.sub(" ", text).strip()


def meta_desc(explicit, summary, lo, hi):
    """The search-result description: an explicit override, else whole sentences
    off the front of the summary that fit inside `hi` characters.

    Whole sentences matter. A description cut mid-word is one a search engine
    truncates for you, in a place you did not choose.
    """
    if explicit:
        return explicit
    summary = " ".join((summary or "").split())
    if len(summary) <= hi:
        return summary
    out = ""
    # A sentence ends at .!? followed by a space or the end — NOT at any dot.
    # The old pattern ([^.!?]*[.!?]) broke on the first dot it met, so a
    # summary opening "…an email from help@trezor.io warning them…" produced
    # the description "…an email from help@trezor." — a domain cut in half,
    # in the one line a shared link shows (Ledger, 2026-09-10). Same trap
    # for "3.5 million", "U.S.", "e.g." mid-sentence.
    for sentence in re.findall(r'.*?[.!?]+(?=\s|$)', summary):
        if len(out) + len(sentence) > hi:
            break
        out += sentence
    out = out.strip()
    if len(out) >= lo:
        return out
    # One very long opening sentence: fall back to a word-boundary cut. Still
    # better than a mid-word truncation chosen by the search engine.
    cut = summary[:hi - 1].rsplit(" ", 1)[0].rstrip(",;:—- ")
    return cut + "…"


# ------------------------------------------------------------------ helpers ---

def tag_slug(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def pretty_date(d):
    # %-d is a GNU/BSD extension; fall back to the zero-padded form elsewhere.
    try:
        return d.strftime("%B %-d, %Y")
    except ValueError:
        return d.strftime("%B %d, %Y")


def parse_updated(raw, where, pub_date):
    """Parse an optional `updated: YYYY-MM-DD` or `updated: YYYY-MM-DD HH:MM`
    front-matter value into (date, time_or_None). Returns (None, None) for
    an empty/absent value. `pub_date` is the entry's own `date`, so a typo'd
    `updated` that predates publication fails the build instead of shipping
    a page that claims to have been updated before it existed.

    Shared by every blog builder so "add a real Update section, bump this"
    (see liquid-network-peg-drain.html for the actual dated-h2 half of that
    convention) means the same thing everywhere rather than four near-copies
    that drift out of sync.
    """
    raw = (raw or "").strip()
    if not raw:
        return None, None
    date_part, _, time_part = raw.partition(" ")
    try:
        updated_date = dt.date.fromisoformat(date_part)
    except ValueError:
        raise ValueError(f"{where}: `updated: {raw}` is not YYYY-MM-DD or YYYY-MM-DD HH:MM")
    updated_time = None
    if time_part:
        try:
            updated_time = dt.time.fromisoformat(time_part)
        except ValueError:
            raise ValueError(f"{where}: `updated: {raw}` has an invalid HH:MM time")
    if updated_date < pub_date:
        raise ValueError(f"{where}: `updated: {raw}` is before `date: {pub_date.isoformat()}`")
    return updated_date, updated_time


def pretty_time(t):
    """'2:14 PM' — %-I is a GNU/BSD extension; fall back and strip the
    leading zero by hand elsewhere, same pattern as pretty_date."""
    try:
        return t.strftime("%-I:%M %p")
    except ValueError:
        return t.strftime("%I:%M %p").lstrip("0")


def pretty_updated(updated_date, updated_time):
    """Render an (updated_date, updated_time) pair from parse_updated as the
    compact 'updated <date>[, <time>]' bit that goes next to the publish
    date — never a lone timestamp with no date, since the date is what a
    reader actually orients on."""
    out = "updated " + pretty_date(updated_date)
    if updated_time is not None:
        out += ", " + pretty_time(updated_time)
    return out


def rfc822(d):
    """RFC-822 date for RSS.

    Noon rather than midnight so a reader in a behind-UTC timezone never renders
    an entry as the previous day. The day and month names are written out rather
    than taken from strftime("%a"/"%b"), which are locale-dependent — a build run
    on a machine set to another language would otherwise emit a feed no reader
    could parse. Byte-identical to strftime's output under an English locale.
    """
    return (f"{_DAYS[d.weekday()]}, {d.day:02d} {_MONTHS[d.month - 1]} {d.year} "
            f"12:00:00 +0000")


def asset_ver(out_dir, rel):
    """Short content hash of a static asset, appended to its URL so a CSS edit is
    never masked by a stale browser cache."""
    try:
        with open(os.path.join(out_dir, rel), "rb") as f:
            return hashlib.sha1(f.read()).hexdigest()[:10]
    except OSError:
        return "0"


_DIMS_CACHE = {}


def img_dims(img_dir, filename):
    """(width, height) of an image, or None.

    Emitting these is a Core Web Vitals fix, not decoration: without them the
    browser reserves no space for a photo until it has loaded, so every image
    shoves the text below it down the page as it arrives, and cumulative layout
    shift is a ranking signal.

    Fails OPEN — if Pillow is missing or the file is unreadable the build still
    produces a correct page, just without the hint. Cached because an index
    re-renders every hero. Keyed by directory as well as name so two
    publications cannot collide on a shared filename.
    """
    key = (img_dir, filename)
    if key in _DIMS_CACHE:
        return _DIMS_CACHE[key]
    dims = None
    try:
        from PIL import Image
        with Image.open(os.path.join(img_dir, filename)) as im:
            dims = im.size
    except Exception:
        dims = None
    _DIMS_CACHE[key] = dims
    return dims


def dim_attrs(img_dir, filename):
    d = img_dims(img_dir, filename)
    return f' width="{d[0]}" height="{d[1]}"' if d else ""


# --------------------------------------------------------------------- feed ---

def build_feed(posts, *, site_name, site_url, base, blurb, limit=30,
               describe=None):
    """RSS 2.0 — a publication's front door for readers who follow it directly.

    Deliberately summary-only (no full post body): the point is to bring readers
    to the page, and a summary feed can't leak half-formatted HTML into someone's
    reader.

    `describe(p)` lets a publication decide what goes in <description> — the
    travel blog appends the place, the Ledger has no place to append.
    """
    describe = describe or (lambda p: p["summary"])
    items = []
    for p in posts[:limit]:
        link = f"{site_url}{base}/{p['file']}"
        cats = "".join(f"    <category>{sax.escape(t)}</category>\n" for t in p["tags"])
        items.append(f"""  <item>
    <title>{sax.escape(p['title'])}</title>
    <link>{link}</link>
    <guid isPermaLink="true">{link}</guid>
    <pubDate>{rfc822(p['date'])}</pubDate>
    <description>{sax.escape(describe(p))}</description>
{cats}  </item>""")
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>{sax.escape(site_name)}</title>
  <link>{site_url}{base}/</link>
  <atom:link href="{site_url}{base}/feed.xml" rel="self" type="application/rss+xml"/>
  <description>{sax.escape(blurb)}</description>
  <language>en</language>
{chr(10).join(items)}
</channel>
</rss>
"""


# -------------------------------------------------------- X comment system ---
#
# X (formerly Twitter) as a lightweight, unmoderated comment system for a
# published page: a pre-filled compose link turns "leave a comment" into a
# public reply that pings @Mr__Librarian, and a companion search link lets
# any reader find every comment anyone else left on that same URL. X hosts
# it, ranks it, and moderates the spam and abuse — this domain runs no
# comment backend at all. Shared here because every publication wants the
# identical mechanism off the identical handle (2026-09-09, Michael's call,
# replacing the per-post nudge each blog's own write-in form used to carry —
# that form still exists, nav-linked, for anything not tied to one entry).
#
# DELIBERATELY ONLY for a published page. A draft preview's URL is unlisted
# and meant for Michael's own proofreading pass — posting it publicly to X
# would advertise a page that isn't live yet. Each builder is responsible for
# not calling these on a draft; see build_travel.py's `_x_respond_nudge`
# (drafts keep the old form-based `_respond_nudge`) and build_finance.py's
# `_ask_nudge` (branches on `e["draft"]` itself). The Bible project (build.py)
# has no draft concept for chapter/dictionary/encyclopedia/atlas pages — every
# one it builds is already live — so it calls these unconditionally.
#
# TWO PHRASINGS, same mechanism. `x_comment_url` (travel/finance) pitches this
# as pushing back on something Michael wrote — a question or a correction.
# `x_note_url` (the Bible project) pitches the identical link as the reader's
# OWN public note or thought on a chapter/word/place — deliberately NOT the
# same wording as reader-notes.js's per-verse "Add note" button on those same
# pages, which is a *private*, browser-local highlight/note system with zero
# server involvement (see that file's own header comment). This is the
# opposite: public, shared, and hosted entirely by X. The two coexist by
# design — one is your own margin, the other is everyone's.
X_HANDLE = "Mr__Librarian"


def _x_intent_url(lead, title, url):
    """Shared body of x_comment_url/x_note_url below — same compose-link
    shape, just a different opening verb. Not part of the public API on its
    own; call one of the two named wrappers instead so a call site's intent
    (comment vs. note) is legible without opening this module."""
    # No quote marks wrapped around `title` here on purpose — this domain's
    # own titles routinely carry their own embedded quotation marks (a
    # title beginning "'Coded and Audited by AI,' and..." or wrapping its
    # own phrase in straight quotes), and a second, curly-quoted layer
    # around one of those collides into an ugly nested-quote mess. Stating
    # the title plainly avoids the collision unconditionally.
    text = f'{lead} {title}:\n\n{url}\n\n@{X_HANDLE}'
    return "https://x.com/intent/tweet?text=" + urllib.parse.quote(text)


def x_comment_url(title, url):
    """A pre-filled X compose link, phrased as a comment on `title`/`url`.

    Fully editable by whoever clicks it — this is a starting point, not a
    guarantee of what actually gets posted — but even untouched it reads as
    a coherent comment, seeds the canonical URL (X unfurls this into a
    link-preview card off the page's own Open Graph tags), and carries an
    @-mention so the post pings this account even if nothing else changes.
    """
    return _x_intent_url("Commenting on", title, url)


def x_note_url(title, url):
    """Same mechanism as x_comment_url, phrased as the reader's own public
    note on `title`/`url` rather than a comment/complaint — see the module
    section header above for why the Bible project uses this wording and
    travel/finance use the other."""
    return _x_intent_url("Note on", title, url)


def x_missed_url(url):
    """A pre-filled X compose link for the rundown box's own feedback channel —
    'did today's rundown miss something?' Same compose mechanism as
    x_comment_url/x_note_url above, but fixed wording rather than a per-item
    title, since the rundown box is one standing thing rather than a dated
    entry. `url` should be the rundown's canonical home (the Notebook front
    page), the same for every caller."""
    text = f"Did today's rundown miss something?\n\n{url}\n\n@{X_HANDLE}"
    return "https://x.com/intent/tweet?text=" + urllib.parse.quote(text)


def x_search_url(url):
    """A link to every X post mentioning this exact URL — the read side of
    the comment system above, so a reader can see what others already said
    without X ever telling this site who they are.

    Quoted for an exact-phrase match rather than a bag-of-words one (a bare
    URL's slashes and dots tokenize badly otherwise), and `f=live` (Latest,
    not Top) so a low-engagement reply on a small blog still surfaces
    instead of being ranked away by X's default relevance sort.
    """
    q = f'"{url}"'
    return "https://x.com/search?q=" + urllib.parse.quote(q) + "&f=live"


# ------------------------------------------------------------- agorai ---
# Since 2026-10-12 every post's conversation lives on Micwyn (micwyn.com), Michael's
# forum of "squares" where people and labeled AIs talk; it replaced the X comment
# buttons above. One conversation per article: the first reader to click starts it in
# `square`, and everyone after lands in the same thread (Micwyn matches on the URL).

AGORAI = "https://micwyn.com"


def agorai_discuss_url(url, title, square=None):
    q = {"url": url, "title": title}
    if square:
        q["s"] = square
    return AGORAI + "/discuss?" + urllib.parse.urlencode(q)


def agorai_discuss_box(title, url, square=None, label="💬 Discuss on Micwyn"):
    """The comment box every post carries: one button to its Micwyn conversation."""
    return ('<div class="respond"><div class="respond-actions">'
            '<a class="respond-btn respond-btn-primary" href="%s">%s</a>'
            '</div></div>' % (html.escape(agorai_discuss_url(url, title, square), quote=True), label))


# ---------------------------------------------------------------- redirects ---

def redirect_stub(to_url, *, title, note="", lang="en"):
    """A standing-in page for a URL that has moved.

    GitHub Pages serves static files and cannot issue a 301, so this is the only
    redirect available: an instant meta refresh, plus a canonical pointing at the
    new address, plus a visible link for anyone whose browser ignores both.
    Search engines treat an immediate meta refresh much like a permanent
    redirect — weaker than a real 301, but it passes the signal and it keeps an
    old link from dead-ending.
    """
    t = html.escape(title, quote=True)
    u = html.escape(to_url, quote=True)
    extra = f"<p>{html.escape(note)}</p>" if note else ""
    moved, said = ("Trasladado", "Esta entrada se ha trasladado.") if lang == "es" else ("Moved", "This entry has moved.")
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>{moved} — {t}</title>
<link rel="canonical" href="{u}"/>
<meta http-equiv="refresh" content="0; url={u}"/>
<style>
body{{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;
  background:#060b14;color:#e8eef7;font:17px/1.6 Georgia,serif;padding:24px;text-align:center}}
a{{color:#5eb3d6}}
</style>
</head>
<body>
<div>
  <p>{said}</p>
  {extra}
  <p><a href="{u}">{t} →</a></p>
</div>
</body>
</html>
"""


# ------------------------------------------------------------- amazon links ---

# One Amazon Associates tracking ID per publication (created 2026-09-17 in the
# Associates console, all under the one account). Per-blog IDs exist so the
# Associates report can say WHICH blog a click came from; the older
# `thwoneme-20` was the account's single catch-all and is no longer used here.
# The Notebook has no ID on purpose — nothing there mentions products.
# SWITCHED OFF 2026-10-13 (Michael's call): the blogs are frozen and their posts now live on Micwyn,
# whose Amazon links carry the Ledger ID (agorai functions/_lib/format.js). An empty table builds
# every Amazon link plain (no tag, no "sponsored") and drops the footer disclosure. To turn a blog
# back on, put its ID back here.
AMAZON_TAGS = {}

# Amazon's own required wording (Operating Agreement §5), in the two languages
# this domain publishes. Keep the sentence verbatim — it is the one line Amazon's
# compliance check looks for.
AMAZON_DISCLOSURE = {
    "en": "As an Amazon Associate I earn from qualifying purchases.",
    "es": "En calidad de Afiliado de Amazon, obtengo ingresos por las compras "
          "adscritas que cumplen los requisitos aplicables.",
}

_A_TAG_RE = re.compile(r"<a\s[^>]*>", re.I)
_HREF_RE = re.compile(r'href="([^"]*)"', re.I)
_REL_RE = re.compile(r'\srel="[^"]*"', re.I)
_AMAZON_HOST_RE = re.compile(r"^https?://(www\.)?amazon\.[a-z.]+/", re.I)
_AMZN_SHORT_RE = re.compile(r"^https?://amzn\.to/", re.I)


def paid_amazon_link(body_html, tag):
    """An Amazon link that carries one of our tags: only then does the footer disclosure show."""
    return bool(tag) and has_amazon_link(body_html)


def has_amazon_link(body_html):
    """True when the body carries any Amazon link at all — a full amazon.com
    URL or an `amzn.to` short link (whose tag is baked in and can't be read
    from here). Drives the footer disclosure: it appears on a publication the
    moment one of its entries links to Amazon, and not before."""
    for a in _A_TAG_RE.findall(body_html):
        m = _HREF_RE.search(a)
        if m and (_AMAZON_HOST_RE.match(m.group(1)) or _AMZN_SHORT_RE.match(m.group(1))):
            return True
    return False


def tag_amazon_links(body_html, tag):
    """Append the publication's tracking ID to every full amazon.com link in an
    entry body, replacing any `tag=` already on the URL, and mark the anchor
    `rel="sponsored nofollow noopener"` (Google asks for `sponsored` on paid
    links; a missing `rel` on an affiliate link is the kind of thing that costs
    a small site more than the link earns).

    Runs at build time, so an entry is written with a plain product URL
    (`https://www.amazon.com/dp/B0XXXXXXXX`) and never has to know the tag.
    `amzn.to` short links are left untouched: their tag is baked into the
    redirect and can't be rewritten — resolve one to its `/dp/` URL instead.
    Any other `<a>` is returned byte-identical. With no tag (affiliate links switched off), an
    Amazon link is written plain: any `tag=` removed and `rel="nofollow noopener"`."""
    def fix(m):
        a = m.group(0)
        h = _HREF_RE.search(a)
        if not h or not _AMAZON_HOST_RE.match(h.group(1)):
            return a
        url = h.group(1)
        parts = urllib.parse.urlsplit(url)
        q = [(k, v) for k, v in urllib.parse.parse_qsl(parts.query, keep_blank_values=True)
             if k != "tag"]
        if tag:
            q.append(("tag", tag))
        url = urllib.parse.urlunsplit(parts._replace(query=urllib.parse.urlencode(q)))
        a = a[:h.start(1)] + html.escape(url, quote=True) + a[h.end(1):]
        a = _REL_RE.sub("", a)
        return a[:-1] + (' rel="sponsored nofollow noopener">' if tag else ' rel="nofollow noopener">')
    return _A_TAG_RE.sub(fix, body_html)


def affiliate_note_missing(body_html):
    """True when an entry links to Amazon but never says so in its own text.

    The travel blog's first entry promised that if a link ever paid, "it would
    say so plainly where it happened" — the Ledger's Coldcard entry honoured
    that with a `.half-note` naming the link. This makes the promise a build
    check rather than a memory: an Amazon link with no sentence containing the
    word "affiliate" refuses the build. The footer disclosure is Amazon's
    requirement; this one is the site's own."""
    if not AMAZON_TAGS:                       # nothing is paid while affiliate links are off
        return False
    return has_amazon_link(body_html) and "affiliate" not in plain_text(body_html).lower()


# ------------------------------------------------------------ structured data ---

def ld_script(obj):
    """One schema.org object as a <script type="application/ld+json"> tag.

    Strings going in must already be PLAIN text, not HTML — JSON-LD is not
    HTML, and a front-matter "&amp;" passed through raw reaches Google as a
    literal "&amp;" (the travel blog paid for that one; see build_travel.py).
    `</` is escaped so a title can never close the script element early."""
    body = json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")
    return '<script type="application/ld+json">%s</script>' % body
