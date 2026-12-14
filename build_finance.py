#!/usr/bin/env python3
"""Build /finance/ — a standing board of the world's largest assets by market cap.

    python3 build_finance.py

STANDARD LIBRARY ONLY, deliberately. The network lives in tools/fetch_asset_board.py,
which writes source/finance/asset_board.json; this reads that file and renders HTML.
Keeping the split means the build has no dependencies to install, cannot fail on a
Yahoo outage, and works offline — and it is the same property build_travel.py has.

FIVE PUBLICATIONS, ONE DOMAIN
─────────────────────────────
mistertranslation.com serves five separate things: the Bible project, now at
/bible.html (build.py — moved off the bare root 2026-09-09), The Librarian Abroad
at /travel/ (build_travel.py), The Librarian's Regimen at /health/
(build_health.py — health, nutrition and medicine; added 2026-09-10, a copy of
this file's WRITING half with none of its boards), The Librarian's Notebook at
/notebook/ (build_notebook.py — the general-purpose commonplace book, added
2026-09-11; the `notes`-tagged non-money pieces that had been landing HERE are
what it exists for — new ones go there), and this at /finance/. The two blogs LINK TO EACH
OTHER (Michael's call, 2026-08-07) — nav, footer, and the odd entry-to-entry
reference. ⚠️ 2026-09-09: the old "Bible project links to neither and is linked
from neither" isolation rule is RETIRED (Michael's call — he'd stopped worrying
about the cross-linking concern that motivated it). The bare domain root is now a
hand-written 3-card hub (index.html, no builder of its own) linking to all three —
this board, the travel blog, and the Bible project's new bible.html home. None of
that changed anything inside finance/ itself; this note is just no longer true.
⚡ 2026-09-18 (Michael's call): the Bible project also joined SIBLINGS directly,
so this board's footer now links straight to it rather than only via the hub.

This builder writes ONLY inside finance/ and never globs or deletes anywhere else,
which is the same discipline that lets the other two coexist safely. build.py's only
glob is a read-only meta-description audit scoped to the repo root plus dict/, ency/,
atlas/ and routes/ — it has never touched travel/ and will not touch finance/.

RENAMING
────────
Edit SITE_NAME / TAGLINE / BLURB below. Nothing else hardcodes the name.
"""
from __future__ import annotations

import collections
import datetime as dt
import html
import json
import math
import os
import re
import sys
import urllib.parse
from datetime import datetime, timezone

import blogkit

SITE_NAME = "The Librarian's Ledger"
PRIVACY_URL = "https://mistertranslation.com/privacy.html"   # the site-wide policy at the hub root
TAGLINE = "What the world's money is actually in"
BLURB = ("A standing count of the largest assets on earth — gold, silver, the biggest "
         "public companies, and Bitcoin — ranked by what the market says they are worth, "
         "and refreshed through the day.")
# The writing index and the feed describe the PUBLICATION, not the board: by
# 2026-09-18 the Ledger carried 36 entries and its own front-page description
# (and the hub card's) still only mentioned the asset count. BLURB stays the
# board's description (board.html); this one is what search and the feed see.
WRITING_BLURB = ("Writing on Bitcoin, money, and the people who regulate it — read from "
                 "the filings and the footnotes — plus a standing board of the world's "
                 "biggest assets, gold, silver, the largest companies and Bitcoin, ranked "
                 "by what the market says they're worth.")

# Moved to its own subdomain 2026-10-10 (m8k.io umbrella): the blog lives at the
# root of ledger.m8k.io, and mistertranslation.com/finance/* 301s there (cf/mt-redirects.js).
BASE_URL = "https://ledger.m8k.io/"
# Bitcoin's encyclopedia entry on Micwyn (Michael 2026-12-14: clicking "Bitcoin" on a Bitcoin board should open it).
BITCOIN_ENTRY = "https://micwyn.com/t/1497/bitcoin"
BTC_WORD = ('<a class="btc-word" href="%s" title="Bitcoin in Micwyn&#x27;s encyclopedia">Bitcoin</a>' % BITCOIN_ENTRY)
BTC_ENTRY_LINE = ('  <p class="btc-entry-line">📖 <a href="%s">Bitcoin in Micwyn&#x27;s encyclopedia</a> ›</p>\n'
                  % BITCOIN_ENTRY)
# The holders on the Treasuries and CEBE boards that have a Micwyn encyclopedia entry (Michael 2026-12-14: link what we
# can). Keyed by the row's `name` exactly as the seed files spell it → (thread id, the entry's title). Only entries
# checked to be about that same holder; a name without one stays plain text. More are requested on Micwyn: add each
# here once its entry is published (find it on https://micwyn.com/s/encyclopedia).
MICWYN_ENTRIES = {
    "Strategy (MicroStrategy)": (1934, "Strategy Inc."),
    "Strive Asset Management": (1936, "Strive Inc."),   # the listed parent (ASST) that holds the bitcoin
    "Metaplanet": (3970, "Metaplanet"),
    "Tesla": (3685, "Tesla, Inc."),
    "Tether Holdings": (3938, "Tether"),
    "United States": (3541, "United States"),
    "China": (3569, "China"),
    "United Kingdom": (3571, "United Kingdom"),
    "Ukraine": (3877, "Ukraine"),
    "India": (3492, "India"),
}
TREASURY_COMPANY_ENTRY = ("https://micwyn.com/t/1928", "Bitcoin treasury company")
BITCOIN_ETF_ENTRY = ("https://micwyn.com/t/1985", "Bitcoin exchange-traded fund")


def _entry_name(name):
    """A holder's name, linked to its Micwyn encyclopedia entry when it has one (MICWYN_ENTRIES)."""
    e = MICWYN_ENTRIES.get(name)
    if not e:
        return esc(name)
    return (f'<a class="ent" href="https://micwyn.com/t/{e[0]}" '
            f'title="{esc(e[1])} in Micwyn&#x27;s encyclopedia">{esc(name)}</a>')


def _entries_line(*links):
    """'📖 In Micwyn's encyclopedia: Bitcoin · Bitcoin treasury company ›' — BTC_ENTRY_LINE with more than one entry."""
    parts = " · ".join(f'<a href="{href}">{esc(title)}</a>' for href, title in links)
    return f'  <p class="btc-entry-line">📖 In Micwyn&#x27;s encyclopedia: {parts} ›</p>\n'
SITE_URL = "https://ledger.m8k.io"
BASE = ""
# The top-left mark is now "m8k" (2026-10-10), linking to the m8k.io front door.
HUB_URL = "https://m8k.io"   # the m8k mark at the top of every page (was the Mister Library hub)
# GoatCounter keeps recording under /finance/… so view counts continue unbroken
# and never collide with the hub's paths on the shared "mistertranslation" site.
STATS_PREFIX = "/finance"
# Branded default link-preview image, the same 1200x630 card the Bible site and
# The Librarian Abroad each carry (img/og-default.png on both). Regenerated by
# every build (see _render_default_card) so it can't drift from the wordmark.
OG_IMAGE = f"{SITE_URL}{BASE}/img/og-default.png"

# Cookie-less, no-consent-banner analytics, same account as the Bible site and
# The Librarian Abroad so there's one dashboard for all three (see
# build.py / build_travel.py — same code, same rationale). Set to None to
# disable entirely.
GOATCOUNTER_CODE = "mistertranslation"
ADSENSE_CLIENT = "ca-pub-2001206283779660"   # Google AdSense publisher id (pub-2001…, swapped 2026-09-18 — the 2026-09-17 pub-7435… account was duplicate-flagged); the tag rides with the GoatCounter script into every <head>

# The Ledger's front-matter vocabulary. Deliberately NOT the travel blog's: an
# entry here has no stars, no subject and no place, because it is writing about
# money rather than a review of somewhere you can go.
#
# `live: true` opts a single entry into the substitution pass in
# _render_live_entry() below — its body may contain {{BTC_*}} tokens that get
# replaced with figures freshly derived from asset_board.json on EVERY build,
# so the entry rebuilds itself hourly right alongside the board. Every other
# entry ignores this key entirely; a body with no tokens is untouched by it.
KNOWN_KEYS = {"title", "date", "time", "updated", "tags", "summary", "meta_desc",
              "hero", "hero_alt", "hero_credit", "draft", "live", "ads"}
REQUIRED_KEYS = {"title", "date", "summary"}
META_DESC_MAX = 155
META_DESC_MIN = 70

# A tag page listing a single entry is a near-duplicate of that entry: nothing
# for a searcher to land on that the entry itself doesn't already answer. The
# pages are still BUILT and still work — a reader clicking a tag gets what they
# asked for — they are just held back from the index (and out of the sitemap)
# until enough entries share the tag to make the page its own answer.
TAG_INDEX_MIN = 2

# The front-page tag filter bar (mirrors build_travel.py's chip bar, same
# reasoning): chips let a reader narrow the front page to one topic in place,
# alongside — not instead of — the permanent per-tag pages above (still
# linked from every entry's own tag chips and from tags.html). A tag earns a
# visible chip by RECURRING more than once; the rest fold behind a "+N more"
# disclosure, or a young blog's one-off tags (measured: 5 entries, 37 tags)
# would outnumber the entries themselves.
TAG_BAR_MIN_COUNT = 2
TAG_BAR_MAX_CHIPS = 18

# How many tiles show on the front page before older ones rotate into the
# Archive list below — the standing pages (Asset Board, Bitcoin Board,
# Treasuries) count against this limit exactly like entries do, sorted into
# the same pool by the same date (see build_front / _parse_generated_date).
# No special-casing: a standing page whose fetcher stalls and stops
# refreshing genuinely ages and can rotate out, same as an old entry would.
# Nothing is ever lost either way — a tile that rotates out moves to the
# Archive list, one click further down, same as it would on the travel
# blog's own index.
FRONT_TILE_LIMIT = 6

# The sibling publications, PLUS the Bible/Translation project itself as of
# 2026-09-18 (Michael's call) — it had been reachable only via the root hub
# since the hub replaced the old "Bible links to neither" isolation rule
# 2026-09-09; this is the first direct blog→Bible link.
# Was a single SIBLING_NAME/SIBLING_URL pair until 2026-09-10, when The
# Librarian's Regimen (/health/, build_health.py) became the fourth
# publication on the domain and the footer had to carry two; The Librarian's
# Notebook (/notebook/, build_notebook.py) made it three on 2026-09-11.
SIBLINGS = (
    ("The Librarian Abroad", "https://abroad.m8k.io/"),
    ("The Librarian's Regimen", "https://regimen.m8k.io/"),
    ("The Librarian's Notebook", "https://notebook.m8k.io/"),
    ("Mister Translation", "https://mistertranslation.com/"),
    ("Eight Miles West", "https://west.m8k.io/"),
)

# The same FormSubmit endpoint the travel blog posts to, so both publications
# land in one inbox; `_subject` is what tells them apart. Reusing it is safe on
# both counts that matter: a shared inbox is not a shared page, so it creates no
# public link between the sites, and the hash is already committed in
# build_travel.py in this same public repo, so nothing new is exposed.
#
# A form rather than comments, for the reasons set out at length in
# build_travel.py: a static site has no backend, and every real comment system
# means ads, a GitHub account, or a server to keep alive — plus a permanent
# spam-moderation chore on a publication written irregularly by design.
FORM_ENDPOINT = "https://formsubmit.co/cea4e687d42ed1897e3ccd3753c4d75c"


ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "source", "finance", "asset_board.json")
BTC_SRC = os.path.join(ROOT, "source", "finance", "bitcoin_stats.json")
TREASURIES_SRC = os.path.join(ROOT, "source", "finance", "treasuries.json")
CEBE_SRC = os.path.join(ROOT, "source", "finance", "cebe.json")
CRYPTO_SRC = os.path.join(ROOT, "source", "finance", "crypto_heatmap.json")
SCREENER_SRC = os.path.join(ROOT, "source", "finance", "crypto_screener.json")
MONEY_WORLDWIDE_SRC = os.path.join(ROOT, "source", "finance", "money_worldwide.json")
OUT = os.path.join(ROOT, "finance")
ENTRY_SRC = os.path.join(ROOT, "source", "finance")

# Bitcoin amber (2026-09-03, Michael's call — was steel cyan #5eb3d6). Still
# deliberately NOT green or red: the table uses those semantically for up and down,
# and an accent that collides with them makes a rising row unreadable.
#
# ⚠️ The one thing to preserve if this ever changes again: this publication and
# The Librarian Abroad share a nav, and the sibling link renders in that blog's own
# accent (#e8865c, a soft terracotta). Amber and terracotta are far enough apart to
# stay legible side by side — a softer orange here would not be.
ACCENT = "#f7931a"

SHARE_JS_VER = blogkit.asset_ver(OUT, "share.js")
READBAR_JS_VER = blogkit.asset_ver(OUT, "reading-bar.js")   # the reading-progress line (2026-11-24)

# The Ledger's email list (2026-09-21) — a Substack publication used ONLY as a
# mailing list + subscribe page, not as a second place this blog gets written.
# See _subscribe_box() and privacy.html §5.
#
# ⚡ 2026-09-21 — every "Subscribe" trigger opens SUBSTACK_EMBED_URL in an
# on-page modal (see _subscribe_modal()) rather than navigating away, so the
# reader never leaves the article. Substack's own /embed iframe is a fixed
# white box with no theming hook — it would clash badly rendered inline in
# the page flow against this site's dark palette, but reads fine as a small
# floating card over a dimmed backdrop, which is what the modal gives it.
# The underlying <a href=SUBSTACK_SUBSCRIBE_URL> is kept as the real,
# JS-off fallback (same "works with JS off" posture as the rest of the
# site's forms) — the iframe itself is only ever requested lazily, on the
# first actual click, never preloaded on every pageview.
SUBSTACK_SUBSCRIBE_URL = "https://misterlibrarian.substack.com/subscribe"
SUBSTACK_EMBED_URL = "https://misterlibrarian.substack.com/embed"

# Monogram colours for anything with no cached logo. Picked by name hash so a given
# company always gets the same one.
MONO = ["#5eb3d6", "#c98f5e", "#8f8fd6", "#5ec98f", "#c95e8f", "#c9b45e"]


# ─────────────────────────────────────────────────────────── formatting helpers ──

def money_cap(v):
    """29895000000000.0 -> '$29.895 T'."""
    if v >= 1e12:
        return f"${v / 1e12:,.3f} T"
    if v >= 1e9:
        return f"${v / 1e9:,.1f} B"
    return f"${v / 1e6:,.0f} M"


def money_full(v):
    """29895000000000.0 -> '$29,895,000,000,000' — the un-abbreviated sibling of
    money_cap(), for the Money Worldwide board only (Michael's call, 2026-09-08:
    "better to see the big number than just the T"). Rounds to the nearest whole
    dollar (real trailing digits from the source, not manufactured zeros) rather
    than truncating to a 3-sig-fig "T"/"B" notation. Deliberately not used by
    money_cap()'s other callers (Treasuries/CEBE/the Asset Board/etc.) — those
    boards were built around the abbreviated form and this isn't meant to
    change them."""
    return f"${v:,.0f}"


def money_px(v):
    """Prices: comma-grouped whole dollars once they are large enough not to need cents."""
    return f"${v:,.0f}" if v >= 1000 else f"${v:,.2f}"


def crypto_px(v):
    """Same idea as money_px, but for the Crypto Heat Map, where a fixed two
    decimals would print PEPE and SHIB as "$0.00" — indistinguishable from
    genuinely worthless. Below $1, show ~4 significant figures instead of a
    fixed decimal count, so a $0.0000036 coin reads as that, not as zero."""
    if v is None:
        return "—"
    if v >= 1000:
        return f"${v:,.0f}"
    if v >= 1:
        return f"${v:,.2f}"
    if v <= 0:
        return "$0"
    decimals = 3 - math.floor(math.log10(v))
    return f"${v:.{decimals}f}"


def pct(v):
    return "—" if v is None else f"{v:+.2f}%"


def abbrev_num(v):
    """29895000000 -> '29.90B' — like money_cap but no $ prefix and no fixed
    3-decimal T tier, for quantities (coin supply) rather than dollar amounts."""
    if v is None:
        return "—"
    if v >= 1e12:
        return f"{v / 1e12:,.2f}T"
    if v >= 1e9:
        return f"{v / 1e9:,.2f}B"
    if v >= 1e6:
        return f"{v / 1e6:,.2f}M"
    if v >= 1e3:
        return f"{v / 1e3:,.2f}K"
    return f"{v:,.0f}"


def _logo_slug(domain):
    """Must match slug() in tools/finance_logos.py."""
    return domain.split(".")[0].lower()


# tools/finance_logos.py's two sources return different formats: Google's s2
# service is a real PNG, DuckDuckGo's icon service is an actual .ico despite
# the URL ending in one image extension either way. Checked in this order —
# whichever the fetcher actually saved is the one on disk.
_LOGO_EXTS = ("png", "ico")


def _cached_logo_img(domain):
    """The <img> tag for a cached logo, or None if nothing's cached for this
    domain under either extension. Centralised so mark() and treasury_mark()
    can't drift on which extensions they know to look for."""
    if not domain:
        return None
    slug = _logo_slug(domain)
    for ext in _LOGO_EXTS:
        if os.path.exists(os.path.join(OUT, "img", f"{slug}.{ext}")):
            return (f'<img class="mk" src="img/{esc(slug)}.{ext}" alt="" '
                    f'width="28" height="28" loading="lazy"/>')
    return None


# Must match CRYPTO_LOGO_EXTS / crypto_slug() in tools/finance_logos.py.
_CRYPTO_LOGO_EXTS = ("png", "jpg", "jpeg", "webp")


def _crypto_logo_slug(coin_id):
    return f"crypto-{coin_id}"


def _cached_crypto_logo_img(coin_id):
    """The <img> tag for a cached CoinGecko coin logo, or None if nothing's
    cached for this coin id under any extension. A coin's logo is fetched
    straight from its own CoinGecko CDN URL (see fetch_crypto_logos() in
    tools/finance_logos.py) rather than guessed at via a domain favicon — a
    coin has no "domain" the way a company does."""
    if not coin_id:
        return None
    slug = _crypto_logo_slug(coin_id)
    for ext in _CRYPTO_LOGO_EXTS:
        if os.path.exists(os.path.join(OUT, "img", f"{slug}.{ext}")):
            return (f'<img class="mk" src="img/{esc(slug)}.{ext}" alt="" '
                    f'width="28" height="28" loading="lazy"/>')
    return None


def esc(s):
    return html.escape(str(s), quote=True)


# ────────────────────────────────────────────────────────────────── components ──

def sparkline(vals, width=132, height=30):
    """A 30-day close series as an inline SVG polyline.

    Inline rather than an <img> because it is a handful of bytes, needs no request,
    and inherits the page's colours. Coloured by the direction of the whole window,
    which is what the shape is actually telling you.
    """
    pts = [v for v in (vals or []) if isinstance(v, (int, float))]
    if len(pts) < 2:
        return '<span class="nosp">—</span>'
    lo, hi = min(pts), max(pts)
    span = (hi - lo) or 1.0
    step = width / (len(pts) - 1)
    coords = " ".join(
        f"{i * step:.1f},{height - 3 - ((v - lo) / span) * (height - 6):.1f}"
        for i, v in enumerate(pts))
    up = pts[-1] >= pts[0]
    colour = "#4ade80" if up else "#f87171"
    return (f'<svg class="spark" viewBox="0 0 {width} {height}" width="{width}" '
            f'height="{height}" aria-hidden="true" focusable="false">'
            f'<polyline points="{coords}" fill="none" stroke="{colour}" '
            f'stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/></svg>')


def mark(a):
    """Logo, emoji, or a coloured monogram — in that order of preference."""
    img = _cached_logo_img(a.get("domain"))
    if img:
        return img
    if a.get("emoji"):
        return f'<span class="mk mk-e" aria-hidden="true">{esc(a["emoji"])}</span>'
    name = a.get("name", "?")
    colour = MONO[sum(ord(c) for c in name) % len(MONO)]
    return (f'<span class="mk mk-m" aria-hidden="true" '
            f'style="background:{colour}22;color:{colour};border-color:{colour}55">'
            f'{esc(name[0].upper())}</span>')


def row(a, btc_rank):
    is_btc = a.get("symbol") == "BTC"
    is_metal = a.get("kind") == "metal"
    cls = " class=\"btc\"" if is_btc else (" class=\"metal\"" if is_metal else "")
    ch = a.get("change_pct")
    ch_cls = "flat" if ch is None else ("up" if ch >= 0 else "down")
    return f"""      <tr{cls}>
        <td class="rk">{a['rank']}</td>
        <td class="as"><span class="asw">{mark(a)}<span class="nm"><span class="n1">{esc(a['name'])}</span><span class="n2">{esc(a['symbol'])}</span></span></span></td>
        <td class="mc">{money_cap(a['market_cap'])}</td>
        <td class="px">{money_px(a['price'])}</td>
        <td class="ch {ch_cls}">{pct(ch)}</td>
        <td class="sp">{sparkline(a.get('spark'))}</td>
        <td class="wh">{esc(a.get('country') or '')}</td>
      </tr>"""



# ──────────────────────────────────────────────────────────── bitcoin, live ──
#
# The one entry in this publication whose numbers are correct only for an
# instant — see source/finance/2026-08-08-how-many-bitcoins-are-there.html.
# Its whole point is that Bitcoin's supply is exact arithmetic, not an
# estimate, so the entry rebuilds that arithmetic from board data on every
# run instead of freezing it at publish time. Everything here is pure — no
# network, nothing yfinance-shaped — because compute() in
# tools/fetch_asset_board.py already did the one thing that needed a network
# call (the live block height) and stamped its result into
# asset_board.json's `constants`. This just does arithmetic on that output.

# Bitcoin's true spendable maximum supply. A fixed mathematical constant —
# see tools/fetch_asset_board.py's _btc_supply_sats() for the derivation —
# not something that needs recomputing each run. 50 BTC under the
# "20,999,999.9769" figure quoted almost everywhere: that number includes
# the genesis block's nominal reward, which was never actually spendable.
BTC_TRUE_MAX = 20_999_949.9769
BTC_HALVING_INTERVAL = 210_000
BTC_INITIAL_SUBSIDY = 50.0
BTC_ZERO_REWARD_BLOCK = 33 * BTC_HALVING_INTERVAL   # 6,930,000

# Every halving to date, exact — historical fact, not an estimate, sourced
# from the blocks' own timestamps. Anything past the last entry here is in
# the future and gets extrapolated at Bitcoin's nominal 10-minutes-a-block
# target instead, by _btc_era_date() below, which is careful to say so.
BTC_KNOWN_HALVINGS = [
    (0, dt.date(2009, 1, 3)),          # genesis block
    (210_000, dt.date(2012, 11, 28)),  # 1st halving: 50 -> 25 BTC
    (420_000, dt.date(2016, 7, 9)),    # 2nd halving: 25 -> 12.5 BTC
    (630_000, dt.date(2020, 5, 11)),   # 3rd halving: 12.5 -> 6.25 BTC
    (840_000, dt.date(2024, 4, 20)),   # 4th halving: 6.25 -> 3.125 BTC
]


def _btc_era_date(block):
    """(date, is_exact) for the block height a halving era starts at.

    Exact for every era that has already happened (the dates above, straight
    off the chain). For a future era this extrapolates from the last known
    halving at Bitcoin's nominal 10-minutes-a-block target — real block
    times vary, so `is_exact=False` is the whole reason this returns a pair
    instead of just a date: every caller has to decide how to label a guess.
    """
    for b, d in BTC_KNOWN_HALVINGS:
        if b == block:
            return d, True
    last_b, last_d = BTC_KNOWN_HALVINGS[-1]
    if block < last_b:
        for (b0, d0), (b1, d1) in zip(BTC_KNOWN_HALVINGS, BTC_KNOWN_HALVINGS[1:]):
            if b0 <= block <= b1:
                frac = (block - b0) / (b1 - b0)
                return d0 + dt.timedelta(days=(d1 - d0).days * frac), True
        return last_d, True
    minutes = (block - last_b) * 10
    return last_d + dt.timedelta(minutes=minutes), False


def _btc_live_stats(board):
    """Everything the live entry's tokens need, derived from board data — or
    None if the board can't supply the one thing that can't be derived (a
    live block height), in which case the caller leaves the entry as it last
    successfully built rather than publish a broken or misleading page.
    Mirrors the fail-safe fetch_asset_board.py already uses: a bad run keeps
    the last good output instead of going blank.
    """
    consts = board.get("constants", {})
    supply = consts.get("btc_circulating")
    height = consts.get("btc_block_height")
    if supply is None or height is None:
        return None

    remaining = BTC_TRUE_MAX - supply
    pct = supply / BTC_TRUE_MAX * 100
    epoch = height // BTC_HALVING_INTERVAL
    reward = BTC_INITIAL_SUBSIDY / (2 ** epoch) if epoch < 40 else 0.0
    next_block = (epoch + 1) * BTC_HALVING_INTERVAL
    blocks_to_go = next_block - height
    months_to_go = blocks_to_go * 10 / 60 / 24 / 30.44
    zero_date, _ = _btc_era_date(BTC_ZERO_REWARD_BLOCK)

    return {
        "supply": supply,
        "height": height,
        "pct": pct,
        "remaining": remaining,
        "epoch": epoch,
        "reward": reward,
        "next_halving_block": next_block,
        "blocks_to_go": blocks_to_go,
        "months_to_go": months_to_go,
        "daily_new": reward * 144,
        "daily_next": (reward / 2) * 144,
        "zero_reward_year": zero_date.year,
        "stamp": board.get("generated", "recently"),
    }


def _btc_era_bar_label(era):
    """'2012–2016' for a settled era, '2024–~2028' for the current one (a
    known start, an estimated end), '~2028–~2032' once both ends are
    guesses. Every bar gets one of these — the hand-drawn original this
    replaces only ever labelled the first bar, which was a real bug.
    """
    start, start_exact = _btc_era_date(era * BTC_HALVING_INTERVAL)
    end, end_exact = _btc_era_date((era + 1) * BTC_HALVING_INTERVAL)
    lo = str(start.year) if start_exact else "~%d" % start.year
    hi = str(end.year) if end_exact else "~%d" % end.year
    return "%s–%s" % (lo, hi)


def _btc_supply_bar_svg(stats):
    """The 'how much of it exists' bar, regenerated from live stats on every
    build. Same house style as the rest of this publication's figures — dark
    card, Georgia serif, bitcoin-orange fill — just computed now instead of
    hand-drawn, because the numbers move.
    """
    pct = stats["pct"]
    mined_w = 760 * pct / 100
    return ("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 340" role="img"
     aria-label="Bar showing Bitcoin's total possible supply: %(pct).2f percent, or
     %(supply)s coins, already mined; the remaining coins, about %(remaining)s, still to
     be created">
  <rect width="900" height="340" fill="#0a0f1a"/>
  <text x="70" y="42" font-family="Georgia, 'Times New Roman', serif" font-size="21"
        fill="#e8dfd2">Bitcoin's total possible supply, right now</text>
  <text x="70" y="88" font-family="ui-sans-serif, system-ui, sans-serif" font-size="12"
        letter-spacing="0.12em" fill="#f7931a">ALREADY MINED</text>
  <text x="70" y="110" font-family="Georgia, 'Times New Roman', serif" font-size="19"
        font-weight="bold" fill="#e8dfd2">%(supply)s BTC</text>
  <rect x="70" y="126" width="760" height="60" rx="10" fill="#161f2e"/>
  <rect x="70" y="126" width="%(mined_w).2f" height="60" rx="10" fill="#f7931a" opacity="0.92"/>
  <rect x="70" y="126" width="760" height="60" rx="10" fill="none"
        stroke="rgba(255,255,255,.12)" stroke-width="1.5"/>
  <text x="410" y="162" text-anchor="middle" font-family="Georgia, 'Times New Roman', serif"
        font-size="22" font-weight="bold" fill="#0a0f1a">%(pct).2f%% already exists</text>
  <line x1="70" y1="204" x2="830" y2="204" stroke="rgba(255,255,255,.18)" stroke-width="1.5"/>
  <line x1="450" y1="199" x2="450" y2="209" stroke="rgba(255,255,255,.18)" stroke-width="1.5"/>
  <text x="70" y="228" font-family="Georgia, serif" font-size="13.5" fill="#94a3b8">0</text>
  <text x="450" y="228" text-anchor="middle" font-family="Georgia, serif" font-size="13.5"
        fill="#94a3b8">10,500,000</text>
  <text x="830" y="228" text-anchor="end" font-family="Georgia, serif" font-size="13.5"
        fill="#94a3b8">≈21,000,000 — the hard cap</text>
  <text x="830" y="278" text-anchor="end" font-family="ui-sans-serif, system-ui, sans-serif"
        font-size="12" letter-spacing="0.12em" fill="#94a3b8">STILL TO BE MINED</text>
  <text x="830" y="300" text-anchor="end" font-family="Georgia, 'Times New Roman', serif"
        font-size="17" fill="#e8dfd2">%(remaining)s BTC — over roughly the next 114 years</text>
  <text x="70" y="326" font-family="Georgia, serif" font-size="14" fill="#94a3b8"
        font-style="italic">As of block %(height)s. That bar's right edge ticks a little
  further every ten minutes, forever slowing, never quite finishing.</text>
</svg>""") % {
        "pct": pct, "supply": "{:,.0f}".format(stats["supply"]),
        "remaining": "{:,.0f}".format(stats["remaining"]),
        "height": "{:,}".format(stats["height"]), "mined_w": mined_w,
    }


def _btc_halving_staircase_svg(stats):
    """The reward-by-era staircase, with a real date range under EVERY bar
    (not just the first — a bug in the hand-drawn original this replaces)
    and the current era pointed out live.
    """
    max_h = 230.0
    bars = []
    for era in range(8):
        reward = BTC_INITIAL_SUBSIDY / (2 ** era)
        h = max_h * reward / BTC_INITIAL_SUBSIDY
        x = 70 + era * 95
        y = 340 - h
        label = _btc_era_bar_label(era)
        is_current = era == stats["epoch"]
        reward_s = "{:g}".format(reward)
        fill_op = "0.95" if is_current else "0.85"
        # Cream, not the site accent: the bars are already bitcoin-orange, so
        # since the accent went amber (2026-09-03) an accent-coloured marker
        # would be invisible against the very bar it is meant to single out.
        stroke = ' stroke="#e8dfd2" stroke-width="2.5"' if is_current else ""
        bars.append(
            '<rect x="%.1f" y="%.2f" width="70" height="%.2f" rx="3" '
            'fill="#f7931a" opacity="%s"%s/>' % (x, y, h, fill_op, stroke))
        # A short bar can't hold its own reward label inside it, so short
        # bars get the number below (next to the date range); only the two
        # tallest get it inside, in dark text on the orange fill.
        if h > 40:
            bars.append(
                '<text x="%.1f" y="%.2f" text-anchor="middle" '
                'font-family="Georgia, serif" font-size="14" font-weight="bold" '
                'fill="#0a0f1a">%s</text>' % (x + 35, y + 20, reward_s))
        else:
            bars.append(
                '<text x="%.1f" y="357" text-anchor="middle" font-family="Georgia, serif" '
                'font-size="11.5" fill="#94a3b8">%s</text>' % (x + 35, reward_s))
        bars.append(
            '<text x="%.1f" y="373" text-anchor="middle" '
            'font-family="ui-sans-serif, system-ui, sans-serif" font-size="10.5" '
            'fill="#6e7d92">%s</text>' % (x + 35, label))
        if is_current:
            bars.append(
                '<line x1="%.1f" y1="285" x2="%.1f" y2="%.2f" stroke="#e8dfd2" '
                'stroke-width="1.6"/>'
                '<text x="%.1f" y="255" text-anchor="middle" '
                'font-family="ui-sans-serif, system-ui, sans-serif" font-size="12.5" '
                'font-weight="bold" letter-spacing="0.08em" fill="#e8dfd2">WE ARE '
                'HERE</text>'
                '<text x="%.1f" y="273" text-anchor="middle" font-family="Georgia, serif" '
                'font-size="13.5" fill="#e8dfd2">%s BTC / block</text>'
                % (x + 35, x + 35, y - 15, x + 35, x + 35, reward_s))
    bars_svg = "\n  ".join(bars)
    return ("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 460" role="img"
     aria-label="Staircase chart of Bitcoin's block reward across eight eras, each exactly
     half the one before, with a real date range under every bar and the current era
     marked WE ARE HERE">
  <rect width="900" height="460" fill="#0a0f1a"/>
  <text x="450" y="46" text-anchor="middle" font-family="Georgia, 'Times New Roman', serif"
        font-size="21" fill="#e8dfd2">Every halving is worth exactly half of the one before it</text>
  <text x="450" y="70" text-anchor="middle" font-family="Georgia, serif" font-size="14"
        fill="#94a3b8" font-style="italic">block reward, by era — each era is 210,000 blocks,
  roughly four years</text>
  <line x1="60" y1="340" x2="880" y2="340" stroke="rgba(255,255,255,.22)" stroke-width="1.5"/>
  %(bars)s
  <line x1="812" y1="339" x2="850" y2="339" stroke="rgba(255,255,255,.18)" stroke-width="1.2"
        stroke-dasharray="2,4"/>
  <text x="830" y="400" text-anchor="middle" font-family="Georgia, serif" font-size="14.5"
        fill="#94a3b8" font-style="italic">and more halvings</text>
  <text x="830" y="420" text-anchor="middle" font-family="Georgia, serif" font-size="14.5"
        fill="#94a3b8" font-style="italic">after that, until</text>
  <text x="830" y="440" text-anchor="middle" font-family="Georgia, serif" font-size="14.5"
        fill="#94a3b8" font-style="italic">≈%(zero_year)s</text>
  <text x="60" y="415" font-family="Georgia, serif" font-size="14" fill="#94a3b8">
    Half a coin, half again — never zero, until the reward finally can't be divided any further.
  </text>
</svg>""") % {"bars": bars_svg, "zero_year": stats["zero_reward_year"]}


def _btc_template(body, stats):
    """Substitute every {{BTC_*}} token in an entry body with a freshly
    computed value. Plain string .replace(), not str.format() — the body is
    prose that may one day contain a literal curly brace, and .replace() is
    a silent no-op for any token this stats dict doesn't touch, which is
    exactly the safety property a templated ENTRY needs (every other entry
    in this publication has none of these tokens and is untouched by this).
    """
    tokens = {
        "{{BTC_SUPPLY}}": "{:,.0f}".format(stats["supply"]),
        "{{BTC_HEIGHT}}": "{:,}".format(stats["height"]),
        "{{BTC_PCT}}": "{:.2f}".format(stats["pct"]),
        "{{BTC_REMAINING}}": "{:,.0f}".format(stats["remaining"]),
        "{{BTC_REWARD}}": "{:g}".format(stats["reward"]),
        "{{BTC_DAILY}}": "{:.0f}".format(stats["daily_new"]),
        "{{BTC_DAILY_NEXT}}": "{:.0f}".format(stats["daily_next"]),
        "{{BTC_NEXT_HALVING_BLOCK}}": "{:,}".format(stats["next_halving_block"]),
        "{{BTC_BLOCKS_TO_GO}}": "{:,}".format(stats["blocks_to_go"]),
        "{{BTC_MONTHS_TO_GO}}": "{:.0f}".format(stats["months_to_go"]),
        "{{BTC_ZERO_YEAR}}": str(stats["zero_reward_year"]),
        "{{BTC_STAMP}}": stats["stamp"],
        "{{BTC_SUPPLY_BAR_SVG}}": _btc_supply_bar_svg(stats),
        "{{BTC_HALVING_SVG}}": _btc_halving_staircase_svg(stats),
    }
    for token, value in tokens.items():
        body = body.replace(token, value)
    return body


# ───────────────────────────────────────────────────────────────── entries ───

# Set by load_entries: True once any entry links to Amazon. _legal reads it so
# Amazon's required disclosure line appears on every page of this publication
# only when there is actually a link somewhere to disclose.
AFFILIATE_LIVE = False


def load_entries(include_drafts=False):
    """Read source/finance/*.html into entry dicts, newest first.

    Shares blogkit's front-matter parser with the travel blog but not its
    vocabulary — see KNOWN_KEYS above.
    """
    global AFFILIATE_LIVE
    if not os.path.isdir(ENTRY_SRC):
        return []
    entries = []
    for fn in sorted(os.listdir(ENTRY_SRC)):
        if not fn.endswith(".html") or fn.startswith("_"):
            continue
        with open(os.path.join(ENTRY_SRC, fn), encoding="utf-8") as fh:
            meta, body = blogkit.parse_front_matter(
                fh.read(), "source/finance/" + fn, KNOWN_KEYS, REQUIRED_KEYS)
        # Affiliate plumbing (2026-09-17): a plain amazon.com URL in the source
        # gets this publication's tracking ID + rel="sponsored" here, so an entry
        # never carries the tag by hand. The footer disclosure switches on the
        # moment any entry links to Amazon (see _legal) — data, not prose.
        body = blogkit.tag_amazon_links(body, blogkit.AMAZON_TAGS.get("finance"))
        AFFILIATE_LIVE = AFFILIATE_LIVE or blogkit.paid_amazon_link(body, blogkit.AMAZON_TAGS.get("finance"))

        m = re.match(r"(\d{4})-(\d{2})-(\d{2})-(.+)\.html$", fn)
        if not m:
            raise ValueError("source/finance/%s: name must be YYYY-MM-DD-slug.html" % fn)
        date = dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        slug = m.group(4)
        if meta["date"].strip() != date.isoformat():
            raise ValueError(
                "source/finance/%s: `date: %s` disagrees with the filename (%s). "
                "This is what stops an entry filing itself under the wrong year."
                % (fn, meta["date"], date.isoformat()))

        draft = meta.get("draft", "").strip().lower() in ("true", "yes", "1")
        if draft and not include_drafts:
            continue
        live = meta.get("live", "").strip().lower() in ("true", "yes", "1")

        # Optional `time: HH:MM` — the publish time-of-day, shown next to
        # `date` on the entry page. Absent for most existing entries; only
        # ever set going forward, never required.
        time_raw = meta.get("time", "").strip()
        pub_time = None
        if time_raw:
            try:
                pub_time = dt.time.fromisoformat(time_raw)
            except ValueError:
                raise ValueError(
                    "source/finance/%s: `time: %s` is not an HH:MM time" % (fn, time_raw))

        # Optional `updated: YYYY-MM-DD` or `updated: YYYY-MM-DD HH:MM` — a
        # living piece (one that gets dated "Update" h2 sections added over
        # time, see liquid-network-peg-drain.html) bumps this so the date
        # line can show both without rewriting `date` itself.
        updated, updated_time = blogkit.parse_updated(
            meta.get("updated", ""), "source/finance/" + fn, date)

        entries.append({
            "slug": slug,
            "file": slug + ".html",
            "date": date,
            "pub_time": pub_time,
            "updated": updated,
            "updated_time": updated_time,
            "title": meta["title"],
            "summary": meta["summary"],
            "meta_desc": meta.get("meta_desc", "").strip(),
            "tags": [t.strip() for t in meta.get("tags", "").split(",") if t.strip()],
            "hero": meta.get("hero", "").strip(),
            "hero_alt": meta.get("hero_alt", "").strip(),
            "hero_credit": meta.get("hero_credit", "").strip(),
            "draft": draft,
            "live": live,
            "noads": blogkit.ads_off(meta, "source/finance/" + fn),
            "body": body,
        })
    entries.sort(key=lambda e: e["date"], reverse=True)
    return entries


def _entry_desc(e):
    return blogkit.meta_desc(e["meta_desc"], e["summary"], META_DESC_MIN, META_DESC_MAX)


def _tag_file(tag):
    return "tag-%s.html" % blogkit.tag_slug(tag)


def _tag_chips(e):
    if not e["tags"]:
        return ""
    chips = "".join('<a class="tg" href="%s">%s</a>' % (_tag_file(t), esc(t))
                    for t in e["tags"])
    return '<div class="tags">%s</div>' % chips


def tag_index(entries):
    """{tag: [entries]} — every tag that appears on a live entry, newest first."""
    out = {}
    for e in entries:
        for t in e["tags"]:
            out.setdefault(t, []).append(e)
    return out


def _nav(active=""):
    def cls(k):
        return ' class="on"' if k == active else ""
    # "Ask" was moved OUT of this list 2026-09-08 (Michael's call), then dropped
    # from the header entirely 2026-09-09 (removed the link beside the search
    # box) — it's reached via the footer's "Ask a question" link and the
    # per-entry "Ask Mr. Librarian" prompt instead.
    return ('<nav class="nav">'
            '<a href="index.html"%s>Writing</a>'
            '<a href="board.html"%s>Asset Board</a>'
            '<a href="bitcoin.html"%s>Bitcoin Board</a>'
            '<a href="treasuries.html"%s>Bitcoin Treasuries</a>'
            '<a href="crypto.html"%s>Crypto Heat Map</a>'
            '<a href="crypto-screener.html"%s>Crypto Screener</a>'
            '<a href="humanity.html"%s>Bitcoin vs. Humanity</a>'
            '<a href="money-worldwide.html"%s>Money Worldwide</a>'
            '</nav>' % (cls("home"), cls("board"), cls("bitcoin"), cls("treasuries"),
                        cls("crypto"), cls("crypto-screener"), cls("humanity"),
                        cls("money-worldwide")))


AGORAI_URL = "https://micwyn.com"
# Which Micwyn square each page belongs to (agorai's functions/_lib/boards.js lists the same boards
# as "Live numbers" buttons on those squares). Anything else goes to Micwyn's front page.
AGORAI_SQUARE = {"bitcoin": "/s/bitcoin", "treasuries": "/s/bitcoin", "humanity": "/s/bitcoin",
                 "crypto": "/s/bitcoin", "board": "/s/markets", "money-worldwide": "/s/markets",
                 "crypto-screener": "/s/markets"}


def _agorai_home(active=""):
    return AGORAI_URL + AGORAI_SQUARE.get(active, "/")


# Micwyn links here with ?from=<the Micwyn page> (its browser only tells other sites the bare
# origin). If it's there, the Micwyn mark goes straight back to that page. Only an Micwyn path
# is accepted, so the parameter can't turn the mark into a link anywhere else.
AGORAI_BACK_JS = """<script>(function(){try{var f=new URLSearchParams(location.search).get("from");
if(!f||f.charAt(0)!=="/"||f.charAt(1)==="/"||f.charAt(1)==="\\\\")return;var u=new URL(f,"%s");
if(u.origin!=="%s")return;var a=document.querySelectorAll("a[data-agorai-back]");
for(var i=0;i<a.length;i++)a[i].href=u.href;}catch(e){}})();</script>""" % (AGORAI_URL, AGORAI_URL)


def _chrome(active=""):
    """Header used by every page in the publication.

    The nav collapses into a menu below 760px via the classic CSS-only
    "checkbox hack" (a hidden checkbox + its <label>, toggled with :checked
    — see .navcb/.navtoggle in the base CSS) — no JavaScript, so it can't
    break. NOT <details>/<summary>: a closed <details>'s non-summary
    content is hidden by the browser's own internal rendering, not by an
    overridable CSS `display` rule, so there is no way to force it open by
    specificity alone on a wide screen — measured, not assumed, after the
    first cut of this shipped with the nav invisible above the breakpoint.
    The checkbox hack has no such native behavior fighting it.

    The search box lives here, not just on the front page, so it's reachable
    from anywhere (a board, an entry, wherever) — same reasoning as the
    travel blog's own header() (see its docstring). It's a REAL form
    (action="index.html", GET, name="q") on purpose: submitting it works
    even with JS off, or from a page with nothing to filter client-side, by
    just navigating to the front page with ?q=… in the URL. The front
    page's own script (see build_front's pagination_js) does the rest:
    filters live as you type, and reads a ?q= it was handed on arrival.

    The search box sits directly beside the brand, on its own line, rather
    than bundled into .hgroup with the nav — the full nav (7 links) is wide
    enough that it always wraps to its own row under the .wrap's 1000px cap,
    so keeping search a separate flex child (in DOM order right after brand)
    means the header's FIRST row reliably reads "brand left, search right"
    with nothing else competing for that row's space.

    """
    hamburger = ('<svg viewBox="0 0 20 14" width="20" height="14" aria-hidden="true" '
                 'focusable="false"><rect width="20" height="2" rx="1"/>'
                 '<rect y="6" width="20" height="2" rx="1"/>'
                 '<rect y="12" width="20" height="2" rx="1"/></svg>')
    search = ('<form class="headersearch" action="index.html" method="get" role="search">'
              '<input type="search" name="q" id="headerSearch" placeholder="Search entries…" '
              'aria-label="Search past entries"/></form>')
    crumbsep = ('<svg class="crumbsep" viewBox="0 0 10 20" width="9" height="20" '
                'aria-hidden="true" focusable="false"><path d="M2 3 L8 10 L2 17" fill="none" '
                'stroke="#7f8fa6" stroke-width="2.6" stroke-linecap="round" '
                'stroke-linejoin="round"/></svg>')
    # Micwyn's wordmark (2026-10-13, Michael's call): the Ledger's writing lives on Micwyn now and
    # these boards are what's left here, so the top-left mark leads back there — to the square the
    # page belongs to, or to the exact page the reader came from (AGORAI_BACK_JS). The m8k mark
    # moved to the footer (_foot).
    hublink = ('<a class="hublink agorailink" href="%s" data-agorai-back aria-label="Back to Micwyn">'
               '<span class="agoraiwm">M\u0131<svg class="mwm-orb" viewBox="0 0 200 200" aria-hidden="true" focusable="false">'
               '<defs><radialGradient id="mwmG" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#FFB84D"/><stop offset=".55" stop-color="#FF7A45"/>'
               '<stop offset="1" stop-color="#E8502A"/></radialGradient></defs><circle cx="100" cy="100" r="86" fill="url(#mwmG)"/>'
               '<circle cx="66" cy="56" r="8" fill="#FFF1D6"/><rect x="68" y="88" width="17" height="38" rx="8.5" fill="#2A1A4A"/>'
               '<rect x="115" y="88" width="17" height="38" rx="8.5" fill="#2A1A4A"/></svg>cwyn</span></a>%s'
               % (_agorai_home(active), crumbsep))
    brand = ('<a class="brand" href="index.html">%s'
             '<span class="wm">The Librarian\'s <span class="em">Ledger</span></span></a>'
             % MARK_SVG.replace("__ACCENT__", ACCENT))
    return ('<header class="hsm">'
            '<div class="brandcrumb">%s%s</div>'
            '%s'
            '<div class="hgroup">'
            '<input type="checkbox" class="navcb" id="navcb"/>'
            '<label class="navtoggle" for="navcb" aria-label="Menu">%s</label>'
            '%s</div></header>'
            % (hublink, brand, search, hamburger, _nav(active)))


def _legal():
    """The small print, deliberately smaller and dimmer than everything else
    in the footer — legalese, not navigation. No personal name anywhere on
    this site: the byline throughout is "Mr. Librarian," and this paragraph
    keeps that same posture rather than becoming the one place a real name
    would otherwise naturally go (a copyright line)."""
    return ('<p class="legal">© %d %s. Nothing on this site is financial, legal, or '
            'investment advice, and no reply from Mr. Librarian is either. This site is '
            'measurement, not a recommendation — nothing here is a recommendation to buy '
            'or sell any security. Figures are drawn from public sources, are not '
            'audited, and are not warranted to be accurate or complete — do your own '
            'research before relying on anything here. No company, fund, or government '
            'named on this site has endorsed it or is affiliated with it. %s'
            '<a href="%s">Privacy policy</a>.</p>'
            % (datetime.now(timezone.utc).year, esc(SITE_NAME),
               (blogkit.AMAZON_DISCLOSURE["en"] + " ") if AFFILIATE_LIVE else "",
               PRIVACY_URL))


# The m8k mark (moved down from the header 2026-10-13): m8k.io lists every publication.
FOOT_M8K = ('<p class="foot-m8k"><a class="hublink" href="%s/" aria-label="m8k — every publication">'
            '<span class="hubwm m8kwm">m<span class="m8k8">8</span>k</span></a></p>' % HUB_URL)


def _foot(hits_path=None):
    """`hits_path` (e.g. "/finance/board.html") gets its own live-fetched view
    count appended, same per-path GoatCounter counter every board already uses
    via `_hits_widget` — just placed here instead of only on entries and the
    index page, so every board/page carries one, not just those two. `None`
    (the index page, which shows its own separate "N visits to this page" line
    in-body instead) or a zero-hit path just renders nothing, same fail-silent
    posture as every other `_hits_widget` call site."""
    hits = _hits_widget(hits_path, " views") if hits_path else ""
    hits_bit = " · %s" % hits if hits else ""
    sibs = " · ".join('<a href="%s">%s</a>' % (url, esc(name)) for name, url in SIBLINGS)
    return ('<footer>%s · <a href="board.html">The Asset Board</a> · '
            '<a href="bitcoin.html">The Bitcoin Board</a> · '
            '<a href="treasuries.html">Bitcoin Treasuries</a> · '
            '<a href="crypto.html">The Crypto Heat Map</a> · '
            '<a href="crypto-screener.html">The Crypto Screener</a> · '
            '<a href="humanity.html">Bitcoin vs. Humanity</a> · '
            '<a href="money-worldwide.html">Money Worldwide</a> · '
            '<a href="tags.html">All tags</a> · <a href="ask.html">Ask a question</a> · '
            '<a href="feed.xml">RSS</a> · '
            '<a href="%s" target="_blank" rel="noopener" class="subscribe-trigger">Subscribe by email</a> · %s · '
            'nothing here is investment advice%s%s%s</footer>%s%s'
            % (esc(SITE_NAME), SUBSTACK_SUBSCRIBE_URL, sibs, hits_bit, _legal(), FOOT_M8K,
               _subscribe_modal(), AGORAI_BACK_JS))


def _shell_hits_path(url):
    """Best-effort "/finance/<file>.html" for `_foot`'s view-count widget,
    derived from the same absolute `url` every `_shell` caller already passes
    (always `BASE_URL + "<file>.html"` here) — no second field to keep in
    sync. Returns None for a url with no filename (the index page's bare
    BASE_URL, which already shows its own "visits to this page" line
    in-body) rather than guessing."""
    # Only the URL's PATH names the page: on a subdomain root (https://ledger.m8k.io/)
    # the last "/"-segment would otherwise be the host itself (2026-10-10 fix).
    name = urllib.parse.urlsplit(url).path.rstrip("/").rsplit("/", 1)[-1]
    return "%s/%s" % (STATS_PREFIX, name) if "." in name else None


FRONT_HERO_IMG = "us-bullion-depository.jpg"
FRONT_HERO_ALT = ("The United States Bullion Depository at Fort Knox, Kentucky — a squat "
                   "granite vault behind a chain-link perimeter fence, guard towers at its "
                   "corners, floodlit windows barred")
FRONT_HERO_CREDIT = (
    'The United States Bullion Depository, Fort Knox — half the gold on the board below is '
    'kept behind that granite. Photo: Cliff, via '
    '<a href="https://commons.wikimedia.org/wiki/File:U.S._Bullion_Depository-adjust2.jpg" '
    'rel="noopener" target="_blank">Wikimedia Commons</a>, licensed '
    '<a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener" '
    'target="_blank">CC BY-SA 4.0</a> (cropped).')


def _front_hero():
    """The publication's one page-wide photo, front and center on the index.

    Not an entry hero (see _entry_hero) — this is the front page's own fixed
    banner, so it has no per-entry credit/alt plumbing to reuse.
    """
    dims = blogkit.dim_attrs(os.path.join(OUT, "img"), FRONT_HERO_IMG)
    return ('<div class="fronthero"><figure><img src="img/%s" alt="%s"%s loading="eager"/>'
            '<figcaption>%s</figcaption></figure></div>'
            % (FRONT_HERO_IMG, esc(FRONT_HERO_ALT), dims, FRONT_HERO_CREDIT))


def _entry_hero(e):
    if not e["hero"]:
        return ""
    dims = blogkit.dim_attrs(os.path.join(OUT, "img"), e["hero"])
    # hero_credit goes in RAW, exactly as FRONT_HERO_CREDIT does — a photo
    # credit has to be able to link its source and its licence. Escaping it
    # (as this did until 2026-09-10) meant a CC BY-SA hero could only carry
    # unlinked attribution, which is weaker than the linked credits every
    # in-body <figure> on this site already uses. The two heroes that predate
    # this are plain prose with no markup, so they render identically.
    cap = "<figcaption>%s</figcaption>" % e["hero_credit"] if e["hero_credit"] else ""
    return ('<figure class="hero"><img src="img/%s" alt="%s"%s loading="eager"/>%s</figure>'
            % (esc(e["hero"]), esc(e["hero_alt"]), dims, cap))


_SVG_DIM_RE = re.compile(r'viewBox="[\d.\-]+\s+[\d.\-]+\s+([\d.]+)\s+([\d.]+)"')


def _svg_social_png(img_dir, svg_filename):
    """Rasterize an SVG hero to a same-basename PNG, for og:image/twitter:image
    ONLY — the on-page <img> keeps using the crisp SVG.

    Caught live 2026-09-23 sharing the diesel-export-ban post on X: the card
    came back as the site's generic branded fallback with no real image at
    all, even though og:image pointed straight at a real, correct SVG file.
    X (like Facebook/LinkedIn) does not render SVG as a link-preview image —
    it fetches the URL, can't decode it as a raster image, and silently
    synthesizes a title-only card instead of erroring. This affected every
    SVG-hero entry on the Ledger, not just that one (six as of this fix).

    Rendered via headless Chromium (already a project dependency through
    Playwright, used for exactly this kind of visual check elsewhere in this
    codebase) rather than cairosvg/rsvg-convert/Pillow — none of those are
    installed and Pillow's own SVG support requires the same missing native
    cairo library. The SVG is loaded through a tiny HTML wrapper, not
    navigated to directly: Chromium's built-in bare-SVG document view adds
    its own chrome/scaling, which a raw screenshot would bake in.

    Cached by mtime (skips relaunching Chromium on a build where the SVG
    hasn't changed) and fails OPEN — if Playwright is missing, the source
    SVG can't be read, or its viewBox can't be parsed, returns None and the
    caller falls back to the SVG URL, i.e. exactly today's (broken) status
    quo, never a build failure.
    """
    base, _ = os.path.splitext(svg_filename)
    png_name = f"{base}.png"
    svg_path = os.path.join(img_dir, svg_filename)
    png_path = os.path.join(img_dir, png_name)
    try:
        if (os.path.exists(png_path)
                and os.path.getmtime(png_path) >= os.path.getmtime(svg_path)):
            return png_name
        with open(svg_path, encoding="utf-8") as f:
            svg_src = f.read()
        m = _SVG_DIM_RE.search(svg_src)
        if not m:
            return None
        w, h = int(float(m.group(1))), int(float(m.group(2)))
        import tempfile
        from playwright.sync_api import sync_playwright
        wrapper = (f'<!DOCTYPE html><html><head><style>'
                   f'*{{margin:0;padding:0}}'
                   f'html,body{{width:{w}px;height:{h}px;overflow:hidden}}'
                   f'img{{display:block;width:{w}px;height:{h}px}}'
                   f'</style></head><body><img src="file://{os.path.abspath(svg_path)}"/>'
                   f'</body></html>')
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
            f.write(wrapper)
            wrapper_path = f.name
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch()
                page = browser.new_page(viewport={"width": w, "height": h},
                                         device_scale_factor=2)
                page.goto(f"file://{wrapper_path}")
                page.wait_for_timeout(100)
                page.screenshot(path=png_path)
                browser.close()
        finally:
            os.unlink(wrapper_path)
        return png_name
    except Exception:
        return None


def _social_tags(title, desc, image=""):
    """The og:image + Twitter-card block a shared link unfurls from — the one
    thing this publication's <head> lacked that its two siblings already had
    (build.py `_og_tags`, build_travel.py `_og`). `image` is a filename under
    finance/img/ (an entry's hero) or "" for the branded default card.

    The CARD TYPE follows the image's shape, and that is the part worth a
    comment. `summary_large_image` is right for a photo — X shows it wide,
    cropped toward 2:1. It is wrong for a 512x512 app icon (the Aqua and Ibis
    heroes): X would crop that to a horizontal band through the middle of the
    icon. Those get `summary`, whose square thumbnail shows the whole icon.
    So: no hero → the default card, large; a landscape hero ≥600px wide →
    large; anything else (small, square, or unreadable) → summary. og:image
    itself always carries the real image — Facebook/LinkedIn/iMessage all
    render a square one as a square thumbnail on their own.

    An SVG `image` is swapped for its rasterized PNG twin here (see
    `_svg_social_png`) before any of the above runs — X/Facebook/LinkedIn
    can't unfurl an SVG at all, so og:image must carry a raster file even
    though the on-page <img> (built separately, in `_entry_hero`) keeps
    using the SVG."""
    if image and image.lower().endswith(".svg"):
        png = _svg_social_png(os.path.join(OUT, "img"), image)
        if png:
            image = png
    if image:
        src = f"{SITE_URL}{BASE}/img/{image}"
        d = blogkit.img_dims(os.path.join(OUT, "img"), image)
        large = bool(d) and d[0] >= 600 and d[0] / d[1] >= 1.3
    else:
        src, large = OG_IMAGE, True
    card = "summary_large_image" if large else "summary"
    t, de = esc(title), esc(desc)
    return (f'<meta property="og:image" content="{esc(src)}"/>\n'
            f'<meta name="twitter:card" content="{card}"/>\n'
            f'<meta name="twitter:title" content="{t}"/>\n'
            f'<meta name="twitter:description" content="{de}"/>\n'
            f'<meta name="twitter:image" content="{esc(src)}"/>')


# schema.org structured data (2026-10-07). The publication's name lives in a
# domain called "mistertranslation", so nothing in the URL tells Google this
# is "The Librarian's Ledger" — these blocks say it in the one vocabulary
# search engines read for that: a named Blog, its BlogPosting entries, and a
# breadcrumb trail (Mr. Librarian › The Librarian's Ledger › entry) that a
# result can show in place of a bare URL. Travel has carried the same kind
# of block since its Review markup; the Ledger had none.
_LD_AUTHOR = {"@type": "Person", "name": "Mr. Librarian",
              "url": f"{SITE_URL}/librarian.html"}
_LD_BLOG = {"@type": "Blog", "name": SITE_NAME, "url": BASE_URL}


def _ld_plain(s):
    """Front matter is HTML-escaped text; JSON-LD wants plain text."""
    return html.unescape(blogkit.plain_text(s or ""))


def _ld_front():
    return blogkit.ld_script({
        "@context": "https://schema.org",
        **_LD_BLOG,
        "alternateName": ["Librarian's Ledger", "The Ledger"],
        "description": _ld_plain(WRITING_BLURB),
        "inLanguage": "en",
        "author": _LD_AUTHOR,
        "publisher": _LD_AUTHOR,
        "isPartOf": {"@type": "WebSite", "name": "Mr. Librarian",
                     "url": f"{SITE_URL}/"},
    })


def _ld_entry(e, desc):
    image = e["hero"]
    if image and image.lower().endswith(".svg"):
        image = _svg_social_png(os.path.join(OUT, "img"), image) or ""
    url = BASE_URL + e["file"]
    title = _ld_plain(e["title"])
    posting = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": title,
        "description": _ld_plain(desc),
        "url": url,
        "mainEntityOfPage": url,
        "datePublished": e["date"].isoformat(),
        "inLanguage": "en",
        "image": f"{SITE_URL}{BASE}/img/{image}" if image else OG_IMAGE,
        "author": _LD_AUTHOR,
        "publisher": _LD_AUTHOR,
        "isPartOf": _LD_BLOG,
    }
    if e.get("updated"):
        posting["dateModified"] = e["updated"].isoformat()
    crumbs = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Mr. Librarian",
             "item": f"{SITE_URL}/"},
            {"@type": "ListItem", "position": 2, "name": SITE_NAME,
             "item": BASE_URL},
            {"@type": "ListItem", "position": 3, "name": title},
        ],
    }
    return blogkit.ld_script(posting) + "\n" + blogkit.ld_script(crumbs)


# Same system fonts build.py's verse cards use (its _CARD_FONT_PATHS) — repeated
# here rather than imported, because importing a 6,700-line sibling builder for
# four file paths is the wrong trade, and build_travel.py is independent too.
_CARD_FONT_PATHS = {
    "serif_b":  "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
    "serif_bi": "/System/Library/Fonts/Supplemental/Georgia Bold Italic.ttf",
    "sans":     "/System/Library/Fonts/Supplemental/Arial.ttf",
}


def _render_default_card(path):
    """Render the branded default og:image (finance/img/og-default.png): the
    family's dark gradient + a framed card, as on the Bible site and The
    Librarian Abroad, in this publication's own dress — the wordmark with
    "Ledger" in the accent orange and italic exactly as the header sets it,
    a divider, the front page's tagline, and the path. Regenerated by every
    build so the asset can't drift from the wordmark; returns False (and the
    build keeps whatever file is already there) if Pillow or the fonts are
    missing, so a CI runner without Georgia still publishes."""
    try:
        from PIL import Image, ImageDraw, ImageFilter, ImageFont
    except Exception:
        return False
    if not all(os.path.exists(p) for p in _CARD_FONT_PATHS.values()):
        return False
    font = lambda kind, size: ImageFont.truetype(_CARD_FONT_PATHS[kind], size)
    accent = (247, 147, 26)                            # ACCENT, #f7931a

    W, H = 1200, 630
    img = Image.new("RGB", (W, H), (13, 21, 32))
    d = ImageDraw.Draw(img)
    top, bot = (13, 21, 32), (6, 11, 20)               # vertical gradient
    for y in range(H):
        t = y / (H - 1)
        d.line([(0, y), (W, y)], fill=(int(top[0] + (bot[0] - top[0]) * t),
                                       int(top[1] + (bot[1] - top[1]) * t),
                                       int(top[2] + (bot[2] - top[2]) * t)))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))     # soft orange glow near the top
    ImageDraw.Draw(glow).ellipse([W * 0.5 - 520, -380, W * 0.5 + 520, 300],
                                 fill=accent + (38,))
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([34, 34, W - 34, H - 34], radius=26, outline=(104, 70, 30), width=2)

    # wordmark: "The Librarian's " in cream, "Ledger" in accent italic — the
    # header's own two-tone treatment (.wm .em)
    wf, wfi = font("serif_b", 74), font("serif_bi", 74)
    p1, p2 = "The Librarian’s ", "Ledger"
    w1 = d.textlength(p1, font=wf); w2 = d.textlength(p2, font=wfi); sx = W / 2 - (w1 + w2) / 2
    d.text((sx, 205), p1, font=wf, fill=(247, 242, 226), anchor="lm")
    d.text((sx + w1, 205), p2, font=wfi, fill=accent, anchor="lm")

    d.rectangle([W / 2 - 48, 278, W / 2 + 48, 282], fill=accent)   # divider

    # typographer's apostrophe on the card only — the wordmark above uses one
    d.text((W / 2, 348), TAGLINE.replace("'", "’"),
           font=font("sans", 30), fill=(200, 206, 214), anchor="mm")
    d.text((W / 2, 440), "ledger.m8k.io",
           font=font("sans", 21), fill=(133, 147, 166), anchor="mm")

    img.quantize(colors=128, dither=Image.FLOYDSTEINBERG).save(path, "PNG", optimize=True)
    return True


def _comment_box(title, url, square="markets"):
    """Every page's conversation lives on Micwyn (2026-10-12, replacing the X buttons):
    one "Discuss on Micwyn" button; Bitcoin-tagged entries go to the Bitcoin square."""
    return blogkit.agorai_discuss_box(title, url, square)


def _ask_nudge(e):
    """_comment_box() for a published entry — replacing the form-based nudge
    below (2026-09-09, Michael's call; see blogkit's own docstring on the two
    functions _comment_box calls). The general ask.html page is unchanged and
    still nav-linked for anything not tied to one entry. A DRAFT keeps the old
    form-based nudge — its URL is unlisted and not meant to be posted
    publicly to X."""
    if e["draft"]:
        return ('<div class="respond">'
                '<p><strong>Got a question?</strong> Something here you want pushed on, '
                'or think I have wrong? <a href="ask.html?re=%s">Ask Mr. Librarian</a> — '
                'it goes straight to my desk.</p></div>'
                % urllib.parse.quote(e["title"]))
    full_url = "%s%s.html" % (BASE_URL, e["slug"])
    tags = " ".join(t.lower() for t in e.get("tags", ()))
    return _comment_box(e["title"], full_url, "bitcoin" if ("bitcoin" in tags or "crypto" in tags) else "markets")


# ──────────────────────────────────────────── entry-page recirculation ──
# A reader who arrives on an entry from a search engine or a shared link has
# never seen the front page. Until 2026-09-10 an entry was the ONE page type
# in this publication carrying neither `_chrome` (nav + search) nor `_foot`
# (every board, All tags, Ask, RSS, the sibling publication) — it hand-rolled
# a brand-only header and a four-item footer instead. So the boards, which
# are the whole reason this publication exists, were invisible to precisely
# the readers most likely to want them, and the only way out of an entry was
# "← Back to the Ledger", which reads as a browser Back button rather than an
# invitation. The Librarian Abroad had already made the opposite choice (see
# build_travel.header — nav and search on every post, entries included).
#
# Both shared functions are now used here like everywhere else. What follows
# is the extra, entry-specific recirculation a nav alone doesn't provide:
# something to read next, and a pointer to the one board this entry is about.


def _related_entries(e, pool, limit=4):
    """Entries to offer at the foot of `e`, best first.

    Ranked by shared-tag count, ties broken by recency, then topped up with
    the most recent entries so the block is never short — a reader who
    reaches the bottom should always have somewhere to go, including on an
    entry whose tags are unique to it.

    Two stable sorts rather than one compound key: `date` sorts descending
    and `shared` also sorts descending, but they're different types, so a
    single `key` would need a negated proxy for the date string. Sorting by
    the weaker criterion first and letting Python's stable sort preserve it
    underneath the stronger one says the same thing without that.

    `pool` is the LIVE entry list. A draft must never surface here — it is
    unlisted and noindexed by contract (see build_entry_page's banner), and
    advertising one from a public page would undo both.
    """
    def tags_of(o):
        return {t.lower() for t in o.get("tags", ())}

    mine = tags_of(e)
    others = [o for o in pool if o["file"] != e["file"] and not o["draft"]]
    others.sort(key=lambda o: o["date"], reverse=True)
    others.sort(key=lambda o: len(mine & tags_of(o)), reverse=True)
    return others[:limit]


def _related_block(e, pool):
    """"Keep reading" — the end-of-article module newspapers get the most
    recirculation out of. Reuses `_tile`/`_front_item` rather than a private
    card of its own so it can never drift from the front page's typography;
    the `data-search`/`data-tags` attributes a tile carries are inert here
    (nothing on an entry page filters), which is a smaller cost than a
    second tile renderer to keep in sync."""
    picks = _related_entries(e, pool)
    if not picks:
        return ""
    tiles = "\n".join(
        _tile(_front_item(href=o["file"],
                          label=blogkit.pretty_date(o["date"]).upper(),
                          title=o["title"], desc=_entry_desc(o),
                          date=o["date"], tags=o.get("tags", ()),
                          hero=o.get("hero", "")))
        for o in picks)
    return ('  <section class="readnext">\n'
            '    <h2>Keep reading</h2>\n'
            '    <div class="tilegrid">\n%s\n    </div>\n'
            '  </section>' % tiles)


# Which standing board an entry's tags make it genuinely about. The board
# with the MOST matching tags wins; this tuple's order only breaks a tie
# (most-specific board first).
#
# ⚠️ Scoring by count rather than by first-match-in-order is load-bearing,
# and was paid for: "how many bitcoins are there" is tagged {bitcoin,
# halving, money supply, mining, scarcity}. It matches Money Worldwide on
# ONE tag ("money supply") and the Bitcoin Board on THREE — and a
# first-match rule handed a Bitcoin-supply entry a pointer to the fiat
# board, because Money Worldwide happens to be declared first. Some tags
# are genuinely ambiguous in isolation ("money supply" is fiat M2 on a
# central-bank entry and coin issuance on a Bitcoin one); the rest of the
# entry's tags are what disambiguate, so the rule has to weigh all of them.
#
# The generic "bitcoin" tag is deliberately absent: it sits on nearly every
# entry here, so including it would match everything and turn a contextual
# pointer into a house ad. Same reasoning excludes the Asset Board and the
# Crypto Heat Map entirely — no tag in use today is really *about* either.
BOARD_PROMOS = (
    ("treasuries.html", "Bitcoin Treasuries",
     "Who holds the world’s Bitcoin — public companies, miners, ETFs, "
     "countries, private companies and DeFi protocols, ranked by coins held.",
     {"treasury", "mstr"}),
    ("money-worldwide.html", "Money Worldwide",
     "What the world’s money is actually in — money supply, reserves, "
     "debt-to-GDP, exchange rates and gold, country by country.",
     {"bis", "imf", "world bank", "sdr", "bretton woods", "central banks",
      "monetary policy", "money supply", "united nations", "federal reserve",
      "bonds", "yields", "deficits"}),
    ("bitcoin.html", "The Bitcoin Board",
     "Bitcoin’s own numbers, live — block height, coins issued, "
     "difficulty, hash rate, the mempool, fees and the next halving.",
     {"mining", "halving", "scarcity", "node", "lightning"}),
)


def _subscribe_box():
    """A quiet pitch for the Ledger's free Substack list (2026-09-21).

    Reuses .respond-btn-primary rather than inventing a second button style.
    The button is a real <a href=SUBSTACK_SUBSCRIBE_URL> (works with JS off,
    same posture as the rest of the site's forms) carrying `subscribe-trigger`
    — _subscribe_modal()'s script intercepts any element with that class and
    opens the embed in an on-page modal instead. No email address is
    collected by this site itself; see privacy.html §5."""
    return ('<aside class="subbox">'
            '<p class="sb-k">Free email list</p>'
            '<p class="sb-t">Get new Ledger entries by email</p>'
            '<p class="sb-s">No spam, no fixed schedule — just an email when something new goes up.</p>'
            '<a class="respond-btn respond-btn-primary sb-btn subscribe-trigger" href="%s" '
            'target="_blank" rel="noopener">Subscribe</a>'
            '</aside>' % SUBSTACK_SUBSCRIBE_URL)


def _subscribe_modal():
    """The one on-page modal every 'Subscribe' trigger opens into (2026-09-21).

    Rendered ONCE per page — called from _foot(), which both build paths
    (build_entry_page's hand-rolled template and every _shell()-based page)
    already call exactly once, so this rides along for free instead of
    needing a third call site threaded through both templates.

    The iframe's `src` is set lazily by the script, on the first actual
    click — never preloaded on every pageview, so a reader who never opens
    the modal never causes a request to Substack at all. `hidden` (the plain
    HTML attribute, not a class) is what keeps this invisible before JS
    runs; the trigger's own real href is the fallback if JS never runs.

    ⚠️ The iframe carries NO `loading="lazy"` attribute — it doesn't need
    one (the script is already the lazy-load: nothing sets `src` until the
    reader clicks Subscribe), and `open()` unhides the modal BEFORE setting
    `src` rather than after, so the iframe always has a real layout box the
    moment it starts fetching. Neither of these was ever the actual bug
    (below) — they're real hygiene, kept because they're harmless and
    correct, not because they explain what readers saw.

    ⚠️ THE ACTUAL BUG (found 2026-09-22, after the above shipped and a
    reader still saw it broken): `.submodal{display:flex}` in the CSS and
    the browser's own default `[hidden]{display:none}` have EQUAL
    specificity, and an author stylesheet rule always wins over a
    user-agent one at equal specificity regardless of source order — so
    `display:flex` won on every single page load, `hidden` attribute or
    not. This modal was never click-triggered in practice: it covered the
    full viewport, showing an iframe whose `src` hadn't been set yet, on
    every device, the instant the CSS parsed — confirmed locally via
    `getComputedStyle(#submodal).display === "flex"` on a fresh load, no
    click, full-viewport bounding box. That's a permanently blank card
    blocking the page, exactly the original report, and exactly the CSS
    mistake `#tiles[hidden],#archiveList[hidden],#loadMoreWrap[hidden]
    {display:none!important}` (the view-toggle CSS, same file) already
    exists to avoid — just not yet applied here. Real fix is the CSS rule
    `.submodal[hidden]{display:none}` next to `.submodal` itself.
    (A same-origin-link-only, JS-gated-by-`matchMedia` workaround was
    tried and reverted once this was found — once the modal actually
    honors `hidden`, there was never a mobile-specific defect for it to
    work around.)
    """
    return ("""<div class="submodal" id="submodal" hidden role="dialog" aria-modal="true"
     aria-label="Subscribe to The Librarian's Ledger">
  <div class="submodal-backdrop"></div>
  <div class="submodal-card">
    <button type="button" class="submodal-close" aria-label="Close">&times;</button>
    <iframe title="Subscribe to The Librarian's Ledger"></iframe>
  </div>
</div>
<script>
(function(){
  var modal = document.getElementById('submodal');
  if (!modal) return;
  var iframe = modal.querySelector('iframe');
  var embedSrc = %(embed)s;
  function open(e){
    if (e) e.preventDefault();
    modal.hidden = false;
    document.body.style.overflow = 'hidden';
    if (!iframe.src) iframe.src = embedSrc;
  }
  function close(){
    modal.hidden = true;
    document.body.style.overflow = '';
  }
  document.querySelectorAll('.subscribe-trigger').forEach(function(t){
    t.addEventListener('click', open);
  });
  modal.querySelector('.submodal-close').addEventListener('click', close);
  modal.querySelector('.submodal-backdrop').addEventListener('click', close);
  document.addEventListener('keydown', function(e){
    if (e.key === 'Escape' && !modal.hidden) close();
  });
})();
</script>""" % {"embed": json.dumps(SUBSTACK_EMBED_URL)})


def _board_promo(e):
    """A pointer to the one standing board this entry is actually about.

    Deliberately precise rather than universal: it renders only on a real
    tag match, and plenty of entries match nothing at all. A promo stapled
    to every entry regardless of subject is an ad, and readers learn to skip
    ads — while the nav and the footer (both now on entries) already carry
    every board unconditionally for anyone who wants the whole list."""
    mine = {t.lower() for t in e.get("tags", ())}
    best, best_n = None, 0
    for href, label, blurb, tags in BOARD_PROMOS:
        n = len(mine & tags)
        # Strictly greater, so an earlier (more specific) board keeps a tie.
        if n > best_n:
            best, best_n = (href, label, blurb), n
    if not best:
        return ""
    href, label, blurb = best
    return ('  <aside class="boardpromo">\n'
            '    <a href="%s">\n'
            '      <span class="bp-k">Standing board</span>\n'
            '      <span class="bp-t">%s →</span>\n'
            '      <span class="bp-s">%s</span>\n'
            '    </a>\n'
            '  </aside>' % (esc(href), esc(label), esc(blurb)))


def build_entry_page(e, board=None, pool=()):
    """Render one entry. Returns None for a `live: true` entry when board
    data can't supply a live block height (see _btc_live_stats) — the
    caller's job in that case is to leave the file exactly as it last
    successfully built, never to overwrite it with something broken or
    silently wrong.
    """
    body = e["body"]
    date_line = blogkit.pretty_date(e["date"]).upper()
    if e.get("pub_time"):
        date_line += ", " + blogkit.pretty_time(e["pub_time"]).upper()
    if e.get("updated"):
        date_line += ' <span class="upd-stamp">· %s</span>' % esc(
            blogkit.pretty_updated(e["updated"], e.get("updated_time")))
    if e.get("live"):
        stats = _btc_live_stats(board or {})
        if stats is None:
            return None
        body = _btc_template(body, stats)
        date_line += (' <span class="live-stamp">· numbers refreshed %s, straight from '
                      'the chain</span>' % esc(stats["stamp"]))

    # Hits are skipped on a draft: it's an unlisted preview, not a real page a
    # visitor lands on, so a view count there would be nearly meaningless noise.
    # `_foot` renders the widget (and drops it silently on a None path), same
    # as it does for every board — the entry page used to build its own.
    hits_path = None if e["draft"] else "%s/%s" % (STATS_PREFIX, e["file"])

    desc = _entry_desc(e)
    url = BASE_URL + e["file"]
    banner = ('<div class="draftban">🔒 <b>Draft preview</b> — not published. This page '
              'is not linked from the site and is absent from the feed.</div>'
              if e["draft"] else "")
    noindex = '<meta name="robots" content="noindex,nofollow"/>\n' if e["draft"] else ""
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>%(title)s — %(site)s</title>
<meta name="description" content="%(desc)s"/>
%(noindex)s<link rel="canonical" href="%(url)s"/>
<link rel="alternate" type="application/rss+xml" title="%(site)s" href="feed.xml"/>
<meta property="og:type" content="article"/>
<meta property="og:site_name" content="%(site)s"/>
<meta property="og:title" content="%(title)s"/>
<meta property="og:description" content="%(desc)s"/>
<meta property="og:url" content="%(url)s"/>
%(social)s%(ld)s
<style>%(css)s</style>%(goat)s
</head>
<body>
<div class="wrap">
  %(chrome)s
<script src="share.js?v=%(sharever)s" defer></script>
<script src="reading-bar.js?v=%(barver)s" defer></script>
  %(banner)s
  <article class="entry">
    <h1 class="etitle">%(title)s</h1>
    <p class="edate"><span class="edate-text">%(date)s</span><span class="share-widget"></span></p>
    %(hero)s
%(body)s
    %(tags)s
  </article>
  %(subscribe)s
%(promo)s
  %(nudge)s
%(related)s
  <p class="backlink"><a href="index.html">← Back to the Ledger</a></p>
%(foot)s
</div>
</body>
</html>
""" % {
        "title": esc(e["title"]),
        "site": esc(SITE_NAME),
        "desc": esc(desc),
        "noindex": noindex,
        "url": url,
        "social": _social_tags(e["title"], desc, e["hero"]),
        # A draft is a noindexed preview; it gets no structured data.
        "ld": "" if e["draft"] else "\n" + _ld_entry(e, desc),
        "css": CSS.replace("__ACCENT__", ACCENT),
        "goat": _goatcounter(e["noads"]),
        # active="home": an entry belongs to Writing, so the nav marks that
        # section current — the newspaper convention of telling an arriving
        # reader which neighbourhood they landed in.
        "chrome": _chrome("home"),
        "sharever": SHARE_JS_VER, "barver": READBAR_JS_VER,
        "banner": banner,
        "date": date_line,
        "hero": _entry_hero(e),
        "body": body,
        "tags": _tag_chips(e),
        "subscribe": _subscribe_box(),
        "promo": _board_promo(e),
        "nudge": _ask_nudge(e),
        "related": _related_block(e, pool),
        "foot": _foot(hits_path),
    }


def _entry_card(e):
    return ('    <a class="ecard" href="%s">\n'
            '      <span class="ec-d">%s</span>\n'
            '      <span class="ec-t">%s</span>\n'
            '      <span class="ec-s">%s</span>\n'
            '    </a>' % (esc(e["file"]), blogkit.pretty_date(e["date"]).upper(),
                          esc(e["title"]), esc(e["summary"])))


_WS_RE = re.compile(r"\s+")


def _front_item(*, href, label, title, desc, date, board=False, tags=(), hero=""):
    """One thing eligible to appear on the front page — an entry or a
    standing page — in the single shape both `_tile` and `_archive_row`
    render from. Keeping entries and standing pages in the same shape,
    each carrying a real `date` to sort by, is what lets them share one
    rotation pool instead of two separate lists that each need their own
    cutoff logic — or worse, a hardcoded "boards always come first" order
    that never actually rotates them.

    `search` is the lowercased haystack the header search box matches
    against (title + description — the label is usually just a date or
    "STANDING PAGE" boilerplate, not something a reader would type).

    `tags` is always empty for a standing page — a board isn't "about" a
    topic the way an entry is, so it carries no chip and naturally drops
    out of view the instant the front-page tag filter is active (an empty
    `data-tags` never matches an active tag), same as any untagged item
    would.

    `hero` is an entry's own hero-image filename (in finance/img/), if any
    — `_tile` leads the card with it, banner-style. Always empty for a
    board tile; a data board has no hero photo to reuse."""
    return {"href": href, "label": label, "title": title, "desc": desc,
            "board": board, "date": date, "tags": list(tags), "hero": hero,
            "search": _WS_RE.sub(" ", (title + " " + desc).lower()).strip()}


def _parse_generated_date(s):
    """A standing page's last-refresh date, pulled from its own JSON's
    `generated` field (e.g. "2026-09-06 21:14 UTC") — for sorting it
    alongside dated entries on the front page. Fails toward `dt.date.min`,
    the oldest possible date, never toward looking artificially fresh: a
    board whose fetcher has stalled should sink in the rotation on its own,
    not jump the queue because its timestamp failed to parse."""
    try:
        return dt.date.fromisoformat((s or "")[:10])
    except ValueError:
        return dt.date.min


def _tile(item):
    """A boxed grid tile — the front page's equivalent of the travel blog's
    `.card`. Reuses the .ec-d/.ec-t/.ec-s text styles from `_entry_card`
    (those only style the spans, not the container), so the two only differ
    in the outer box, not the typography. `data-search` is what the header
    search box's client-side filter matches against; `data-tags` is what the
    front-page tag chips match against (see pagination_js). Deliberately no
    visible tag pills inside the tile itself — the whole tile is already one
    `<a>`, and nesting a second clickable pill inside it would be invalid,
    unreliably-clickable HTML; a reader reaches a tag either via the filter
    bar above or the real chips on the entry page itself. When the entry has
    a hero image, a full-width 16:9 crop of that same photo (never a
    separate/stock image) leads the card — the same banner treatment The
    Librarian Abroad's cards use (and now the Notebook's and the Regimen's),
    reusing the hero file directly rather than a generated derivative. A
    board tile never has one — it renders text-only, same as before."""
    cls = "tile board-card" if item["board"] else "tile"
    data_tags = " ".join(blogkit.tag_slug(t) for t in item["tags"])
    media = ""
    if item["hero"]:
        dims = blogkit.dim_attrs(os.path.join(OUT, "img"), item["hero"])
        media = ('      <span class="tile-media"><img src="img/%s" alt=""%s '
                  'loading="lazy"/></span>\n' % (esc(item["hero"]), dims))
    return ('    <a class="%s" href="%s" data-search="%s" data-tags="%s">\n'
            '%s'
            '      <span class="tile-body">\n'
            '        <span class="ec-d">%s</span>\n'
            '        <span class="ec-t">%s</span>\n'
            '        <span class="ec-s">%s</span>\n'
            '      </span>\n'
            '    </a>' % (cls, esc(item["href"]), esc(item["search"]), esc(data_tags), media,
                          esc(item["label"]), esc(item["title"]), esc(item["desc"])))


def _archive_row(item):
    """A compact one-line fallback for whatever doesn't fit in
    FRONT_TILE_LIMIT tiles — same information as a tile, no box, no
    description, just enough to find it again. Mirrors the travel blog's
    own `<ul class="archive">` pattern. Carries the same `data-tags` a tile
    does, so the filter bar works identically whichever view is on screen."""
    data_tags = " ".join(blogkit.tag_slug(t) for t in item["tags"])
    return ('    <li data-search="%s" data-tags="%s"><span class="ec-d">%s</span><a href="%s">%s</a></li>'
            % (esc(item["search"]), esc(data_tags), esc(item["label"]), esc(item["href"]), esc(item["title"])))


def _goatcounter(noads=False):
    if not GOATCOUNTER_CODE:
        return ""
    return (f'\n<script>window.goatcounter = {{path: function(p) {{ return "{STATS_PREFIX}" + p; }}}};</script>'
            f'\n<script data-goatcounter="https://{GOATCOUNTER_CODE}.goatcounter.com/count" '
            f'async src="//gc.zgo.at/count.js"></script>'
            + ('' if noads else
               f'\n<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js'
               f'?client={ADSENSE_CLIENT}" crossorigin="anonymous"></script>'))


def _hits_id(path):
    return "hits-" + re.sub(r"[^a-z0-9]+", "-", path.lower()).strip("-")


def _hits_widget(path, suffix=""):
    """A small, inline view-count chip — GoatCounter's public PER-PATH counter
    (same account as the other two sites, so this rides the one
    already-configured dashboard), fetched client-side. `path` is the page's
    own path from the domain root, e.g. "/finance/board.html" — NOT the bare
    filename, since GoatCounter records whatever `location.pathname` actually
    was for a visit, and every internal link here is relative (so index.html
    always resolves to the full /finance/index.html path, never the bare
    "/finance/"). Same pattern as build_travel.py's _hits_widget.

    Fails SILENT (hides the chip) on any error or a zero-hit path, rather than
    leave a stuck "—" behind — GoatCounter 404s a thin/zero-data path even
    though the JSON body is still valid, so this doesn't gate on response.ok.
    """
    if not GOATCOUNTER_CODE:
        return ""
    hid = _hits_id(path)
    encoded = urllib.parse.quote(path, safe="")
    return f"""<span class="hits" id="{hid}">\U0001f441 <span id="{hid}-n">—</span>{html.escape(suffix)}</span>
<script>
(function(){{
  fetch("https://{GOATCOUNTER_CODE}.goatcounter.com/counter/{encoded}.json")
    .then(function(r){{ return r.json(); }})
    .then(function(d){{
      var n = document.getElementById("{hid}-n");
      if (n && d && d.count) n.textContent = d.count;
      else {{ var el = document.getElementById("{hid}"); if (el) el.style.display = "none"; }}
    }})
    .catch(function(){{
      var el = document.getElementById("{hid}"); if (el) el.style.display = "none";
    }});
}})();
</script>"""


def _shell(*, title, desc, url, body, active="", noindex=False, og_type="website",
           extra_css="", extra_js="", image="", ld=""):
    """`extra_css`/`extra_js` exist so one page's chrome does not become every
    page's weight. Every page inlines its whole stylesheet (no external CSS file
    to fetch), so a Bitcoin-board-only grid appended to the shared CSS would ride
    along on all thirty pages that never use a line of it.

    `image` is a filename under finance/img/ for a page with a picture of its
    own; every standing page today leaves it "" and gets the branded card."""
    robots = ""  # no published page is noindexed since 2026-10-07 (Michael's call); `noindex` is accepted and ignored
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>%(title)s</title>
<meta name="description" content="%(desc)s"/>
%(robots)s<link rel="canonical" href="%(url)s"/>
<link rel="alternate" type="application/rss+xml" title="%(site)s" href="feed.xml"/>
<meta property="og:type" content="%(ogt)s"/>
<meta property="og:site_name" content="%(site)s"/>
<meta property="og:title" content="%(title)s"/>
<meta property="og:description" content="%(desc)s"/>
<meta property="og:url" content="%(url)s"/>
%(social)s%(ld)s
<style>%(css)s</style>%(goat)s
</head>
<body>
<div class="wrap">
  %(chrome)s
<script src="share.js?v=%(sharever)s" defer></script>
%(body)s
  %(foot)s
</div>
%(js)s</body>
</html>
""" % {"title": esc(title), "desc": esc(desc), "robots": robots, "url": url,
       "site": esc(SITE_NAME), "ogt": og_type,
       "social": _social_tags(title, desc, image),
       "ld": ("\n" + ld) if ld else "",
       "css": (CSS + extra_css).replace("__ACCENT__", ACCENT),
       # The accent is substituted in the SCRIPT too, not just the stylesheet.
       # Page JavaScript that builds SVG has to name the colour somewhere, and
       # a sentinel left in reaches the browser as a colour it cannot parse —
       # which silently paints the thing black rather than erroring.
       "js": ("<script>\n%s\n</script>\n" % extra_js.replace("__ACCENT__", ACCENT)
              if extra_js else ""),
       "chrome": _chrome(active), "sharever": SHARE_JS_VER, "barver": READBAR_JS_VER, "body": body,
       "foot": _foot(_shell_hits_path(url)), "goat": _goatcounter()}



def build_ask():
    """The one place a reader can reach the librarian about money writing.

    Posts to FormSubmit, so there is no backend, no database and no cookie. The
    `re` query parameter carries which entry the reader came from (set by the
    per-entry nudge) and is filled in client-side.

    ⚠️ The expectations paragraph is not boilerplate. This is a publication about
    money, so "what should I buy?" is the question it will attract most, and it
    is the one question that must never get an answer here — not out of caution
    but because answering it would be giving individual financial advice to a
    stranger whose circumstances are unknown. Saying so on the form is kinder
    than saying it in a reply, and it steers people toward the questions that
    can actually be answered well.
    """
    body = """  <section class="asklede">
    <h1 class="wtitle">Ask Mr. Librarian</h1>
    <p class="wsub">A question about something written here, a correction, or a number
    you think is wrong. It goes straight to my desk.</p>
  </section>

  <div class="panel">
    <form action="%(endpoint)s" method="POST" class="askform">
      <input type="hidden" name="_subject" value="The Librarian's Ledger — a question from a reader"/>
      <input type="hidden" name="_template" value="table"/>
      <input type="hidden" name="_next" value="%(next)s"/>
      <!-- Honeypot: a real person never sees this, a bot fills it in. -->
      <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off"/>

      <label>What is this about? <span class="opt">(optional)</span>
        <input type="text" name="entry" id="entryField"
               placeholder="An entry, the board, or leave blank"/>
      </label>
      <label>Your name <span class="opt">(optional)</span>
        <input type="text" name="name" placeholder="However you'd like to be known — or leave blank"/>
      </label>
      <label>Your email <span class="opt">(optional — only if you'd like a reply)</span>
        <input type="email" name="email" placeholder="you@example.com"/>
      </label>
      <label>Your question <span class="req">(required)</span>
        <textarea name="message" required rows="7"
          placeholder="Why is silver's number the softest on the board? What actually happens if a hardware wallet maker goes under?"></textarea>
      </label>
      <button class="btn" type="submit">Send it</button>
      <p class="formnote">Sending shows a quick captcha to keep the robots out, then brings
      you back here. Nothing is posted publicly — messages go to my inbox and I read all
      of them.</p>
    </form>
  </div>

  <div class="panel expect">
    <h2>What I can and can't answer</h2>
    <p><b>Ask me</b> how a number on the board is worked out, why I think an estimate is
    soft, what I actually do about something and why, to tell me I have got a fact
    wrong, or to point me at a Treasuries holder I've missed entirely — those last two
    are the most useful messages anyone sends.</p>
    <p><b>Don't ask me</b> what to buy, when to buy it, or what to do with your money.
    I am not going to answer that, and you should be wary of anyone who would: they do
    not know your circumstances, your taxes, or what would keep you up at night. Nothing
    on this site is investment advice and no reply from me will be either.</p>
  </div>

<script>
// Pre-fill "what is this about" when a reader arrives from the foot of an entry.
// Set with .value (never innerHTML) so a crafted URL cannot inject markup.
(function(){
  try {
    var re = new URLSearchParams(location.search).get('re');
    var f = document.getElementById('entryField');
    if (re && f) f.value = re.slice(0, 200);
  } catch (e) {}
})();
</script>
""" % {"endpoint": FORM_ENDPOINT, "next": "%sthanks.html" % BASE_URL}

    return _shell(title="Ask Mr. Librarian — %s" % SITE_NAME,
                  desc="Ask a question about something written on %s, or tell me I have "
                       "a number wrong." % SITE_NAME,
                  url="%sask.html" % BASE_URL, active="ask", body=body)


def build_thanks():
    body = """  <section class="asklede">
    <h1 class="wtitle">It's on the desk</h1>
  </section>
  <div class="panel">
    <p><b>Your question is in.</b> Thank you — I read everything that arrives, and
    being told I have a number wrong is the most useful thing anyone sends.</p>
    <p>If you left an email and it wants an answer, you'll get one. Meanwhile there is
    <a href="index.html">the rest of the writing</a>, and
    <a href="board.html">the board</a>.</p>
  </div>
"""
    # noindex: this page exists only as somewhere to land after submitting.
    return _shell(title="Question received — %s" % SITE_NAME,
                  desc="Your question is on the librarian's desk.",
                  url="%sthanks.html" % BASE_URL, body=body, noindex=True)


def build_front(entries, board, stats=None, treasuries=None, crypto=None, money_worldwide=None):
    """The publication's front page: what has been written, newest first —
    as a bounded grid of tiles, not a list that grows forever.

    The board used to live here and has moved to its own page. It is a standing
    reference that rewrites itself every few hours, not a piece of writing, and
    keeping it at the top pushed the actual entries below the fold on a laptop —
    which is a strange thing for a publication to do to its own writing.

    Everything eligible for the front page — the standing pages AND every
    entry — goes into one pool (`_front_item` gives both the same shape,
    each carrying a real `date`), sorted newest-first, and the first
    FRONT_TILE_LIMIT of THAT renders as tiles; whatever's left over renders
    as compact rows in an Archive list below (see `_tile`, `_archive_row`).
    No special-casing: a standing page's date is when its own JSON was last
    generated (`_parse_generated_date`), so it competes on exactly the same
    footing as an entry's publish date and rotates out the same way — it
    just usually won't, because these refresh often enough to stay recent.
    On a tied date, an entry sorts ahead of a standing page: publishing
    something new is the more significant event of the two.
    """
    btc = board.get("btc_rank")
    board_line = ("Gold, silver, the biggest public companies and Bitcoin, ranked by "
                  "what the market says they are worth")
    if btc:
        board_line += " — Bitcoin currently sits at #%d" % btc
    pool = [_front_item(href="board.html", label="STANDING PAGE · UPDATED THROUGH THE DAY",
                        title="The Asset Board", desc=board_line + ".", board=True,
                        date=_parse_generated_date(board.get("generated")))]

    # The Bitcoin board's tile only appears once there is a board to link to. A
    # tile promising a live page, pointing at a file the build never wrote
    # because the network was down, is worse than no tile.
    if stats and stats.get("tip", {}).get("height"):
        btc_line = ("Block height, supply, difficulty, the mempool and the next "
                    "halving — the network's own numbers, live while you watch")
        pool.append(_front_item(href="bitcoin.html", label="STANDING PAGE · LIVE",
                                title="The Bitcoin Board", desc=btc_line + ".", board=True,
                                date=_parse_generated_date(stats.get("generated"))))

    # Same "don't link to a page the build didn't write" rule as the Bitcoin tile.
    if treasuries and treasuries.get("rows"):
        trs_line = ("Public companies, miners, ETFs, countries, private companies "
                    "and DeFi protocols — %s BTC, ranked by who holds it"
                    % _btc_amt(treasuries.get("grand_total_btc", 0)))
        pool.append(_front_item(href="treasuries.html", label="STANDING PAGE · UPDATED THROUGH THE DAY",
                                title="Bitcoin Treasuries", desc=trs_line + ".", board=True,
                                date=_parse_generated_date(treasuries.get("generated"))))

    # Same "don't link to a page the build didn't write" rule as the other tiles.
    if crypto and crypto.get("rows"):
        dom = crypto.get("btc_dominance_pct")
        cry_line = ("The top %d coins by market cap, grouped into Bitcoin & "
                    "Derivatives, Infrastructure & Platform, and Others, colour-graded "
                    "by how much each has moved" % len(crypto["rows"]))
        if dom:
            cry_line += " — Bitcoin currently holds %.0f%% of it" % dom
        pool.append(_front_item(href="crypto.html", label="STANDING PAGE · UPDATED THROUGH THE DAY",
                                title="The Crypto Heat Map", desc=cry_line + ".", board=True,
                                date=_parse_generated_date(crypto.get("generated"))))

    # Same "don't link to a page the build didn't write" rule, and the same
    # data it depends on, as the Bitcoin Board tile above (both come from
    # bitcoin_stats.json's live height/supply).
    if stats and stats.get("tip", {}).get("height") and stats.get("supply_sats"):
        pool.append(_front_item(
            href="humanity.html", label="STANDING PAGE · LIVE",
            title="Bitcoin vs. Humanity",
            desc="Every person alive, set against a currency that cannot print more "
                 "of itself — satoshis per person on Earth, and what happens if all "
                 "the world's wealth wanted in.",
            board=True, date=_parse_generated_date(stats.get("generated"))))

    # Same "don't link to a page the build didn't write" rule as every tile above.
    if money_worldwide and (money_worldwide.get("fx") or money_worldwide.get("debt_gdp")):
        mw_line = ("Exchange rates, money supply, reserves and gold, and global debt & "
                   "GDP — with Bitcoin's own market cap set against every one of them")
        pool.append(_front_item(
            href="money-worldwide.html", label="STANDING PAGE · UPDATED THROUGH THE DAY",
            title="Money Worldwide", desc=mw_line + ".", board=True,
            date=_parse_generated_date(money_worldwide.get("generated"))))

    pool += [_front_item(href=e["file"], label=blogkit.pretty_date(e["date"]).upper(),
                         title=e["title"], desc=e["summary"], date=e["date"],
                         tags=e["tags"], hero=e["hero"]) for e in entries]

    # Ascending on this transformed key == newest date first, entry-before-
    # board on a tie (see docstring) — no reverse=True, which would also
    # flip the tie-break the wrong way round.
    pool.sort(key=lambda it: (-it["date"].toordinal(), it["board"]))

    # Every item renders BOTH ways — as a tile and as a compact row — same as
    # the travel blog's cards/list toggle. Cards vs. list is a VIEW of the
    # same pool, not a second section: the old Archive panel duplicated
    # whatever rotated past FRONT_TILE_LIMIT with no cap of its own (the
    # "can become endless" problem), and the tile grid itself never went past
    # FRONT_TILE_LIMIT even when a reader wanted to see more. Both view's
    # reveal is paginated client-side; see the script below.
    tiles = "\n".join(_tile(it) for it in pool)
    rows = "\n".join(_archive_row(it) for it in pool)
    archive_html = '\n    <ul class="archive" id="archiveList" hidden>\n%s\n    </ul>' % rows

    # The tag filter bar — same "recur to earn a chip, fold the rest" rule
    # as build_travel.py's (see TAG_BAR_MIN_COUNT above). Counted across the
    # WHOLE pool, not just what's currently revealed, since every tile is
    # already in the DOM and pagination only hides some of it — a chip's
    # count has to match what filtering it will actually turn up. Standing
    # pages contribute nothing here (their `tags` is always []).
    counts = collections.Counter(t for it in pool for t in it["tags"])
    all_tags = sorted(counts, key=str.lower)
    chips = ""
    if all_tags:
        shown = [t for t in all_tags if counts[t] >= TAG_BAR_MIN_COUNT]
        if len(shown) > TAG_BAR_MAX_CHIPS:
            keep = set(sorted(shown, key=lambda t: (-counts[t], t.lower()))
                       [:TAG_BAR_MAX_CHIPS])
            shown = [t for t in all_tags if t in keep]
        shown_set = set(shown)
        rare = [t for t in all_tags if t not in shown_set]

        def _chip(t, is_rare=False):
            n = counts[t]
            cls = "chip"
            if is_rare:
                cls += " rare"
            elif n >= 5:
                cls += " w3"
            elif n >= 3:
                cls += " w2"
            return ('<button class="%s" data-tag="%s" title="%d %s">%s</button>'
                    % (cls, blogkit.tag_slug(t), n, "entry" if n == 1 else "entries", esc(t)))

        more = ""
        if rare:
            more = ('<button class="chip more" id="tagMore" type="button" '
                    'aria-expanded="false" aria-controls="filters" data-count="%d">'
                    '+ %d more</button>' % (len(rare), len(rare)))
        chips = ('<div class="filters" id="filters">'
                 '<button class="chip on" data-tag="">All</button>'
                 + "".join(_chip(t) for t in shown)
                 + more
                 + "".join(_chip(t, is_rare=True) for t in rare)
                 + "</div>")

    viewbar = ('<div class="viewbar" id="viewbar">View: '
               '<button class="viewbtn on" data-view="cards" type="button">\U0001F5C2 Cards</button>'
               '<button class="viewbtn" data-view="list" type="button">\U0001F4CB List</button></div>')
    loadmore = ('<div class="loadmorewrap" id="loadMoreWrap" hidden>'
                '<button class="loadmore" id="loadMoreBtn" type="button">Show more</button>'
                '<div class="viewcount" id="viewCount"></div></div>')
    pagination_js = ("""
(function(){
  var TILE_FIRST = %d, TILE_STEP = 12, LIST_FIRST = 20, LIST_STEP = 40;
  var tilesWrap = document.getElementById('tiles');
  if (!tilesWrap) return;
  var archiveList = document.getElementById('archiveList');
  var viewbar = document.getElementById('viewbar');
  var filterBar = document.getElementById('filters');
  var loadMoreWrap = document.getElementById('loadMoreWrap');
  var loadMoreBtn = document.getElementById('loadMoreBtn');
  var viewCount = document.getElementById('viewCount');
  var searchEmpty = document.getElementById('searchEmpty');
  var activeView = 'cards';
  var revealCount = TILE_FIRST;
  var query = '';
  var activeTag = '';

  function firstFor(v){ return v === 'list' ? LIST_FIRST : TILE_FIRST; }
  function stepFor(v){ return v === 'list' ? LIST_STEP : TILE_STEP; }
  function allOf(v){
    return Array.prototype.slice.call(
      (v === 'list' ? archiveList : tilesWrap).children);
  }
  function matches(el){
    var tags = (el.dataset.tags || '').split(/\s+/);
    var tagOk = !activeTag || tags.indexOf(activeTag) !== -1;
    var textOk = !query || (el.dataset.search || '').indexOf(query) !== -1;
    return tagOk && textOk;
  }

  // Filter first (search), THEN paginate what's left — a search narrows
  // the same pool the view/load-more controls already work on, rather than
  // being a second, separate mechanism.
  function render(){
    var all = allOf(activeView);
    var matched = all.filter(matches);
    var total = matched.length;
    var showN = Math.min(revealCount, total);
    var shown = matched.slice(0, showN);
    all.forEach(function(el){
      el.style.display = shown.indexOf(el) !== -1 ? '' : 'none';
    });
    var remaining = total - showN;
    if (loadMoreWrap) loadMoreWrap.hidden = remaining <= 0;
    if (loadMoreBtn) loadMoreBtn.textContent = 'Show ' + Math.min(stepFor(activeView), remaining) + ' more';
    if (viewCount) viewCount.textContent = total ? ('Showing ' + showN + ' of ' + total) : '';
    if (searchEmpty) searchEmpty.hidden = !(query && total === 0);
  }

  function setView(v){
    activeView = v;
    revealCount = firstFor(v);
    tilesWrap.hidden = v !== 'cards';
    if (archiveList) archiveList.hidden = v !== 'list';
    if (viewbar) {
      viewbar.querySelectorAll('.viewbtn').forEach(function(b){
        b.classList.toggle('on', b.dataset.view === v);
      });
    }
    render();
  }

  if (viewbar) {
    viewbar.addEventListener('click', function(e){
      var b = e.target.closest('[data-view]');
      if (!b) return;
      setView(b.dataset.view);
    });
  }
  if (loadMoreBtn) {
    loadMoreBtn.addEventListener('click', function(){
      revealCount += stepFor(activeView);
      render();
    });
  }

  // Unfold the long tail of one-off tags. Kept separate from the filter
  // click handler below because this button is a disclosure, not a filter —
  // it must never become the active tag or it would blank the listing.
  function openTags(){
    if (!filterBar) return;
    var more = document.getElementById('tagMore');
    filterBar.classList.add('tags-open');
    if (more) {
      more.setAttribute('aria-expanded', 'true');
      more.textContent = '− fewer';
    }
  }

  if (filterBar) {
    filterBar.addEventListener('click', function(e){
      var b = e.target.closest('.chip');
      if (!b) return;
      if (b.id === 'tagMore') {
        if (filterBar.classList.contains('tags-open')) {
          filterBar.classList.remove('tags-open');
          b.setAttribute('aria-expanded', 'false');
          b.textContent = '+ ' + b.dataset.count + ' more';
        } else {
          openTags();
        }
        return;
      }
      activeTag = b.dataset.tag;
      filterBar.querySelectorAll('.chip').forEach(function(c){ c.classList.toggle('on', c === b); });
      revealCount = firstFor(activeView);
      render();
    });
  }

  // The header search box (see _chrome()) — a real form that still works
  // with JS off (it just navigates here with ?q=…). With JS on: filters
  // live as you type, keeps the URL in sync via replaceState so the search
  // survives a reload or gets shared, and reads a ?q= this page was handed
  // on arrival (a search that started on a board or entry page lands here
  // already filtered).
  var searchInput = document.getElementById('headerSearch');
  if (searchInput) {
    var form = searchInput.closest('form');
    if (form) form.addEventListener('submit', function(e){ e.preventDefault(); });
    searchInput.addEventListener('input', function(){
      query = searchInput.value.toLowerCase().trim();
      revealCount = firstFor(activeView);
      render();
      var url = new URL(location.href);
      if (searchInput.value) url.searchParams.set('q', searchInput.value);
      else url.searchParams.delete('q');
      history.replaceState(null, '', url.pathname + url.search + url.hash);
    });
    var handed = new URLSearchParams(location.search).get('q');
    if (handed) { searchInput.value = handed; query = handed.toLowerCase().trim(); }
  }

  // Arriving from a tag chip at the foot of an entry lands as
  // index.html?tag=<slug> — the same plain-GET handoff the header search
  // uses. Only honoured if a chip with that slug actually exists, so a
  // stale or hand-typed tag shows everything rather than an empty page.
  var handedTag = new URLSearchParams(location.search).get('tag');
  if (handedTag && filterBar) {
    var match = filterBar.querySelector('.chip[data-tag="' + handedTag + '"]');
    if (match) {
      // Most tags here are one-off, so the chip handed over is usually one
      // of the folded ones — unfold it, or the reader sees a filtered list
      // with no visible chip explaining why and no obvious way back.
      if (match.classList.contains('rare')) openTags();
      activeTag = handedTag;
      filterBar.querySelectorAll('.chip').forEach(function(c){ c.classList.toggle('on', c === match); });
    }
  }

  setView('cards');
})();
""" % FRONT_TILE_LIMIT)

    # Shown at the bottom of the page, not up under the tagline — page
    # metadata belongs near the footer, not competing with the intro for a
    # reader's first-glance attention.
    index_hits = _hits_widget("%s/index.html" % STATS_PREFIX, " visits to this page")
    index_hits_html = ('\n  <p class="pagehits">%s</p>' % index_hits) if index_hits else ""
    intro = '  <p class="tag ftag">%s</p>\n' % esc(TAGLINE)
    # Micwyn launch, 2026-10-14: the entries moved there (each old entry URL 301s to its
    # article, cf/static-site.js). The live boards stay on this site.
    intro += ('  <p class="tag ftag" style="font-style:normal">The Librarian\'s articles now live on '
              '<a href="https://micwyn.com/u/TheLibrarian">Micwyn</a>. The live boards stay here.</p>\n')
    return _shell(
        title="%s — %s" % (SITE_NAME, TAGLINE),
        desc=WRITING_BLURB, url=BASE_URL, active="home", ld=_ld_front(),
        body="""%s%s%s  <section class="writing">
    %s
    %s
    <p class="empty" id="searchEmpty" hidden>No entries match that search.</p>
    <div class="tilegrid" id="tiles">
%s
    </div>%s
    %s
  </section>%s
%s
""" % (_front_hero(), _subscribe_box(), intro, chips, viewbar, tiles, archive_html, loadmore,
       index_hits_html, _comment_box(SITE_NAME, BASE_URL)),
        extra_js=pagination_js)


def build_tag_page(tag, entries, indexable):
    slug = blogkit.tag_slug(tag)
    n = len(entries)
    desc = ("%d entr%s on %s from %s."
            % (n, "y" if n == 1 else "ies", tag, SITE_NAME))
    cards = "\n".join(_entry_card(e) for e in entries)
    return _shell(
        title="%s — %s" % (tag, SITE_NAME),
        desc=desc, url="%stag-%s.html" % (BASE_URL, slug),
        noindex=not indexable,
        body="""  <section class="writing">
    <h1 class="wtitle">%s</h1>
    <p class="wsub">%d entr%s tagged <b>%s</b>. <a href="index.html">All writing</a>.</p>
%s
  </section>
""" % (esc(tag), n, "y" if n == 1 else "ies", esc(tag), cards))


def build_tag_list(tags):
    """Every tag, as one browsable page. The thing that makes a tag system
    usable once there are more tags than fit in a sidebar."""
    if not tags:
        return None
    items = "".join(
        '<a class="tg" href="%s">%s <span class="tgn">%d</span></a>'
        % (_tag_file(t), esc(t), len(v))
        for t, v in sorted(tags.items(), key=lambda kv: (-len(kv[1]), kv[0].lower())))
    return _shell(
        title="All tags — %s" % SITE_NAME,
        desc="Every subject written about on %s." % SITE_NAME,
        url="%stags.html" % BASE_URL,
        noindex=True,   # a list of links, nothing to rank for
        body="""  <section class="writing">
    <h1 class="wtitle">All tags</h1>
    <p class="wsub">%d subject%s so far. <a href="index.html">All writing</a>.</p>
    <div class="tags taglist">%s</div>
  </section>
""" % (len(tags), "" if len(tags) == 1 else "s", items))


# ─────────────────────────────────────────────────────────────────────── page ──

CSS = """
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:#060b14;color:#e8eef7;
  font:16px/1.65 Georgia,'Iowan Old Style','Palatino Linotype',serif;
  -webkit-font-smoothing:antialiased}
/* Two ambient washes, not one: the original cool wash up top (unchanged),
   plus a second, warm accent-toned glow centered on the viewport so there's
   a soft light sitting behind whatever cards/content are on screen — not
   just at the very top of a long page. Both are `fixed`, so they stay put
   as ambient lighting rather than scrolling with the page (same behavior
   the top wash already had). The cards themselves have their own solid
   background (`.ecard`/`.board-card` etc.), so this shows through in the
   margins around and between them — a glow "behind the cards," not one
   painted on top of them. */
body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:0;
  background:radial-gradient(120% 80% at 50% -8%,rgba(94,179,214,.10),transparent 60%),
    radial-gradient(70% 60% at 50% 48%,rgba(247,147,26,.16),transparent 72%)}
.wrap{position:relative;z-index:1;max-width:1060px;margin:0 auto;padding:0 22px 72px}
header{padding:46px 0 8px;text-align:center}
.brand{display:inline-flex;align-items:center;gap:14px;text-decoration:none;color:inherit}
.bmark{width:61px;height:61px;flex:0 0 61px;overflow:visible}
h1{margin:0;font-size:31px;font-weight:400;letter-spacing:.01em}

/* Breadcrumb up to the hub (2026-09-21, Michael's ask, ported from the
   Notebook after he approved it there): "Mister Library › The Librarian's
   Ledger" — a page here had no way back to the root hub except the
   browser's back button. The hub mark below is a byte-for-byte copy of the
   <svg class="mark"> in the root index.html (hand-written, not built —
   nothing to import; keep the two in step by hand if it ever changes).
   Same size (45px, header.hsm context) and same gold gradient text-fill +
   drop-shadow halo as the hub's own <h1>/.mark, so the hub's identity
   travels with it rather than borrowing the Ledger's own amber accent.
   No CSS `order` needed here — unlike the Notebook/Regimen's two-row
   layout, this header has no flex `order` on `.brand` at all (it's simply
   first in DOM order, with `.hgroup`'s own margin-left:auto doing the
   pushing), so `.brandcrumb` just inherits that same first-child position. */
.brandcrumb{display:inline-flex;align-items:center;gap:10px}
.hublink{display:inline-flex;align-items:center;gap:10px;text-decoration:none;
  transition:opacity .15s ease}
.hublink:hover{opacity:.82}
.hubmark{width:45px;height:45px;flex:0 0 45px;overflow:visible;
  filter:drop-shadow(0 0 6px rgba(232,201,104,.55)) drop-shadow(0 0 14px rgba(232,201,104,.35))}
.hublink .hubwm{font-size:23px;font-weight:400;letter-spacing:.01em;white-space:nowrap;
  background:linear-gradient(90deg,#f7931a,#e8865c 45%,#e8c968 85%);
  -webkit-background-clip:text;background-clip:text;color:#e8c968;
  -webkit-text-fill-color:transparent}
.crumbsep{flex:0 0 auto}
.shelf-spine{transform-box:fill-box;transform-origin:bottom center;
  animation:spinePop 3.6s ease-in-out infinite;animation-delay:var(--d)}
@keyframes spinePop{0%,84%,100%{transform:translateY(0);filter:brightness(1)}
  10%{transform:translateY(-2.4px);filter:brightness(1.55)}}
@media (prefers-reduced-motion:reduce){.shelf-spine{animation:none}}
@media (max-width:480px){.hublink .hubwm{display:none}}
/* m8k mark (2026-10-10, Michael's choice): replaces the round Mister Library badge;
   links to m8k.io, which lists every publication. The 8 tips over into an infinity sign. */
.hublink .hubwm.m8kwm{background:none;-webkit-text-fill-color:currentColor;color:#e8eef7;
  font-family:Georgia,'Times New Roman',serif;font-size:27px;letter-spacing:-.01em;line-height:1}
.m8k8{display:inline-block;margin:0 .05em;color:#00ff9d;-webkit-text-fill-color:#00ff9d;
  text-shadow:0 0 6px rgba(0,255,157,.55),0 0 16px rgba(0,255,157,.35);animation:m8kLie 12s ease-in-out infinite}
@keyframes m8kLie{0%,17.5%{transform:rotate(0)}25%,42.5%{transform:rotate(90deg)}50%,67.5%{transform:rotate(180deg)}75%,92.5%{transform:rotate(270deg)}100%{transform:rotate(360deg)}}
@media (prefers-reduced-motion:reduce){.m8k8{animation:none}}
@media (max-width:480px){.hublink .hubwm.m8kwm{display:inline-block}}
/* Micwyn wordmark (2026-10-13): leads back to Micwyn, where the writing lives now. */
/* Since 2026-11-01 the site is Micwyn: its wordmark, the dotless ı under the orange Spark (as on micwyn.com). */
.hublink .agoraiwm{position:relative;display:inline-block;font-family:Georgia,'Times New Roman',serif;font-size:27px;font-weight:600;
  letter-spacing:-.015em;line-height:1;padding-top:.12em;background:linear-gradient(90deg,#ff6a3d,#ffd23f);
  -webkit-background-clip:text;background-clip:text;color:transparent}
.hublink .agoraiwm .mwm-orb{position:absolute;top:-.2em;left:1.02em;width:.42em;height:.42em;overflow:visible}
.hublink:hover .agoraiwm{text-decoration:none}
footer .foot-m8k{margin:18px 0 0}
footer .foot-m8k .hubwm.m8kwm{font-size:21px}
footer .foot-m8k a:hover{text-decoration:none}
@media (max-width:480px){.hublink .agoraiwm{font-size:23px}}

/* Animated mark: a lighthouse on a rock, ringed by a circle. The halo
   (`.bmark-glow`) is drawn FIRST (behind the rock, the tower and the ring
   itself) as an unfilled, wide-stroked circle — a RING, not a disc —
   whose own radius already sits outside the crisp ring's r=21. Blurred,
   that reads unambiguously as a nimbus surrounding the icon from outside
   it: the icon's interior (rock/tower/lamp) stays on the plain dark
   background, untouched by any inside glow, and the light only appears
   past the ring's own edge. The beam is clipped to a circle just inside
   the ring (`#bmarkClip`, r=19) so it never crosses the ring line, and it
   sweeps back and forth around the lamp — brightening at the middle of
   each pass, dimming at the two extremes — because a lighthouse only
   reads as "on" when it happens to be aimed at the viewer; the opacity
   keyframes ride the same timeline as the rotation for exactly that
   reason. `animation-direction:alternate` on a 2-keyframe animation
   retraces the same sweep backwards each cycle instead of snapping back
   to the start, which is what gives the back-and-forth motion rather than
   a one-way spin. No transform-box override — for an SVG child, a plain
   px transform-origin already resolves against the SVG's own viewBox
   coordinates in every current browser. Respects reduced-motion. */
.bmark-glow{filter:blur(8px);transform-origin:33px 33px;
  animation:bmarkGlow 4.2s ease-in-out infinite}
.bmark-beam{transform-origin:33px 21px;
  animation:bmarkSweep 4s ease-in-out infinite alternate}
@keyframes bmarkGlow{
  0%,100%{opacity:.32;transform:scale(.92)}
  50%{opacity:.7;transform:scale(1.12)}
}
@keyframes bmarkSweep{
  0%{transform:rotate(-50deg);opacity:.1}
  50%{transform:rotate(0deg);opacity:.95}
  100%{transform:rotate(50deg);opacity:.1}
}
@media (prefers-reduced-motion:reduce){
  .bmark-glow,.bmark-beam{animation:none}
}
h1 .em{color:__ACCENT__;font-style:italic}
.tag{margin:12px 0 0;color:#93a4bd;font-size:15px;font-style:italic}
.lede{margin:30px auto 0;max-width:760px;color:#b9c6d8;font-size:16.5px}
.lede b{color:#e8eef7;font-weight:400}
.hl{color:__ACCENT__}
.btc-word{color:inherit;text-decoration:underline;text-decoration-color:rgba(247,147,26,.55);text-underline-offset:3px}
.btc-word:hover,.btc-word:focus{color:#f7931a}
.btc-entry-line{margin:10px auto 0;max-width:780px;font-size:14px;color:#7f8fa6;
  font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
.btc-entry-line a{color:#f7931a;font-weight:600;text-decoration:none}
.btc-entry-line a:hover,.btc-entry-line a:focus{text-decoration:underline}
.stamp{margin:22px 0 26px;text-align:center;color:#7f8fa6;font-size:13.5px;
  font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
.stamp .dot{color:#3f4c5f;margin:0 8px}

/* The table is the one element that can be intrinsically wider than a phone.
   Letting it scroll inside its own box is what stops it stretching .wrap and
   pushing the whole page sideways — the prose must never overflow because a
   number column did. */
.tw{overflow-x:auto;-webkit-overflow-scrolling:touch}
.board{width:100%;border-collapse:collapse;
  font-family:ui-sans-serif,system-ui,-apple-system,'Segoe UI',sans-serif}
.board th{text-align:left;font-weight:500;font-size:11px;letter-spacing:.14em;
  text-transform:uppercase;color:#6e7d92;padding:0 12px 10px;border-bottom:1px solid #1b2534}
.board td{padding:11px 12px;border-bottom:1px solid #131b27;font-size:15px;vertical-align:middle}
.board tr:last-child td{border-bottom:0}
.rk{color:#6e7d92;font-variant-numeric:tabular-nums;width:44px}
.asw{display:flex;align-items:center;gap:11px;min-width:0}
.mk{width:28px;height:28px;flex:0 0 28px;border-radius:7px;object-fit:contain;background:#0d1521}
.mk-e,.mk-m{display:inline-flex;align-items:center;justify-content:center;
  font-size:16px;border:1px solid #1e2938;font-family:ui-sans-serif,system-ui,sans-serif}
.mk-m{font-weight:600}
.nm{display:flex;flex-direction:column;line-height:1.25;min-width:0}
.n1{font-weight:600;color:#e8eef7}
.n2{font-size:11.5px;color:#6e7d92;letter-spacing:.05em}
.mc{font-weight:600;font-variant-numeric:tabular-nums;white-space:nowrap}
.px,.ch{font-variant-numeric:tabular-nums;color:#a9b7c9;white-space:nowrap}
.ch.up{color:#4ade80}.ch.down{color:#f87171}.ch.flat{color:#6e7d92}
.sp{width:140px}.spark{display:block}.nosp{color:#3f4c5f}
.wh{text-align:right;font-size:17px;width:52px}
tr.btc{background:linear-gradient(90deg,rgba(247,147,26,.10),rgba(247,147,26,.02))}
tr.btc .n1{color:#f7931a}
tr.metal{background:rgba(255,255,255,.018)}

.panel{margin:44px 0 0;padding:24px 26px;border:1px solid #1b2534;border-radius:12px;
  background:#0a111c}
.panel h2{margin:0 0 12px;font-size:19px;font-weight:400;color:#e8eef7}
/* 760px is this publication's reading measure (see .lede and .entry). Without
   it the methods panel inherits the full 1,016px column and sets prose about
   145 characters to the line, which is roughly twice a comfortable measure. */
.panel p,.panel ul{max-width:760px}
.panel p{margin:0 0 12px;color:#b9c6d8;font-size:15px}
.panel p:last-child{margin-bottom:0}
.panel code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:13.5px;
  color:__ACCENT__;background:#0e1724;padding:1px 6px;border-radius:4px}
.panel ul{margin:0 0 12px;padding-left:20px;color:#b9c6d8;font-size:15px}
.panel li{margin:0 0 6px}
footer{margin:52px 0 0;padding-top:22px;border-top:1px solid #131b27;text-align:center;
  color:#6e7d92;font-size:13.5px;font-family:ui-sans-serif,system-ui,sans-serif}
.legal{margin:14px auto 0;max-width:560px;color:#3f4c5f;font-size:10.5px;line-height:1.6;
  font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
.ftag{margin:20px 0 26px;color:#93a4bd;font-size:15px;font-style:italic;text-align:center}
.pagehits{margin:34px 0 0;color:#6e7d92;font-size:12.5px;text-align:center}

/* ── ask form ────────────────────────────────────────────────────────────── */
.asklede{margin:30px 0 22px}
.askform{display:flex;flex-direction:column;gap:17px}
.askform label{display:flex;flex-direction:column;gap:7px;color:#c3d0e0;font-size:15px;
  font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
.askform .opt{color:#6e7d92;font-size:13px}
.askform .req{color:__ACCENT__;font-size:13px}
.askform input[type=text],.askform input[type=email],.askform textarea{
  width:100%;box-sizing:border-box;padding:11px 13px;border:1px solid #1e2938;border-radius:9px;
  background:#0d1521;color:#e8eef7;font:15px/1.5 ui-sans-serif,system-ui,-apple-system,sans-serif}
.askform input:focus,.askform textarea:focus{outline:none;border-color:__ACCENT__}
.askform textarea{resize:vertical;min-height:130px}
.askform .btn{align-self:flex-start;padding:11px 26px;border:0;border-radius:9px;
  background:__ACCENT__;color:#06131c;font:600 15px ui-sans-serif,system-ui,sans-serif;
  cursor:pointer}
.askform .btn:hover{filter:brightness(1.1)}
.formnote{margin:0;color:#7f8fa6;font-size:13.5px;line-height:1.6}
.expect{margin-top:22px}
.expect h2{margin:0 0 12px;font-size:19px;font-weight:400;color:#e8eef7}
.expect p{margin:0 0 12px;color:#b9c6d8;font-size:15px}
.expect p:last-child{margin:0}
.expect b{color:#e8eef7;font-weight:600}
.respond{max-width:760px;margin:34px auto 0;padding:16px 20px;border:1px solid #1b2534;
  border-radius:11px;background:#0a111c}
.respond p{margin:0;color:#a9b7c9;font-size:15px;
  font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
.respond strong{color:#e8eef7}
.respond-actions{display:flex;gap:12px;margin-top:16px;flex-wrap:wrap}
.respond-btn{flex:1 1 180px;text-align:center;padding:12px 20px;border-radius:999px;
  font-weight:700;font-size:14.5px;letter-spacing:.2px;text-decoration:none;
  font-family:ui-sans-serif,system-ui,-apple-system,sans-serif;
  transition:transform .12s ease,filter .12s ease}
.respond-btn:hover,.respond-btn:focus{filter:brightness(1.1);transform:translateY(-1px)}
.respond-btn:active{transform:translateY(0)}
.respond-btn-primary{background:__ACCENT__;color:#06131c}
.respond-btn-secondary{background:transparent;border:1px solid __ACCENT__;color:__ACCENT__}
/* Pinned explicitly, not left to source order — see the identical note in
   travel/style.css. No generic `a:hover{color:...}` rule collides with these
   two today, but a bare pseudo-class selector outranks a single class no
   matter which comes later, so a future one added anywhere on this page
   could silently blank the PRIMARY button's text again the same way it did
   on the travel site (2026-09-09). Cheap insurance, pinned now. */
.respond-btn-primary:hover,.respond-btn-primary:focus{color:#06131c}
.respond-btn-secondary:hover,.respond-btn-secondary:focus{color:__ACCENT__}
@media (prefers-reduced-motion:reduce){
  .respond-btn{transition:none}
  .respond-btn:hover,.respond-btn:focus,.respond-btn:active{transform:none}
}

/* ── front-page hero photo ───────────────────────────────────────────────── */
.fronthero{margin:8px 0 2px}
.fronthero figure{margin:0}
.fronthero img{display:block;width:100%;height:300px;object-fit:cover;
  object-position:center 38%;border-radius:14px;border:1px solid #1b2534}
.fronthero figcaption{margin:11px 4px 0;color:#7f8fa6;font-size:13px;font-style:italic;
  line-height:1.55;text-align:center}
.fronthero figcaption a{color:#8b9ab0}
@media (max-width:720px){
  .fronthero img{height:170px;border-radius:10px}
  .fronthero figcaption{font-size:12px}
}

/* ── nav + cross-publication link ────────────────────────────────────────── */
header.hsm{display:flex;align-items:center;justify-content:space-between;gap:18px;
  flex-wrap:wrap;padding:26px 0 8px;border-bottom:1px solid #131b27;margin-bottom:4px}
.nav{display:flex;align-items:center;gap:20px;flex-wrap:wrap;
  font-family:ui-sans-serif,system-ui,-apple-system,sans-serif;font-size:13px}
.nav a{color:#93a4bd;text-decoration:none}
.nav a:hover{color:#e8eef7}
.nav a.on{color:__ACCENT__}
/* Share rides as the last item in .nav itself (see _nav()) -- sized to match
   .nav a so it reads as a native nav item, not a separate floating widget. */
.share-widget{display:inline-flex;align-items:center;gap:8px}
.share-btn{font-family:inherit;font-size:12px;font-weight:700;color:#93a4bd;
  background:transparent;padding:6px 14px;border:1px solid transparent;border-radius:14px;
  cursor:pointer;user-select:none;transition:color .12s,border-color .12s,background .12s}
.share-btn:hover,.share-btn:focus-visible{color:__ACCENT__;border-color:__ACCENT__;
  background:rgba(255,255,255,.05)}
.share-toast{font-size:11.5px;font-weight:600;color:__ACCENT__;opacity:0;transition:opacity .15s;
  white-space:nowrap}
.share-toast.show{opacity:1}

/* Collapsible on narrow screens via the CSS-only checkbox hack (see
   _chrome()'s docstring for why this is a checkbox + label rather than
   <details>/<summary>). The checkbox itself is never seen — only its
   <label> (the hamburger) and, once :checked, the sibling .nav. */
.navcb{position:absolute;width:1px;height:1px;opacity:0;pointer-events:none}
label.navtoggle{display:none;cursor:pointer;color:#93a4bd;
  padding:9px;border-radius:8px;align-items:center;justify-content:center}
label.navtoggle svg rect{fill:currentColor}
label.navtoggle:hover{color:#e8eef7;background:rgba(255,255,255,.05)}
.navcb:checked + label.navtoggle{color:__ACCENT__}
.navcb:focus-visible + label.navtoggle{outline:2px solid __ACCENT__;outline-offset:1px}

/* Groups the nav toggle with the nav itself so the two move together as one
   unit, and — via margin-left:auto — always hugs the right edge of
   whichever row it lands on: the same row as the brand+search on a screen
   wide enough to fit the full nav there too, or its own full row underneath
   once the nav (8 links) is too wide to share one with them. Also the
   positioning context the mobile dropdown below anchors against. */
.hgroup{position:relative;display:flex;align-items:center;gap:14px;flex-wrap:wrap;
  justify-content:flex-end;margin-left:auto}
.headersearch{margin:0}
.headersearch input[type=search]{
  width:150px;font:14px/1.3 Georgia,'Iowan Old Style','Palatino Linotype',serif;
  color:#e8eef7;background:#0d1521;border:1px solid #1e2938;border-radius:999px;
  padding:8px 15px;-webkit-appearance:none;appearance:none;transition:width .15s ease}
.headersearch input[type=search]::-webkit-search-cancel-button{display:none}
.headersearch input[type=search]::placeholder{color:#5a6b80}
.headersearch input[type=search]:focus{outline:none;width:190px;border-color:__ACCENT__;
  box-shadow:0 0 0 3px rgba(247,147,26,.14)}

@media (max-width:760px){
  label.navtoggle{display:flex}
  .hgroup .nav{display:none;position:absolute;right:0;top:calc(100% + 10px);z-index:30;
    flex-direction:column;align-items:stretch;gap:1px;min-width:210px;
    background:#0e1522;border:1px solid #1e2938;border-radius:12px;padding:8px;
    box-shadow:0 16px 40px rgba(0,0,0,.5)}
  .navcb:checked ~ .nav{display:flex}
  .hgroup .nav a{padding:10px 12px;border-radius:8px}
  .hgroup .nav a:hover{background:rgba(255,255,255,.05)}
  .hgroup .nav a.on{background:rgba(247,147,26,.10)}
}
/* Below this, brand + the hamburger alone no longer reliably fit beside a
   150px search input on one line — .hgroup (order 1, its own margin-left:auto
   already pins it to the row's right edge) stays pinned next to the brand,
   and search (order 2) drops to its own full-width row underneath, the same
   "give up the single row" fallback the travel blog's own absolutely-
   positioned search box makes at its 640px. */
@media (max-width:480px){
  header.hsm{flex-wrap:wrap}
  .hgroup{order:1;flex-wrap:wrap}
  .headersearch{order:2;flex:1 1 100%}
  .headersearch input[type=search]{width:100%}
  .headersearch input[type=search]:focus{width:100%}
}

.btitle{font-size:31px;font-weight:400;margin:26px 0 12px;letter-spacing:.01em}
.board-card{border-color:#22384a}
.board-card .ec-d{color:__ACCENT__}

/* ── tags ────────────────────────────────────────────────────────────────── */
a.tg{text-decoration:none;transition:border-color .15s,color .15s}
a.tg:hover{border-color:__ACCENT__;color:#e8eef7}
.taglist{gap:9px}
.taglist .tg{font-size:13.5px;padding:6px 13px}
.tgn{color:#5a6b80;margin-left:6px;font-variant-numeric:tabular-nums}

/* ── entries ─────────────────────────────────────────────────────────────── */
header.hsm{padding:30px 0 6px;text-align:left}
header.hsm .brand{gap:11px}
header.hsm .bmark{width:45px;height:45px;flex:0 0 45px}
.wm{font-size:23px;letter-spacing:.01em}
.wm .em{color:__ACCENT__;font-style:italic}
a{color:__ACCENT__}
.draftban{margin:16px 0 0;padding:11px 15px;border:1px solid #7a5a2a;border-radius:9px;
  background:#1a1408;color:#e2c489;font-size:14.5px;
  font-family:ui-sans-serif,system-ui,sans-serif}
.entry{max-width:760px;margin:22px auto 0}
.etitle{font-size:33px;font-weight:400;line-height:1.22;margin:0 0 10px;letter-spacing:.01em}
.edate{margin:0 0 26px;display:flex;align-items:center;justify-content:space-between;
  gap:14px;flex-wrap:wrap}
.edate-text{color:#5a6b80;font-size:7px;letter-spacing:.06em;
  font-family:ui-sans-serif,system-ui,sans-serif}
.edate-text .live-stamp,.edate-text .upd-stamp{letter-spacing:normal;text-transform:none;
  font-style:italic;color:#4d5c70}
.edate .share-widget{flex:none}
.edate .share-btn{font-size:10px}
.entry p{margin:0 0 20px;color:#c3d0e0;font-size:17px;line-height:1.72}
.entry h2{margin:38px 0 14px;font-size:23px;font-weight:400;color:#e8eef7;
  padding-bottom:7px;border-bottom:1px solid #1b2534}
.entry h3{margin:28px 0 10px;font-size:19px;font-weight:400;color:#e8eef7}
.entry strong{color:#e8eef7;font-weight:700}
.entry em{color:#d6e0ee}
.entry ul,.entry ol{margin:0 0 20px;padding-left:22px;color:#c3d0e0;font-size:17px;
  line-height:1.72}
.entry li{margin:0 0 8px}
.entry figure{margin:26px 0;text-align:center}
.entry figure img{max-width:100%;height:auto;border-radius:10px;display:block;margin:0 auto}
.entry figure video{width:auto;max-width:100%;max-height:640px;border-radius:10px;display:block;
  margin:0 auto;background:#000}
.entry figcaption{margin-top:9px;color:#7f8fa6;font-size:13.5px;font-style:italic;
  line-height:1.55}
.entry blockquote{margin:26px 0;padding:2px 0 2px 20px;border-left:3px solid __ACCENT__;
  color:#d6e0ee;font-size:18.5px;font-style:italic}
.entry blockquote p{color:inherit;font-size:inherit;margin:0}
.entry .verdict{margin:32px 0 0;padding:20px 24px;border-left:3px solid #4ade80;
  border-radius:0 10px 10px 0;background:#0a141c}
.entry .verdict p{margin:0 0 12px}
.entry .verdict p:last-child{margin:0}
.entry .aside{margin:32px 0 26px;padding:20px 24px;border-left:3px solid __ACCENT__;
  border-radius:0 10px 10px 0;background:#0a111c}
.entry .aside p{margin:0 0 12px}
.entry .aside p:last-child{margin:0}
.entry .half-note{color:#7f8fa6;font-size:14.5px;font-style:italic}
.entry hr{border:0;border-top:1px solid #1b2534;margin:34px 0}
.entry table.cmp{width:100%;min-width:480px;border-collapse:collapse;margin:26px 0;font-size:15px}
.entry table.cmp th{text-align:left;padding:10px 14px;color:#e8eef7;font-weight:600;
  font-size:12.5px;letter-spacing:.04em;text-transform:uppercase;border-bottom:2px solid __ACCENT__}
.entry table.cmp td{padding:11px 14px;border-bottom:1px solid #1b2534;color:#c3d0e0;
  vertical-align:top;line-height:1.5}
.entry table.cmp tr:last-child td{border-bottom:0}
.entry table.cmp td:first-child,.entry table.cmp th:first-child{color:#8b9ab0;
  font-size:12.5px;letter-spacing:.03em;text-transform:uppercase;white-space:nowrap}
.tags{margin:34px 0 0;display:flex;flex-wrap:wrap;gap:7px}
.tg{font-family:ui-sans-serif,system-ui,sans-serif;font-size:12px;color:#8b9ab0;
  border:1px solid #1e2938;border-radius:999px;padding:4px 11px;background:#0a111c}
.backlink{max-width:760px;margin:34px auto 0;font-family:ui-sans-serif,system-ui,sans-serif;
  font-size:14.5px}

/* ── the writing list on the board page ──────────────────────────────────── */
.writing{margin:52px 0 0}
.wtitle{margin:0 0 6px;font-size:23px;font-weight:400;color:#e8eef7}
.wsub{margin:0 0 20px;color:#93a4bd;font-size:15px;font-style:italic}
.ecard{display:block;text-decoration:none;padding:18px 20px;margin:0 0 12px;
  border:1px solid #1b2534;border-radius:11px;background:#0a111c;transition:border-color .15s}
.ecard:hover{border-color:#2f4257}
.ec-d{display:block;color:#6e7d92;font-size:9px;letter-spacing:.08em;
  font-family:ui-sans-serif,system-ui,sans-serif;margin-bottom:6px}
.ec-t{display:block;color:#e8eef7;font-size:20px;line-height:1.3;margin-bottom:7px}
.ec-s{display:block;color:#a9b7c9;font-size:15px;line-height:1.6}

/* ── the front-page tile grid ────────────────────────────────────────────── */
/* Same box language as .ecard (border, radius, background), just gridded
   into columns instead of stacked full-width — the shift the front page
   needed once it could no longer show every entry AND every standing page
   as one ever-growing list. See FRONT_TILE_LIMIT / build_front. */
.empty{margin:8px 0 22px;color:#7f8fa6;font-size:14.5px;font-style:italic}
.tilegrid{display:grid;gap:16px}
.tile{display:block;text-decoration:none;overflow:hidden;
  border:1px solid #1b2534;border-radius:12px;background:#0a111c;
  box-shadow:0 1px 2px rgba(0,0,0,.3);transition:transform .15s,border-color .15s,box-shadow .15s}
.tile:hover{border-color:#2f4257;transform:translateY(-2px);
  box-shadow:0 4px 12px rgba(0,0,0,.35),0 14px 32px rgba(0,0,0,.35)}
.tile-media{display:block;margin:0;background:#111a28}
.tile-media img{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover}
.tile-body{display:block;padding:20px 22px}
@media (min-width:640px){
  .tilegrid{grid-template-columns:1fr 1fr}
}
@media (min-width:980px){
  .tilegrid{grid-template-columns:1fr 1fr 1fr}
}

/* ── entry-page recirculation: "Keep reading" + the board pointer ───────── */
/* Both sit under the article and match its 760px measure rather than the
   .wrap's full 1000px — an end-of-article module that runs wider than the
   text it follows reads as a different page bolted on, not as the end of
   this one. Two columns at that width, never the front page's three. */
.readnext{max-width:760px;margin:52px auto 0;
  border-top:1px solid #1b2534;padding-top:26px}
.readnext h2{font:600 12.5px/1 ui-sans-serif,system-ui,sans-serif;
  letter-spacing:.15em;text-transform:uppercase;color:#6e7d92;margin:0 0 16px}
.readnext .tilegrid{grid-template-columns:1fr}
.readnext .ec-t{font-size:17px}
.readnext .ec-s{font-size:14px}
@media (min-width:640px){
  .readnext .tilegrid{grid-template-columns:1fr 1fr}
}
@media (min-width:980px){
  .readnext .tilegrid{grid-template-columns:1fr 1fr}
}
/* Accent-tinted rather than the neutral .tile box, so it reads as "this is
   a different KIND of thing" (a live board, not another article) without
   shouting — it sits between the article and the comment prompt. */
.boardpromo{max-width:760px;margin:38px auto 0}
.boardpromo a{display:block;text-decoration:none;padding:18px 20px;
  border:1px solid rgba(247,147,26,.28);border-radius:12px;
  background:rgba(247,147,26,.05);
  transition:border-color .15s,background .15s}
.boardpromo a:hover{border-color:rgba(247,147,26,.55);
  background:rgba(247,147,26,.09)}
.bp-k{display:block;font:600 11px/1 ui-sans-serif,system-ui,sans-serif;
  letter-spacing:.15em;text-transform:uppercase;color:__ACCENT__;margin-bottom:7px}
.bp-t{display:block;color:#e8eef7;font-size:18px;line-height:1.3;margin-bottom:6px}
.bp-s{display:block;color:#a9b7c9;font-size:14.5px;line-height:1.6}

/* ── the email-list pitch — same accent-tinted-card language as .boardpromo,
   so the two read as siblings rather than two different callout styles ─── */
.subbox{max-width:760px;margin:26px auto 0;padding:20px 22px;text-align:center;
  border:1px solid rgba(247,147,26,.28);border-radius:12px;
  background:rgba(247,147,26,.05)}
.sb-k{margin:0 0 8px;font:600 11px/1 ui-sans-serif,system-ui,sans-serif;
  letter-spacing:.15em;text-transform:uppercase;color:__ACCENT__}
.sb-t{margin:0 0 6px;color:#e8eef7;font-size:19px;line-height:1.3;font-weight:400}
.sb-s{margin:0 0 16px;color:#a9b7c9;font-size:14.5px;line-height:1.6}
.sb-btn{display:inline-block;flex:none;min-width:160px}

/* ── the subscribe modal every .subscribe-trigger opens (2026-09-21) ──────
   Substack's own /embed iframe is a fixed white box with no theming hook —
   wrong rendered inline in the page flow against this site's dark palette,
   but fine as a small floating card over a dimmed backdrop, which is what
   this gives it.
   ⚠️ THE ACTUAL BUG (found 2026-09-22, after two rounds of chasing the
   wrong thing in the iframe/lazy-load timing — see _subscribe_modal()'s
   docstring): the comment that used to sit here claimed `hidden` alone
   kept this invisible, "no extra display rule needed." That's false, and
   it's the exact mistake `#tiles[hidden],#archiveList[hidden],
   #loadMoreWrap[hidden]{display:none!important}` below (the view-toggle
   section) already exists to avoid: `.submodal{display:flex}` and the UA
   stylesheet's `[hidden]{display:none}` have EQUAL specificity, and an
   author rule always beats a UA rule at equal specificity regardless of
   source order — so `display:flex` won on every single page load,
   `hidden` attribute or not. The modal was never click-triggered in
   practice; it covered the whole viewport (confirmed via
   getComputedStyle: `display: flex`, a full-viewport bounding box) the
   instant the CSS parsed, on every device, showing an iframe whose `src`
   was never set until a click that had nothing left to reveal — hence a
   permanently blank card blocking the page, exactly the original report.
   `.submodal[hidden]` below (two simple selectors, strictly higher
   specificity than `.submodal` alone) is what actually keeps it hidden. */
.submodal{position:fixed;inset:0;z-index:999;display:flex;
  align-items:center;justify-content:center;padding:16px}
.submodal[hidden]{display:none}
.submodal-backdrop{position:absolute;inset:0;background:rgba(6,11,20,.75)}
.submodal-card{position:relative;z-index:1;background:#fff;border-radius:14px;
  box-shadow:0 24px 70px rgba(0,0,0,.55);max-width:100%;
  animation:submodal-in .15s ease-out}
.submodal-card iframe{display:block;width:480px;max-width:100%;height:380px;
  border:0;border-radius:14px}
.submodal-close{position:absolute;top:-14px;right:-14px;z-index:2;
  width:32px;height:32px;border:0;border-radius:999px;
  background:#0a111c;border:1px solid #1b2534;color:#e8eef7;
  font-size:20px;line-height:1;cursor:pointer}
.submodal-close:hover{background:#131e2e}
@keyframes submodal-in{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:translateY(0)}}
@media (prefers-reduced-motion:reduce){
  .submodal-card{animation:none}
}

/* ── the archive list — the LIST view of the same pool the tiles show ───── */
/* No longer scoped to `.panel ul.archive` — the list used to only ever
   appear inside the Archive panel; now it's a bare alternate view sitting
   right where the tile grid does (see build_front), same as the travel
   blog's own cards/list toggle. */
ul.archive{list-style:none;margin:0;padding:0;max-width:none}
.archive li{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 12px;
  padding:9px 0;border-bottom:1px dotted #1b2534;color:inherit;margin:0}
.archive li:last-child{border-bottom:0}
.archive .ec-d{display:inline;flex:none;min-width:9.5em;margin-bottom:0}
.archive a{color:#e8eef7;text-decoration:none}
.archive a:hover{text-decoration:underline}

/* ── front-page tag filter bar ───────────────────────────────────────────── */
/* Same pill language as .viewbar/.viewbtn below, so the two control rows
   read as one family. A tag earns a solid or bold chip only by recurring
   (see TAG_BAR_MIN_COUNT); the long tail stays in the DOM (still filterable,
   still linked from an entry's own tag chips) but folded out of sight until
   "+N more" is clicked. */
.filters{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;
  gap:8px;margin:0 0 20px}
.chip{font:13px/1 ui-sans-serif,system-ui,-apple-system,sans-serif;padding:7px 13px;
  border-radius:999px;border:1px solid #1b2534;background:transparent;color:#b9c6d8;
  cursor:pointer;transition:all .15s}
.chip:hover{border-color:__ACCENT__;color:__ACCENT__}
.chip.on{background:__ACCENT__;border-color:__ACCENT__;color:#06131c}
.chip.rare{display:none}
.filters.tags-open .chip.rare{display:inline-block}
.chip.more{border-style:dashed;color:#6e7d92;background:transparent}
.chip.more:hover{border-color:__ACCENT__;color:__ACCENT__}
.chip.w2{color:#e8eef7}
.chip.w3{color:#e8eef7;font-weight:600;border-color:#2f4257}
.chip.w2.on,.chip.w3.on{color:#06131c}
@media (max-width:560px){
  .filters{flex-wrap:nowrap;overflow-x:auto;-webkit-overflow-scrolling:touch;
    justify-content:flex-start;padding-bottom:4px;margin:0 0 16px}
  .chip{flex:0 0 auto;white-space:nowrap}
}

/* ── view toggle + "show more" pagination (front page) ──────────────────── */
/* #tiles/#archiveList are shown/hidden via the `hidden` attribute from JS —
   [hidden] alone loses to a later class rule of equal specificity
   (.tilegrid{display:grid} would win), so each gets an explicit override
   here rather than relying on the UA default. Individual items still use
   inline style.display for pagination, which already wins on specificity. */
#tiles[hidden],#archiveList[hidden],#loadMoreWrap[hidden]{display:none!important}
.viewbar{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;
  gap:8px;margin:22px 0 16px;font:13px/1 ui-sans-serif,system-ui,-apple-system,sans-serif;
  color:#93a4bd}
.viewbtn{font:inherit;padding:7px 13px;border-radius:999px;border:1px solid #1b2534;
  background:transparent;color:#b9c6d8;cursor:pointer;transition:all .15s}
.viewbtn:hover{border-color:__ACCENT__;color:__ACCENT__}
.viewbtn.on{background:__ACCENT__;border-color:__ACCENT__;color:#06131c}
.loadmorewrap{text-align:center;margin:22px 0 0}
.loadmore{font:15px/1 ui-sans-serif,system-ui,-apple-system,sans-serif;
  background:__ACCENT__;color:#06131c;border:0;border-radius:999px;
  padding:13px 28px;cursor:pointer;transition:filter .15s}
.loadmore:hover{filter:brightness(1.1)}
.viewcount{margin:10px 0 0;font:12.5px/1 ui-sans-serif,system-ui,-apple-system,sans-serif;
  color:#6e7d92}

@media (max-width:720px){
  .etitle{font-size:26px}
  .entry p,.entry ul,.entry ol{font-size:16px}
  .ec-t{font-size:18px}
}

@media (max-width:720px){
  .wrap{padding:0 15px 56px}
  h1{font-size:25px}
  .board th,.board td{padding:10px 7px}
  .sp,th.sp,.wh,th.wh{display:none}       /* sparkline + flag are the first to go */
  .n2{display:none}
  .board td{font-size:14px}
  .mk{width:24px;height:24px;flex:0 0 24px}
}
@media (max-width:560px){
  .px,th.px{display:none}                 /* on a phone, rank + name + cap + today */
  .n1{font-size:14px}
}
"""

MARK_SVG = """<svg class="bmark" viewBox="0 0 66 66" fill="none" aria-hidden="true">
  <defs>
    <radialGradient id="bmarkBeamGrad" cx="33" cy="21" r="19" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="__ACCENT__" stop-opacity=".95"/>
      <stop offset="100%" stop-color="__ACCENT__" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="bmarkClip"><circle cx="33" cy="33" r="19"/></clipPath>
  </defs>
  <circle class="bmark-glow" cx="33" cy="33" r="24" fill="none" stroke="__ACCENT__" stroke-width="5"/>
  <g clip-path="url(#bmarkClip)">
    <ellipse cx="33" cy="46" rx="13" ry="5.5" fill="#374357"/>
    <ellipse cx="23" cy="45" rx="6" ry="4.5" fill="#31404f"/>
    <ellipse cx="43" cy="46" rx="6.5" ry="4.5" fill="#3a4a5e"/>
    <polygon points="29,41 37,41 35,23 31,23" fill="#f2f5f9"/>
    <rect x="29.5" y="35" width="7" height="2.2" fill="__ACCENT__" opacity=".85"/>
    <polygon points="30,19 36,19 33,14.5" fill="#f2f5f9"/>
    <rect x="30" y="19" width="6" height="4.2" rx=".7" fill="__ACCENT__"/>
    <circle cx="33" cy="13.8" r=".9" fill="__ACCENT__"/>
    <g class="bmark-beam">
      <path d="M33 21 L51 15 L51 27 Z" fill="url(#bmarkBeamGrad)"/>
    </g>
  </g>
  <circle cx="33" cy="33" r="21" stroke="__ACCENT__" stroke-width="1.4" opacity=".6"/>
</svg>"""

# The hub mark: a byte-for-byte copy of <svg class="mark"> in the hand-written
# root index.html, sized down for the breadcrumb (see the CSS block above).
# That file is hand-written, not built by a script here, so there is nothing
# to import — if the hub mark ever changes, this copy needs to change with
# it, same as every other cross-file "port it by hand" case in this repo.
HUB_MARK_SVG = """<svg class="hubmark" viewBox="0 0 46 46" aria-hidden="true">
  <circle cx="23" cy="23" r="22.5" fill="#0b1929"/>
  <circle cx="23" cy="23" r="22.5" fill="none" stroke="#e8c968" stroke-width="0.7" opacity="0.4"/>
  <line x1="9.5" y1="33.2" x2="36.5" y2="33.2" stroke="#3a4657" stroke-width="1.4"/>
  <rect class="shelf-spine" style="--d:0s" x="11" y="15" width="3.4" height="18" rx="1" fill="#f7931a"/>
  <rect class="shelf-spine" style="--d:.22s" x="15.2" y="12" width="3.4" height="21" rx="1" fill="#e8865c"/>
  <rect class="shelf-spine" style="--d:.44s" x="19.4" y="17" width="3.4" height="16" rx="1" fill="#3fd2a8"/>
  <rect class="shelf-spine" style="--d:.66s" x="23.6" y="13" width="3.4" height="20" rx="1" fill="#e8c968"/>
  <rect class="shelf-spine" style="--d:.88s" x="27.8" y="16" width="3.4" height="17" rx="1" fill="#8fa3ff"/>
  <rect class="shelf-spine" style="--d:1.1s" x="32" y="14" width="3.4" height="19" rx="1" fill="#4fa8dc"/>
</svg>"""


BOARD_BODY_TEMPLATE = """  <div class="tw">
  <table class="board">
    <thead>
      <tr>
        <th class="rk">#</th>
        <th class="as">Asset</th>
        <th class="mc">Market cap</th>
        <th class="px">Price</th>
        <th class="ch">Today</th>
        <th class="sp">30 days</th>
        <th class="wh">Where</th>
      </tr>
    </thead>
    <tbody>
%(rows)s
    </tbody>
  </table>
  </div>

  <div class="panel">
    <h2>How these numbers are made</h2>
    <p>A market capitalisation is just a price multiplied by a count of the thing. For a
    company that count is public and exact. For gold and silver it is a genuine estimate.
    For Bitcoin, it turns out not to be a guess at all — it can be computed exactly from
    public information anyone can check. The working for all four is shown here rather
    than asked to be taken on faith:</p>
    <ul>
      <li><b>Companies</b> — market cap as reported for the listed shares.</li>
      <li><b>Gold</b> — spot price × <code>%(gold)s tonnes</code> of above-ground stock,
      converted at 32,150.7466 troy ounces per tonne.</li>
      <li><b>Silver</b> — the same arithmetic on <code>%(silver)s tonnes</code>. Silver's
      above-ground figure is the softest number on this page; estimates differ a great deal
      depending on whether industrial silver that has been used up is counted.</li>
      <li><b>Bitcoin</b> — price × <code>%(btcc)s</code> coins, computed exactly from
      block height <code>%(btch)s</code> and Bitcoin's own halving schedule. Not an
      estimate — <a href="how-many-bitcoins-are-there.html">the arithmetic is worked
      out here →</a>.</li>
    </ul>
    <p>Gold and silver's tonnage estimates move slowly and are refreshed about once a
    year. Everything else on this board — prices, company values, and now Bitcoin's exact
    coin count — refreshes roughly hourly. The 30-day line is a shape, not a scale — each
    one is drawn to its own high and low, so two sparklines cannot be compared against
    each other.</p>
    <p>This is a curated list, not every asset on earth: the metals, Bitcoin, and the
    large companies that sit near enough to Bitcoin's rank to give it context. Nothing here
    is investment advice, and nothing here is for sale.</p>
  </div>

"""


def build_board(board):
    """The standing asset board. Its own page since 2026-08-07 — it was the front
    page, but a publication's front page should be its writing."""
    assets = board.get("assets", [])
    btc_rank = board.get("btc_rank")
    consts = board.get("constants", {})
    gold_t = consts.get("gold_tonnes")
    silver_t = consts.get("silver_tonnes")
    btc_c = consts.get("btc_circulating")
    btc_h = consts.get("btc_block_height")

    btc_line = ""
    if btc_rank:
        btc_line = ('<span class="dot">·</span><span class="hl">Bitcoin is the '
                    '#%d largest asset on earth</span>' % btc_rank)
    rows = "\n".join(row(a, btc_rank) for a in assets)

    desc = ("The largest assets in the world by market capitalisation — gold, silver, "
            "the biggest public companies and Bitcoin"
            + (", where Bitcoin currently ranks #%d" % btc_rank if btc_rank else "") + ".")

    body = """  <h1 class="btitle">The Asset Board</h1>
  <p class="lede">%(blurb)s</p>
  <p class="stamp">Updated %(gen)s%(btc)s</p>
%(table)s
%(nudge)s
""" % {"blurb": esc(BLURB), "gen": esc(board.get("generated", "—")),
       "btc": btc_line, "table": BOARD_BODY_TEMPLATE % {"rows": rows,
                                                        "gold": "{:,}".format(gold_t),
                                                        "silver": "{:,}".format(silver_t),
                                                        "btcc": "{:,}".format(btc_c),
                                                        "btch": ("{:,}".format(btc_h)
                                                                 if btc_h else "the current block")},
       "nudge": _comment_box("The Asset Board", "%sboard.html" % BASE_URL)}

    # The <title> keeps the descriptive phrase the H1 used to carry. "The Asset
    # Board" is what it is CALLED (and now has a sibling it must be told apart
    # from); "the biggest assets in the world" is what anyone actually searches
    # for, and dropping it from the title to match the shorter H1 would trade a
    # real search term for a house name nobody is looking up yet.
    return _shell(title="The Asset Board — the biggest assets in the world",
                  desc=desc, url="%sboard.html" % BASE_URL, active="board", body=body)


# ─────────────────────────────────────────────────────────── the Crypto Heat Map ──
#
# The top 100 coins by market cap, grouped into three sections and colour-graded
# like a heat map. Rendered from source/finance/crypto_heatmap.json
# (tools/fetch_crypto_heatmap.py). See that script's own docstring for the two
# things worth knowing before touching this: (1) categorisation is one
# deliberately-singleton category (Bitcoin — the coin itself, and nothing
# else, not even its own chain forks or wrapped/custodied representations)
# plus one curated positive list (Infrastructure & Platform), with
# everything else — including Bitcoin's forks/wraps/codebase-cousins —
# falling to "Others" by default, and (2) 3M/6M/YTD are filled in gradually
# by a paced background crawl (CoinGecko has no bulk endpoint for those
# periods at any price, and the free anonymous tier throttles hard) — a
# coin not yet reached by the crawl reads "—" for those three buttons rather
# than a guess or a mislabeled stand-in.

CRYPTO_CATEGORY_ORDER = ("Bitcoin", "Infrastructure & Platform", "Others")
CRYPTO_CATEGORY_BLURB = {
    "Bitcoin": "Bitcoin itself — nothing else. Not its own chain forks "
        "(Bitcoin Cash, Bitcoin SV, Bitcoin Gold), not wrapped or custodied "
        "representations of it (WBTC, cbBTC, ...), and not the independent "
        "chains that only reused its original code (Litecoin, Zcash, Dash, "
        "...). All of those are real coins with their own market caps, and "
        "all of them are grouped under Others instead.",
    "Infrastructure & Platform": "Base-layer blockchains, scaling layers, oracles "
        "and interoperability protocols — the networks everything else is built on.",
    "Others": "Stablecoins, tokenized funds, DeFi applications, exchange tokens, "
        "meme coins — everything that isn't Bitcoin's own family or a base network.",
}
CRYPTO_PERIODS = ("1H", "1D", "7D", "1M", "3M", "6M", "YTD", "1Y")

# ── the treemap — a squarified treemap (Bruls/Huizing/van Wijk, 2000), laid
# out once in Python at build time, not recomputed in the browser. Box AREA is
# each coin's market cap; box COLOUR is its change for whichever period is
# selected. Two levels: the three categories tile the whole canvas first
# (sized by each category's total market cap, which is why Bitcoin &
# Derivatives — really just BTC — dominates the left of the page), then each
# category's own coins are squarified again inside its own rectangle. A fixed
# design canvas (TREEMAP_W × TREEMAP_H) is used for the geometry and then
# expressed as percentages, so the whole thing scales with the page via CSS
# `aspect-ratio` — no JS resize handler needed. Font sizes use CSS container
# query units (`cqw`, relative to .treemapwrap's width) computed from each
# box's own design-time dimensions, so text scales exactly with its box at
# any viewport width without ever being measured at runtime.

TREEMAP_W, TREEMAP_H = 1000.0, 520.0
TREEMAP_HEADER_H = 16.0
TREEMAP_ASPECT = TREEMAP_W / TREEMAP_H


def _treemap_layoutrow(sizes, x, y, dx, dy):
    covered = sum(sizes)
    width = covered / dy
    rects, cy = [], y
    for s in sizes:
        h = s / width
        rects.append((x, cy, width, h))
        cy += h
    return rects


def _treemap_layoutcol(sizes, x, y, dx, dy):
    covered = sum(sizes)
    height = covered / dx
    rects, cx = [], x
    for s in sizes:
        w = s / height
        rects.append((cx, y, w, height))
        cx += w
    return rects


def _treemap_layout(sizes, x, y, dx, dy):
    return (_treemap_layoutrow(sizes, x, y, dx, dy) if dx >= dy
            else _treemap_layoutcol(sizes, x, y, dx, dy))


def _treemap_leftover(sizes, x, y, dx, dy):
    covered = sum(sizes)
    if dx >= dy:
        width = covered / dy
        return (x + width, y, dx - width, dy)
    height = covered / dx
    return (x, y + height, dx, dy - height)


def _treemap_worst(sizes, x, y, dx, dy):
    return max(max(w / h, h / w) for _, _, w, h in _treemap_layout(sizes, x, y, dx, dy))


def _squarify(sizes, x, y, dx, dy):
    """[(x, y, w, h), ...] tiling the given rect, one rect per (already
    area-scaled, already descending-sorted) size in `sizes` — see
    _treemap_areas. Descending order is what makes the greedy row-building
    produce good (near-square) aspect ratios rather than thin slivers."""
    sizes = [s for s in sizes if s > 1e-9]
    if not sizes:
        return []
    if len(sizes) == 1 or dx <= 0 or dy <= 0:
        return _treemap_layout(sizes, x, y, dx, dy)
    i = 1
    while (i < len(sizes)
           and _treemap_worst(sizes[:i], x, y, dx, dy)
               >= _treemap_worst(sizes[:i + 1], x, y, dx, dy)):
        i += 1
    current, remaining = sizes[:i], sizes[i:]
    rects = _treemap_layout(current, x, y, dx, dy)
    if remaining:
        lx, ly, ldx, ldy = _treemap_leftover(current, x, y, dx, dy)
        rects += _squarify(remaining, lx, ly, ldx, ldy)
    return rects


def _treemap_areas(values, dx, dy):
    total = sum(values)
    area = dx * dy
    if total <= 0:
        return [0.0] * len(values)
    return [v / total * area for v in values]


def _crypto_heat_color(v):
    """Same red/green heat scale as CRYPTO_JS's own heatColor() — duplicated
    on purpose (one runs at build time in Python, one in the browser after a
    period toggle) and kept deliberately simple so the two can't drift apart."""
    if v is None:
        return "#1b2534"
    if abs(v) < 0.05:
        return "hsl(210,10%,45%)"
    hue = 142 if v >= 0 else 4
    mag = min(abs(v), 10.0) / 10.0
    lightness = 62 - mag * 20
    return "hsl(%d,68%%,%.0f%%)" % (hue, lightness)


# A flat "0.6x font-size per character" average (the first cut of this
# function) sized every symbol as if it were made of average-width letters —
# fine for "BTC", but "WOO"/"MEW"/"MOODENG" run 25-30% WIDER per character
# than that average (measured directly: rendered each letter A-Z/0-9 alone
# and full ticker strings at a fixed font-size in this exact font stack via
# headless Chrome, then compared pixel widths — see the 2026-09-08 session
# that built this table). Using the flat average for a W/M-heavy symbol
# computed a font-size that looked right by CHARACTER COUNT but visibly
# overflowed its box in the browser (Michael: "you need to make the other
# ones smaller... oversized... compared to Bitcoin" — the ellipsis-truncated
# ETH/BNB/XRP/SOL symbols were this bug, not a proportionality bug; Bitcoin's
# own tile never hit it because its font is HEIGHT-bound, not width-bound,
# so the same wrong formula happened to have slack there). Per-character
# widths fix it exactly instead of guessing a single safer-but-wasteful
# constant for every symbol regardless of its actual letters.
_CRYPTO_CHAR_WIDTH = {
    "A": 0.66, "B": 0.555, "C": 0.64, "D": 0.605, "E": 0.465, "F": 0.46,
    "G": 0.65, "H": 0.61, "I": 0.145, "J": 0.475, "K": 0.59, "L": 0.455,
    "M": 0.745, "N": 0.595, "O": 0.675, "P": 0.53, "Q": 0.675, "R": 0.565,
    "S": 0.565, "T": 0.555, "U": 0.59, "V": 0.645, "W": 0.92, "X": 0.64,
    "Y": 0.63, "Z": 0.545,
    "0": 0.57, "1": 0.33, "2": 0.52, "3": 0.545, "4": 0.58, "5": 0.535,
    "6": 0.56, "7": 0.5, "8": 0.565, "9": 0.565,
}
_CRYPTO_CHAR_W_DEFAULT = 0.6  # any character outside A-Z/0-9 (e.g. "_")
# Two effects stack on top of the raw per-letter widths above, both measured
# directly (render + pixel-measure, not guessed): (1) real inter-letter
# spacing (kerning + each glyph's own side bearings) runs +8-12% wider than
# summing isolated single-letter bounding boxes; (2) at the SMALL sizes most
# tiles actually render at (most tickers are a fraction of Bitcoin's own
# tile), font hinting rounds glyphs to whole device pixels and widens the
# rendered text a further +5-10% beyond what a linear scale-down from a
# large calibration size predicts — a string measured at 200px and divided
# down to 18px comes out measurably narrower than that same string actually
# rendered AT 18px. Both effects together needed +19-23% across every test
# case (8px-90px, ten symbols including the worst offenders: LINK's narrow
# "I", the long compound "FIGR_HELOC"); 1.3 clears the worst of those with
# margin to spare for symbols not in the test set.
_CRYPTO_CHAR_SPACING = 1.3


def _crypto_text_width_ratio(text):
    """Total width of `text`, in units of its own font-size (i.e. the cqw
    value that would make its rendered width exactly fill width_cqw)."""
    return sum(_CRYPTO_CHAR_WIDTH.get(c, _CRYPTO_CHAR_W_DEFAULT)
               for c in text.upper()) * _CRYPTO_CHAR_SPACING


# Every .ctsym/.ctpx/.ctpc/.ctdom span carries its own `max-width:96%` (CSS,
# below) as a last-ditch overflow guard. That 96% is relative to the SPAN'S
# OWN containing tile, a completely different basis than the `cqw` this
# function computes in (relative to the whole .treemapwrap canvas) — the two
# don't automatically agree. Targeting a font that fills exactly 100% of a
# box's width, as this function did before, computes a value CSS then clips
# straight back down to 96% width with an ellipsis: a "correct" fit that
# still visibly truncates every width-bound symbol (paid for 2026-09-08 —
# ETH/BNB/XRP/SOL all read "ET…"/"B…" etc. even after the per-character width
# model above was exact, because the target itself was still 4% too wide;
# Bitcoin's own tile never showed it only because ITS font is HEIGHT-bound,
# comfortably under 96% either way). Targeting this same 96% here — with a
# hair of its own margin — keeps both ceilings in agreement.
_CRYPTO_WIDTH_TARGET = 0.94


def _crypto_fit_font(text, width_cqw, height_cap_cqw):
    """Largest font-size (in cqw units) that fits `text` across width_cqw
    without overflowing sideways, capped at height_cap_cqw so a short string
    in a tall-but-narrow box doesn't blow past its own line's vertical share."""
    width_fit = width_cqw * _CRYPTO_WIDTH_TARGET / max(_crypto_text_width_ratio(text), 0.1)
    return min(width_fit, height_cap_cqw)


# The widest .treemapwrap itself can ever get — .wrap's own max-width (1060)
# minus its 22px left+right padding. `clamp()`'s third argument used to be a
# flat px number (50/16/17/14) picked without this in mind, which meant it
# silently OVERRODE the whole width-proportional design at any ordinary
# desktop width: BTC's computed ~21cqw is ~215px at this container width,
# but the flat 50px ceiling clipped it down to the same 50px as ETH's
# computed ~10cqw (also >50px, also clipped) and BNB's ~6.6cqw (~67px, also
# clipped) — three coins with genuinely different box sizes rendering at the
# identical font size (paid for 2026-09-08: reported as "ETH/BNB/XRP don't
# look smaller than BTC" even though the underlying cqw values already were).
# Deriving the ceiling from each tile's OWN computed value at this container
# width keeps it a pure safety net (only bites if the container ever grows
# past its CSS-enforced maximum) instead of a second, uncoordinated cap that
# fights the first one.
TREEMAP_CONTAINER_PX = 1016.0


def _cqw_px_cap(cqw_value):
    """The pixel size `cqw_value` cqw resolves to at the container's own
    maximum width — i.e. a clamp() ceiling that is a no-op at every width the
    container can actually reach, rather than an independent, smaller cap."""
    return max(cqw_value / 100.0 * TREEMAP_CONTAINER_PX, 6.0)


def _crypto_tile(r, rect, dominance=None):
    x, y, w, h = rect
    left, top = x / TREEMAP_W * 100, y / TREEMAP_H * 100
    width, height = w / TREEMAP_W * 100, h / TREEMAP_H * 100
    # width% IS already width-in-cqw (both relative to the same container
    # width); height% needs the canvas aspect ratio folded in to become
    # comparable, since cqw is a WIDTH-relative unit even when sizing a
    # box's height. See the module note above.
    basis_h = height / TREEMAP_ASPECT
    ch = r.get("chg_1d")
    sym, px_s, pc_s = r["symbol"], crypto_px(r.get("price")), pct(ch)
    # Bitcoin's own box only — the one stat that's a fleet-wide figure
    # (market share of the whole top 100) rather than something about the
    # coin itself, so it never applies to any other tile.
    dom_s = "%.1f%% dominance" % dominance if dominance is not None else None

    lines = ""
    sym_share = 0.42 if dom_s else 0.5
    sym_full = _crypto_fit_font(sym, width, basis_h * sym_share)
    if sym_full >= 6.0:
        sub_share = 0.16 if dom_s else 0.22
        px_f = _crypto_fit_font(px_s, width, basis_h * sub_share)
        pc_f = _crypto_fit_font(pc_s, width, basis_h * sub_share)
        lines = ('<span class="ctsym" style="font-size:clamp(6px,%.2fcqw,%.1fpx)">%s</span>'
                  '<span class="ctpx" style="font-size:clamp(6px,%.2fcqw,%.1fpx)">%s</span>'
                  '<span class="ctpc" style="font-size:clamp(6px,%.2fcqw,%.1fpx)">%s</span>'
                  % (sym_full, _cqw_px_cap(sym_full), esc(sym),
                     px_f, _cqw_px_cap(px_f), px_s,
                     pc_f, _cqw_px_cap(pc_f), pc_s))
        if dom_s:
            dom_f = _crypto_fit_font(dom_s, width, basis_h * sub_share)
            lines += ('<span class="ctdom" style="font-size:clamp(6px,%.2fcqw,%.1fpx)">%s</span>'
                      % (dom_f, _cqw_px_cap(dom_f), dom_s))
    else:
        # No blank tiles: even a box too small for the price/pct lines still
        # shows its symbol, sized as large as actually fits — down to a small
        # but non-zero floor rather than disappearing (Michael's call:
        # "make the symbol relatively sized to the box" instead of a hard
        # cutoff that leaves a wall of unlabelled colour swatches).
        sym_solo = _crypto_fit_font(sym, width, basis_h * 0.85)
        lines = ('<span class="ctsym" style="font-size:clamp(3.5px,%.2fcqw,%.1fpx)">%s</span>'
                  % (sym_solo, _cqw_px_cap(sym_solo), esc(sym)))
    tip = "%s (%s) · %s · %s" % (esc(r["name"]), esc(sym), px_s, pc_s)
    if dom_s:
        tip += " · " + dom_s
    return ('<a class="crytile" href="#row-%s" style="left:%.3f%%;top:%.3f%%;width:%.3f%%;'
            'height:%.3f%%;background:%s" %s title="%s">%s</a>'
            % (esc(r["id"]), left, top, width, height, _crypto_heat_color(ch),
               _crypto_chg_attrs(r), tip, lines))


# Pure squarify is mathematically honest about a lopsided pair — a dominant
# item plus a much smaller remainder ends up EXACTLY area-proportional — but
# geometrically that forces the dominant item's "row" to span the cell's
# full height (or width), and the remainder inherits whatever sliver-thin
# strip is left over. Sizes don't help: it's the SHAPE. That's what turned
# ZEC/BCH/LTC/DASH (roughly 2% of what "Bitcoin" used to include, Bitcoin
# itself being the other ~98%) into a full-height, ~11px-wide column no
# matter how they were stacked inside it — a human can't judge "is that box
# a fifth the size of that one" from a hairline (Michael, 2026-09-08:
# "something about those vertical lines skews the ability to proportionally
# see the box size"). _squarify_floor is the same algorithm with one
# deliberate, disclosed compromise: once a single item exceeds
# MIN_LEFTOVER_FRAC's complement of a cell's share, its row is capped so AT
# LEAST MIN_LEFTOVER_FRAC of the cell's own shorter side is reserved for
# everything else — trading a small, bounded slice of the dominant item's
# exact area (its own numbers are printed on the tile regardless, so nothing
# about it is actually hidden or misstated) for giving the remainder real
# width AND height to be tiled into, which is what actually reads as boxes
# rather than lines. ⭐ Narrowing BITCOIN_DERIVATIVES down to Bitcoin ALONE
# (fetch_crypto_heatmap.py, same day) made this a no-op for Bitcoin's own
# cell specifically — a single-item category has nothing left to be
# dominant OVER — but the function stays: it's generic infrastructure for
# whichever category next develops this shape, not a Bitcoin-specific
# patch. Below the threshold (the ordinary case today — Infrastructure &
# Platform, Others, and Bitcoin's own now-single-item cell) it's a
# byte-for-byte no-op.
MIN_LEFTOVER_FRAC = 0.12
DOMINANT_SHARE_THRESHOLD = 0.85


def _squarify_floor(sizes, x, y, dx, dy, min_leftover_frac=MIN_LEFTOVER_FRAC):
    sizes = [s for s in sizes if s > 1e-9]
    if len(sizes) <= 1 or dx <= 0 or dy <= 0:
        return _squarify(sizes, x, y, dx, dy)
    total = sum(sizes)
    dominant, rest = sizes[0], sizes[1:]
    if not rest or dominant / total < DOMINANT_SHARE_THRESHOLD:
        return _squarify(sizes, x, y, dx, dy)
    min_leftover = min(dx, dy) * min_leftover_frac
    if dx >= dy:
        w = min(dominant / dy, dx - min_leftover)
        dom_rect = [(x, y, w, dy)]
        rest_rects = _squarify_floor(rest, x + w, y, dx - w, dy, min_leftover_frac)
    else:
        h = min(dominant / dx, dy - min_leftover)
        dom_rect = [(x, y, dx, h)]
        rest_rects = _squarify_floor(rest, x, y + h, dx, dy - h, min_leftover_frac)
    return dom_rect + rest_rects


def _crypto_treemap(rows, dominance=None):
    known = set(CRYPTO_CATEGORY_ORDER)
    by_cat = {c: [] for c in CRYPTO_CATEGORY_ORDER}
    for r in rows:
        by_cat.get(r.get("category") if r.get("category") in known else "Others",
                   by_cat["Others"]).append(r)

    # Categories in size order so the biggest anchors the top-left, same
    # reasoning as sorting each category's own coins below.
    cats = [c for c in CRYPTO_CATEGORY_ORDER if by_cat[c]]
    cats.sort(key=lambda c: sum(r["market_cap"] or 0 for r in by_cat[c]), reverse=True)
    cat_totals = [sum(r["market_cap"] or 0 for r in by_cat[c]) for c in cats]
    cat_rects = _squarify(_treemap_areas(cat_totals, TREEMAP_W, TREEMAP_H),
                           0, 0, TREEMAP_W, TREEMAP_H)

    parts = []
    for cat, (cx, cy, cw, cdy) in zip(cats, cat_rects):
        header_h = min(TREEMAP_HEADER_H, max(cdy * 0.12, 12))
        parts.append(
            '<div class="crycat-hdr" style="left:%.3f%%;top:%.3f%%;width:%.3f%%;'
            'height:%.3f%%">%s</div>'
            % (cx / TREEMAP_W * 100, cy / TREEMAP_H * 100, cw / TREEMAP_W * 100,
               header_h / TREEMAP_H * 100, esc(cat)))
        coins = sorted(by_cat[cat], key=lambda r: r["market_cap"] or 0, reverse=True)
        inner_y, inner_h = cy + header_h, cdy - header_h
        if inner_h <= 0 or not coins:
            continue
        values = _treemap_areas([r["market_cap"] or 0 for r in coins], cw, inner_h)
        rects = _squarify_floor(values, cx, inner_y, cw, inner_h)
        parts += [_crypto_tile(r, rect, dominance=(dominance if r["id"] == "bitcoin" else None))
                  for r, rect in zip(coins, rects)]

    return ('  <div class="treemapwrap"><div class="treemap">\n    '
            + "\n    ".join(parts) + "\n  </div></div>")


def _crypto_chg_attrs(r):
    fields = {"1h": "chg_1h", "1d": "chg_1d", "7d": "chg_7d", "1m": "chg_1m",
              "3m": "chg_3m", "6m": "chg_6m", "ytd": "chg_ytd", "1y": "chg_1y"}
    return " ".join(
        'data-chg-%s="%s"' % (key, "" if r.get(field) is None else "%.4f" % r[field])
        for key, field in fields.items())


def crypto_mark(r):
    """The coin's own CoinGecko logo behind a soft colour glow, or — if that
    logo was never cached (fetch failed, or an older checkout hasn't run
    tools/finance_logos.py yet) — the same coloured-monogram fallback every
    other board uses. The glow colour is the same deterministic per-name pick
    the monogram itself would have used, so a coin looks consistent whether
    or not its logo happened to be cached."""
    name = r.get("name", "?")
    colour = MONO[sum(ord(c) for c in name) % len(MONO)]
    img = _cached_crypto_logo_img(r.get("id"))
    if img:
        return f'<span class="mkglow" aria-hidden="true" style="--glow:{colour}">{img}</span>'
    return (f'<span class="mk mk-m" aria-hidden="true" '
            f'style="background:{colour}22;color:{colour};border-color:{colour}55">'
            f'{esc(r.get("symbol", "?")[:1])}</span>')


def crypto_row(r):
    ch = r.get("chg_1d")
    ch_cls = "flat" if ch is None else ("up" if ch >= 0 else "down")
    return f"""      <tr id="row-{esc(r['id'])}" class="cryrow">
        <td class="rk">{r['rank']}</td>
        <td class="as"><span class="asw">{crypto_mark(r)}<span class="nm">
          <span class="n1">{esc(r['symbol'])}</span>
          <span class="n2">{esc(r['name'])}</span>
        </span></span></td>
        <td class="px">{crypto_px(r.get('price'))}</td>
        <td class="mc">{money_cap(r['market_cap']) if r.get('market_cap') is not None else '—'}</td>
        <td class="cs">{abbrev_num(r.get('circulating_supply'))} {esc(r['symbol'])}</td>
        <td class="mc">{money_cap(r['volume_24h']) if r.get('volume_24h') is not None else '—'}</td>
        <td class="ch chp {ch_cls}" {_crypto_chg_attrs(r)}>{pct(ch)}</td>
      </tr>"""


def _crypto_table(rows, label="Subtotal"):
    body = "\n".join(crypto_row(r) for r in rows)
    n = len(rows)
    tot_mc = sum(r["market_cap"] or 0 for r in rows)
    tot_vol = sum(r["volume_24h"] or 0 for r in rows)
    return f"""  <div class="tw">
  <table class="board crypto">
    <thead>
      <tr>
        <th class="rk">#</th>
        <th class="as">Coin</th>
        <th class="px">Price</th>
        <th class="mc">Market cap</th>
        <th class="cs">Circ. supply</th>
        <th class="mc">24h volume</th>
        <th class="ch">Change</th>
      </tr>
    </thead>
    <tbody>
{body}
    </tbody>
    <tfoot>
      <tr>
        <td class="rk"></td>
        <td class="as crytot-l">{label} — {n} coin{'' if n == 1 else 's'}</td>
        <td class="px"></td>
        <td class="mc">{money_cap(tot_mc)}</td>
        <td class="cs"></td>
        <td class="mc">{money_cap(tot_vol)}</td>
        <td class="ch"></td>
      </tr>
    </tfoot>
  </table>
  </div>"""


# Vanilla JS — reads the eight data-chg-* values already baked into each row at
# build time (see _crypto_chg_attrs) and repaints the one Change column when a
# period button is clicked. No fetch, no framework, nothing re-computed: every
# number for every period already exists in the page, this just decides which
# one is showing. Same "click swaps a baked-in value" posture as the Bitcoin
# Board's own range buttons (.bbb), reused here rather than invented twice.
CRYPTO_JS = """
(function(){
  var tabs = document.getElementById('cryptoTabs');
  if(!tabs) return;
  var cells = document.querySelectorAll('table.crypto td.chp');
  var tiles = document.querySelectorAll('.crytile');
  // Mirrors _crypto_heat_color() in build_finance.py — see that function's
  // own note on why the two copies exist and are kept deliberately simple.
  function heatColor(v){
    if(v === null || isNaN(v)) return '#1b2534';
    if(Math.abs(v) < 0.05) return 'hsl(210,10%,45%)';
    var hue = v >= 0 ? 142 : 4;
    var mag = Math.min(Math.abs(v), 10) / 10;
    return 'hsl(' + hue + ',68%,' + (62 - mag * 20).toFixed(0) + '%)';
  }
  function paint(period){
    cells.forEach(function(td){
      var raw = td.getAttribute('data-chg-' + period);
      var v = raw === '' ? null : parseFloat(raw);
      td.classList.remove('up', 'down', 'flat');
      if(v === null || isNaN(v)){
        td.textContent = '\\u2014';
        td.classList.add('flat');
        td.style.background = 'none';
        td.title = (period === '3m' || period === '6m' || period === 'ytd')
          ? 'Not computed yet for this coin \\u2014 3M/6M/YTD fill in gradually in the background.'
          : '';
        return;
      }
      td.textContent = (v >= 0 ? '+' : '') + v.toFixed(2) + '%';
      td.classList.add(v >= 0 ? 'up' : 'down');
      td.title = '';
      var alpha = Math.min(Math.abs(v) / 15, 1) * 0.35;
      td.style.background = v >= 0
        ? 'rgba(74,222,128,' + alpha.toFixed(2) + ')'
        : 'rgba(248,113,113,' + alpha.toFixed(2) + ')';
    });
    tiles.forEach(function(tile){
      var raw = tile.getAttribute('data-chg-' + period);
      var v = raw === '' ? null : parseFloat(raw);
      tile.style.background = heatColor(v);
      var pc = tile.querySelector('.ctpc');
      if(pc) pc.textContent = (v === null || isNaN(v)) ? '\\u2014'
        : (v >= 0 ? '+' : '') + v.toFixed(2) + '%';
    });
  }
  tabs.querySelectorAll('.bbb').forEach(function(btn){
    btn.addEventListener('click', function(){
      tabs.querySelectorAll('.bbb').forEach(function(b){ b.classList.remove('on'); });
      btn.classList.add('on');
      paint(btn.getAttribute('data-period'));
    });
  });
  paint('1d');

  // Clicking a treemap tile jumps to (and briefly flashes) its row in the
  // table below, instead of just a plain in-page anchor jump — a reader
  // clicking a tiny unlabelled sliver in the map needs to actually SEE which
  // row lit up, not just have the page silently scroll.
  function jumpTo(id){
    var row = document.getElementById(id);
    if(!row) return;
    row.scrollIntoView({behavior: 'smooth', block: 'center'});
    row.classList.remove('cryflash');
    void row.offsetWidth;  // restart the CSS transition if it's already mid-fade
    row.classList.add('cryflash');
    setTimeout(function(){ row.classList.remove('cryflash'); }, 1600);
  }
  tiles.forEach(function(tile){
    tile.addEventListener('click', function(e){
      e.preventDefault();
      var id = tile.getAttribute('href').slice(1);
      jumpTo(id);
      history.replaceState(null, '', '#' + id);
    });
  });
  // Loading the page with a #row-... link already in the URL: the browser's
  // OWN native fragment jump (top-aligned, no highlight) can land AFTER this
  // script runs and silently override a same-tick jumpTo() call — waiting for
  // the window 'load' event guarantees this runs last and wins, landing the
  // row centered with its flash rather than pinned to the very top.
  if(location.hash){
    window.addEventListener('load', function(){ jumpTo(location.hash.slice(1)); });
  }
})();
"""

CRYPTO_CSS = """
/* ── The Crypto Heat Map ─────────────────────────────────────────────────── */
.cryh{margin:38px 0 4px;font-size:20px;font-weight:500;color:#e8eef7}
.crycount{margin-left:8px;font-size:12.5px;font-weight:400;color:#6e7d92}
.crysub{margin:0 0 14px;color:#8b9ab0;font-size:13.5px;max-width:640px}
.chtabs{display:flex;flex-wrap:wrap;gap:5px;margin:20px 0 10px}
.crynote{margin:0 0 8px;color:#6e7d92;font-size:12.5px;font-style:italic}
table.crypto td.ch{transition:background .15s;border-radius:4px}
table.crypto td.cs{font-variant-numeric:tabular-nums;color:#a9b7c9;white-space:nowrap}
.treemapwrap{margin:20px 0 6px;container-type:inline-size}
.treemap{position:relative;width:100%;aspect-ratio:1000/520;border-radius:10px;
  overflow:hidden;background:#0a111c}
.crycat-hdr{position:absolute;display:flex;align-items:center;padding:0 10px;
  background:#05080d;color:#e8eef7;font-size:clamp(9px,1.3cqw,14px);font-weight:600;
  letter-spacing:.03em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;z-index:2;
  box-sizing:border-box}
.crytile{position:absolute;display:flex;flex-direction:column;align-items:center;
  justify-content:center;gap:1px;outline:1px solid rgba(5,8,13,.55);color:#fff;
  text-align:center;overflow:hidden;text-shadow:0 1px 2px rgba(0,0,0,.35);
  box-sizing:border-box;transition:filter .12s;font-family:ui-sans-serif,system-ui,sans-serif;
  text-decoration:none;cursor:pointer}
.crytile:hover{filter:brightness(1.15);z-index:3}
.ctsym,.ctpx,.ctpc,.ctdom{max-width:96%;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ctsym{font-weight:700;line-height:1.05}
.ctpx{opacity:.85;line-height:1.15}
.ctpc{font-weight:600;line-height:1.15}
.ctdom{opacity:.8;font-style:italic;line-height:1.15;margin-top:2px}
.crytot-l{color:#93a4bd;font-weight:600;font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
/* The grand total's own double rule (accounting-style "this is the final
   sum") — set apart from every per-category subtotal's plain single line.
   Needs the same `tr:last-child` as the shared `.board tr:last-child td`
   rule it's overriding (that rule zeroes the last row's border on every
   plain data table); matching it is what wins the specificity tie instead
   of reaching for !important. */
table.crygrand tfoot tr:last-child td{border-bottom:3px double #3a4f66;padding-bottom:14px}
/* The flash a table row gets when a treemap tile scrolls it into view —
   fades from the accent colour back to nothing so the reader's eye lands on
   the right row without a jarring permanent highlight. */
table.crypto tr.cryflash td{background:rgba(247,147,26,.28);transition:background 1.3s ease-out}
/* Each coin's cached logo gets a soft colour glow behind it — the same
   per-name colour its monogram fallback would use, so a coin reads
   consistently whether or not its logo was cached. `::before` sits behind
   the <img> (z-index) and blurs a radial swatch of that colour outward past
   the 28px icon; the icon's own shared `.mk` background (opaque, meant to
   backstop a transparent PNG on a light theme) is cleared here so the glow
   actually shows through instead of being boxed in by it. */
.mkglow{position:relative;display:inline-flex;align-items:center;justify-content:center;
  width:28px;height:28px;flex:0 0 28px}
.mkglow::before{content:"";position:absolute;inset:-7px;border-radius:50%;
  background:radial-gradient(circle,var(--glow) 0%,transparent 70%);
  opacity:.55;filter:blur(3px);z-index:0}
.mkglow .mk{position:relative;z-index:1;background:transparent}
@media (max-width:720px){
  .mkglow{width:24px;height:24px;flex:0 0 24px}
}
"""


def _crypto_grand_total(rows):
    """A header-plus-footer-only table (no body — the 100 rows already exist
    above) so the grand total lines up under the same columns as every
    category table, at the true bottom of the page."""
    n = len(rows)
    tot_mc = sum(r["market_cap"] or 0 for r in rows)
    tot_vol = sum(r["volume_24h"] or 0 for r in rows)
    return f"""  <h2 class="cryh">All coins</h2>
  <div class="tw">
  <table class="board crypto crygrand">
    <thead>
      <tr>
        <th class="rk">#</th>
        <th class="as">Coin</th>
        <th class="px">Price</th>
        <th class="mc">Market cap</th>
        <th class="cs">Circ. supply</th>
        <th class="mc">24h volume</th>
        <th class="ch">Change</th>
      </tr>
    </thead>
    <tfoot>
      <tr>
        <td class="rk"></td>
        <td class="as crytot-l">Total — {n} coin{'' if n == 1 else 's'}</td>
        <td class="px"></td>
        <td class="mc">{money_cap(tot_mc)}</td>
        <td class="cs"></td>
        <td class="mc">{money_cap(tot_vol)}</td>
        <td class="ch"></td>
      </tr>
    </tfoot>
  </table>
  </div>"""


def build_crypto_heatmap(board):
    rows = board.get("rows", [])
    known = set(CRYPTO_CATEGORY_ORDER)
    by_cat = {c: [] for c in CRYPTO_CATEGORY_ORDER}
    for r in rows:
        by_cat.get(r.get("category") if r.get("category") in known else "Others",
                   by_cat["Others"]).append(r)

    sections = "\n".join(
        '  <h2 class="cryh">%s<span class="crycount">%d coin%s</span></h2>\n'
        '  <p class="crysub">%s</p>\n%s'
        % (esc(cat), len(by_cat[cat]), "" if len(by_cat[cat]) == 1 else "s",
           esc(CRYPTO_CATEGORY_BLURB[cat]), _crypto_table(by_cat[cat]))
        for cat in CRYPTO_CATEGORY_ORDER if by_cat[cat])

    crawl = board.get("crawl", {})
    covered, total = crawl.get("covered", 0), crawl.get("total", len(rows))
    dom = board.get("btc_dominance_pct")
    btc_row = next((r for r in rows if r["id"] == "bitcoin"), None)
    period_btns = "".join(
        '<button type="button" class="bbb%s" data-period="%s">%s</button>'
        % (" on" if p == "1D" else "", p.lower(), p) for p in CRYPTO_PERIODS)

    desc = ("The top %d cryptocurrencies by market cap, grouped into Bitcoin & "
            "Derivatives, Infrastructure & Platform, and Others, colour-graded by "
            "how much each has moved — with 1H, 1D, 7D, 1M, 3M, 6M, YTD and 1Y "
            "toggle buttons." % len(rows))

    body = f"""  <h1 class="btitle">The Crypto Heat Map</h1>
  <p class="lede">The top {len(rows)} coins by market cap, grouped into three
  kinds. Box size is market cap, colour is how much each has moved. Pick a
  period below — the map and every table column update at once, nothing
  reloads.</p>
  <p class="stamp">Updated {esc(board.get('generated', '—'))}
    <span class="dot">·</span><span class="hl">{len(rows)} coins</span>
    {f'<span class="dot">·</span>BTC dominance {dom:.1f}%' if dom is not None else ''}</p>
  <p class="crynote">Data provided by <a href="https://www.coingecko.com" target="_blank"
    rel="noopener">CoinGecko</a>.</p>
  <div class="chtabs" id="cryptoTabs">{period_btns}</div>
{_crypto_treemap(rows, dominance=dom)}
  <p class="crynote">{covered} of {total} coins have real 3M/6M/YTD figures so
  far — CoinGecko has no bulk endpoint for those periods, so they fill in a
  few coins at a time in the background (see the note below). Until a coin
  is reached, those three buttons read "—" for it rather than a guess.</p>
{sections}
{_crypto_grand_total(rows)}
  <div class="panel">
    <h2>How this board is made, and what it is not</h2>
    <p>The <b>map above</b> is a squarified treemap: every box's AREA is that
    coin's market cap, its COLOUR is the change for whichever period is
    selected, and the three black header bars are the same three categories as
    the tables below — sized by each category's own total market cap, which is
    why Bitcoin (literally just the one coin, at this kind of market cap)
    tends to dominate the page. A coin small enough that its box can't hold
    readable text still gets a colour and a hover tooltip; nothing is dropped
    from the map. <b>One safeguard that exists but isn't active on today's
    board:</b> if a single coin ever came to overwhelm the rest of its own
    category so completely that a purely proportional split would squeeze
    everything else into an unreadable hairline, that coin's box would be
    trimmed by a small, bounded amount so the rest get real width and height
    to be tiled into — genuine boxes, not lines — with that coin's own
    numbers still printed on its tile regardless, so nothing about its true
    size would be hidden or misstated. No category is skewed enough to
    trigger it right now (Bitcoin's own category is just Bitcoin — nothing
    to be dominant OVER).</p>
    <p><b>What Bitcoin's own market cap here actually is — and isn't:</b>
    {("Bitcoin's %s figure is exactly one thing: %s BTC currently in "
      "existence, times its own price. Nothing else." % (
          money_cap(btc_row["market_cap"]), abbrev_num(btc_row["circulating_supply"]))
      ) if btc_row and btc_row.get("market_cap") and btc_row.get("circulating_supply") else
      "Bitcoin's market cap here is exactly one thing: the coins currently in existence, times its own price. Nothing else."}
    It does <b>not</b> add anything for the Bitcoin ETFs (IBIT, FBTC, GBTC and the
    rest) — those are separate securities with their own share price and share
    count, roughly tracking the BTC they hold in trust, but never merged into
    this number. It also does <b>not</b> add anything for the Bitcoin any
    company holds — a company like Strategy buys existing coins on the open
    market, so those coins are already counted inside the circulating-supply
    figure above, not stacked on top of it a second time. That company's own
    STOCK, meanwhile, has its own separate market cap (and often trades at a
    premium to the BTC it holds) that never appears on this board at all.
    <b>Every coin here is priced the same way</b> — circulating supply times
    price, nothing wrapped, staked, or held-in-trust on top of it — which is
    what makes comparing Bitcoin against the other 99 a fair comparison: each
    one is that network's own native asset, not a fund or a company built on
    top of it. <b>Bitcoin's own category holds Bitcoin alone</b> — not its
    chain forks (Bitcoin Cash, Bitcoin SV, Bitcoin Gold), not wrapped or
    custodied representations of it (Wrapped Bitcoin and the like), and not
    the independent chains that only reused its original code (Litecoin,
    Zcash, Dash) — all of those, when they chart in the top 100, are grouped
    under Others instead, on their own separate supply and their own market
    cap. The one double-counting risk worth naming: a wrapped-BTC token's
    market cap represents coins already counted inside Bitcoin's own number,
    so summing "Bitcoin" and "Others" together would count that BTC twice —
    each category's own total stays correct on its own, only a combined
    figure across both would need to net it back out, and none of this
    board's totals do that today.</p>
    <p><b>3M, 6M and YTD are different</b> from every other column on this
    board: CoinGecko has no bulk field for those periods at any price, so each
    one is computed from that coin's own daily price history, fetched a
    handful of coins at a time on a schedule — the same paced-crawl approach
    this site's Ledger uses for slow background jobs elsewhere. A coin's
    3M/6M/YTD is real once it appears, never an approximation of a different
    window standing in for it.</p>
    <p><b>Categories</b> are a deliberately short, curated list rather than an
    exhaustive taxonomy: Bitcoin is the coin itself and only the coin itself;
    Infrastructure & Platform is base chains, scaling layers, oracles and
    interoperability protocols; Others is everything else, including every
    stablecoin and tokenized fund now sitting in the top 100, plus Bitcoin's
    own chain forks, wrapped/custodied representations, and the independent
    chains that merely reused its original code. A brand-new coin entering
    the top 100 renders under Others until it's worth curating into one of
    the first two.</p>
    <p>This is a snapshot of the market, not a recommendation. Nothing here is
    investment advice, and a coin's presence in the top 100 is not an
    endorsement of it.</p>
  </div>
{_comment_box("The Crypto Heat Map", "%scrypto.html" % BASE_URL)}
"""
    return _shell(title="The Crypto Heat Map — top 100 cryptocurrencies — %s" % SITE_NAME,
                  desc=desc, url="%scrypto.html" % BASE_URL, active="crypto",
                  body=body, extra_css=CRYPTO_CSS, extra_js=CRYPTO_JS)


# ─────────────────────────────────────────────────────────── the Crypto Screener ──
#
# An independent, self-contained reimplementation of the 4-pillar scoring behind
# mstr-trader's own private MiSTeRCryptoScreener — see tools/fetch_crypto_screener.py's
# own docstring for the full story (why CoinGecko rather than that tool's own output,
# what's genuinely adapted vs. faithfully ported, and why there is deliberately no
# BUY/HOLD/TRIM/AVOID label anywhere on this page). Reuses MW_JS unmodified for
# sorting — same `table.mw-sort` + `th[data-sort]` + `tr data-*` contract, no new
# client-side script needed.

SCREENER_PILLARS = (
    ("composite", "Score"), ("trend_score", "Trend"), ("momentum_score", "Momentum"),
    ("vol_score", "Volatility"), ("rel_strength_score", "Rel. Strength"),
)


def _screener_bar(v):
    """A plain 0-100 gradient bar — deliberately the same visual language
    regardless of whether the number is good or bad news, since this board
    shows a measurement, not a verdict (no green-means-buy/red-means-sell)."""
    if v is None:
        return '<span class="neutral">—</span>'
    v = max(0.0, min(100.0, v))
    hue = 200 - v * 1.1  # a single blue→amber gradient, not red/green
    return (f'<span class="scb" title="{v:.1f}"><span class="scbfill" '
            f'style="width:{v:.0f}%;background:hsl({hue:.0f},55%,55%)"></span></span>')


def _screener_row(r):
    return f"""      <tr data-composite="{r['composite']}" data-trend="{r['trend_score']}"
        data-momentum="{r['momentum_score']}" data-vol="{r['vol_score']}"
        data-rs="{r['rel_strength_score']}" data-ret1m="{r.get('ret_1m') or 0}"
        data-ret3m="{r.get('ret_3m') or 0}" data-price="{r.get('price') or 0}">
        <td class="rk">{r['rank']}</td>
        <td class="as"><span class="asw">{crypto_mark(r)}<span class="nm">
          <span class="n1">{esc(r['symbol'])}</span>
          <span class="n2">{esc(r['name'])}</span>
        </span></span></td>
        <td class="px">{crypto_px(r.get('price'))}</td>
        <td>{_screener_bar(r['composite'])}</td>
        <td>{_screener_bar(r['trend_score'])}</td>
        <td>{_screener_bar(r['momentum_score'])}</td>
        <td>{_screener_bar(r['vol_score'])}</td>
        <td>{_screener_bar(r['rel_strength_score'])}</td>
        <td class="ch chp {'up' if (r.get('ret_1m') or 0) >= 0 else 'down'}">{pct(r.get('ret_1m'))}</td>
        <td class="ch chp {'up' if (r.get('ret_3m') or 0) >= 0 else 'down'}">{pct(r.get('ret_3m'))}</td>
      </tr>"""


def _screener_table(rows):
    body = "\n".join(_screener_row(r) for r in rows)
    return f"""  <div class="tw">
  <table class="board crypto mw-sort">
    <thead>
      <tr>
        <th class="rk" data-sort="composite">#</th>
        <th class="as">Coin</th>
        <th class="px" data-sort="price">Price</th>
        <th data-sort="composite">Score ▼</th>
        <th data-sort="trend">Trend</th>
        <th data-sort="momentum">Momentum</th>
        <th data-sort="vol">Volatility</th>
        <th data-sort="rs">Rel. Strength</th>
        <th class="ch" data-sort="ret1m">1M</th>
        <th class="ch" data-sort="ret3m">3M</th>
      </tr>
    </thead>
    <tbody>
{body}
    </tbody>
  </table>
  </div>"""


def _screener_unscored(rows):
    if not rows:
        return ""
    items = "\n".join(
        f'      <li>{crypto_mark(r)} <b>{esc(r["symbol"])}</b> '
        f'<span class="dim">{esc(r["name"])} · {crypto_px(r.get("price"))}</span></li>'
        for r in sorted(rows, key=lambda r: r["symbol"]))
    return f"""  <div class="panel">
    <p><b>{len(rows)} more coin{"" if len(rows) == 1 else "s"} not yet scored:</b>
    each needs a year of its own daily price HISTORY on file before Trend, Momentum,
    Volatility and Relative Strength can be computed — not a year to fetch it. That
    history arrives a handful of coins at a time (CoinGecko rate-limits how fast an
    anonymous caller can pull it), so this list typically empties out within about a
    day of a fresh start, never all at once. Nothing here is ever guessed at in the
    meantime — a coin just waits here, showing its real price, until its real score
    is ready.</p>
    <ul class="screenerwait">
{items}
    </ul>
  </div>"""


SCREENER_CSS = """
.scb{display:inline-block;width:64px;height:8px;border-radius:4px;background:#00000014;
  vertical-align:middle;position:relative;overflow:hidden}
:root[data-theme="dark"] .scb, @media (prefers-color-scheme:dark){.scb{background:#ffffff1a}}
.scbfill{display:block;height:100%;border-radius:4px}
.screenerwait{list-style:none;padding:0;margin:0;display:grid;gap:6px;
  grid-template-columns:repeat(auto-fill,minmax(220px,1fr))}
.screenerwait li{display:flex;align-items:center;gap:8px;font-size:13px}
"""


def build_crypto_screener(board):
    rows = board.get("rows", [])
    unscored = board.get("unscored", [])
    crawl = board.get("crawl", {})
    covered, total = crawl.get("covered", 0), crawl.get("total", len(rows) + len(unscored))

    desc = ("A curated ~%d-coin universe ranked on Trend, Momentum, Volatility and "
            "Relative Strength vs. Bitcoin — the calculations behind a screener, with "
            "no buy/sell verdict attached to any coin." % total)

    body = f"""  <h1 class="btitle">The Crypto Screener</h1>
  <p class="lede">A curated universe of {total} coins, scored across four pillars —
  Trend, Momentum, Volatility, and Relative Strength against Bitcoin — and ranked by
  a composite of the four. This shows the calculations, not a recommendation: there
  is no buy, sell, or hold label anywhere on this page.</p>
  <p class="stamp">Updated {esc(board.get('generated', '—'))}
    <span class="dot">·</span><span class="hl">{len(rows)} of {total} coins scored</span></p>
  <p class="crynote">Data provided by <a href="https://www.coingecko.com" target="_blank"
    rel="noopener">CoinGecko</a>.</p>
{_screener_table(rows)}
{_screener_unscored(unscored)}
  <div class="panel">
    <h2>How this board is made, and what it is not</h2>
    <p>Every coin is scored on four pillars, weighted <b>Trend 35% / Momentum 35% /
    Volatility 15% / Relative Strength 15%</b>: <b>Trend</b> is price against its own
    20/50/200-day moving averages, plus whether the 50-day average is itself rising
    and above the 200-day (a "golden cross"). <b>Momentum</b> blends a 1-month and
    3-month return, ranked against every other coin in the universe, refined by a
    small bounded adjustment for RSI position, recent volume expansion, and MACD
    direction. <b>Volatility</b> rewards a coin trading in its own normal range and
    penalises one that has gone dormant or is spiking — moderate is "good," not
    high or low on its own. <b>Relative Strength</b> is the same 1-month/3-month
    blend, but measured as <i>excess</i> return over Bitcoin's own, ranked the same
    way — is this coin outperforming the market's own benchmark, not just rising.</p>
    <p><b>Volatility here is not a true ATR%</b>, the way it is in some private
    tools — CoinGecko's public data gives one closing price per coin per day, not
    the intraday High/Low a true trading range needs. This uses the size of each
    day's price move instead (a close-to-close realized-volatility proxy), scored
    against that same coin's own 20-day average the identical way a true ATR% would
    be — same goal, same shape of scoring, a different raw ingredient.</p>
    <p><b>{covered} of {total}</b> coins have a full year of history cached so far —
    CoinGecko rate-limits how fast an anonymous caller can pull a coin's own daily
    price history (a handful of coins per run before it says no), the same
    paced-crawl approach as this Ledger's Crypto Heat Map board. That's a limit on
    SPEED, not on whether a coin ever gets there — with the boards refreshing several
    times a day, a fresh universe typically finishes filling in within about a day,
    not weeks or months. A coin not yet reached shows its price and name above but
    no score — never a guessed one.</p>
    <p>This is a snapshot of the market, not a recommendation. Nothing here is
    investment advice, and a coin's score is not an endorsement of it — a screener
    ranks against its own universe, not against every coin that exists.</p>
  </div>
{_comment_box("The Crypto Screener", "%scrypto-screener.html" % BASE_URL)}
"""
    return _shell(title="The Crypto Screener — Trend, Momentum, Volatility, Relative Strength — %s" % SITE_NAME,
                  desc=desc, url="%scrypto-screener.html" % BASE_URL, active="crypto-screener",
                  body=body, extra_css=CRYPTO_CSS + SCREENER_CSS, extra_js=MW_JS)


# ─────────────────────────────────────────────────────────── the Treasuries board ──
#
# Our own version of bitbo.io/treasuries: who holds the world's Bitcoin, across six
# kinds of holder. That page is one very long scroll; this one is split the same
# way The Asset Board and The Bitcoin Board already split off their own standing
# pages — a hub with the totals + a compact overall leaderboard, and one full page
# per category. Rendered from source/finance/treasuries.json
# (tools/fetch_treasuries.py), which is itself just a curated BTC-holdings count
# (source/finance/treasuries_seed.json) times one live BTC/USD price — see that
# script's own docstring for why this board ranks by coins held rather than market
# cap the way The Asset Board does.

TREASURY_CATEGORIES = {
    "public":  {"title": "Public Companies", "file": "treasuries-public.html",
                "icon": "🏢", "entry": "treasury_company",
                "blurb": "Publicly traded companies holding Bitcoin on their own "
                         "balance sheet, disclosed in their own SEC/regulatory filings."},
    "mining":  {"title": "Mining Companies", "file": "treasuries-mining.html",
                "icon": "⛏️",
                "blurb": "Bitcoin miners that keep some or all of what they mine "
                         "instead of selling it immediately."},
    "etf":     {"title": "ETFs", "file": "treasuries-etf.html", "icon": "📈", "entry": "etf",
                "blurb": "Exchange-traded funds holding spot Bitcoin directly on "
                         "behalf of their shareholders."},
    "country": {"title": "Countries", "file": "treasuries-countries.html",
                "icon": "🏛️",
                "blurb": "Sovereign and government holdings — mostly assets seized "
                         "in criminal cases, which is what makes these the most "
                         "contested figures on this whole board."},
    "private": {"title": "Private Companies", "file": "treasuries-private.html",
                "icon": "🔒",
                "blurb": "Privately held companies known or publicly reported to "
                         "hold Bitcoin. The softest numbers here: none of these "
                         "file the disclosures a public company has to."},
    "defi":    {"title": "DeFi", "file": "treasuries-defi.html", "icon": "🔗",
                "blurb": "Bitcoin custodied to back a tokenized, on-chain "
                         "representation of itself — wrapped or bridged BTC."},
}
TREASURY_CATEGORY_ORDER = ("public", "etf", "country", "mining", "private", "defi")


def _btc_amt(v):
    """847363 -> '847,363'; 11.69 -> '11.69' — a sub-1,000 holding keeps its
    decimals (otherwise a company holding a fraction of a coin reads as zero)."""
    return f"{v:,.0f}" if v >= 1000 else f"{v:,.2f}"


def treasury_mark(r):
    """A real logo when one is cached (see treasuries_seed.json's `domain`
    field + tools/finance_logos.py), else a flag for a country row (the
    sovereign IS the icon — no logo lookup would ever beat that), else a
    coloured monogram. Same fallback order as mark(), just with a country
    flag standing in for `emoji` — a flag on a MINING company would be a
    domicile claim this board cannot actually verify, so that substitution
    only fires for the country category itself."""
    img = _cached_logo_img(r.get("domain"))
    if img:
        return img
    if r["category"] == "country" and r.get("country"):
        return f'<span class="mk mk-e" aria-hidden="true">{esc(r["country"])}</span>'
    name = r.get("name", "?")
    colour = MONO[sum(ord(c) for c in name) % len(MONO)]
    return (f'<span class="mk mk-m" aria-hidden="true" '
            f'style="background:{colour}22;color:{colour};border-color:{colour}55">'
            f'{esc(name[0].upper())}</span>')


def treasury_row(r, rank, show_category=False):
    sub = esc(r.get("ticker") or TREASURY_CATEGORIES[r["category"]]["title"])
    cat_chip = (f'<span class="trscat">{TREASURY_CATEGORIES[r["category"]]["icon"]} '
                f'{esc(TREASURY_CATEGORIES[r["category"]]["title"])}</span>'
                if show_category else "")
    where = esc(r.get("country") or "") if r["category"] != "country" else ""
    # A row's own `as_of` means it was individually checked against a real
    # source (see its source_note); one that only inherited the seed file's
    # top-level date is a rougher estimate — the "~" says so at a glance,
    # without needing the reader to open source_note to find out.
    as_of = esc(r.get("as_of") or "—")
    verified = bool(r.get("verified"))
    return f"""      <tr>
        <td class="rk">{rank}</td>
        <td class="as"><span class="asw">{treasury_mark(r)}<span class="nm">
          <span class="n1">{_entry_name(r['name'])}</span><span class="n2">{sub}</span></span></span>{cat_chip}</td>
        <td class="mc">{_btc_amt(r['btc_holdings'])} BTC</td>
        <td class="px">{money_cap(r['value_usd'])}</td>
        <td class="pc">{r['pct_of_21m']:.3f}%</td>
        <td class="ao{' v' if verified else ''}" title="{'Individually verified against a real source' if verified else 'Estimate — not yet individually sourced'}">{'' if verified else '~'}{as_of}</td>
        <td class="wh">{where}</td>
      </tr>"""


TREASURY_CSS = """
/* ── The Treasuries board ─────────────────────────────────────────────────────
   Appended only to treasuries*.html (see _shell's extra_css) — namespaced .trs*
   so it can never collide with the asset table's .board/.mc/.px it also reuses. */
.trs-hl{color:__ACCENT__;font-variant-numeric:tabular-nums}
.trsboxes{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:24px 0 0}
.trsbox{display:block;padding:18px 20px;border:1px solid #24303f;border-radius:13px;
  background:linear-gradient(158deg,#111927 0%,#0a111c 64%);
  text-decoration:none;color:inherit;transition:border-color .15s}
.trsbox:hover{border-color:__ACCENT__}
.trsbox .tb-top{display:flex;align-items:center;justify-content:space-between;gap:8px}
.trsbox .tb-i{font-size:20px}
.trsbox .tb-t{font-size:10.5px;letter-spacing:.15em;text-transform:uppercase;color:#93a4bd;
  font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
.trsbox .tb-v{margin-top:9px;font-size:24px;line-height:1.15;color:__ACCENT__;
  letter-spacing:-.01em;font-variant-numeric:tabular-nums;
  font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
.trsbox .tb-s{margin-top:6px;font-size:13px;color:#93a4bd;line-height:1.4}
.trsbox .tb-d{margin:12px 0 0;padding-top:12px;border-top:1px solid #1b2534;
  font-size:13px;color:#93a4bd;line-height:1.45}
.pc{font-variant-numeric:tabular-nums;color:#a9b7c9;white-space:nowrap;text-align:right}
.trscat{display:block;margin-top:2px;font-size:11px;color:#6e7d92}
a.ent{color:inherit;text-decoration:underline dotted #5a6b80;text-underline-offset:3px}
a.ent:hover,a.ent:focus{color:__ACCENT__;text-decoration-color:__ACCENT__}
.ao{font-variant-numeric:tabular-nums;color:#5a6b80;font-size:12.5px;white-space:nowrap}
.ao.v{color:#7f8fa6}
.trsfresh{margin:20px 0 0;color:#5a6b80;font-size:12.5px;font-style:italic;line-height:1.6}
.board tfoot td{border-top:2px solid #24303f;border-bottom:0;padding-top:12px;
  font-weight:700;color:#e8eef7}
.board tfoot .mc,.board tfoot .px,.board tfoot .pc{color:__ACCENT__}
.trstot-l{color:#93a4bd;font-weight:600;font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
@media (max-width:900px){.trsboxes{grid-template-columns:repeat(2,1fr)}}
@media (max-width:520px){.trsboxes{grid-template-columns:1fr}}

/* The Bitcoin Board's own coin mark (BB_COIN_SVG) + its glow, reused here so
   the H1 on every Treasuries page literally carries the same Bitcoin logo —
   just this one component out of BB_CSS, not the whole stylesheet, since
   these pages don't draw the rest of that page's chart/grid. Keep both in
   sync if the coin mark itself ever changes. */
.bbmark{position:relative;display:inline-flex;align-items:center;justify-content:center;
  width:1.16em;height:1.16em;margin-right:.34em;vertical-align:-.17em}
.bbmark::before{content:"";position:absolute;inset:-58%;border-radius:50%;
  background:radial-gradient(circle,rgba(247,147,26,.60) 0%,rgba(247,147,26,.34) 32%,
    rgba(247,147,26,.10) 55%,rgba(247,147,26,0) 72%);
  animation:bbglow 4.2s ease-in-out infinite}
.bbmark svg{position:relative;width:100%;height:100%;display:block;
  filter:drop-shadow(0 1px 7px rgba(247,147,26,.60))}
@keyframes bbglow{0%,100%{opacity:.6;transform:scale(.92)}
  50%{opacity:1;transform:scale(1.08)}}

.trskicker{margin:0 0 10px}
.trskicker a{display:inline-flex;align-items:center;font-size:12px;letter-spacing:.1em;
  text-transform:uppercase;color:#7f8fa6;text-decoration:none;
  font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
.trskicker a:hover{color:__ACCENT__}
.trskicker .bbmark{width:1em;height:1em}

/* ⚠️ Must stay LAST — see BB_CSS's own note on why a rule of equal
   specificity placed earlier silently loses to this one. */
@media (prefers-reduced-motion:reduce){
  .bbmark::before{animation:none;opacity:.8}
}
"""


def _treasury_table(rows, show_category=False):
    body = "\n".join(
        treasury_row(r, (r["rank_category"] if not show_category else r["rank_overall"]),
                     show_category=show_category)
        for r in rows)
    # A footer total for exactly the rows in THIS table — the hub's top-20
    # slice totals the top 20, a category page totals that whole category.
    # Labelled by count rather than assumed, so it's honest either way.
    n = len(rows)
    tot_btc = sum(r["btc_holdings"] for r in rows)
    tot_usd = sum(r["value_usd"] for r in rows)
    tot_pct = sum(r["pct_of_21m"] for r in rows)
    return f"""  <div class="tw">
  <table class="board">
    <thead>
      <tr>
        <th class="rk">#</th>
        <th class="as">Holder</th>
        <th class="mc">BTC held</th>
        <th class="px">Value</th>
        <th class="pc">% of 21M</th>
        <th class="ao" title="~ = estimate; a plain date = individually verified against a real source">As of</th>
        <th class="wh">Where</th>
      </tr>
    </thead>
    <tbody>
{body}
    </tbody>
    <tfoot>
      <tr>
        <td class="rk"></td>
        <td class="as trstot-l">Total — {n} holder{'' if n == 1 else 's'}</td>
        <td class="mc">{_btc_amt(tot_btc)} BTC</td>
        <td class="px">{money_cap(tot_usd)}</td>
        <td class="pc">{tot_pct:.3f}%</td>
        <td class="ao"></td>
        <td class="wh"></td>
      </tr>
    </tfoot>
  </table>
  </div>"""


def _treasury_freshness_line(board):
    """The price and the holdings figures it's multiplied against are not the
    same kind of fresh — the price refreshes hourly with everything else on
    this site, but a holdings count is only as current as the last time
    someone actually checked it (see each row's own "As of" column). Saying
    both, separately, is the same discipline the Bitcoin board already
    applies to its own COMPUTED/POLLED/SNAPSHOT numbers."""
    return (f'<p class="trsfresh">Bitcoin price refreshed {esc(board.get("generated", "—"))} '
            f'(${_n(board.get("btc_price"))}/BTC) — holdings figures are dated '
            f'individually per row below (a plain date is verified against a real '
            f'source, "~" is an estimate); this file was last reviewed '
            f'{esc(board.get("seed_as_of", "—"))}.</p>')


def _treasury_methods_panel():
    return """  <div class="panel">
    <h2>How this board is made, and what it is not</h2>
    <p>Every row here is a count of coins, not a stock price: <code>value = BTC held ×
    the current BTC/USD price</code>. That is simpler than The Asset Board's market-cap
    arithmetic and it is also more honest about what most of these holders actually
    are — a country or a DeFi protocol has no shares outstanding to price.</p>
    <p>This is a <b>curated top-holders list, not an exhaustive registry</b>. Public
    companies and mining companies come from their own SEC/regulatory filings; ETF
    holdings are approximate and move with
    daily fund flows; private companies, countries, and DeFi protocols have no filings
    to check at all; and government figures in particular are frequently disputed,
    partly unconfirmed, and subject to ongoing legal disposal. Every figure is dated and
    will be refreshed periodically, not continuously — treat the ranking as directionally
    right, not as an audited count. Nothing here is investment advice.</p>
  </div>
"""


def build_treasuries_hub(board, cebe=None):
    """The top of the tree: one combined stat+description card per category
    (linking into that category's own full page), plus a compact overall
    leaderboard. `cebe` is the optional companion board (see build_cebe) —
    when present it gets its own featured card, set apart from the six
    holder-category boxes above it since it isn't a seventh category, it's a
    different LENS on the public-company rows already counted above."""
    totals = board.get("totals", {})
    boxes = "\n".join(
        f'    <a class="trsbox" href="{TREASURY_CATEGORIES[c]["file"]}">'
        f'<div class="tb-top"><span class="tb-i">{TREASURY_CATEGORIES[c]["icon"]}</span>'
        f'<span class="tb-t">{esc(TREASURY_CATEGORIES[c]["title"])} →</span></div>'
        f'<div class="tb-v">{_btc_amt(totals.get(c, {}).get("btc", 0))} BTC</div>'
        f'<div class="tb-s">{money_cap(totals.get(c, {}).get("value_usd", 0))} · '
        f'{totals.get(c, {}).get("count", 0)} holders</div>'
        f'<p class="tb-d">{esc(TREASURY_CATEGORIES[c]["blurb"])}</p></a>'
        for c in TREASURY_CATEGORY_ORDER)

    cebe_card = ""
    if cebe and cebe.get("rows"):
        n = len(cebe["rows"])
        top = cebe["rows"][0]
        cebe_card = f"""
  <div class="trsboxes" style="grid-template-columns:1fr;margin-top:14px">
    <a class="trsbox" href="cebe.html">
      <div class="tb-top"><span class="tb-i">🧮</span>
        <span class="tb-t">CEBE — Common Equity Bitcoin Exposure →</span></div>
      <div class="tb-v">{n} companies, sortable</div>
      <div class="tb-s">Leader right now: {esc(top['ticker'])} at {_cbe_int(top['cebe_sats_per_100'])} sats/$100</div>
      <p class="tb-d">A sharper companion board: not how much BTC a company holds, but how
      much of it actually belongs to a COMMON shareholder once debt and preferred stock
      are paid first. Click any column to sort.</p>
    </a>
  </div>"""

    top_rows = sorted(board.get("rows", []), key=lambda r: r["btc_holdings"], reverse=True)[:20]
    table = _treasury_table(top_rows, show_category=True)

    grand_total = _btc_amt(board.get("grand_total_btc", 0))
    desc = (f"Who holds the world's Bitcoin — {grand_total} BTC "
            f"across {board.get('count', 0)} public companies, miners, ETFs, "
            "countries, private companies and DeFi protocols, ranked by coins held.")
    # The grand total gets its own highlight in the on-page lede (not in the
    # plain-text meta/OG descriptions, which can't carry markup) — the one
    # number on the page meant to read as the headline figure.
    lede_html = (f"Who holds the world&#x27;s {BTC_WORD} — "
                 f'<span class="trs-hl">{grand_total} BTC</span> '
                 f"across {board.get('count', 0)} public companies, miners, ETFs, "
                 "countries, private companies and DeFi protocols, ranked by coins held.")
    body = f"""  <h1 class="btitle">{BB_COIN_SVG.replace("__ACCENT__", ACCENT)}Bitcoin Treasuries</h1>
  <p class="lede">{lede_html}</p>
{_entries_line(("%s" % BITCOIN_ENTRY, "Bitcoin"), TREASURY_COMPANY_ENTRY, BITCOIN_ETF_ENTRY)}  <p class="stamp">Updated {esc(board.get('generated', '—'))} · BTC ${_n(board.get('btc_price'))}</p>
  <div class="trsboxes">
{boxes}
  </div>{cebe_card}
  {_treasury_freshness_line(board)}
  <h2 style="margin:34px 0 4px;font-weight:400;font-size:19px">The top 20, across every category</h2>
{table}
{_treasury_methods_panel()}
{_comment_box("Bitcoin Treasuries", "%streasuries.html" % BASE_URL)}
"""
    return _shell(title="Bitcoin Treasuries — who holds the world's Bitcoin",
                  desc=desc, url="%streasuries.html" % BASE_URL, active="treasuries",
                  body=body, extra_css=TREASURY_CSS)


def build_treasuries_category(board, category):
    meta = TREASURY_CATEGORIES[category]
    rows = sorted((r for r in board.get("rows", []) if r["category"] == category),
                  key=lambda r: r["btc_holdings"], reverse=True)
    total = board.get("totals", {}).get(category, {})
    desc = (f"{meta['title']} holding Bitcoin, ranked by coins held — "
            f"{_btc_amt(total.get('btc', 0))} BTC across {total.get('count', 0)} "
            f"holders. {meta['blurb']}")
    table = _treasury_table(rows, show_category=False)
    kicker = (f'  <p class="trskicker"><a href="treasuries.html">'
              f'{BB_COIN_SVG.replace("__ACCENT__", ACCENT)}Bitcoin Treasuries</a></p>')
    body = f"""{kicker}
  <h1 class="btitle">{meta['icon']} {esc(meta['title'])}</h1>
  <p class="lede">{esc(meta['blurb'])}</p>
{_entries_line({"treasury_company": TREASURY_COMPANY_ENTRY, "etf": BITCOIN_ETF_ENTRY}[meta["entry"]]) if meta.get("entry") else ""}  <p class="stamp">Updated {esc(board.get('generated', '—'))} · BTC ${_n(board.get('btc_price'))}
    <span class="dot">·</span><span class="hl">{_btc_amt(total.get('btc', 0))} BTC
    ({money_cap(total.get('value_usd', 0))}) across {total.get('count', 0)} holders</span></p>
  {_treasury_freshness_line(board)}
{table}
{_treasury_methods_panel()}
{_comment_box(meta["title"] + " — Bitcoin Treasuries", "%s%s" % (BASE_URL, meta["file"]))}
  <p class="backlink"><a href="treasuries.html">← All Bitcoin Treasuries categories</a></p>
"""
    return _shell(title=f"{meta['title']} — Bitcoin Treasuries — {SITE_NAME}",
                  desc=desc, url="%s%s" % (BASE_URL, meta["file"]), active="treasuries",
                  body=body, extra_css=TREASURY_CSS)


# ──────────────────────────────────────────────────────────────── the CEBE board ──
#
# A sharper companion to the plain Treasuries board above: not "how much BTC does
# this company hold" but "how much of that BTC actually belongs to a COMMON
# shareholder once every senior claim ahead of them is paid." Ported 2026-09-06
# from mstr-trader's own MiSTeRCEBE tracker — same formula (verified against
# cebetracker.io's own published spec), same curated companies, same measured
# inclusion/exclusion discipline. See tools/fetch_cebe.py's docstring for the
# full math and source/finance/cebe_seed.json's note for provenance.
#
# THE ONE REAL DIFFERENCE FROM EVERY OTHER BOARD ON THIS SITE: it needs a live
# per-company STOCK price, not just one BTC price — see fetch_cebe.py. And it is
# the only page in /finance/ with genuine client-side interactivity beyond the
# Bitcoin board's chart: a click-to-sort table (CEBE_JS below), because ranking
# by a single fixed column (the way the Treasuries board ranks by BTC held) would
# hide the point of a board whose whole thesis is "the headline number isn't the
# only one that matters here."

CEBE_CSS = """
/* ── The CEBE board ───────────────────────────────────────────────────────────
   Namespaced .cbe* so it can never collide with .board/.trs* it also reuses. */
.cbe-g{color:#4ade80}
.cbe-r{color:#f87171}
.cbe-hl{color:__ACCENT__;font-variant-numeric:tabular-nums}
table.cbe th[data-sort]{cursor:pointer;user-select:none;white-space:nowrap}
table.cbe th[data-sort]:hover{color:#e8eef7}
table.cbe td{font-variant-numeric:tabular-nums;white-space:nowrap}
table.cbe td.cbe-nm{white-space:normal;max-width:220px}
.cbe-sub{display:block;margin-top:1px;font-size:11px;color:#6e7d92}
.cbenote{margin:20px 0 0;color:#5a6b80;font-size:12.5px;font-style:italic;line-height:1.6}
"""

# Vanilla JS click-to-sort — reads numeric sort keys off each <tr>'s own
# data-* attributes (baked in at build time, see cebe_row below) and reorders
# the DOM directly. No fetch, no framework: the data never changes without a
# rebuild, so there is nothing to poll. Same interaction pattern as
# mstr-trader's own cebe_tracker.html (click a header to sort desc, click
# again to toggle asc) so the two boards feel like the same tool.
CEBE_JS = """
(function(){
  var tbody = document.getElementById('cbe-tbody');
  if(!tbody) return;
  var ths = document.querySelectorAll('table.cbe th[data-sort]');
  var curKey = null, asc = false;
  function apply(key, toggling){
    var rows = Array.prototype.slice.call(tbody.querySelectorAll('tr'));
    rows.sort(function(a, b){
      var av = parseFloat(a.dataset[key]);
      var bv = parseFloat(b.dataset[key]);
      if(isNaN(av)) av = asc ? Infinity : -Infinity;
      if(isNaN(bv)) bv = asc ? Infinity : -Infinity;
      return asc ? (av - bv) : (bv - av);
    });
    rows.forEach(function(r, i){
      tbody.appendChild(r);
      var rk = r.querySelector('.rk');
      if(rk) rk.textContent = i + 1;
    });
    ths.forEach(function(h){
      h.textContent = h.textContent.replace(/[\\u25B2\\u25BC]/g, '').trim();
    });
    var active = document.querySelector('table.cbe th[data-sort="' + key + '"]');
    if(active) active.textContent += asc ? ' \\u25B2' : ' \\u25BC';
  }
  ths.forEach(function(th){
    th.addEventListener('click', function(){
      var key = th.dataset.sort;
      asc = (curKey === key) ? !asc : false;
      curKey = key;
      apply(key);
    });
  });
})();
"""


def cebe_mark(r):
    """Same fallback tail as treasury_mark() (real logo, else a coloured
    monogram) — the country-flag branch doesn't apply here since every CEBE
    row is a public company, never a country."""
    img = _cached_logo_img(r.get("domain"))
    if img:
        return img
    name = r.get("name", "?")
    colour = MONO[sum(ord(c) for c in name) % len(MONO)]
    return (f'<span class="mk mk-m" aria-hidden="true" '
            f'style="background:{colour}22;color:{colour};border-color:{colour}55">'
            f'{esc(name[0].upper())}</span>')


def _cbe_int(v):
    return "—" if v is None else f"{v:,.0f}"


def _cbe_mnav_cell(m):
    if m is None:
        return '<span class="cbe-sub">—</span>'
    cls = "cbe-g" if m < 1 else ("cbe-r" if m >= 3 else "")
    disc = " ◆" if m < 1 else ""
    return f'<span class="{cls}">{m:.2f}×{disc}</span>'


def _cbe_pct_cell(v):
    if v is None:
        return '<span class="cbe-sub">—</span>'
    cls = "cbe-g" if v < 10 else ("cbe-r" if v >= 30 else "")
    return f'<span class="{cls}">{v:.1f}%</span>'


_COVERAGE_REASON_TXT = {
    "no_preferred": "No preferred stock outstanding — nothing to cover",
    "ocf_undisclosed": "Real preferred stock exists, but this company's operating "
                        "cash flow isn't disclosed at a comparable (core-business-"
                        "only) level — showing a number here would mean forcing "
                        "one, not reporting one",
    "rate_unknown": "Preferred stock exists but its dividend rate is not yet curated",
}


def _cbe_coverage_cell(r):
    ratio = r.get("coverage_ratio")
    if ratio is None:
        reason = r.get("coverage_reason")
        label = "—" if reason == "no_preferred" else "n/a"
        return (f'<span class="cbe-sub" title="{esc(_COVERAGE_REASON_TXT.get(reason, "Not available"))}">'
                f'{label}</span>')
    cls = "cbe-g" if ratio >= 1 else ("cbe-r" if ratio < 0 else "")
    tip = esc(f"Operating cash flow {money_cap(r['operating_cf_usd'])} ÷ annual preferred "
              f"dividend obligation {money_cap(r['annual_div_obligation'])} "
              f"(blended rate {r['preferred_div_rate_pct']:.2f}%) — can the core "
              f"business's own cash flow service the dividend bill?")
    return f'<span class="{cls}" title="{tip}">{ratio:.3f}×</span>'


def _cbe_stress_cell(r):
    s20, s50, base = r.get("stress_sats_per_100_20"), r.get("stress_sats_per_100_50"), r.get("cebe_sats_per_100")
    if s20 is None and s50 is None:
        return '<span class="cbe-sub">—</span>'
    cls50 = "cbe-r" if (s50 is not None and s50 < 0) else ""
    tip = esc(f"At today's price this reads {_cbe_int(base)} sats/$100. Holding the stock "
              f"price and all claims fixed: at BTC −20% it would read {_cbe_int(s20)}; "
              f"at BTC −50% it would read {_cbe_int(s50)}. Not a forecast — a sensitivity test.")
    return (f'<span title="{tip}"><span class="cbe-sub">{_cbe_int(s20)}</span> / '
            f'<span class="{cls50}">{_cbe_int(s50)}</span></span>')


def _cbe_stale_mark(r):
    """A small warning mark when this row's curated figures haven't been touched or re-confirmed in too long
    (tools/figure_freshness.py: 60 days hand-curated, 135 for a row on a quarterly SEC refresh)."""
    if not r.get("figures_stale"):
        return ""
    tip = esc(f"These figures were last confirmed {r.get('figures_age_days')} days ago "
              f"({r.get('figures_confirmed')}). They are curated from the company's filings and may be behind.")
    return f' <span title="{tip}" style="color:#b8860b;cursor:help;font-size:.85em">&#9888;</span>'


def cebe_row(r):
    kind_label = {"miner": "Miner", "exchange": "Exchange"}.get(r["kind"], "Treasury")
    where = esc(r.get("country") or "")
    primary = r.get("primary_ticker")
    sub = esc(primary) if primary else ""
    debt_s = money_cap(r["debt_usd"]) if r["debt_usd"] else "$0"
    pref_s = money_cap(r["preferred_usd"]) if r["preferred_usd"] else "$0"
    tip_parts = [f"Debt {debt_s}", f"Preferred {pref_s}"]
    if r.get("cash_usd"):
        tip_parts.append(f"minus Cash {money_cap(r['cash_usd'])}")
    if r.get("breakeven_btc_price") is not None:
        tip_parts.append(f"break-even BTC price ~${r['breakeven_btc_price']:,.0f}")
    claims_tip = esc(" · ".join(tip_parts))
    claims_cls = "cbe-g" if r["claims_usd"] < 0 else ""
    ds = {
        "price": r["price"], "mnav": r["mnav"] if r["mnav"] is not None else "",
        "claimspct": r["claims_pct"] if r["claims_pct"] is not None else "",
        "cebebtc": r["cebe_btc"], "sats100": r["cebe_sats_per_100"],
        "satsshare": r["cebe_sats_per_share"], "btc": r["btc_holdings"],
        "claimsusd": r["claims_usd"],
        "coverage": r["coverage_ratio"] if r["coverage_ratio"] is not None else "",
        "stress50": r["stress_sats_per_100_50"] if r["stress_sats_per_100_50"] is not None else "",
    }
    ds_attrs = " ".join(f'data-{k}="{v}"' for k, v in ds.items())
    return f"""      <tr {ds_attrs}>
        <td class="rk">{r['rank']}</td>
        <td class="cbe-nm"><span class="asw">{cebe_mark(r)}<span class="nm">
          <span class="n1">{esc(r['ticker'])}</span>
          <span class="cbe-sub">{_entry_name(r['name'])}{(' · ' + sub) if sub else ''} · {where}</span>
        </span></span></td>
        <td>{money_px(r['price'])}</td>
        <td>{_cbe_mnav_cell(r['mnav'])}</td>
        <td>{_cbe_pct_cell(r['claims_pct'])}</td>
        <td class="{claims_cls}">{_cbe_int(r['cebe_btc'])} BTC</td>
        <td class="cbe-hl" style="font-weight:700">{_cbe_int(r['cebe_sats_per_100'])}</td>
        <td>{_cbe_int(r['cebe_sats_per_share'])}</td>
        <td>{_btc_amt(r['btc_holdings'])}{_cbe_stale_mark(r)}</td>
        <td title="{claims_tip}" class="{claims_cls}">{money_cap(r['claims_usd']) if r['claims_usd'] >= 0 else '-' + money_cap(-r['claims_usd'])}</td>
        <td>{_cbe_coverage_cell(r)}</td>
        <td>{_cbe_stress_cell(r)}</td>
      </tr>"""


def _cebe_table(rows):
    body = "\n".join(cebe_row(r) for r in rows)
    return f"""  <div class="tw">
  <table class="board cbe">
    <thead>
      <tr>
        <th class="rk">#</th>
        <th>Company</th>
        <th data-sort="price" title="Live last-trade price">Price</th>
        <th data-sort="mnav" title="Market cap ÷ gross BTC NAV — reference only, ignores the claims waterfall. Below 1× (◆) = trading under its own gross BTC">mNAV</th>
        <th data-sort="claimspct" title="Net (Debt + Preferred − Cash) as % of BTC NAV">Claims %</th>
        <th data-sort="cebebtc" title="BTC NAV minus net senior claims — what's left for common">CEBE (BTC)</th>
        <th data-sort="sats100" title="CEBE sats/share × 100 ÷ stock price — the number to actually compare across tickers. ▼ default sort">Sats/$100 ▼</th>
        <th data-sort="satsshare" title="CEBE expressed as sats behind each common share">CEBE sats/sh</th>
        <th data-sort="btc" title="Total BTC held">BTC held</th>
        <th data-sort="claimsusd" title="Net senior claims (debt + preferred − cash) — hover a row for the breakdown and break-even price">Claims $</th>
        <th data-sort="coverage" title="Operating cash flow (core business, TTM) ÷ annual preferred dividend obligation — a going-concern check, not a liquidation one. — for names with no preferred stock">Pref coverage</th>
        <th data-sort="stress50" title="Sats/$100 if BTC fell 20% / 50% from today, holding the stock price and all claims fixed. Not a forecast.">BTC stress (−20%/−50%)</th>
      </tr>
    </thead>
    <tbody id="cbe-tbody">
{body}
    </tbody>
  </table>
  </div>"""


def _cebe_methods_panel(board):
    excluded = board.get("excluded_count", 0)
    return f"""  <div class="panel">
    <h2>How this board is made, and what it is not</h2>
    <p><b>Claims</b> = Debt + Preferred stock liquidation preference − Cash on hand
    (cash can pay those claims down before the BTC is ever touched, so it nets
    against them — matches cebetracker.io's own published formula).
    <b>CEBE (BTC)</b> = (BTC held × BTC price − Claims) ÷ BTC price — what's
    actually left for a COMMON shareholder once debt and preferred stock are
    paid. <b>Sats/$100</b> is the number to actually compare across tickers:
    sats of real common-equity BTC exposure per $100 spent on the STOCK, after
    every senior claim is netted out.</p>
    <p>This is a <b>liquidation-waterfall stress test, not a going-concern
    figure</b> — it assumes every claim is paid TODAY. In practice a company
    services its preferred dividends and debt coupons as a going concern and
    the BTC just compounds; low CEBE coverage is a solvency-stress signal, not
    evidence the stock is mispriced right now. Debt, preferred, and cash
    figures are curated approximations refreshed periodically from filings — except Strategy's, Strive's, MARA's, Twenty One's, Riot's, CleanSpark's, Hut 8's and Block's, which are read from their own SEC filings on EDGAR (MARA, Twenty One, Riot and CleanSpark: bitcoin and cash from the latest 10-Q or 10-K, plus debt for MARA, Riot and CleanSpark; Hut 8 and Block: bitcoin only, Hut 8's own coins excluding American Bitcoin's; Strategy: its latest 10-Q, cash is cash and equivalents plus short-term investments; Strive: its weekly 8-K, cash is cash and equivalents only, preferred is SATA plus SATS shares at their $100 stated amount).
    {f"{excluded} compan{'y' if excluded == 1 else 'ies'} from the same curated list "
      "were checked and left off this run because yfinance could not price "
      f"{'it' if excluded == 1 else 'them'}, or the most recent quote was too old to "
      "trust — a company disappearing from here is a data gap, not a claim it stopped "
      "holding Bitcoin." if excluded else ''}
    Nothing here is investment advice.</p>
  </div>

  <div class="panel">
    <h2>Pref coverage — a going-concern check, not a liquidation one</h2>
    <p>Everything above this point is a liquidation snapshot — what would be left if
    every claim were paid off TODAY. That's the wrong lens for a question that
    actually matters day to day: <i>can the company keep paying its preferred
    dividend out of its own business, or is it funding that dividend some other
    way?</i> <b>Annual dividend obligation</b> = preferred liquidation preference ×
    blended dividend rate. <b>Coverage</b> = operating cash flow (core business,
    trailing twelve months) ÷ that obligation. Above 1× means operations cover the
    bill; below 1× — and especially negative, like MSTR today — means the dividend
    is being funded some other way entirely: a capital raise, asset sales, a
    dedicated cash reserve, not the business itself.</p>
    <p>A blank here means one of two different things, kept separate on purpose: a
    dash (—) means the company has no preferred stock at all, so there's nothing to
    cover. "n/a" means real preferred stock exists but the company's own disclosures
    don't isolate core-business cash flow cleanly enough to compute this honestly
    (Metaplanet today, whose consolidated cash flow is swamped by its Bitcoin
    Income Business) — that's a data gap, not a zero, and we'd rather show the gap
    than force a number into it.</p>
  </div>

  <div class="panel">
    <h2>BTC stress — a sensitivity test, not a forecast</h2>
    <p>Shows what Sats/$100 would read if BTC fell 20% or 50% from today, holding
    the stock price and every claim (debt, preferred, cash) exactly where they are.
    It deliberately does NOT also drop the stock price in proportion — if it did, a
    company whose whole balance sheet is BTC would show an artificially stable
    ratio (both sides of the fraction shrinking together), which would hide the
    exact risk this exists to expose: fixed-dollar claims eating a growing share of
    a shrinking BTC pile. This is why a heavily preferred- or debt-funded name's
    stress numbers fall off faster than a debt-free one's — the claims don't shrink
    when BTC does, so they consume a bigger bite of a smaller pie. A negative −50%
    reading is a real signal: common's claimed BTC backing would be gone at that
    price, even though the company still legally owns every coin. Not a prediction
    of what BTC will do, and not a claim the stock price would actually hold
    still — a pure "how much of the cushion is claims-related" isolation test.</p>
  </div>
"""


def build_cebe(board):
    rows = board.get("rows", [])
    kicker = (f'  <p class="trskicker"><a href="treasuries.html">'
              f'{BB_COIN_SVG.replace("__ACCENT__", ACCENT)}Bitcoin Treasuries</a></p>')
    desc = ("Common Equity Bitcoin Exposure — what's left of a treasury company's "
            "Bitcoin for COMMON shareholders after every senior claim (debt, "
            "preferred stock) is paid, ranked by sats of real exposure per $100. "
            f"{len(rows)} companies, sortable.")
    table = _cebe_table(rows)
    body = f"""{kicker}
  <h1 class="btitle">{BB_COIN_SVG.replace("__ACCENT__", ACCENT)}CEBE — Common Equity Bitcoin Exposure</h1>
  <p class="lede">Plain "BTC per share" counts every coin a company holds as if it
  all belonged to you. It doesn't — debt and preferred stock sit ahead of common
  stock in line. <span class="cbe-hl">CEBE</span> answers the sharper question:
  what's actually left once they're paid? Click any column to sort.</p>
{_entries_line(("%s" % BITCOIN_ENTRY, "Bitcoin"), TREASURY_COMPANY_ENTRY)}  <p class="stamp">Updated {esc(board.get('generated', '—'))} · BTC ${_n(board.get('btc_price'))}
    <span class="dot">·</span><span class="hl">{len(rows)} companies priced</span></p>
{table}
{_cebe_methods_panel(board)}
{_comment_box("CEBE — Common Equity Bitcoin Exposure", "%scebe.html" % BASE_URL)}
  <p class="backlink"><a href="treasuries.html">← All Bitcoin Treasuries categories</a></p>
"""
    return _shell(title="CEBE — Common Equity Bitcoin Exposure — Bitcoin Treasuries — %s" % SITE_NAME,
                  desc=desc, url="%scebe.html" % BASE_URL, active="treasuries",
                  body=body, extra_css=TREASURY_CSS + CEBE_CSS, extra_js=CEBE_JS)


# ───────────────────────────────────────────────────────── the Bitcoin board ──
#
# A standing page for the network's own numbers, the way board.html is a standing
# page for the world's assets. Rendered from source/finance/bitcoin_stats.json
# (tools/fetch_bitcoin_stats.py) plus asset_board.json for the gold comparison.
#
# THREE KINDS OF NUMBER LIVE ON THIS PAGE AND THEY ARE NOT THE SAME KIND OF TRUE.
# The page says which is which, in its own methods panel, because a dashboard that
# presents an hourly snapshot, a live poll and a deterministic clock in identical
# type is quietly lying about two of them:
#   1. COMPUTED — supply, halvings, milestones. Bitcoin's issuance is a public rule;
#      these are arithmetic on the live block height and are exact.
#   2. POLLED   — price, height, mempool, fees, difficulty, hash rate. Baked at
#      build time and then refreshed in the reader's browser (see BB_JS).
#   3. SNAPSHOT — chain size, all-time totals, Lightning. Hourly at best, and
#      Lightning's own upstream snapshot can be days old, so it carries its date.

SATS = 100_000_000
TYPICAL_TX_VBYTES = 141    # 1 input, 2 outputs, native segwit — the ordinary case


def _n(v, dp=0):
    """Comma-grouped, or an em dash when the source did not answer. Never 0:
    a zero that means "we don't know" is the most expensive kind of wrong on a
    page like this."""
    return "—" if v is None else f"{v:,.{dp}f}"


def _usd(v, dp=0):
    return "—" if v is None else f"${v:,.{dp}f}"


def _hashrate_fmt(v):
    """907647359369144800000 -> '907.6 EH/s'."""
    if not v:
        return "—"
    for unit, size in (("ZH/s", 1e21), ("EH/s", 1e18), ("PH/s", 1e15), ("TH/s", 1e12)):
        if v >= size:
            return f"{v / size:,.1f} {unit}"
    return f"{v:,.0f} H/s"


def _bytes_fmt(v):
    if not v:
        return "—"
    for unit, size in (("TB", 1e12), ("GB", 1e9), ("MB", 1e6)):
        if v >= size:
            return f"{v / size:,.1f} {unit}"
    return f"{v:,.0f} B"


def _clock(seconds):
    """'588d 04:11:22'. The pre-JavaScript paint of every countdown on the page,
    so the numbers are right for a reader with scripting off — they simply do
    not tick."""
    if seconds is None or seconds < 0:
        return "—"
    d, rem = divmod(int(seconds), 86400)
    h, rem = divmod(rem, 3600)
    m, s = divmod(rem, 60)
    return ("%sd " % f"{d:,}" if d else "") + "%02d:%02d:%02d" % (h, m, s)


def _ago(seconds):
    if seconds is None or seconds < 0:
        return "—"
    seconds = int(seconds)
    if seconds < 60:
        return "%ds ago" % seconds
    if seconds < 3600:
        return "%dm %ds ago" % (seconds // 60, seconds % 60)
    return "%dh %dm ago" % (seconds // 3600, seconds % 3600 // 60)


def _btc_height_at_supply(target_btc):
    """The first block at which cumulative issuance reaches `target_btc`.

    The inverse of the subsidy sum, and the only way to date a supply
    milestone: "when was 95% of all bitcoin issued" is a question about a block
    height, which _btc_era_date() can then turn into a date.
    """
    target = int(round(target_btc * SATS))
    total = 0
    for epoch in range(64):
        subsidy = (50 * SATS) >> epoch
        if subsidy == 0:
            return None
        lo = max(1, epoch * BTC_HALVING_INTERVAL)
        hi = epoch * BTC_HALVING_INTERVAL + BTC_HALVING_INTERVAL - 1
        blocks = hi - lo + 1
        if total + blocks * subsidy >= target:
            return lo + -(-(target - total) // subsidy) - 1
        total += blocks * subsidy
    return None


def _bb_milestone(fraction):
    """'≈March 12, 2035' — the ≈ is load-bearing. Every date past the last real
    halving is extrapolated at Bitcoin's 10-minute target, and real blocks do
    not keep to it."""
    h = _btc_height_at_supply(BTC_TRUE_MAX * fraction)
    if h is None:
        return "—"
    d, exact = _btc_era_date(h)
    return ("" if exact else "≈") + blogkit.pretty_date(d)


def _bb_chart(points, w=320, h=62, cls="bbchart"):
    """A wide area chart from [[timestamp, value], …], scaled to its own range.

    Same honesty caveat as the board's sparklines: this is a SHAPE, not a scale.
    It carries no axis because it is drawn between its own high and low, so two
    of these cannot be compared against each other.
    """
    vals = [p[1] for p in (points or [])
            if isinstance(p, list) and len(p) == 2 and isinstance(p[1], (int, float))]
    if len(vals) < 3:
        return ""
    lo, hi = min(vals), max(vals)
    span = (hi - lo) or 1.0
    step = w / (len(vals) - 1)
    pts = " ".join("%.1f,%.1f" % (i * step, h - 4 - (v - lo) / span * (h - 8))
                   for i, v in enumerate(vals))
    # ACCENT, not the __ACCENT__ sentinel: _shell only substitutes that inside the
    # stylesheet, so a placeholder left in the body reaches the browser as a colour
    # it cannot parse and the chart paints itself black. (Which it did, once.)
    return ('<svg class="%s" viewBox="0 0 %d %d" preserveAspectRatio="none" '
            'aria-hidden="true" focusable="false">'
            '<polygon points="0,%d %s %d,%d" fill="%s" opacity=".14"/>'
            '<polyline points="%s" fill="none" stroke="%s" stroke-width="1.7" '
            'stroke-linejoin="round" stroke-linecap="round" '
            'vector-effect="non-scaling-stroke"/></svg>'
            % (cls, w, h, h, pts, w, h, ACCENT, pts, ACCENT))


def _bb_row(label, value, vid=None, note=None, cls=""):
    """One label/value line. `vid` is the id the live layer writes into — a row
    without one is a number that genuinely cannot change between builds."""
    return ('<div class="bbrow"><span class="bbk">%s%s</span>'
            '<span class="bbv%s"%s>%s</span></div>'
            % (esc(label),
               '<span class="bbn">%s</span>' % esc(note) if note else "",
               (" " + cls) if cls else "",
               ' id="%s"' % vid if vid else "", value))


def _bb_card(title, rows, extra=""):
    return ('  <section class="bbc">\n    <h2>%s</h2>\n%s%s\n  </section>'
            % (esc(title), "\n".join("    " + r for r in rows if r), extra))


# The coin in the page title. Drawn as geometry rather than set as the ₿
# character (U+20BF) on purpose: that codepoint arrived in Unicode 10 and is
# still missing from plenty of installed fonts, including some builds of the
# Georgia this publication sets its headings in. A tofu box in an <h1> is worse
# than no icon at all, and a path renders identically everywhere.
BB_COIN_SVG = """<span class="bbmark" aria-hidden="true"><svg viewBox="0 0 44 44">
  <defs>
    <linearGradient id="bbCoinFace" x1="0.15" y1="0" x2="0.8" y2="1">
      <stop offset="0%" stop-color="#ffd694"/>
      <stop offset="46%" stop-color="__ACCENT__"/>
      <stop offset="100%" stop-color="#a85c07"/>
    </linearGradient>
    <linearGradient id="bbCoinRim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffe3b4"/>
      <stop offset="100%" stop-color="#7d4304"/>
    </linearGradient>
  </defs>
  <circle cx="22" cy="22" r="21" fill="url(#bbCoinRim)"/>
  <circle cx="22" cy="22" r="18.4" fill="url(#bbCoinFace)"/>
  <g stroke="#fffaf0" fill="none">
    <!-- The prongs run UNDER the letter and are drawn first, so the bowls'
         bars cap them cleanly. Round ends; the letter's own strokes are butt
         ended, because a round cap on the stem overshoots the top bar and
         leaves a bump on the left shoulder. -->
    <g stroke-width="2.2" stroke-linecap="round">
      <path d="M16.9 8.7v5.4M23.4 8.7v5.4M16.9 29.9v5.4M23.4 29.9v5.4"/>
    </g>
    <g stroke-width="3.4" stroke-linecap="butt" stroke-linejoin="round">
      <path d="M16.9 13.6v16.8"/>
      <!-- The bars start at the stem's OUTER edge (16.9 − 3.4/2 = 15.2), not at
           its centre line: starting at the centre leaves the letter's top edge
           1.7 higher to the right of x=16.9 than to the left of it, which reads
           as a shelf cut out of the left shoulder. -->
      <path d="M15.2 13.6h7a4.05 4.05 0 010 8.1H15.2"/>
      <path d="M15.2 21.7h7.8a4.35 4.35 0 010 8.7H15.2"/>
    </g>
  </g>
</svg></span>"""


BB_CSS = """
/* ── The Bitcoin Board ────────────────────────────────────────────────────────
   Appended to that one page only (see _shell's extra_css), because every page
   here inlines its whole stylesheet and thirty pages should not carry a grid
   none of them draws. Namespaced .bb* so it can never reach the asset table. */
/* The coin, and the glow behind it. The glow is a separate blurred layer
   rather than a shadow on the SVG so it can breathe on its own timing without
   the coin itself moving — a title that pulses is a title that is hard to
   read. Sized in em, so it tracks the heading at every breakpoint. */
.bbmark{position:relative;display:inline-flex;align-items:center;justify-content:center;
  width:1.16em;height:1.16em;margin-right:.34em;vertical-align:-.17em}
.bbmark::before{content:"";position:absolute;inset:-58%;border-radius:50%;
  background:radial-gradient(circle,rgba(247,147,26,.60) 0%,rgba(247,147,26,.34) 32%,
    rgba(247,147,26,.10) 55%,rgba(247,147,26,0) 72%);
  animation:bbglow 4.2s ease-in-out infinite}
.bbmark svg{position:relative;width:100%;height:100%;display:block;
  filter:drop-shadow(0 1px 7px rgba(247,147,26,.60))}
@keyframes bbglow{0%,100%{opacity:.6;transform:scale(.92)}
  50%{opacity:1;transform:scale(1.08)}}

.bblede{margin:10px 0 0;color:#b9c6d8;font-size:16.5px;max-width:780px}
.bbstamp{margin:15px 0 0;color:#7f8fa6;font-size:13.5px;display:flex;
  align-items:center;gap:9px;flex-wrap:wrap;
  font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
.bbdot{width:8px;height:8px;border-radius:50%;background:#4ade80;flex:0 0 8px;
  animation:bbpulse 2.6s ease-out infinite}
.bbdot.off{background:#6e7d92;animation:none}
@keyframes bbpulse{0%{box-shadow:0 0 0 0 rgba(74,222,128,.5)}
  70%{box-shadow:0 0 0 7px rgba(74,222,128,0)}
  100%{box-shadow:0 0 0 0 rgba(74,222,128,0)}}
.bbsep{color:#3f4c5f}

.bbhero{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:24px 0 0}
.bbh{padding:17px 19px;border:1px solid #24303f;border-radius:13px;
  background:linear-gradient(158deg,#111927 0%,#0a111c 64%)}
.bbh-l{font-size:10.5px;letter-spacing:.15em;text-transform:uppercase;color:#7f8fa6;
  font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
.bbh-v{margin-top:8px;font-size:28px;line-height:1.1;color:#e8eef7;
  letter-spacing:-.01em;font-variant-numeric:tabular-nums;white-space:nowrap;
  font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
.bbh-v.am{color:__ACCENT__}
.bbh-s{margin-top:8px;font-size:13px;color:#93a4bd;line-height:1.45}

.bbgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(298px,1fr));
  gap:16px;margin:16px 0 0;align-items:start}
.bbc{border:1px solid #1b2534;border-radius:13px;background:#0a111c;padding:16px 19px}
.bbc h2{margin:0 0 8px;font-size:11.5px;letter-spacing:.15em;text-transform:uppercase;
  font-weight:500;color:__ACCENT__;border:0;padding:0;
  font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
.bbrow{display:flex;align-items:baseline;justify-content:space-between;gap:16px;
  padding:8px 0;border-bottom:1px solid #131b27}
.bbrow:last-child{border-bottom:0}
.bbk{color:#93a4bd;font-size:14.5px;line-height:1.35}
.bbn{display:block;color:#5a6b80;font-size:12px;font-style:italic}
.bbv{color:#e8eef7;font-size:15px;font-weight:600;white-space:nowrap;
  font-variant-numeric:tabular-nums;
  font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
.bbv.am{color:__ACCENT__}.bbv.up{color:#4ade80}.bbv.down{color:#f87171}
/* The flash is the whole "it is alive" signal, so it is deliberately a
   background wash and not a colour change: recolouring the digits makes a
   number that merely refreshed look like a number that moved. */
.bbflash{animation:bbflash 1.4s ease-out}
@keyframes bbflash{0%{background:rgba(247,147,26,.30)}100%{background:transparent}}

.bbbar{margin:13px 0 5px;height:9px;border-radius:999px;background:#151f2c;
  overflow:hidden}
.bbbar i{display:block;height:100%;border-radius:999px;background:__ACCENT__;
  transition:width .6s ease}
.bbbarl{display:flex;justify-content:space-between;gap:12px;color:#6e7d92;
  font-size:12px;font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
.bbchart{margin:12px 0 2px;display:block;width:100%;height:62px}

/* ── the full-width market card ──────────────────────────────────────────── */
.bbwide{grid-column:1/-1}
.bbctl{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;
  justify-content:space-between;margin:4px 0 2px}
.bbbtns{display:flex;flex-wrap:wrap;gap:5px}
.bbb{font-family:ui-sans-serif,system-ui,-apple-system,sans-serif;font-size:11.5px;
  letter-spacing:.05em;color:#8b9ab0;background:#0d1521;border:1px solid #1e2938;
  border-radius:7px;padding:5px 9px;cursor:pointer;
  transition:color .14s,border-color .14s,background .14s}
.bbb:hover{color:#e8eef7;border-color:#3a4f66}
.bbb.on{color:#0a111c;font-weight:700;background:__ACCENT__;border-color:__ACCENT__}
/* Each average keeps its own colour on its own button, so the legend IS the
   control — there is no separate key to read against the lines. */
.bbb.m50.on{background:#5eb3d6;border-color:#5eb3d6}
.bbb.m100.on{background:#a78bfa;border-color:#a78bfa}
.bbb.m200.on{background:#e8dfd2;border-color:#e8dfd2}
.bbb.lg.on{background:#4b5f77;border-color:#4b5f77;color:#eef4fb}
.bbchartwrap{position:relative;margin:8px 0 0}
.bbchartwrap svg{display:block;width:100%;height:310px;touch-action:pan-y}
.bbax{fill:#6e7d92;font-size:11px;font-family:ui-sans-serif,system-ui,sans-serif}
.bbgrid-l{stroke:#131b27;stroke-width:1}
.bbcross{stroke:#3f4c5f;stroke-width:1;stroke-dasharray:3 3}
.bbread{position:absolute;top:4px;pointer-events:none;white-space:nowrap;
  font-family:ui-sans-serif,system-ui,-apple-system,sans-serif;font-size:12.5px;
  color:#93a4bd;background:rgba(8,14,24,.92);border:1px solid #24303f;
  border-radius:9px;padding:7px 11px;display:none;line-height:1.55}
.bbread b{color:#e8eef7;font-variant-numeric:tabular-nums}
.bbread i{font-style:normal}
.bbnote{margin:8px 0 0;color:#6e7d92;font-size:12.5px;font-style:italic}
.bbstats{display:grid;grid-template-columns:repeat(auto-fit,minmax(166px,1fr));
  gap:4px 20px;margin:12px 0 0;border-top:1px solid #131b27;padding-top:13px}
.bbst{padding:5px 0}
.bbst-l{color:#93a4bd;font-size:13px;line-height:1.35}
.bbst-n{color:#5a6b80;font-size:11.5px;font-style:italic}
.bbst-v{margin-top:3px;color:#e8eef7;font-size:16.5px;font-weight:600;
  font-variant-numeric:tabular-nums;
  font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
.bbst-v.am{color:__ACCENT__}
@media (max-width:640px){.bbchartwrap svg{height:240px}}
.bbchips{display:flex;flex-wrap:wrap;gap:7px;margin:11px 0 2px}
.bbchip{font-family:ui-sans-serif,system-ui,-apple-system,sans-serif;font-size:12px;
  color:#8b9ab0;border:1px solid #1e2938;border-radius:999px;padding:5px 11px;
  background:#0d1521}
.bbchip b{color:#e8eef7;font-variant-numeric:tabular-nums;font-weight:600}
.bbmore{margin:12px 0 0;font-size:13.5px}
.bbasof{margin:11px 0 0;color:#5a6b80;font-size:12.5px;font-style:italic;
  line-height:1.5}

@media (max-width:900px){.bbhero{grid-template-columns:repeat(2,1fr)}}
@media (max-width:520px){
  .bbhero{grid-template-columns:1fr}
  .bbh-v{font-size:26px}
  .bbgrid{grid-template-columns:1fr}
}

/* Two things here animate forever — the title's glow and the live dot. Both are
   decoration on a number, so both stop for a reader who has asked the system to
   stop moving things.
   ⚠️ This block must stay LAST. Everything in it matches with the same
   specificity as the rule it is overriding, so placed higher up it loses to the
   later declaration and silently does nothing — which is exactly what it did on
   the first attempt (the glow obeyed, the dot kept pulsing). */
@media (prefers-reduced-motion:reduce){
  .bbmark::before{animation:none;opacity:.8}
  .bbdot{animation:none}
}
"""


BB_JS = """
// The Bitcoin Board's live layer.
//
// The page ships complete: every number below is already rendered server-side
// from the hourly snapshot, and this only ever OVERWRITES a value with a fresher
// one. So a reader with JavaScript off, or a mempool.space that is down, gets a
// correct page with an honest "as of" stamp rather than a grid of dashes.
//
// Two clocks, deliberately:
//   fast (60s)  price, chain tip, mempool, fee estimates — things that move
//   slow (5min) difficulty and hash rate — things that cannot move faster
// Both are skipped while the tab is hidden, which is both polite to a free
// public API and pointless to do otherwise.
(function () {
  "use strict";
  var API = "https://mempool.space/api";
  var S = __SEED__;
  var fails = 0, lastOk = Date.now();

  function $(id) { return document.getElementById(id); }

  function set(id, txt, flash) {
    var el = $(id);
    if (!el || txt == null || el.textContent === txt) return;
    el.textContent = txt;
    if (flash) {
      el.classList.remove("bbflash");
      void el.offsetWidth;               // restart the animation, not queue it
      el.classList.add("bbflash");
    }
  }

  function n(v, dp) {
    if (v == null || !isFinite(v)) return "\\u2014";
    dp = dp || 0;
    return v.toLocaleString("en-US",
      { minimumFractionDigits: dp, maximumFractionDigits: dp });
  }
  function usd(v, dp) { return v == null ? "\\u2014" : "$" + n(v, dp); }

  function clock(sec) {
    if (sec == null || sec < 0) return "\\u2014";
    sec = Math.floor(sec);
    var d = Math.floor(sec / 86400), h = Math.floor((sec % 86400) / 3600),
        m = Math.floor((sec % 3600) / 60), s = sec % 60;
    var p = function (x) { return (x < 10 ? "0" : "") + x; };
    return (d ? n(d) + "d " : "") + p(h) + ":" + p(m) + ":" + p(s);
  }

  function ago(sec) {
    if (sec == null || sec < 0) return "\\u2014";
    sec = Math.floor(sec);
    if (sec < 60) return sec + "s ago";
    if (sec < 3600) return Math.floor(sec / 60) + "m " + (sec % 60) + "s ago";
    return Math.floor(sec / 3600) + "h " + Math.floor((sec % 3600) / 60) + "m ago";
  }

  // Bitcoin Core's consensus subsidy rule, summed in whole satoshis — the same
  // arithmetic tools/fetch_bitcoin_stats.py runs server-side, so the supply on
  // screen stays exact between builds instead of freezing at the last one.
  // Note Math.floor(50e8 / 2^e) rather than a shift: 5,000,000,000 overflows
  // JavaScript's 32-bit bitwise operators, and >> would silently wrap it.
  // The total (~2.1e15) is comfortably inside the 2^53 a Number holds exactly.
  function supplyBtc(height) {
    var total = 0;
    for (var e = 0; e < 34; e++) {
      var subsidy = Math.floor(5000000000 / Math.pow(2, e));
      if (subsidy <= 0) break;
      var lo = Math.max(1, e * 210000);
      var hi = Math.min(height, e * 210000 + 209999);
      if (hi >= lo) total += (hi - lo + 1) * subsidy;
    }
    return total / 1e8;
  }

  function render() {
    var price = S.price, h = S.height;
    var supply = supplyBtc(h);
    var cap = price ? supply * price : null;
    var epoch = Math.floor(h / 210000);
    var subsidy = 50 / Math.pow(2, epoch);

    set("bbPrice", usd(price), true);
    set("bbBlock", n(h), true);
    set("bbIssued", n(supply));
    set("bbIssuedPct", (supply / S.maxSupply * 100).toFixed(2) + "%");
    if (price) set("bbSats", n(Math.round(1e8 / price)) + " satoshis to the dollar");

    set("mPrice", usd(price), true);
    set("mCap", cap ? "$" + n(cap / 1e12, 3) + " T" : "\\u2014", true);
    set("mSatsD", price ? n(Math.round(1e8 / price)) : "\\u2014");
    if (price && S.athUsd) {
      set("mAthDown", ((price - S.athUsd) / S.athUsd * 100).toFixed(1) + "%");
      set("mAthDays", n(Math.floor((Date.now() / 1000 - S.athTs) / 86400)) + " days");
    }
    if (price && S.goldPx) set("mGoldOz", n(price / S.goldPx, 1) + " oz");
    if (cap && S.goldCap) set("mGoldPct", (cap / S.goldCap * 100).toFixed(2) + "%");

    set("sIssued", n(supply) + " BTC");
    set("sPct", (supply / S.maxSupply * 100).toFixed(2) + "%");
    set("sLeft", n(S.maxSupply - supply) + " BTC");
    var bar = $("sBar");
    if (bar) bar.style.width = (supply / S.maxSupply * 100).toFixed(2) + "%";
    set("hEpoch", "no. " + (epoch + 1));
    set("hSubsidy", n(subsidy, 3) + " BTC");
    set("hBlocks", n(S.halvingBlock - h) + " blocks");
    set("sPerDay", n(subsidy * 144, 1) + " BTC");

    if (S.hashrate) set("dHash", S.hashrate);
    if (S.difficulty) set("dDiff", n(S.difficulty / 1e12, 1) + " T");
    if (S.retarget) {
      var r = S.retarget;
      var prog = $("dProg");
      if (prog && r.progressPercent != null) {
        prog.style.width = r.progressPercent.toFixed(1) + "%";
      }
      if (r.progressPercent != null) {
        set("dProgTxt", r.progressPercent.toFixed(1) + "% through this epoch");
      }
      if (r.remainingBlocks != null) set("dLeft", n(r.remainingBlocks) + " blocks");
      if (r.difficultyChange != null) {
        set("dChange", (r.difficultyChange >= 0 ? "+" : "") +
            r.difficultyChange.toFixed(2) + "%");
      }
      if (r.timeAvg) set("dBlockTime", (r.timeAvg / 60000).toFixed(1) + " min");
    }

    if (S.mempool) {
      set("pCount", n(S.mempool.count), true);
      set("pVsize", n(S.mempool.vsize / 1e6, 1) + " MvB");
      set("pBlocks", n(Math.ceil(S.mempool.vsize / 1e6)) + " blocks");
      if (price && S.mempool.total_fee != null) {
        set("pFees", usd(S.mempool.total_fee / 1e8 * price));
      }
    }
    if (S.fees) {
      set("fFast", n(S.fees.fastestFee));
      set("fHalf", n(S.fees.halfHourFee));
      set("fHour", n(S.fees.hourFee));
      set("fEcon", n(S.fees.economyFee));
      set("fMin", n(S.fees.minimumFee));
      if (price) {
        set("pTypical", "$" + (S.fees.halfHourFee * """ + str(TYPICAL_TX_VBYTES) + """
          / 1e8 * price).toFixed(2));
      }
    }
    set("cHeight", n(h));
  }

  function tick() {
    var now = Date.now() / 1000;
    if (S.tipTs) set("bbSince", ago(now - S.tipTs));
    // Counted from the LAST BLOCK, not from page load, so the clock re-bases
    // itself every time a block lands instead of drifting all afternoon.
    var base = S.tipTs || now;
    set("bbHalving", clock(base + (S.halvingBlock - S.height) * 600 - now));
    if (S.retarget && S.retarget.estimatedRetargetDate) {
      set("dRetarget", clock(S.retarget.estimatedRetargetDate / 1000 - now));
    }
    var stale = fails > 2;
    set("bbLive", stale
      ? "live updates paused \\u2014 showing the last good reading"
      : "live \\u00b7 refreshed " + ago((Date.now() - lastOk) / 1000));
    var dot = $("bbDot");
    if (dot) dot.className = stale ? "bbdot off" : "bbdot";
  }

  function j(path) {
    return fetch(API + path, { cache: "no-store" }).then(function (r) {
      if (!r.ok) throw new Error(r.status);
      return r.json();
    }).catch(function () { return null; });
  }

  function fast() {
    if (document.hidden) return;
    Promise.all([j("/v1/blocks"), j("/mempool"),
                 j("/v1/fees/recommended"), j("/v1/prices")]).then(function (r) {
      var ok = false;
      if (r[0] && r[0][0] && r[0][0].height) {
        S.height = r[0][0].height; S.tipTs = r[0][0].timestamp; ok = true;
      }
      if (r[1] && r[1].count != null) { S.mempool = r[1]; ok = true; }
      if (r[2] && r[2].minimumFee != null) { S.fees = r[2]; ok = true; }
      if (r[3] && r[3].USD) { S.price = r[3].USD; ok = true; }
      if (ok) { fails = 0; lastOk = Date.now(); } else { fails++; }
      render(); tick();
      if (ok) chartFollowLive();
    });
  }

  function slow() {
    if (document.hidden) return;
    Promise.all([j("/v1/difficulty-adjustment"),
                 j("/v1/mining/hashrate/3d")]).then(function (r) {
      if (r[0] && r[0].remainingBlocks != null) S.retarget = r[0];
      if (r[1] && r[1].currentHashrate) {
        S.hashrate = fmtHash(r[1].currentHashrate);
        S.difficulty = r[1].currentDifficulty;
      }
      render();
    });
  }

  function fmtHash(v) {
    var units = [["ZH/s", 1e21], ["EH/s", 1e18], ["PH/s", 1e15], ["TH/s", 1e12]];
    for (var i = 0; i < units.length; i++) {
      if (v >= units[i][1]) return n(v / units[i][1], 1) + " " + units[i][0];
    }
    return n(v) + " H/s";
  }

  // ── the price chart ──────────────────────────────────────────────────────
  //
  // Three sources feed one chart, chosen by how far back the range reaches:
  //   weekly  the whole history, baked into this page. Also the ONLY input to
  //           the moving averages — they are 50/100/200-WEEK averages, so they
  //           are a rolling mean over 50/100/200 of these points, full stop.
  //   daily   two years, baked in. Anything from a month to a year.
  //   cb      Coinbase candles, fetched only if a reader asks for 1H/1D/1W.
  //           Baking minute resolution would be pointless — it is stale the
  //           moment it is committed — so those three ranges are live or they
  //           say they are unavailable. They never quietly show daily data
  //           relabelled as an hour.
  var RANGES = {
    "1H":  {span: 3600,         src: "cb", gran: 60},
    "1D":  {span: 86400,        src: "cb", gran: 300},
    "1W":  {span: 7 * 86400,    src: "cb", gran: 3600},
    "1M":  {span: 30 * 86400,   src: "daily"},
    "3M":  {span: 91 * 86400,   src: "daily"},
    "6M":  {span: 182 * 86400,  src: "daily"},
    "YTD": {span: null,         src: "daily"},
    "1Y":  {span: 365 * 86400,  src: "daily"},
    "3Y":  {span: 1095 * 86400, src: "weekly"},
    "10Y": {span: 3652 * 86400, src: "weekly"},
    "ALL": {span: null,         src: "weekly"}
  };
  var MACOL = {50: "#5eb3d6", 100: "#a78bfa", 200: "#e8dfd2"};
  var MON = ["Jan","Feb","Mar","Apr","May","Jun",
             "Jul","Aug","Sep","Oct","Nov","Dec"];
  var CH = {range: "1Y", ma: {}, log: false, logPinned: false, intraday: {},
            pending: {}, note: "", draw: null};
  var maCache = {};

  function maSeries(p) {
    if (maCache[p]) return maCache[p];
    var w = S.weekly || [], out = [], sum = 0;
    for (var i = 0; i < w.length; i++) {
      sum += w[i][1];
      if (i >= p) sum -= w[i - p][1];
      if (i >= p - 1) out.push([w[i][0], sum / p]);
    }
    maCache[p] = out;
    return out;
  }

  function crop(s, from, to) {
    var out = [];
    for (var i = 0; i < s.length; i++) {
      if (s[i][0] >= from && s[i][0] <= to) out.push(s[i]);
    }
    return out;
  }

  // Linear interpolation, so a moving average still draws across a window too
  // short to contain one of its weekly points. On a one-hour view the 200-week
  // average is a flat line — which is exactly what it is, to within a week.
  function sampleAt(s, ts) {
    if (!s.length) return null;
    if (ts <= s[0][0]) return s[0][1];
    if (ts >= s[s.length - 1][0]) return s[s.length - 1][1];
    var lo = 0, hi = s.length - 1;
    while (hi - lo > 1) {
      var m = (lo + hi) >> 1;
      if (s[m][0] <= ts) lo = m; else hi = m;
    }
    var a = s[lo], b = s[hi];
    return a[1] + (b[1] - a[1]) * ((ts - a[0]) / (b[0] - a[0] || 1));
  }

  function coinbase(key, gran) {
    if (CH.pending[key]) return;
    CH.pending[key] = 1;
    fetch("https://api.exchange.coinbase.com/products/BTC-USD/candles" +
          "?granularity=" + gran, {cache: "no-store"})
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (rows) {
        // [time, low, high, open, close, volume], newest first.
        CH.intraday[key] = rows.map(function (c) { return [c[0], c[4]]; })
          .sort(function (a, b) { return a[0] - b[0]; });
      })
      .catch(function () { CH.intraday[key] = []; })
      .then(function () { CH.pending[key] = 0; drawChart(); });
  }

  function niceStep(raw) {
    var mag = Math.pow(10, Math.floor(Math.log10(raw))), n = raw / mag;
    return (n <= 1 ? 1 : n <= 2 ? 2 : n <= 5 ? 5 : 10) * mag;
  }

  // `step` is the gap between neighbouring ticks, and it decides the precision:
  // rounding $81,200 and $81,900 both to "$81k" prints the same label twice and
  // makes the axis unreadable, which is what a one-hour view did at first.
  // Below $1 the trailing zeros are stripped so the axis does not mix "$0.050"
  // with "$1.0" in the same column.
  function axisPx(v, step) {
    if (v >= 1e6) return "$" + n(v / 1e6, v >= 1e7 ? 0 : 1) + "M";
    if (v >= 1e3) {
      var dp = !step ? 0 : step < 100 ? 2 : step < 500 ? 1 : 0;
      return "$" + n(v / 1e3, dp) + "k";
    }
    if (v >= 10) return "$" + n(Math.round(v));
    return "$" + String(+v.toFixed(v >= 1 ? 2 : 4));
  }

  function p2(x) { return (x < 10 ? "0" : "") + x; }

  function axisDate(ts, span) {
    var d = new Date(ts * 1000);
    if (span <= 2 * 86400) return p2(d.getHours()) + ":" + p2(d.getMinutes());
    if (span <= 120 * 86400) return d.getDate() + " " + MON[d.getMonth()];
    if (span <= 1200 * 86400) return MON[d.getMonth()] + " " + d.getFullYear();
    return "" + d.getFullYear();
  }

  function fullDate(ts, span) {
    var d = new Date(ts * 1000);
    var day = d.getDate() + " " + MON[d.getMonth()] + " " + d.getFullYear();
    return span <= 2 * 86400
      ? day + ", " + p2(d.getHours()) + ":" + p2(d.getMinutes())
      : day;
  }

  function esc2(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;"); }

  function drawChart() {
    var svg = $("bbChart"), wrap = $("bbChartWrap"), note = $("bbChartNote");
    if (!svg || !wrap) return;
    var key = CH.range, r = RANGES[key];
    var W = Math.max(320, wrap.clientWidth || 900);
    var H = svg.clientHeight || 310;
    // Both of these are width-dependent because a phone cannot hold a desktop
    // axis: five "Mon YYYY" labels across 358px overlap into gibberish, which
    // is what this drew at 390px before the divisor moved with the width.
    var L = W < 480 ? 46 : 62, R = 14, T = 12, B = 26;
    var nx = W < 420 ? 2 : W < 700 ? 3 : 4;

    var pts;
    if (r.src === "cb") {
      pts = CH.intraday[key];
      if (!pts) { coinbase(key, r.gran); pts = null; }
    } else {
      pts = (r.src === "weekly" ? S.weekly : S.daily) || [];
    }

    if (!pts || pts.length < 2) {
      svg.innerHTML = '<text class="bbax" x="' + L + '" y="' + (H / 2) +
        '">' + (pts ? "That range is not available right now."
                    : "Loading\\u2026") + '</text>';
      if (note) note.textContent = pts
        ? "Coinbase did not answer, so the intraday view is empty. " +
          "Every other range is drawn from data already in this page."
        : "";
      CH.draw = null;
      return;
    }

    var last = pts[pts.length - 1][0];
    var from;
    if (key === "ALL") from = pts[0][0];
    else if (key === "YTD") {
      var d0 = new Date(last * 1000);
      from = new Date(d0.getFullYear(), 0, 1).getTime() / 1000;
    } else from = last - r.span;
    var win = crop(pts, from, last + 1);
    if (win.length < 2) win = pts.slice(-2);

    var x0 = win[0][0], x1 = win[win.length - 1][0];
    var span = x1 - x0 || 1;

    var mas = [];
    [50, 100, 200].forEach(function (p) {
      if (!CH.ma[p]) return;
      var s = maSeries(p);
      if (!s.length) return;
      var body = crop(s, x0, x1), line = body.slice();
      // Meet the window edges ONLY where the average actually exists.
      // Extending it RIGHT is honest — the newest value is the average now, and
      // a weekly series can trail the present by up to a week. Extending it
      // LEFT is not: before its first point there were fewer than 50 (or 100,
      // or 200) weeks of Bitcoin to average, and a flat line reaching back to
      // 2010 claims an average that had nothing behind it. That is what the
      // first cut of this drew.
      var end = s[s.length - 1];
      if (x0 > s[0][0]) line.unshift([x0, sampleAt(s, x0)]);
      if (x1 > end[0]) line.push([x1, end[1]]);
      else if (body.length && x1 > body[body.length - 1][0]) {
        line.push([x1, sampleAt(s, x1)]);
      }
      if (line.length > 1) mas.push({p: p, pts: line, col: MACOL[p]});
    });

    var lo = Infinity, hi = -Infinity;
    win.forEach(function (p) { if (p[1] < lo) lo = p[1]; if (p[1] > hi) hi = p[1]; });
    mas.forEach(function (m) {
      m.pts.forEach(function (p) { if (p[1] < lo) lo = p[1]; if (p[1] > hi) hi = p[1]; });
    });

    var useLog = CH.log && lo > 0;
    if (useLog) { lo /= 1.12; hi *= 1.12; }
    else { var pad = (hi - lo) * 0.06 || hi * 0.02 || 1; lo -= pad; hi += pad;
           if (lo < 0) lo = 0; }
    var t = function (v) { return useLog ? Math.log10(Math.max(v, 1e-9)) : v; };
    var ty0 = t(lo), ty1 = t(hi), tspan = (ty1 - ty0) || 1;
    var X = function (ts) { return L + (W - L - R) * (ts - x0) / span; };
    var Y = function (v) { return T + (H - T - B) * (1 - (t(v) - ty0) / tspan); };

    var yticks = [], st = null;
    if (useLog) {
      var d1 = Math.floor(Math.log10(lo)), d2 = Math.ceil(Math.log10(hi));
      for (var dd = d1; dd <= d2; dd++) {
        [1, 2, 5].forEach(function (m) {
          var v = m * Math.pow(10, dd);
          if (v >= lo && v <= hi) yticks.push(v);
        });
      }
      while (yticks.length > 7) {
        yticks = yticks.filter(function (v, i) { return i % 2 === 0; });
      }
    } else {
      st = niceStep((hi - lo) / 4);
      for (var v0 = Math.ceil(lo / st) * st; v0 <= hi; v0 += st) yticks.push(v0);
    }

    var parts = [];
    yticks.forEach(function (v) {
      var y = Y(v).toFixed(1);
      parts.push('<line class="bbgrid-l" x1="' + L + '" y1="' + y +
                 '" x2="' + (W - R) + '" y2="' + y + '"/>');
      parts.push('<text class="bbax" x="' + (L - 8) + '" y="' + (+y + 3.5) +
                 '" text-anchor="end">' + axisPx(v, st) + '</text>');
    });
    for (var i = 0; i <= nx; i++) {
      var ts = x0 + span * i / nx, x = X(ts).toFixed(1);
      parts.push('<text class="bbax" x="' + x + '" y="' + (H - 8) +
                 '" text-anchor="' +
                 (i === 0 ? "start" : i === nx ? "end" : "middle") + '">' +
                 axisDate(ts, span) + '</text>');
    }

    var line = win.map(function (p) {
      return X(p[0]).toFixed(1) + "," + Y(p[1]).toFixed(1);
    }).join(" ");
    parts.push('<polygon points="' + X(x0).toFixed(1) + "," + (H - B) + " " +
               line + " " + X(x1).toFixed(1) + "," + (H - B) +
               '" fill="__ACCENT__" opacity=".10"/>');
    mas.forEach(function (m) {
      parts.push('<polyline points="' + m.pts.map(function (p) {
        return X(p[0]).toFixed(1) + "," + Y(p[1]).toFixed(1);
      }).join(" ") + '" fill="none" stroke="' + m.col +
        '" stroke-width="1.4" stroke-linejoin="round" opacity=".85"/>');
    });
    parts.push('<polyline points="' + line + '" fill="none" stroke="__ACCENT__" ' +
               'stroke-width="1.9" stroke-linejoin="round" stroke-linecap="round"/>');
    parts.push('<g id="bbHover"></g>');

    svg.setAttribute("viewBox", "0 0 " + W + " " + H);
    svg.innerHTML = parts.join("");
    CH.draw = {win: win, mas: mas, X: X, Y: Y, x0: x0, x1: x1, span: span,
               W: W, H: H, L: L, R: R, T: T, B: B};

    if (note) {
      note.textContent =
        (r.src === "cb" ? "Live candles from Coinbase, refreshed with the rest of "
                          + "the page."
         : r.src === "daily" ? "Daily closes."
         : "Weekly closes, back to July 2010.") +
        (mas.length ? "  The averages are weekly, so on a short range they are "
                      + "nearly flat \\u2014 which is what a 200-week average is."
                    : "") +
        (useLog ? "  Logarithmic axis." : "");
    }
  }

  function onHover(ev) {
    var d = CH.draw, g = $("bbHover"), read = $("bbRead"), svg = $("bbChart");
    if (!d || !g || !read || !svg) return;
    var box = svg.getBoundingClientRect();
    var px = (ev.clientX - box.left) * (d.W / box.width);
    if (px < d.L || px > d.W - d.R) { onLeave(); return; }
    var ts = d.x0 + (px - d.L) / (d.W - d.L - d.R) * d.span;
    var best = d.win[0], bd = Infinity;
    for (var i = 0; i < d.win.length; i++) {
      var dist = Math.abs(d.win[i][0] - ts);
      if (dist < bd) { bd = dist; best = d.win[i]; }
    }
    var hx = d.X(best[0]), hy = d.Y(best[1]);
    g.innerHTML = '<line class="bbcross" x1="' + hx.toFixed(1) + '" y1="' + d.T +
      '" x2="' + hx.toFixed(1) + '" y2="' + (d.H - d.B) + '"/>' +
      '<circle cx="' + hx.toFixed(1) + '" cy="' + hy.toFixed(1) +
      '" r="3.4" fill="__ACCENT__" stroke="#0a111c" stroke-width="1.4"/>';
    var html = '<i>' + esc2(fullDate(best[0], d.span)) + '</i><br><b>' +
      usd(Math.round(best[1] * 100) / 100, best[1] < 10 ? 2 : 0) + '</b>';
    d.mas.forEach(function (m) {
      var v = sampleAt(m.pts, best[0]);
      if (v == null) return;
      html += '<br><span style="color:' + m.col + '">' + m.p + 'W</span> ' +
              usd(Math.round(v), 0);
    });
    read.innerHTML = html;
    read.style.display = "block";
    var w = read.offsetWidth || 120;
    var leftPx = (hx / d.W) * box.width + 14;
    if (leftPx + w > box.width - 4) leftPx = (hx / d.W) * box.width - w - 14;
    read.style.left = Math.max(2, leftPx) + "px";
  }

  function onLeave() {
    var g = $("bbHover"), read = $("bbRead");
    if (g) g.innerHTML = "";
    if (read) read.style.display = "none";
  }

  function syncChartButtons() {
    var rs = document.querySelectorAll("#bbRanges .bbb");
    for (var i = 0; i < rs.length; i++) {
      rs[i].classList.toggle("on", rs[i].getAttribute("data-r") === CH.range);
    }
    [50, 100, 200].forEach(function (p) {
      var b = document.querySelector('.bbb[data-ma="' + p + '"]');
      if (b) b.classList.toggle("on", !!CH.ma[p]);
    });
    var lg = $("bbLog");
    if (lg) lg.classList.toggle("on", CH.log);
  }

  function setRange(k) {
    CH.range = k;
    // Log is chosen for you on the ranges where a linear axis is useless — a
    // sixteen-year Bitcoin chart on a linear scale is a flat line with a spike
    // on the end — and left alone once you have said what you want.
    if (!CH.logPinned) CH.log = (k === "3Y" || k === "10Y" || k === "ALL");
    syncChartButtons();
    drawChart();
  }

  function wireChart() {
    var rs = document.querySelectorAll("#bbRanges .bbb");
    for (var i = 0; i < rs.length; i++) {
      rs[i].addEventListener("click", function () {
        setRange(this.getAttribute("data-r"));
      });
    }
    [50, 100, 200].forEach(function (p) {
      var b = document.querySelector('.bbb[data-ma="' + p + '"]');
      if (!b) return;
      b.addEventListener("click", function () {
        CH.ma[p] = !CH.ma[p];
        syncChartButtons();
        drawChart();
      });
    });
    var lg = $("bbLog");
    if (lg) lg.addEventListener("click", function () {
      CH.log = !CH.log; CH.logPinned = true;
      syncChartButtons(); drawChart();
    });
    var svg = $("bbChart");
    if (svg) {
      svg.addEventListener("mousemove", onHover);
      svg.addEventListener("mouseleave", onLeave);
    }
    var t;
    window.addEventListener("resize", function () {
      clearTimeout(t); t = setTimeout(drawChart, 140);
    });
    setRange(CH.range);
  }

  // The newest point in a baked series is "the close so far" for that day or
  // week, so moving it to the live price is what those series MEAN — not a
  // fabricated extra point. Anything older is history and is never touched.
  function chartFollowLive() {
    if (!S.price) return;
    [S.daily, S.weekly].forEach(function (s) {
      if (s && s.length) s[s.length - 1][1] = S.price;
    });
    maCache = {};
    var r = RANGES[CH.range];
    if (r && r.src === "cb") { CH.intraday[CH.range] = null; }
    drawChart();
  }

  tick();
  setInterval(tick, 1000);
  setInterval(fast, 60000);
  setInterval(slow, 300000);
  fast(); slow();
  wireChart();
  document.addEventListener("visibilitychange", function () {
    if (!document.hidden) { fast(); slow(); }
  });
})();
"""


def build_bitcoin_board(stats, board):
    """The Bitcoin Board. Returns None when there is no live block height —
    same contract as build_entry_page's live entry: leave the last good page
    on disk rather than publish one full of dashes."""
    tip = (stats or {}).get("tip") or {}
    height = tip.get("height")
    if not height:
        return None

    now = datetime.now(timezone.utc).timestamp()
    price = stats.get("price_usd")
    supply = stats["supply_sats"] / SATS
    cap = supply * price if price else None
    epoch = height // BTC_HALVING_INTERVAL
    subsidy = BTC_INITIAL_SUBSIDY / (2 ** epoch)
    halving_block = (epoch + 1) * BTC_HALVING_INTERVAL
    blocks_to_halving = halving_block - height
    halving_date, _ = _btc_era_date(halving_block)
    issued_pct = supply / BTC_TRUE_MAX * 100
    per_day = subsidy * 144
    annual_pct = per_day * 365 / supply * 100 if supply else None
    s2f = supply / (per_day * 365) if per_day else None

    ath = stats.get("ath") or {}
    ath_usd, ath_ts = ath.get("usd"), ath.get("ts")
    gold = next((a for a in board.get("assets", []) if a.get("symbol") == "GOLD"), {})
    gold_px, gold_cap = gold.get("price"), gold.get("market_cap")

    rt = stats.get("retarget") or {}
    hr = stats.get("hashrate") or {}
    mp = stats.get("mempool") or {}
    fees = stats.get("fees") or {}
    rw = stats.get("reward_144") or {}
    ln = stats.get("lightning") or {}
    ch = stats.get("chain") or {}

    # ── hero ──────────────────────────────────────────────────────────────
    hero = [
        ("Price", _usd(price), "bbPrice",
         '<span id="bbSats">%s</span>'
         % (_n(round(SATS / price)) + " satoshis to the dollar" if price else "—")),
        ("Block height", _n(height), "bbBlock",
         'last block <span id="bbSince">%s</span>'
         % _ago(now - tip["timestamp"] if tip.get("timestamp") else None)),
        # The unit lives in the sub-line, not the value: "20,079,200 BTC" is wide
        # enough to wrap this tile onto two lines and strand the "BTC" on its own.
        ("Bitcoin issued", _n(supply), "bbIssued",
         'BTC <span class="bbsep">·</span> <span id="bbIssuedPct">%.2f%%</span> of '
         'every coin there will ever be' % issued_pct),
        ("Next halving", _clock(blocks_to_halving * 600), "bbHalving",
         'at block %s <span class="bbsep">·</span> ≈%s'
         % (_n(halving_block), blogkit.pretty_date(halving_date))),
    ]
    hero_html = "\n".join(
        '    <div class="bbh"><div class="bbh-l">%s</div>'
        '<div class="bbh-v am" id="%s">%s</div><div class="bbh-s">%s</div></div>'
        % (esc(label), vid, value, sub) for label, value, vid, sub in hero)

    # ── cards ─────────────────────────────────────────────────────────────
    cards = []

    stat_blocks = [
        ("Price", None, _usd(price), "mPrice", "am"),
        ("Market capitalisation", None, money_cap(cap) if cap else "—", "mCap", ""),
        ("Satoshis to the dollar", None,
         _n(round(SATS / price)) if price else "—", "mSatsD", ""),
        ("All-time high",
         blogkit.pretty_date(datetime.fromtimestamp(ath_ts, timezone.utc).date())
         if ath_ts else None, _usd(ath_usd), None, ""),
        ("Down from that high", None,
         "%.1f%%" % ((price - ath_usd) / ath_usd * 100)
         if price and ath_usd else "—", "mAthDown", ""),
        ("Days since that high", None,
         _n((now - ath_ts) // 86400) + " days" if ath_ts else "—", "mAthDays", ""),
        ("One bitcoin, priced in gold", None,
         _n(price / gold_px, 1) + " oz" if price and gold_px else "—", "mGoldOz", ""),
        ("Against all the gold ever mined", None,
         "%.2f%%" % (cap / gold_cap * 100) if cap and gold_cap else "—",
         "mGoldPct", ""),
    ]
    stats_html = "".join(
        '<div class="bbst"><div class="bbst-l">%s%s</div>'
        '<div class="bbst-v%s"%s>%s</div></div>'
        % (esc(label), '<span class="bbst-n"> · %s</span>' % esc(note) if note else "",
           (" " + cls) if cls else "", ' id="%s"' % vid if vid else "", value)
        for label, note, value, vid, cls in stat_blocks)

    ranges = ["1H", "1D", "1W", "1M", "3M", "6M", "YTD", "1Y", "3Y", "10Y", "ALL"]
    range_btns = "".join(
        '<button type="button" class="bbb r%s" data-r="%s">%s</button>'
        % (r, r, r) for r in ranges)
    ma_btns = "".join(
        '<button type="button" class="bbb m%d" data-ma="%d">%dW</button>' % (p, p, p)
        for p in (50, 100, 200))

    cards.append(
        '  <section class="bbc bbwide">\n'
        '    <h2>The market</h2>\n'
        '    <div class="bbctl">\n'
        '      <div class="bbbtns" id="bbRanges">' + range_btns + '</div>\n'
        '      <div class="bbbtns">' + ma_btns +
        '<button type="button" class="bbb lg" id="bbLog" '
        'title="Logarithmic price axis — the only way a sixteen-year Bitcoin '
        'chart shows anything before 2017">LOG</button></div>\n'
        '    </div>\n'
        '    <div class="bbchartwrap" id="bbChartWrap">\n'
        '      <svg id="bbChart" role="img" aria-label="Bitcoin price over the '
        'selected period, with optional 50, 100 and 200 week moving averages">'
        '</svg>\n'
        '      <div class="bbread" id="bbRead"></div>\n'
        '    </div>\n'
        '    <p class="bbnote" id="bbChartNote"></p>\n'
        '    <div class="bbstats">' + stats_html + '</div>\n'
        '  </section>')

    cards.append(_bb_card("The supply", [
        _bb_row("Issued so far", _n(supply) + " BTC", "sIssued"),
        _bb_row("Of the 21 million", "%.2f%%" % issued_pct, "sPct", cls="am"),
        _bb_row("Still to be mined", _n(BTC_TRUE_MAX - supply) + " BTC", "sLeft"),
        _bb_row("New coins a day", _n(per_day, 1) + " BTC", "sPerDay"),
        _bb_row("Annual issuance", "%.2f%%" % annual_pct if annual_pct else "—", None,
                "as a share of the coins that already exist"),
        _bb_row("Years of issuance held in the stock",
                _n(s2f, 0) if s2f else "—", None,
                "the stock-to-flow ratio, as a fact rather than a forecast"),
    ], ('<div class="bbbar"><i id="sBar" style="width:%.2f%%"></i></div>'
        '<div class="bbbarl"><span>0</span><span>21,000,000</span></div>'
        '<p class="bbmore"><a href="how-many-bitcoins-are-there.html">'
        'How that number is worked out, exactly →</a></p>') % issued_pct))

    cards.append(_bb_card("Halvings", [
        _bb_row("Reward era", "no. %d" % (epoch + 1), "hEpoch",
                "each one is 210,000 blocks, about four years"),
        _bb_row("Reward per block now", _n(subsidy, 3) + " BTC", "hSubsidy"),
        _bb_row("After the next halving", _n(subsidy / 2, 4) + " BTC"),
        _bb_row("Blocks to go", _n(blocks_to_halving) + " blocks", "hBlocks"),
        _bb_row("Expected date", "≈" + blogkit.pretty_date(halving_date), None,
                "at Bitcoin's ten-minute target; real blocks vary"),
        _bb_row("The last one that pays anything", "≈%d" % _btc_era_date(
            BTC_ZERO_REWARD_BLOCK)[0].year, None, "block 6,930,000"),
    ]))

    fee_share = (rw.get("fee_sats") / rw["reward_sats"] * 100
                 if rw.get("reward_sats") else None)
    cards.append(_bb_card("Difficulty and mining", [
        _bb_row("Hash rate", _hashrate_fmt(hr.get("current")), "dHash", cls="am"),
        _bb_row("Difficulty",
                _n(hr.get("difficulty") / 1e12, 1) + " T" if hr.get("difficulty")
                else "—", "dDiff"),
        _bb_row("Blocks to the next retarget",
                _n(rt.get("remaining_blocks")) + " blocks"
                if rt.get("remaining_blocks") is not None else "—", "dLeft"),
        _bb_row("Expected change",
                ("%+.2f%%" % rt["estimated_change_pct"])
                if rt.get("estimated_change_pct") is not None else "—", "dChange"),
        _bb_row("Retarget in",
                _clock(rt["estimated_ts"] - now) if rt.get("estimated_ts") else "—",
                "dRetarget"),
        _bb_row("Average block, this epoch",
                _n(rt["block_time_s"] / 60, 1) + " min" if rt.get("block_time_s")
                else "—", "dBlockTime", "the target is ten"),
        _bb_row("Paid to miners, last 24 hours",
                _usd(rw["reward_sats"] / SATS * price, 0)
                if rw.get("reward_sats") and price else "—"),
        _bb_row("Of which was fees",
                "%.2f%%" % fee_share if fee_share is not None else "—", None,
                "the rest is newly minted coin"),
    ], ('<div class="bbbar"><i id="dProg" style="width:%.1f%%"></i></div>'
        '<div class="bbbarl"><span id="dProgTxt">%.1f%% through this epoch</span>'
        '<span>2,016 blocks</span></div>'
        % (rt.get("progress_pct") or 0, rt.get("progress_pct") or 0))
        + _bb_chart(hr.get("series"))
        + '<p class="bbasof">A year of hash rate.</p>'))

    fee_chips = ""
    if fees:
        fee_chips = ('<div class="bbchips">'
                     + "".join('<span class="bbchip">%s <b id="%s">%s</b></span>'
                               % (lbl, vid, _n(fees.get(key)))
                               for lbl, key, vid in
                               (("Next block", "fastest", "fFast"),
                                ("Half hour", "half_hour", "fHalf"),
                                ("An hour", "hour", "fHour"),
                                ("Economy", "economy", "fEcon"),
                                ("Minimum", "minimum", "fMin")))
                     + '</div><p class="bbasof">Satoshis per virtual byte — what it '
                       'costs to be included that quickly.</p>')
    typical = (fees.get("half_hour", 0) * TYPICAL_TX_VBYTES / SATS * price
               if fees.get("half_hour") and price else None)
    cards.append(_bb_card("The mempool", [
        _bb_row("Transactions waiting", _n(mp.get("count")), "pCount"),
        _bb_row("Weight waiting",
                _n(mp["vsize"] / 1e6, 1) + " MvB" if mp.get("vsize") else "—",
                "pVsize", "a block holds about one"),
        _bb_row("Blocks to clear it",
                _n(-(-mp["vsize"] // 1000000)) + " blocks" if mp.get("vsize") else "—",
                "pBlocks"),
        _bb_row("Fees waiting to be collected",
                _usd(mp["total_fee_sats"] / SATS * price, 0)
                if mp.get("total_fee_sats") and price else "—", "pFees"),
        _bb_row("An ordinary payment, right now",
                _usd(typical, 2) if typical else "—", "pTypical",
                "one input, two outputs, confirmed within the half hour"),
    ], fee_chips))

    cards.append(_bb_card("The chain", [
        _bb_row("Block height", _n(height), "cHeight"),
        _bb_row("Size on disk", _bytes_fmt(ch.get("size_bytes")), None,
                "what a full node stores"),
        _bb_row("Transactions, all time", _n(ch.get("tx_total"))),
        _bb_row("Outputs, all time", _n(ch.get("outputs_total"))),
        _bb_row("Transactions a second",
                _n(ch["tx_24h"] / 86400, 1) if ch.get("tx_24h") else "—", None,
                "averaged over the last day"),
        _bb_row("In the last block",
                "%s txs" % _n(tip.get("tx_count")) if tip.get("tx_count") else "—",
                None, ("%s of data" % _bytes_fmt(tip["size"])) if tip.get("size")
                else None),
    ]))

    if ln:
        ln_cap = ln["capacity_sats"] / SATS
        cards.append(_bb_card("Lightning", [
            _bb_row("Public capacity", _n(ln_cap, 1) + " BTC"),
            _bb_row("That, in dollars",
                    money_cap(ln_cap * price) if price else "—"),
            _bb_row("Nodes", _n(ln.get("nodes"))),
            _bb_row("Channels", _n(ln.get("channels"))),
            _bb_row("Average channel",
                    _n(ln["avg_capacity_sats"] / SATS, 3) + " BTC"
                    if ln.get("avg_capacity_sats") else "—"),
            # NOT "only over Tor": mempool's tor_nodes counts every node with an
            # onion address, including the ones that also advertise a clearnet one.
            _bb_row("Reachable over Tor",
                    "%.0f%%" % (ln["tor_nodes"] / ln["nodes"] * 100)
                    if ln.get("tor_nodes") and ln.get("nodes") else "—", None,
                    "of the nodes that announce themselves"),
        ], '<p class="bbasof">Only the public network is countable, and a great '
           'deal of Lightning is deliberately private. This snapshot is dated '
           '%s — it is the one panel here that is not refreshed hourly.</p>'
           % esc(ln.get("as_of") or "unknown")))

    cards.append(_bb_card("Further out", [
        _bb_row("90% of all bitcoin issued", _bb_milestone(0.90)),
        _bb_row("95%", _bb_milestone(0.95)),
        _bb_row("99%", _bb_milestone(0.99)),
        _bb_row("99.9%", _bb_milestone(0.999)),
        _bb_row("The last whole coin",
                _bb_milestone((BTC_TRUE_MAX - 1) / BTC_TRUE_MAX)),
        _bb_row("The reward reaches zero",
                "≈%d" % _btc_era_date(BTC_ZERO_REWARD_BLOCK)[0].year, None,
                "after which miners are paid in fees alone"),
    ], '<p class="bbasof">Every date past the last halving is extrapolated at '
       'ten minutes a block, which is a target rather than a promise. Read them '
       'as years, not appointments.</p>'))

    # ── the methods panel ─────────────────────────────────────────────────
    methods = """
  <div class="panel">
    <h2>How these numbers are made</h2>
    <p>Three different kinds of number sit on this page, and they are not equally
    true. Rather than set them all in the same type and let you assume, here is
    which is which.</p>
    <ul>
      <li><b>Computed, and exact.</b> Everything about supply and halvings.
      Bitcoin's issuance is a published rule — 50 coins a block, halved every
      210,000 blocks — so the number of coins in existence is not an estimate
      anyone has to make. It is that schedule added up in whole satoshis from
      the block height above, and the working is
      <a href="how-many-bitcoins-are-there.html">set out here</a>.</li>
      <li><b>Polled, and live.</b> Price, block height, the mempool and the fee
      estimates are refreshed from <a href="https://mempool.space/">mempool.space</a>
      every minute while this page is open; difficulty and hash rate every five,
      because they cannot move faster than that. The chart's hour, day and week
      views are candles from <a href="https://www.coinbase.com/">Coinbase</a>,
      fetched only if you ask for them — baking minute resolution into this page
      would mean serving you a snapshot of an hour that ended before you
      arrived. If any of it fails the page keeps the last good reading and says
      so beside the dot at the top.</li>
      <li><b>Snapshots, taken through the day.</b> The all-time high, the chain's
      size and its all-time totals, the year of hash rate, and the price history
      behind the chart — weekly closes back to July 2010, daily for the last two
      years. The moving averages are worked out from those weekly closes in your
      own browser, which is why they are exactly 50, 100 and 200 weeks rather
      than an approximation of them. Lightning is the exception worth knowing
      about: its upstream statistics are rebuilt on someone else's schedule, so
      that panel carries its own date.</li>
    </ul>
    <p>The clocks — time since the last block, and the two countdowns — tick
    without asking anything, because they are arithmetic on a timestamp. The
    halving countdown assumes Bitcoin's ten-minute target, so it is an estimate
    that jumps a little each time a block actually lands.</p>
    <p>Sources: <a href="https://mempool.space/">mempool.space</a>,
    <a href="https://blockchair.com/">Blockchair</a> and
    <a href="https://www.coinbase.com/">Coinbase</a> — all public, none of them
    requiring an account. Nothing here is investment advice, and nothing here is
    for sale.</p>
  </div>
"""

    seed = json.dumps({
        "height": height,
        "tipTs": tip.get("timestamp"),
        "price": price,
        "maxSupply": BTC_TRUE_MAX,
        # The chart's own data. It rides in the page rather than being fetched,
        # because it is the same JSON this page was built from — fetching it
        # again at view time would download a second copy of what is already here.
        "weekly": stats.get("price_weekly") or [],
        "daily": stats.get("price_daily") or [],
        "halvingBlock": halving_block,
        "athUsd": ath_usd,
        "athTs": ath_ts,
        "goldPx": gold_px,
        "goldCap": gold_cap,
        "hashrate": _hashrate_fmt(hr.get("current")),
        "difficulty": hr.get("difficulty"),
        "mempool": {"count": mp.get("count"), "vsize": mp.get("vsize"),
                    "total_fee": mp.get("total_fee_sats")},
        "fees": {"fastestFee": fees.get("fastest"),
                 "halfHourFee": fees.get("half_hour"),
                 "hourFee": fees.get("hour"),
                 "economyFee": fees.get("economy"),
                 "minimumFee": fees.get("minimum")},
        "retarget": {"progressPercent": rt.get("progress_pct"),
                     "remainingBlocks": rt.get("remaining_blocks"),
                     "difficultyChange": rt.get("estimated_change_pct"),
                     "estimatedRetargetDate": (rt["estimated_ts"] * 1000
                                               if rt.get("estimated_ts") else None),
                     "timeAvg": (rt["block_time_s"] * 1000
                                 if rt.get("block_time_s") else None)},
    }, separators=(",", ":"))

    body = ('  <h1 class="btitle">%s'
            'The Bitcoin Board</h1>\n' % BB_COIN_SVG.replace("__ACCENT__", ACCENT) +
            '  <p class="bblede">Everything ' + BTC_WORD + ' publishes about itself, on one '
            'page: how many coins exist, how hard they are to mine, what is waiting '
            'to be confirmed, and how long until the next halving. The network is '
            'the only source — nobody is asked to take a figure on faith.</p>\n'
            + BTC_ENTRY_LINE +
            # The separator is inside the span it belongs to, so a narrow screen
            # cannot wrap the line and leave a dangling "·" at the end of it.
            '  <p class="bbstamp"><span class="bbdot" id="bbDot"></span>'
            '<span id="bbLive">live</span>'
            '<span><span class="bbsep">·</span> snapshot taken %s</span></p>\n'
            '  <div class="bbhero">\n%s\n  </div>\n'
            '  <div class="bbgrid">\n%s\n  </div>\n%s\n%s'
            % (esc(stats.get("generated", "—")), hero_html,
               "\n".join(cards), methods,
               _comment_box("The Bitcoin Board", "%sbitcoin.html" % BASE_URL)))

    return _shell(
        title="The Bitcoin Board — Bitcoin by the numbers, live",
        desc="Bitcoin's own numbers on one page: block height, coins issued, "
             "difficulty, hash rate, the mempool, fees and the next halving.",
        url="%sbitcoin.html" % BASE_URL, active="bitcoin", body=body,
        extra_css=BB_CSS, extra_js=BB_JS.replace("__SEED__", seed))


# ── Bitcoin vs. Humanity ─────────────────────────────────────────────────────
# Every person alive, set against Bitcoin's fixed supply. Reuses the same
# bitcoin_stats.json this file already loads for the Bitcoin Board — no new
# fetcher (see tools/fetch_bitcoin_stats.py) — for the one thing that needs a
# network call: the live block height. Everything else here is either the
# halving schedule (exact, same BTC_TRUE_MAX above) or a slow-moving human
# constant refreshed by hand roughly once a year, because no public API
# answers "how many people are alive" or "how much is everyone worth" live.

# World population: a straight-line extrapolation from the UN World
# Population Prospects 2024 (medium variant) net growth rate, anchored at a
# point-in-time estimate. A MODEL, not a census — no source updates this
# figure live — so the honest thing is a deterministic clock that says what
# it is (see the page's own methods panel). Refresh the anchor ~yearly.
POP_ANCHOR_TS = datetime(2026, 6, 25, tzinfo=timezone.utc).timestamp()
WORLD_POP_ANCHOR = 8_231_600_000     # UN WPP 2024 medium variant, mid-2026
WORLD_POP_RATE = 2.18                # net persons/second (~68.7M/yr)

# Total global household wealth and the world's population of USD
# millionaires — UBS Global Wealth Report 2025, year-end 2024. Same
# refresh-by-hand discipline as the population anchor.
WORLD_WEALTH_USD = 471e12
WORLD_WEALTH_SRC = "UBS Global Wealth Report 2025 · year-end 2024"
WORLD_MILLIONAIRES = 60_000_000

GENESIS_TS = datetime(2009, 1, 3, tzinfo=timezone.utc).timestamp()


def _hb_world_pop(ts):
    return WORLD_POP_ANCHOR + WORLD_POP_RATE * (ts - POP_ANCHOR_TS)


def _hb_issued_sats(height):
    """Whole-satoshi issued supply through `height`, from the halving
    schedule alone — the forward twin of _btc_height_at_supply() above,
    built the same way (genesis's own reward excluded, matching
    BTC_TRUE_MAX). Used only for the chart's synthetic historical points;
    every LIVE figure on this page uses the real fetched supply_sats
    instead — the same 'computed' vs 'polled, live' split the Bitcoin
    Board draws elsewhere on this page."""
    total = 0
    for epoch in range(64):
        subsidy = (50 * SATS) >> epoch
        if subsidy == 0:
            break
        lo = max(1, epoch * BTC_HALVING_INTERVAL)
        hi = epoch * BTC_HALVING_INTERVAL + BTC_HALVING_INTERVAL - 1
        if lo > height:
            break
        total += (min(height, hi) - lo + 1) * subsidy
    return total


def _hb_spp_at(ts):
    h = max(0, int((ts - GENESIS_TS) // 600))
    return _hb_issued_sats(h) / _hb_world_pop(ts)


def _hb_btc(sats):
    return f"{sats / SATS:,.4f} BTC"


def _hb_box(label, value, vid, color, sub=""):
    return ('<div class="hbbox"><div class="hbbox-l">%s</div>'
            '<div class="hbbox-v" id="%s" style="color:%s">%s</div>'
            '%s</div>'
            % (esc(label), vid, color, value,
               '<div class="hbbox-s">%s</div>' % sub if sub else ""))


def _hb_spp_chart(height, supply_sats):
    """('<svg>…', '<div>…strip…</div>') for the sats-per-person-over-time
    chart, or ('', '') if there isn't enough history to draw a line yet.
    Monthly points on Bitcoin's theoretical ten-minutes-a-block schedule
    (same deliberate simplification the Bitcoin Board's own weekly price
    closes make — a clean, reproducible line rather than one that quietly
    depends on when the build happened to run); the final point is the real
    live issued supply.
    """
    pts = []
    cur = datetime(2020, 1, 1, tzinfo=timezone.utc)
    now = datetime.now(timezone.utc)
    while cur <= now:
        ts = cur.timestamp()
        h = max(0, int((ts - GENESIS_TS) // 600))
        pts.append({"ts": ts, "spp": _hb_issued_sats(h) / _hb_world_pop(ts)})
        y, m = cur.year, cur.month
        cur = datetime(y + 1, 1, 1, tzinfo=timezone.utc) if m == 12 \
            else datetime(y, m + 1, 1, tzinfo=timezone.utc)
    if len(pts) < 2:
        return "", ""

    now_ts = now.timestamp()
    live_spp = supply_sats / _hb_world_pop(now_ts)
    last = pts[-1]
    if datetime.fromtimestamp(last["ts"], timezone.utc).strftime("%Y-%m") == \
            now.strftime("%Y-%m"):
        last["ts"], last["spp"] = now_ts, live_spp
    else:
        pts.append({"ts": now_ts, "spp": live_spp})

    W, H, pL, pR, pT, pB = 600, 150, 56, 16, 12, 32
    x0 = pts[0]["ts"]
    xr = (pts[-1]["ts"] - x0) or 1
    ys = [p["spp"] for p in pts]
    ymin, ymax = min(ys), max(ys)
    pad = (ymax - ymin) * 0.18 or 300
    ymin, ymax = max(0, ymin - pad), ymax + pad
    yrange = (ymax - ymin) or 1

    def px(ts):
        return pL + (ts - x0) / xr * (W - pL - pR)

    def py(v):
        return pT + (1 - (v - ymin) / yrange) * (H - pT - pB)

    grid = []
    step = math.ceil((ymax - ymin) / 4 / 500) * 500 or 1000
    tv = math.ceil(ymin / step) * step
    while tv <= ymax + step * 0.1:
        yy = py(tv)
        grid.append(
            '<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#fff" '
            'stroke-opacity=".05"/><text x="%d" y="%.1f" text-anchor="end" '
            'font-size="8" fill="#475569">%s</text>'
            % (pL, yy, W - pR, yy, pL - 4, yy + 3.5, _n(round(tv))))
        tv += step

    hv = []
    for ds, label in (("2020-05-11", "3rd halving"), ("2024-04-20", "4th halving")):
        hts = datetime.strptime(ds, "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp()
        if x0 <= hts <= pts[-1]["ts"]:
            x = px(hts)
            # The label sits just inside the TOP of the plot, not down beside
            # the year axis — the 2020 and 2024 halvings land close enough to
            # their own year tick that a shared row reads as one merged word
            # ("2020ard halving").
            hv.append(
                '<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#f7931a" '
                'stroke-opacity=".4" stroke-dasharray="3,3"/>'
                '<text x="%.1f" y="%d" text-anchor="middle" font-size="7.5" '
                'fill="rgba(247,147,26,.7)">%s</text>'
                % (x, pT, x, H - pB, x, pT + 9, label))

    line = ('<polyline points="%s" fill="none" stroke="#22d3ee" stroke-width="2" '
            'stroke-linejoin="round" stroke-linecap="round"/>'
            % " ".join("%.1f,%.1f" % (px(p["ts"]), py(p["spp"])) for p in pts))

    lp = pts[-1]
    dot = ('<circle cx="%.1f" cy="%.1f" r="3.5" fill="#22d3ee"/>'
           '<text x="%.1f" y="%.1f" text-anchor="end" font-size="9" '
           'fill="#22d3ee" font-weight="700">%s</text>'
           % (px(lp["ts"]), py(lp["spp"]), px(lp["ts"]) - 7, py(lp["spp"]) - 6,
              _n(round(lp["spp"]))))

    h4ts = datetime(2024, 4, 20, tzinfo=timezone.utc).timestamp()
    peak = min(pts, key=lambda p: abs(p["ts"] - h4ts))
    pk = ('<circle cx="%.1f" cy="%.1f" r="2.5" fill="none" stroke="#f7931a" '
          'stroke-width="1.5"/><text x="%.1f" y="%.1f" font-size="7.5" '
          'fill="rgba(247,147,26,.75)">peak %s</text>'
          % (px(peak["ts"]), py(peak["spp"]), px(peak["ts"]) + 5,
             py(peak["spp"]) + 3, _n(round(peak["spp"]))))

    xl = []
    for yr_label in range(2020, now.year + 1):
        yts = datetime(yr_label, 1, 1, tzinfo=timezone.utc).timestamp()
        if x0 <= yts <= pts[-1]["ts"] + 32 * 86400:
            x = px(yts)
            xl.append('<text x="%.1f" y="%d" text-anchor="middle" font-size="8" '
                       'fill="#475569">%d</text>' % (x, H - pB + 13, yr_label))

    svg = ('<svg viewBox="0 0 %d %d" style="width:100%%;height:auto;display:block" '
           'role="img" aria-label="Satoshis issued per person on Earth, 2020 to '
           'present">%s%s%s%s%s%s</svg>'
           % (W, H, "".join(grid), "".join(hv), line, dot, pk, "".join(xl)))

    strip = []
    for label, secs in (("1D", 86400), ("1M", 30 * 86400), ("1Y", 365 * 86400),
                        ("3Y", 3 * 365 * 86400), ("5Y", 5 * 365 * 86400)):
        ref_ts = now_ts - secs
        if ref_ts < GENESIS_TS + 365 * 86400:
            strip.append('<div class="hbchip"><div class="hbchip-l">%s</div>'
                          '<div class="hbchip-v off">—</div></div>' % label)
            continue
        delta = live_spp - _hb_spp_at(ref_ts)
        col = "#22d3ee" if delta >= 0 else "#f87171"
        mag = abs(delta)
        val = ("%.2f" % mag if mag < 1 else "%.1f" % mag if mag < 10
               else _n(round(mag)))
        strip.append('<div class="hbchip"><div class="hbchip-l">%s</div>'
                      '<div class="hbchip-v" style="color:%s">%s%s</div></div>'
                      % (label, col, "+" if delta >= 0 else "−", val))

    return svg, '<div class="hbstrip">%s</div>' % "".join(strip)


HB_CSS = """
/* ── Bitcoin vs. Humanity ─────────────────────────────────────────────────────
   Its own self-contained namespace (.hb*), sized to what this one page draws
   — a hero row of three counters, a chart and a couple of feature cards —
   rather than reusing the much larger Bitcoin Board stylesheet wholesale
   (see that board's own note on why extra_css is per-page). Palette matches
   it on purpose: cyan for population/derived counts, the shared accent for
   anything that is fundamentally a Bitcoin quantity, so the pages read as
   siblings without literally sharing a stylesheet. */
.hblede{margin:10px 0 0;color:#b9c6d8;font-size:16.5px;max-width:780px}
.hbquote{margin:20px 0 0;padding:15px 21px;border-left:3px solid __ACCENT__;
  background:rgba(247,147,26,.05);border-radius:0 10px 10px 0;
  font-family:Georgia,'Times New Roman',serif;font-style:italic;
  font-size:16px;color:#d7c9ad;line-height:1.6}
.hbquote cite{display:block;margin-top:8px;font-style:normal;font-size:12.5px;
  color:#8b9ab0;font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
.hbstamp{margin:15px 0 0;color:#7f8fa6;font-size:13.5px;display:flex;
  align-items:center;gap:9px;flex-wrap:wrap;
  font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
.hbdot{width:8px;height:8px;border-radius:50%;background:#4ade80;flex:0 0 8px;
  animation:hbpulse 2.6s ease-out infinite}
.hbdot.off{background:#6e7d92;animation:none}
@keyframes hbpulse{0%{box-shadow:0 0 0 0 rgba(74,222,128,.5)}
  70%{box-shadow:0 0 0 7px rgba(74,222,128,0)}
  100%{box-shadow:0 0 0 0 rgba(74,222,128,0)}}
.hbsep{color:#3f4c5f}

.hbherogrid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:22px 0 0}
.hbbox{padding:17px 19px;border:1px solid #24303f;border-radius:13px;
  background:linear-gradient(158deg,#111927 0%,#0a111c 64%)}
.hbbox-l{font-size:10.5px;letter-spacing:.15em;text-transform:uppercase;color:#7f8fa6;
  font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
.hbbox-v{margin-top:8px;font-size:26px;line-height:1.15;letter-spacing:-.01em;
  font-variant-numeric:tabular-nums;white-space:nowrap;
  font-family:ui-sans-serif,system-ui,-apple-system,sans-serif}
.hbbox-s{margin-top:8px;font-size:12.5px;color:#93a4bd;line-height:1.4}
.hbmuted{font-size:.62em;font-weight:400;color:#5a6b80}

.hbaside{margin:14px 0 0;color:#93a4bd;font-size:13px;font-style:italic;line-height:1.6}
.hbaside a{color:__ACCENT__}

.hbc{border:1px solid #1b2534;border-radius:13px;background:#0a111c;
  padding:18px 21px;margin:16px 0 0}
.hbc h2{margin:0 0 8px;font-size:17px;font-weight:400;
  font-family:Georgia,'Times New Roman',serif;color:#e8dfd2;border:0;padding:0}
.hbfeature h2{color:__ACCENT__}
.hbnote{margin:0 0 12px;color:#93a4bd;font-size:13.5px;line-height:1.55}
.hbboxrow{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:12px}
.hbboxrow .hbbox-v{font-size:19px}
.hbline{margin:14px 0 0;padding-top:12px;border-top:1px dashed #24303f;
  color:#b9c6d8;font-size:13.5px;line-height:1.65}

.hbflash{animation:hbflash 1.4s ease-out}
@keyframes hbflash{0%{background:rgba(247,147,26,.30)}100%{background:transparent}}

.hbstrip{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0 0}
.hbchip{flex:1;min-width:64px;text-align:center;padding:7px 6px;
  background:rgba(255,255,255,.02);border:1px solid rgba(255,255,255,.06);border-radius:7px}
.hbchip-l{font-size:9px;letter-spacing:.08em;color:#6e7d92;margin-bottom:2px;
  text-transform:uppercase}
.hbchip-v{font-size:13px;font-weight:700;font-variant-numeric:tabular-nums}
.hbchip-v.off{color:#475569;font-weight:400}

@media (max-width:900px){.hbherogrid{grid-template-columns:1fr 1fr}}
@media (max-width:560px){.hbherogrid{grid-template-columns:1fr}}
@media (prefers-reduced-motion:reduce){.hbdot{animation:none}}
"""

# Bitcoin vs. Humanity's live layer.
#
# The page ships complete from the last build; this only ever overwrites a
# number with a fresher one. Population ticks every second from the pure
# formula above (no API answers "how many people are alive right now"); the
# block height is polled from mempool.space about once a minute, the same
# cadence and the same honesty rule as the Bitcoin Board's own live layer.
HB_JS = """
(function () {
  "use strict";
  var API = "https://mempool.space/api";
  var S = __SEED__;
  var fails = 0, lastOk = Date.now();

  function $(id) { return document.getElementById(id); }
  function set(id, txt, flash) {
    var el = $(id);
    if (!el || txt == null || el.textContent === txt) return;
    el.textContent = txt;
    if (flash) {
      el.classList.remove("hbflash");
      void el.offsetWidth;
      el.classList.add("hbflash");
    }
  }
  function n(v, dp) {
    if (v == null || !isFinite(v)) return "\\u2014";
    dp = dp || 0;
    return v.toLocaleString("en-US",
      { minimumFractionDigits: dp, maximumFractionDigits: dp });
  }
  function usdBig(v) {
    if (!(v > 0)) return "\\u2014";
    if (v >= 1e12) return "$" + (v / 1e12).toFixed(3) + " T";
    if (v >= 1e9) return "$" + (v / 1e9).toFixed(1) + " B";
    return "$" + n(v / 1e6, 0) + " M";
  }
  function usd(v, dp) { return (v > 0) ? "$" + n(v, dp) : "\\u2014"; }
  function btcEach(sats) { return n(sats / 1e8, 4) + " BTC"; }
  function ago(sec) {
    if (sec == null || sec < 0) return "\\u2014";
    sec = Math.floor(sec);
    if (sec < 60) return sec + "s ago";
    if (sec < 3600) return Math.floor(sec / 60) + "m " + (sec % 60) + "s ago";
    return Math.floor(sec / 3600) + "h " + Math.floor((sec % 3600) / 60) + "m ago";
  }

  // Same consensus subsidy sum as the Bitcoin Board's own live layer (see
  // its BB_JS supplyBtc()) — kept in whole satoshis here rather than BTC,
  // since sats-per-person needs that precision.
  function issuedSats(height) {
    var total = 0;
    for (var e = 0; e < 34; e++) {
      var subsidy = Math.floor(5000000000 / Math.pow(2, e));
      if (subsidy <= 0) break;
      var lo = Math.max(1, e * 210000);
      var hi = Math.min(height, e * 210000 + 209999);
      if (hi >= lo) total += (hi - lo + 1) * subsidy;
    }
    return total;
  }

  function render() {
    var pop = S.popAnchor + S.popRate * ((Date.now() / 1000) - S.popAnchorTs);
    var issued = S.supplySats;
    var spp = issued / pop;

    set("hbPop", n(Math.round(pop)));
    set("hbSpp", n(Math.round(spp)));
    if (S.price) set("hbSppUsd", "(" + usd(spp / 1e8 * S.price, 2) + ")", true);
    set("hbIssued", n(issued / 1e8, 0) + " BTC", true);

    var perCoinCap = S.wealthUsd / (S.maxSupplySats / 1e8);
    var perCoinIssued = S.wealthUsd / (issued / 1e8);
    var perSatCap = perCoinCap / 1e8;
    set("hbPerCoinCap", usdBig(perCoinCap), true);
    set("hbPerCoinIssued", usdBig(perCoinIssued), true);
    set("hbPerSat", perSatCap >= 0.01 ? "$" + perSatCap.toFixed(2)
                                       : "$" + perSatCap.toFixed(4), true);
    set("hbBtcEachCap", btcEach(S.maxSupplySats / S.millionaires), true);
    set("hbBtcEachIssued", btcEach(issued / S.millionaires), true);

    var stale = fails > 2;
    set("hbLive", stale
      ? "live updates paused \\u2014 showing the last good reading"
      : "live \\u00b7 refreshed " + ago((Date.now() - lastOk) / 1000));
    var dot = $("hbDot");
    if (dot) dot.className = stale ? "hbdot off" : "hbdot";
  }

  function j(path) {
    return fetch(API + path, { cache: "no-store" }).then(function (r) {
      if (!r.ok) throw new Error(r.status);
      return r.json();
    }).catch(function () { return null; });
  }

  function poll() {
    if (document.hidden) return;
    Promise.all([
      fetch(API + "/blocks/tip/height?v=" + Math.floor(Date.now() / 60000),
            { cache: "no-store" }).then(function (r) {
        return r.ok ? r.text() : Promise.reject();
      }),
      j("/v1/prices")
    ]).then(function (r) {
      var h = parseInt(r[0], 10);
      if (!(h > 0)) return Promise.reject();
      if (h !== S.height) { S.height = h; S.supplySats = issuedSats(h); }
      if (r[1] && r[1].USD) S.price = r[1].USD;
      fails = 0; lastOk = Date.now();
      render();
    }).catch(function () { fails++; render(); });
  }

  render();
  setInterval(render, 1000);
  poll();
  setInterval(poll, 60000);
  document.addEventListener("visibilitychange", function () {
    if (!document.hidden) poll();
  });
})();
"""


def build_humanity_board(stats):
    """The Bitcoin vs. Humanity board. Same optional-page contract as
    build_bitcoin_board: returns None (leave the last good page on disk)
    when the live supply isn't available, since every number here
    ultimately depends on it.
    """
    tip = (stats or {}).get("tip") or {}
    height = tip.get("height")
    supply_sats = stats.get("supply_sats")
    if not height or not supply_sats:
        return None

    now = datetime.now(timezone.utc)
    world_pop = _hb_world_pop(now.timestamp())
    issued_btc = supply_sats / SATS
    spp = supply_sats / world_pop
    cap_sats = BTC_TRUE_MAX * SATS
    price = stats.get("price_usd")
    spp_usd = (spp / SATS) * price if price else None

    # Custom markup rather than _hb_box: the dollar figure needs its own id
    # (and its own muted colour) sitting inline next to — not replacing — the
    # satoshi count, so the live layer can refresh the two independently.
    spp_box = (
        '<div class="hbbox"><div class="hbbox-l">Satoshis per person on Earth</div>'
        '<div class="hbbox-v" style="color:#22d3ee"><span id="hbSpp">%s</span>%s</div>'
        '<div class="hbbox-s">issued supply ÷ world population, live</div></div>'
        % (_n(round(spp)),
           ' <span class="hbmuted" id="hbSppUsd">(%s)</span>' % _usd(spp_usd, 2)
           if spp_usd else ""))

    hero = (
        _hb_box("World population", _n(round(world_pop)), "hbPop", "#22d3ee",
                "extrapolated · +%s/sec" % WORLD_POP_RATE)
        + _hb_box("Bitcoin issued", _n(issued_btc, 0) + " BTC", "hbIssued", ACCENT,
                  "%.2f%% of the 21 million cap" % (issued_btc / BTC_TRUE_MAX * 100))
        + spp_box
    )

    aside = (
        '  <p class="hbaside">Even that "issued" figure overstates what can ever be '
        'spent: <a href="https://blockchair.com/bitcoin/block/501726" rel="noopener" '
        'target="_blank">block 501,726</a>, mined December 30, 2017, has a coinbase '
        'transaction that claims 0 BTC instead of the 12.5 BTC subsidy then in effect '
        '— an entirely empty block, its reward destroyed by whatever mining bug '
        'produced it. That satoshi will never exist. The 21 million cap this page '
        'computes from the halving schedule is Bitcoin’s theoretical ceiling; the '
        'real one is smaller still, and no one can ever put it back.</p>\n'
    )

    chart_svg, chart_strip = _hb_spp_chart(height, supply_sats)
    chart_card = (
        '  <section class="hbc hbwide">\n'
        '    <h2>Satoshis per person on Earth — over time</h2>\n'
        '    <p class="hbnote">Computed from Bitcoin’s halving schedule and the '
        'population model above, month by month since 2020. Halvings marked; the '
        'last point is today’s real issued supply.</p>\n'
        '    ' + chart_svg + "\n"
        + chart_strip + "\n"
        '  </section>'
    ) if chart_svg else ""

    per_coin_cap = WORLD_WEALTH_USD / BTC_TRUE_MAX
    per_coin_issued = WORLD_WEALTH_USD / issued_btc
    per_sat_cap = per_coin_cap / SATS
    wealth_card = (
        '  <section class="hbc hbwide hbfeature">\n'
        '    <h2>If all the world’s wealth were Bitcoin</h2>\n'
        '    <p class="hbnote">%s of global household wealth, divided by a fixed '
        'supply of 21 million coins — %s.</p>\n'
        '    <div class="hbboxrow">%s</div>\n'
        '  </section>'
        % (money_cap(WORLD_WEALTH_USD), WORLD_WEALTH_SRC,
           _hb_box("Per bitcoin (÷ 21M cap)", money_cap(per_coin_cap),
                   "hbPerCoinCap", ACCENT, "every coin that will ever exist")
           + _hb_box("Per bitcoin (÷ mined so far)", money_cap(per_coin_issued),
                     "hbPerCoinIssued", "#facc15",
                     "only %s BTC exist today" % _n(issued_btc, 0))
           + _hb_box("Per satoshi",
                     _usd(per_sat_cap, 2 if per_sat_cap >= 0.01 else 4),
                     "hbPerSat", "#22d3ee", "1 BTC = 100,000,000 sats"))
    )

    per_millionaire_cap = cap_sats / WORLD_MILLIONAIRES
    per_millionaire_issued = supply_sats / WORLD_MILLIONAIRES
    millionaire_card = (
        '  <section class="hbc hbwide hbfeature">\n'
        '    <h2>If every millionaire wanted one</h2>\n'
        '    <p class="hbnote">21 million bitcoin will ever exist, split among the '
        'world’s millionaires — %s.</p>\n'
        '    <div class="hbboxrow">%s</div>\n'
        '    <p class="hbline">There are <b style="color:#22d3ee">%s</b> USD '
        'millionaires alive and only <b style="color:%s">%s</b> bitcoin will ever '
        'exist — so if every one of them wanted in, each would get just '
        '<b style="color:%s">%s</b>.</p>\n'
        '  </section>'
        % (WORLD_WEALTH_SRC,
           _hb_box("Millionaires (world)", _n(WORLD_MILLIONAIRES), "hbMillionaires",
                   "#22d3ee", "USD millionaires")
           + _hb_box("BTC per millionaire (÷ 21M cap)",
                     _hb_btc(per_millionaire_cap), "hbBtcEachCap", ACCENT,
                     "if the whole future supply split evenly")
           + _hb_box("BTC per millionaire (÷ mined so far)",
                     _hb_btc(per_millionaire_issued), "hbBtcEachIssued", "#facc15",
                     "of today’s supply"),
           _n(WORLD_MILLIONAIRES), ACCENT, _n(BTC_TRUE_MAX, 0), ACCENT,
           _hb_btc(per_millionaire_cap))
    )

    methods = """
  <div class="panel">
    <h2>How these numbers are made</h2>
    <p>Four different kinds of number sit on this page, and they are not equally
    true.</p>
    <ul>
      <li><b>Computed, and exact.</b> Bitcoin issued and the 21 million cap — the
      published halving schedule, summed in whole satoshis from the live block
      height, exactly like <a href="bitcoin.html">the Bitcoin Board</a> and
      <a href="how-many-bitcoins-are-there.html">its own working</a>.</li>
      <li><b>Polled, and live.</b> That block height itself, refreshed from
      <a href="https://mempool.space/">mempool.space</a> about once a minute
      while this page is open.</li>
      <li><b>Extrapolated, continuously.</b> World population. No public source
      publishes a live headcount — there is no census running in real time — so
      this is a straight line drawn from the United Nations World Population
      Prospects 2024 (medium variant) net growth rate, ticking forward in your
      browser every second. It is a model, not a measurement, refreshed by hand
      roughly once a year from the next UN revision.</li>
      <li><b>Fixed, and refreshed by hand.</b> Global household wealth and the
      world's count of USD millionaires, both from the UBS Global Wealth Report
      2025 (year-end 2024) — there is no live feed for either, so these are
      updated roughly once a year as new editions of that report appear.</li>
    </ul>
    <p>The chart's historical points use the theoretical ten-minutes-a-block
    schedule rather than real block timestamps — real blocks land a little
    faster than that on average, which is why the live point sits a hair off
    the theoretical line. Sources: the
    <a href="https://population.un.org/wpp/">UN World Population Prospects</a>,
    the <a href="https://www.ubs.com/global/en/family-office-uhnw/reports/global-wealth-report-2025.html">UBS
    Global Wealth Report</a>, and <a href="https://mempool.space/">mempool.space</a>
    — all public. Nothing here is investment advice, and nothing here is for
    sale.</p>
  </div>
"""

    seed = json.dumps({
        "height": height, "supplySats": supply_sats,
        "popAnchorTs": POP_ANCHOR_TS, "popAnchor": WORLD_POP_ANCHOR,
        "popRate": WORLD_POP_RATE, "maxSupplySats": cap_sats,
        "wealthUsd": WORLD_WEALTH_USD, "millionaires": WORLD_MILLIONAIRES,
    }, separators=(",", ":"))

    body = (
        '  <h1 class="btitle">Bitcoin vs. Humanity</h1>\n'
        '  <p class="bblede hblede">Every person alive, set against a currency that '
        'cannot print more of itself. The world’s population keeps growing; '
        + BTC_WORD + '’s supply is capped at 21 million coins and most of it is already '
        'mined — so every birth divides a fixed pie a little thinner. Here is what '
        'that looks like in the actual numbers.</p>\n'
        + BTC_ENTRY_LINE +
        '  <blockquote class="hbquote">“It might make sense just to get some in '
        'case it catches on. If enough people think the same way, that becomes a self '
        'fulfilling prophecy.”<cite>— Satoshi Nakamoto, January 2009, days '
        'after the first bitcoin transaction</cite></blockquote>\n'
        '  <p class="hbstamp"><span class="hbdot" id="hbDot"></span>'
        '<span id="hbLive">live</span>'
        '<span><span class="hbsep">·</span> block %s <span class="hbsep">·'
        '</span> population model anchored %s</span></p>\n'
        '  <div class="hbherogrid">%s</div>\n'
        '%s'
        '%s'
        '%s'
        '%s'
        '%s'
        '%s'
        % (_n(height),
           esc(blogkit.pretty_date(datetime.fromtimestamp(POP_ANCHOR_TS, timezone.utc).date())),
           hero, aside, chart_card, wealth_card, millionaire_card, methods,
           _comment_box("Bitcoin vs. Humanity", "%shumanity.html" % BASE_URL))
    )

    return _shell(
        title="Bitcoin vs. Humanity — 8 billion people, 21 million coins",
        desc="How many satoshis exist per person on Earth, and what happens if "
             "all the world's wealth — or every millionaire — wanted a piece "
             "of Bitcoin's fixed 21 million coin supply.",
        url="%shumanity.html" % BASE_URL, active="humanity", body=body,
        extra_css=HB_CSS, extra_js=HB_JS.replace("__SEED__", seed))


# ───────────────────────────────────────────────────── the Money Worldwide board ──
#
# What a dollar buys elsewhere, how much money actually exists, who holds the
# world's reserves (foreign exchange AND gold), how big the world's economy
# and government debt actually are — and where Bitcoin's own market cap lands
# against all four. Rendered from source/finance/money_worldwide.json
# (tools/fetch_money_worldwide.py); see that script's own docstring for the
# full research trail behind each section's source (short version: IMF's own
# systems either don't resolve, require a login, or are a structure registry
# that returns real metadata but flatly refuses actual data queries — verified
# directly, not assumed — so three of the four sections lean on other real,
# keyless, official sources instead: ECB reference rates, the Federal Reserve
# + ECB's own SDMX APIs for money supply, and FRED's mirror of IMF's own
# International Financial Statistics reserve series. Only the debt/GDP
# section pulls straight from an IMF system that actually serves data —
# DataMapper — but it does so for a genuinely broad ~195 economies, not a
# curated handful).
#
# ADDED 2026-09-08. Sortable tables (MW_JS below) — the same click-a-header
# pattern CEBE_JS already established on this site, generalised here to work
# on every table on the page (CEBE's own version only ever drove one table).

MW_ISO3 = {
    # Name + flag for the ISO3 codes that actually appear in the debt/GDP
    # table's top-30-by-GDP slice, plus enough of the next tier that a
    # ranking reshuffle over time doesn't immediately fall back to a bare
    # code. DataMapper itself gives no country names — only codes — so this
    # lookup exists purely to make its table readable.
    "USA": ("United States", "🇺🇸"), "CHN": ("China", "🇨🇳"),
    "DEU": ("Germany", "🇩🇪"), "JPN": ("Japan", "🇯🇵"),
    "GBR": ("United Kingdom", "🇬🇧"), "IND": ("India", "🇮🇳"),
    "FRA": ("France", "🇫🇷"), "ITA": ("Italy", "🇮🇹"),
    "RUS": ("Russia", "🇷🇺"), "BRA": ("Brazil", "🇧🇷"),
    "CAN": ("Canada", "🇨🇦"), "AUS": ("Australia", "🇦🇺"),
    "MEX": ("Mexico", "🇲🇽"), "ESP": ("Spain", "🇪🇸"),
    "KOR": ("South Korea", "🇰🇷"), "TUR": ("Turkey", "🇹🇷"),
    "IDN": ("Indonesia", "🇮🇩"), "NLD": ("Netherlands", "🇳🇱"),
    "SAU": ("Saudi Arabia", "🇸🇦"), "CHE": ("Switzerland", "🇨🇭"),
    "POL": ("Poland", "🇵🇱"), "TWN": ("Taiwan", "🇹🇼"),
    "IRL": ("Ireland", "🇮🇪"), "BEL": ("Belgium", "🇧🇪"),
    "SWE": ("Sweden", "🇸🇪"), "ISR": ("Israel", "🇮🇱"),
    "ARG": ("Argentina", "🇦🇷"), "SGP": ("Singapore", "🇸🇬"),
    "AUT": ("Austria", "🇦🇹"), "ARE": ("United Arab Emirates", "🇦🇪"),
    # Next tier — kept as a buffer against a ranking reshuffle:
    "THA": ("Thailand", "🇹🇭"), "NGA": ("Nigeria", "🇳🇬"),
    "EGY": ("Egypt", "🇪🇬"), "ZAF": ("South Africa", "🇿🇦"),
    "PHL": ("Philippines", "🇵🇭"), "BGD": ("Bangladesh", "🇧🇩"),
    "VNM": ("Vietnam", "🇻🇳"), "MYS": ("Malaysia", "🇲🇾"),
    "DNK": ("Denmark", "🇩🇰"), "COL": ("Colombia", "🇨🇴"),
    "FIN": ("Finland", "🇫🇮"), "CHL": ("Chile", "🇨🇱"),
    "ROU": ("Romania", "🇷🇴"), "CZE": ("Czechia", "🇨🇿"),
    "PRT": ("Portugal", "🇵🇹"), "PER": ("Peru", "🇵🇪"),
    "NZL": ("New Zealand", "🇳🇿"), "QAT": ("Qatar", "🇶🇦"),
    "KAZ": ("Kazakhstan", "🇰🇿"), "HUN": ("Hungary", "🇭🇺"),
    "UKR": ("Ukraine", "🇺🇦"), "IRQ": ("Iraq", "🇮🇶"),
    "DZA": ("Algeria", "🇩🇿"), "KWT": ("Kuwait", "🇰🇼"),
    "MAR": ("Morocco", "🇲🇦"), "ETH": ("Ethiopia", "🇪🇹"),
    "SVK": ("Slovakia", "🇸🇰"), "PAK": ("Pakistan", "🇵🇰"),
    "HKG": ("Hong Kong", "🇭🇰"), "NOR": ("Norway", "🇳🇴"),
}


def _mw_flag_name(iso3):
    return MW_ISO3.get(iso3, (iso3, "🌐"))


# Split 2026-09-08 (Michael's call — "too much data on that one page"): the
# board used to be one long scroll of four sections. Now it's a hub (one card
# per section, plus the scarcity chart and methodology panel that stay on the
# hub itself — see build_money_worldwide_hub's own docstring for why those two
# stay put) + one full page per section, same hub/sub-page split as the
# Treasuries board (TREASURY_CATEGORIES above). Reserves and gold, which used
# to share one <h2> on the long page, are now two separate cards/pages —
# they were always two separate tables, just under one heading.
MW_SECTIONS = {
    "exchange-rates": {
        "title": "Exchange Rates", "file": "money-worldwide-exchange-rates.html",
        # 💱 (2026-09-08 -> 💹): swapped out — Michael's call, "kind of dark to
        # see what's really in there." 💱 renders mostly navy/teal on most
        # platforms, which reads as muddy against this site's own dark theme;
        # 💹 has a bright white card face, so it actually reads at a glance.
        "icon": "💹",
        "blurb": "What a US dollar buys in other currencies today — European "
                 "Central Bank reference rates."},
    "money-supply": {
        "title": "Money Supply", "file": "money-worldwide-money-supply.html",
        "icon": "🏦",
        "blurb": "How much money actually exists, by aggregate — narrowest to "
                 "broadest — across every economy a real, honest, keyless "
                 "source could be found or confirmed missing for."},
    "reserves": {
        "title": "Reserves (excl. gold)", "file": "money-worldwide-reserves.html",
        "icon": "💵",
        "blurb": "Foreign-exchange + SDR + IMF reserve-position holdings, by "
                 "economy — gold is shown separately, on its own page."},
    "gold": {
        "title": "Gold Reserves", "file": "money-worldwide-gold.html",
        "icon": "🪙",
        "blurb": "Official-sector gold reserves by country, priced at today's "
                 "live gold quote."},
    "debt-gdp": {
        "title": "Global Debt & GDP", "file": "money-worldwide-debt-gdp.html",
        "icon": "🌍",
        "blurb": "The world's largest economies by GDP, and each one's "
                 "government debt as a share of its own GDP."},
}
MW_SECTION_ORDER = ("exchange-rates", "money-supply", "reserves", "gold", "debt-gdp")


MW_CSS = """
/* ── The Money Worldwide board ────────────────────────────────────────────────
   Namespaced .mw* so it can never collide with .board/.trs*/.cbe* it also
   reuses for its tables. */
.mwlede-hl{color:__ACCENT__;font-variant-numeric:tabular-nums}
table.mw-sort th[data-sort]{cursor:pointer;user-select:none;white-space:nowrap}
table.mw-sort th[data-sort]:hover{color:#e8eef7}
table.mw-sort td{font-variant-numeric:tabular-nums;white-space:nowrap}
table.mw-sort td.mw-nm{white-space:normal}
.mw-sub{display:block;margin-top:1px;font-size:11px;color:#6e7d92}
.mw-r{color:#f87171}
.mwh2{margin:34px 0 4px;font-weight:400;font-size:19px}
.mwsub{margin:0 0 14px;color:#93a4bd;font-size:14px;line-height:1.55}
.mwcaveat{margin:10px 0 0;padding:11px 14px;border-left:3px solid __ACCENT__;
  background:#111927;border-radius:0 8px 8px 0;color:#a9b7c9;font-size:13px;
  line-height:1.55}
.mwscarcity{margin:22px 0 0;display:flex;flex-direction:column;gap:14px}
.mwbarrow{display:grid;grid-template-columns:230px 1fr auto;align-items:center;gap:12px}
.mwbarrow .mwbl{font-size:13px;color:#c7d2e0}
.mwbarrow .mwbv{font-variant-numeric:tabular-nums;color:__ACCENT__;font-weight:600;
  white-space:nowrap;text-align:right;font-size:14.5px}
.mwbartrack{position:relative;height:22px;background:#0a111c;border:1px solid #1b2534;
  border-radius:6px;overflow:hidden}
.mwbarfill{position:absolute;left:0;top:0;bottom:0;border-radius:5px 0 0 5px;
  transition:width .2s}
.mwbarnote{margin:2px 0 0;font-size:11.5px;color:#5a6b80;line-height:1.5;grid-column:1/-1}
@media (max-width:640px){.mwbarrow{grid-template-columns:1fr}.mwbv{text-align:left}}
/* Bigger, glowing icons — Michael's call, 2026-09-08. Scoped to THIS board only:
   .trsbox .tb-i repeats the Treasuries board's own selector at equal specificity,
   so it overrides that 20px rule here (MW_CSS loads after TREASURY_CSS) without
   touching Treasuries' own cards, which never load this stylesheet at all.
   .mw-page-icon is a brand-new class with nothing to collide with. */
.trsbox .tb-i{font-size:34px;line-height:1;display:inline-block;
  filter:drop-shadow(0 0 6px __ACCENT__) drop-shadow(0 0 16px __ACCENT__)}
.mw-page-icon{display:inline-block;font-size:1.3em;line-height:1;vertical-align:-0.1em;
  filter:drop-shadow(0 0 6px __ACCENT__) drop-shadow(0 0 16px __ACCENT__)}
/* The breadcrumb icon sits inside 12px kicker text — a much smaller stage
   than the card/H1 icons, so it gets a lighter glow at a gentler size bump
   rather than the same blur radius, which would read as a fuzzy blob at
   this scale instead of a glow. */
.mw-kicker-icon{display:inline-block;font-size:1.5em;line-height:1;vertical-align:-0.2em;
  filter:drop-shadow(0 0 3px __ACCENT__) drop-shadow(0 0 8px __ACCENT__)}

/* The currency-market-cap ranking on the Exchange Rates page (see
   _mw_marketcap_table) — Bitcoin's row gets a soft pulsing orange glow
   instead of the flat tint board.html's own tr.btc uses elsewhere on this
   site (Michael's call, 2026-09-08: "highlight the Bitcoin row in orange
   glow"). Applied to each <td> rather than the <tr> itself — box-shadow on
   a table-row with border-collapse:collapse renders unreliably across
   browsers, but every browser paints box-shadow on a table-cell correctly,
   and three glowing cells read as one glowing row. */
.mw-btcrow td{background:linear-gradient(90deg,rgba(247,147,26,.16),rgba(247,147,26,.03));
  animation:mwbtcglow 2.6s ease-in-out infinite}
.mw-btcrow .rk,.mw-btcrow .n1{color:__ACCENT__;font-weight:700}
@keyframes mwbtcglow{
  0%,100%{box-shadow:inset 0 0 0 1px rgba(247,147,26,.28),0 0 10px rgba(247,147,26,.22)}
  50%{box-shadow:inset 0 0 0 1px rgba(247,147,26,.55),0 0 20px rgba(247,147,26,.42)}
}
@media (prefers-reduced-motion:reduce){
  .mw-btcrow td{animation:none;
    box-shadow:inset 0 0 0 1px rgba(247,147,26,.4),0 0 16px rgba(247,147,26,.3)}
}
"""

# Generalised version of CEBE_JS's click-to-sort — that one only ever drove a
# single fixed table id; this drives every `table.mw-sort` on the page
# independently (each gets its own closure over which column/direction is
# active), because this board renders four separate sortable tables, not one.
MW_JS = """
(function(){
  function wire(table){
    var tbody = table.querySelector('tbody');
    if(!tbody) return;
    var ths = table.querySelectorAll('th[data-sort]');
    var curKey = null, asc = false;
    function apply(key){
      var rows = Array.prototype.slice.call(tbody.querySelectorAll('tr'));
      rows.sort(function(a, b){
        var av = parseFloat(a.dataset[key]);
        var bv = parseFloat(b.dataset[key]);
        if(isNaN(av)) av = asc ? Infinity : -Infinity;
        if(isNaN(bv)) bv = asc ? Infinity : -Infinity;
        return asc ? (av - bv) : (bv - av);
      });
      rows.forEach(function(r, i){
        tbody.appendChild(r);
        var rk = r.querySelector('.rk');
        if(rk) rk.textContent = i + 1;
      });
      ths.forEach(function(h){
        h.textContent = h.textContent.replace(/[\\u25B2\\u25BC]/g, '').trim();
      });
      var active = table.querySelector('th[data-sort="' + key + '"]');
      if(active) active.textContent += asc ? ' \\u25B2' : ' \\u25BC';
    }
    ths.forEach(function(th){
      th.addEventListener('click', function(){
        var key = th.dataset.sort;
        asc = (curKey === key) ? !asc : false;
        curKey = key;
        apply(key);
      });
    });
  }
  document.querySelectorAll('table.mw-sort').forEach(wire);
})();
"""


def _mw_currency_mark(code, currency_flags):
    flag = currency_flags.get(code, "🌐")
    return f'<span class="mk mk-e" aria-hidden="true">{esc(flag)}</span>'


def _mw_fx_table(fx, currency_flags, btc_price_usd=None):
    """`btc_price_usd` comes from the same board snapshot's `bitcoin.price_usd` —
    the same live figure the scarcity-lineup chart on the hub page already uses,
    so the two BTC columns here are never a second, independently-fetched price.
    Both new columns derive from `rate` (units of this currency per $1) and
    `btc_price_usd` ($ per BTC): a currency unit's sat value is
    `1e8 / (rate * btc_price_usd)` (how many of the $1-buys-`rate`-units chain's
    satoshis one unit is worth) and a whole bitcoin's price in that currency is
    `rate * btc_price_usd`. Both are None-safe — a missing/zero price (the
    snapshot's Bitcoin lineup failed to fetch that run) renders "—" and drops
    the `data-*` sort attribute entirely, so MW_JS's `isNaN` fallback sorts
    those rows last rather than crashing on a bad parseFloat."""
    rates = fx["rates"]
    rows = []
    for code in sorted(rates, key=lambda c: rates[c]):
        rate = rates[code]
        per_usd = (1.0 / rate) if rate else 0.0
        if btc_price_usd and rate:
            sats_per_unit = 1e8 / (rate * btc_price_usd)
            per_btc = rate * btc_price_usd
            btc_ds = f' data-sats="{sats_per_unit}" data-perbtc="{per_btc}"'
            sats_cell = f"{sats_per_unit:,.4f}"
            perbtc_cell = f"{per_btc:,.2f}"
        else:
            btc_ds = ""
            sats_cell = perbtc_cell = "—"
        rows.append(f"""      <tr data-rate="{rate}" data-perusd="{per_usd}"{btc_ds}>
        <td class="mw-nm"><span class="asw">{_mw_currency_mark(code, currency_flags)}
          <span class="nm"><span class="n1">{esc(code)}</span></span></span></td>
        <td>{rate:,.4f}</td>
        <td>{per_usd:,.4f}</td>
        <td>{sats_cell}</td>
        <td>{perbtc_cell}</td>
      </tr>""")
    body = "\n".join(rows)
    btc_note = (f' Bitcoin columns priced at ${btc_price_usd:,.0f}/BTC, the same live '
                'snapshot as the rates above.' if btc_price_usd else
                ' Bitcoin columns read "—" this build — the snapshot\'s bitcoin price '
                "wasn't available when this page was generated.")
    return f"""  <div class="tw">
  <table class="board mw-sort">
    <thead>
      <tr>
        <th>Currency</th>
        <th data-sort="rate" title="How many units of this currency one US dollar buys, today">Per $1</th>
        <th data-sort="perusd" title="How many US dollars one unit of this currency buys, today">$ per unit</th>
        <th data-sort="sats" title="How many satoshis (1/100,000,000 of a bitcoin) one unit of this currency buys, at today's bitcoin price">Sats per unit</th>
        <th data-sort="perbtc" title="How many units of this currency one whole bitcoin costs, today">Per ₿1</th>
      </tr>
    </thead>
    <tbody>
{body}
    </tbody>
  </table>
  </div>
  <p class="mwbarnote">No totals row here on purpose — summing exchange rates
  across currencies has no meaningful unit; unlike every other table on this
  page, this one has nothing sensible to add up.{btc_note}</p>"""


def _mw_marketcap_table(ms, bitcoin, fx):
    """Ranks Bitcoin's total market cap against each currency's own "market
    cap" — the total value of that currency actually in existence, i.e. the
    same `broad_usd` figure (each economy's own broadest published
    money-supply aggregate, in USD at today's exchange rate) the Money
    Supply page's totals row and the hub's scarcity-lineup "Broad money" bar
    already use. Deliberately scoped to the economies THAT figure actually
    exists for — not every currency in the {fx} table above, most of which
    have no live money-supply source at all (see that page's own honest "—"
    cells) and would need a fabricated number to appear in a ranking here.
    Built 2026-09-08 at Michael's request ("show where Bitcoin ranks in
    market cap... list and rank all the other currencies the same way").

    ⚡ Same day: gained two more sortable columns, `volatility_pct` (annualized
    stdev of daily log returns — the exact same statistic for every fiat row
    AND Bitcoin, from `fetch_fx_volatility()`/`fetch_bitcoin_market_stats()` in
    the fetcher) and `broad_yoy_pct` (this economy's own broadest aggregate's
    year-over-year growth in ITS OWN currency — a currency's "debasement
    rate" — from `_money_broad_yoy_pct()`/`_btc_annual_issuance_pct()`,
    Bitcoin's own row computed exactly from the halving schedule rather than
    fetched). Both are None-safe: a row with no resolvable figure (China's
    hand-curated values have no queryable history; India's RBI scrape wasn't
    extended; USD has no volatility against itself, being this whole page's
    numeraire) renders "—" and sorts last, same convention as every other
    honest gap on this board — never a fabricated number.

    ⚡ 2026-09-09 — one more: `turnover_usd`, each currency's implied daily FX
    trading volume, from the curated BIS Triennial Survey shares
    (`fetch_fx_turnover()` — a periodic SURVEY, refreshed once every three
    years like the gold-reserve tonnages, not a live feed) alongside
    Bitcoin's own live 24h volume (`fetch_bitcoin_market_stats()`'s second
    return value, off the SAME CoinGecko call the volatility column already
    makes — no extra request). Resolves for all 12 currencies here (the BIS
    survey happens to cover exactly this board's roster), so unlike the
    other two new columns this one has no "—" gaps on the fiat side."""
    entries = []
    for r in ms.get("rows", []):
        cap = r.get("broad_usd")
        if cap is None:
            continue
        entries.append({"flag": r["flag"], "name": r["area"], "code": r["currency"],
                         "cap": cap * 1e9, "is_btc": False,
                         "vol": r.get("volatility_pct"), "yoy": r.get("broad_yoy_pct"),
                         "turn": r.get("turnover_usd")})
    btc_cap = (bitcoin or {}).get("market_cap_usd")
    if btc_cap:
        entries.append({"flag": "₿", "name": "Bitcoin", "code": "BTC",
                         "cap": btc_cap, "is_btc": True,
                         "vol": (bitcoin or {}).get("volatility_pct"),
                         "yoy": (bitcoin or {}).get("broad_yoy_pct"),
                         "turn": (bitcoin or {}).get("turnover_usd")})
    entries.sort(key=lambda e: e["cap"], reverse=True)
    n = len(entries)
    if n == 0:
        return ""
    btc_rank = next((i + 1 for i, e in enumerate(entries) if e["is_btc"]), None)
    n_currencies = sum(1 for e in entries if not e["is_btc"])

    rows = []
    for i, e in enumerate(entries):
        cls = ' class="mw-btcrow"' if e["is_btc"] else ""
        ds = {"cap": e["cap"]}
        if e["yoy"] is not None:
            ds["yoy"] = e["yoy"]
        if e["vol"] is not None:
            ds["vol"] = e["vol"]
        if e["turn"] is not None:
            ds["turn"] = e["turn"]
        ds_attrs = " ".join(f'data-{k}="{v}"' for k, v in ds.items())
        yoy_cell = pct(e["yoy"])
        vol_cell = "—" if e["vol"] is None else f"{e['vol']:.2f}%"
        turn_cell = "—" if e["turn"] is None else money_full(e["turn"])
        rows.append(f"""      <tr{cls} {ds_attrs}>
        <td class="rk">{i + 1}</td>
        <td class="mw-nm"><span class="asw"><span class="mk mk-e" aria-hidden="true">{esc(e['flag'])}</span>
          <span class="nm"><span class="n1">{esc(e['name'])}</span>
          <span class="n2">{esc(e['code'])}</span></span></span></td>
        <td class="mc">{money_full(e['cap'])}</td>
        <td>{yoy_cell}</td>
        <td>{vol_cell}</td>
        <td>{turn_cell}</td>
      </tr>""")
    body = "\n".join(rows)

    btc_line = (f' Bitcoin lands at <b class="mwlede-hl">#{btc_rank}</b> of {n} on this '
                f'list today.' if btc_rank else "")
    fx_n = len(fx.get("rates", {})) if fx else 0
    return f"""  <h2 class="mwh2">Where Bitcoin ranks by market cap</h2>
  <p class="mwsub">Each economy's own broadest published money-supply aggregate — the
  total value of that currency actually in existence, at today's exchange rate — set
  against Bitcoin's total market cap, ranked together.{btc_line} Scoped to the
  {n_currencies} economies the <a href="money-worldwide-money-supply.html">Money Supply
  page</a> has a real, live figure for today — most of the {fx_n} currencies in the
  exchange-rate table above have no live money-supply source yet (see that page's own
  "—" cells), so they're left off this ranking rather than shown with a fabricated
  number. Click any column to re-sort.</p>
  <div class="tw">
  <table class="board mw-sort">
    <thead>
      <tr>
        <th>Rank</th>
        <th>Currency</th>
        <th data-sort="cap" title="Each economy's own broadest published money-supply aggregate, in US dollars at today's exchange rate — Bitcoin's own total market cap for comparison">Market cap</th>
        <th data-sort="yoy" title="This economy's own broadest money-supply aggregate, year-over-year, in its OWN currency (not USD — a currency's exchange-rate move against the dollar is a different fact from how much more of it now exists) — a currency's own debasement rate. Bitcoin's figure is computed exactly from its halving schedule, not fetched.">Supply growth (YoY)</th>
        <th data-sort="vol" title="Annualized volatility — the standard deviation of daily log returns over the trailing year, computed the same way for every fiat currency and for Bitcoin (Frankfurter's ECB reference rates; CoinGecko's daily close for Bitcoin)">Volatility</th>
        <th data-sort="turn" title="Daily trading volume — for fiat, each currency's implied share of the BIS Triennial Central Bank Survey's global FX turnover (April 2025, a periodic survey, refreshed once every three years, not a live feed); for Bitcoin, live 24h spot volume across the exchanges CoinGecko tracks. Two different measurement methods for the same underlying question — see the note below.">Daily trading volume</th>
      </tr>
    </thead>
    <tbody>
{body}
    </tbody>
  </table>
  </div>
  <p class="mwbarnote">"Market cap" here means the total value of each currency
  actually in existence (M2/M3/M4-class, whichever aggregate an economy's own central
  bank considers its broadest published one) — the closest fiat equivalent to a
  fixed-supply asset's market cap, and the same figure used in the "Broad money" bar on
  the <a href="money-worldwide.html#how-this-board-is-made">Money Worldwide hub</a>'s
  scarcity chart and the <a href="money-worldwide-money-supply.html">Money Supply
  page</a>'s own totals row. "Supply growth" and "Volatility" read "—" where no real,
  live source resolves one (China's money-supply figures are hand-curated from a press
  release with no queryable history behind them; USD has no volatility against itself,
  being this whole page's own numeraire) — never a filled-in guess. "Daily trading
  volume" mixes two genuinely different measurements on purpose, not by oversight: the
  fiat figures are a currency's implied share of a periodic survey's global total (BIS
  Triennial Survey, April 2025 — a snapshot from central banks and dealers, taken once
  every three years), while Bitcoin's is a live daily figure from spot exchanges. A
  currency's real trading activity moves throughout each three-year gap; Bitcoin's does
  not sit still for the comparison the way a survey year does.</p>"""


def _mw_money_supply_table(ms):
    rows = []
    for r in ms["rows"]:
        def cell(usd_b, native_b, native_ccy, date):
            if usd_b is None:
                return "<td class=\"mw-sub\">—</td>"
            native_s = (f"{native_b:,.1f} {native_ccy}B as of {esc(date)}"
                        if native_ccy != "USD" and native_b is not None else esc(date or ""))
            return f'<td title="{native_s}">{money_full(usd_b * 1e9)}</td>'
        c0 = cell(r.get("usd_m0"), r.get("m0"), r["currency"], r.get("m0_date"))
        c1 = cell(r.get("usd_m1"), r.get("m1"), r["currency"], r.get("m1_date"))
        c2 = cell(r.get("usd_m2"), r.get("m2"), r["currency"], r.get("m2_date"))
        c3 = cell(r.get("usd_m3"), r.get("m3"), r["currency"], r.get("m3_date"))
        # Sort keys live on the <tr> itself (see MW_JS — it reads a.dataset[key]
        # off each row), one attribute per sortable column, matching CEBE_JS's
        # own established convention.
        ds = {"m0": r.get("usd_m0"), "m1": r.get("usd_m1"),
              "m2": r.get("usd_m2"), "m3": r.get("usd_m3")}
        ds_attrs = " ".join(f'data-{k}="{v}"' for k, v in ds.items() if v is not None)
        rows.append(f"""      <tr {ds_attrs}>
        <td class="mw-nm"><span class="asw"><span class="mk mk-e" aria-hidden="true">{esc(r['flag'])}</span>
          <span class="nm"><span class="n1">{esc(r['area'])}</span>
          <span class="mw-sub">{esc(r['source'])}</span></span></span></td>
        {c0}
        {c1}
        {c2}
        {c3}
      </tr>""")
    body = "\n".join(rows)
    tot0 = sum(r["usd_m0"] for r in ms["rows"] if r.get("usd_m0") is not None)
    tot1 = sum(r["usd_m1"] for r in ms["rows"] if r.get("usd_m1") is not None)
    tot2 = sum(r["usd_m2"] for r in ms["rows"] if r.get("usd_m2") is not None)
    tot3 = sum(r["usd_m3"] for r in ms["rows"] if r.get("usd_m3") is not None)
    eu_row = next((r for r in ms["rows"] if r["area"] == "Euro area"), {})
    eu_m0_date = eu_row.get("m0_date") or "date unknown"
    return f"""  <div class="tw">
  <table class="board mw-sort">
    <thead>
      <tr>
        <th>Economy</th>
        <th data-sort="m0" title="Physical currency + bank reserves at the central bank — the narrowest aggregate, an M0-class figure">Monetary base (M0-class)</th>
        <th data-sort="m1" title="Currency in circulation + demand deposits">M1</th>
        <th data-sort="m2" title="M1 + savings/small time deposits">M2</th>
        <th data-sort="m3" title="The broadest aggregate this economy itself publishes — M3 for most rows here, or another headline aggregate shown in this column where that's what a central bank calls its own broadest tier (e.g. the UK's M4); the US does not publish a distinct M3">M3</th>
      </tr>
    </thead>
    <tbody>
{body}
    </tbody>
    <tfoot>
      <tr>
        <td class="mw-nm trstot-l">Total (at today's exchange rate)</td>
        <td>{money_full(tot0 * 1e9) if tot0 else '—'}</td>
        <td>{money_full(tot1 * 1e9) if tot1 else '—'}</td>
        <td>{money_full(tot2 * 1e9) if tot2 else '—'}</td>
        <td>{money_full(tot3 * 1e9) if tot3 else '—'}</td>
      </tr>
    </tfoot>
  </table>
  </div>
  <p class="mwbarnote">Euro area monetary base (M0) is the one figure on this whole board that
  is hand-curated rather than live-queried. The Eurosystem calls it "Base money" (banknotes in
  circulation plus bank reserves at the ECB — the same idea as the Fed's monetary base) and
  states it in plain English every week in its own Consolidated Financial Statement press
  release — but the underlying series lives in a different ECB dataset (Internal Liquidity
  Management, the Eurosystem's own weekly financial statement) from the one used for M1/M2/M3
  here (Balance Sheet Items), and a real, substantial attempt at a live keyless query against
  it — the exact item code plus roughly 155 real dimension-value combinations tried against
  the ECB's own API — found no working query. So this figure is read by hand from that weekly
  release ({esc(eu_m0_date)}) and refreshed periodically rather than every build, the same
  posture this board already takes with gold reserves — its DOLLAR value still recomputes
  from today's live exchange rate like every other cell here, only the underlying euro figure
  itself is periodic. The totals row above therefore blends one periodic figure into an
  otherwise-live row.</p>"""


def _mw_reserves_fx_table(reserves_fx):
    rows = []
    for r in reserves_fx["rows"]:
        usd_b = r["usd_m"] / 1000.0
        date_key = (r.get("as_of") or "").replace("-", "") or "0"
        rows.append(f"""      <tr data-usd="{usd_b}" data-date="{date_key}">
        <td class="mw-nm"><span class="asw"><span class="mk mk-e" aria-hidden="true">{esc(r['flag'])}</span>
          <span class="nm"><span class="n1">{esc(r['area'])}</span></span></span></td>
        <td>{money_full(r['usd_m'] * 1e6)}</td>
        <td class="ao">{esc(r.get('as_of') or '—')}</td>
      </tr>""")
    body = "\n".join(rows)
    n = len(reserves_fx["rows"])
    return f"""  <div class="tw">
  <table class="board mw-sort">
    <thead>
      <tr>
        <th>Economy</th>
        <th data-sort="usd" title="Foreign exchange + SDRs + IMF reserve position — excludes gold, shown separately below">Reserves, excl. gold</th>
        <th data-sort="date" title="The most recent month this economy's own reporting covers">As of</th>
      </tr>
    </thead>
    <tbody>
{body}
    </tbody>
    <tfoot>
      <tr>
        <td class="mw-nm trstot-l">Total — {n} economies</td>
        <td>{money_full(reserves_fx["total_usd_m"] * 1e6)}</td>
        <td></td>
      </tr>
    </tfoot>
  </table>
  </div>"""


def _mw_gold_table(gold):
    rows = []
    for r in gold["rows"]:
        rows.append(f"""      <tr data-tonnes="{r['tonnes']}" data-usd="{r['usd']}">
        <td class="mw-nm"><span class="asw"><span class="mk mk-e" aria-hidden="true">{esc(r['flag'])}</span>
          <span class="nm"><span class="n1">{esc(r['country'])}</span></span></span></td>
        <td>{r['tonnes']:,} tons</td>
        <td>{money_full(r['usd'])}</td>
      </tr>""")
    body = "\n".join(rows)
    n = len(gold["rows"])
    return f"""  <div class="tw">
  <table class="board mw-sort">
    <thead>
      <tr>
        <th>Country</th>
        <th data-sort="tonnes" title="Official-sector gold reserves, in metric tons">Gold reserves</th>
        <th data-sort="usd" title="Tons × troy ounces per ton × today's gold price">Value, today's price</th>
      </tr>
    </thead>
    <tbody>
{body}
    </tbody>
    <tfoot>
      <tr>
        <td class="mw-nm trstot-l">Total — {n} countries shown</td>
        <td>{gold['total_tonnes']:,} tons</td>
        <td>{money_full(gold['total_usd'])}</td>
      </tr>
    </tfoot>
  </table>
  </div>
  <p class="mwbarnote">These {n} are a curated top slice, not every reporting
  country — the World Gold Council's own estimate for ALL central banks and
  the IMF together is ≈{gold.get('world_official_tonnes_estimate', 0):,} tons,
  well above the {gold['total_tonnes']:,} tons summed here.</p>"""


def _mw_debt_gdp_table(dg):
    rows = []
    for r in dg["rows"]:
        name, flag = _mw_flag_name(r["area"])
        debt_b = r.get("debt_usd_b")
        debt_pct = r.get("debt_pct_gdp")
        ds = {"gdp": r["gdp_usd_b"]}
        if debt_pct is not None:
            ds["pct"] = debt_pct
        if debt_b is not None:
            ds["debt"] = debt_b
        ds_attrs = " ".join(f'data-{k}="{v}"' for k, v in ds.items())
        rows.append(f"""      <tr {ds_attrs}>
        <td class="mw-nm"><span class="asw"><span class="mk mk-e" aria-hidden="true">{esc(flag)}</span>
          <span class="nm"><span class="n1">{esc(name)}</span></span></span></td>
        <td>{money_full(r['gdp_usd_b'] * 1e9)}</td>
        <td class="{'mw-r' if (debt_pct or 0) >= 100 else ''}">
          {('%.1f%%' % debt_pct) if debt_pct is not None else '—'}</td>
        <td>{money_full(debt_b * 1e9) if debt_b is not None else '—'}</td>
      </tr>""")
    body = "\n".join(rows)
    tot_gdp = sum(r["gdp_usd_b"] for r in dg["rows"])
    tot_debt = sum(r["debt_usd_b"] for r in dg["rows"] if r.get("debt_usd_b") is not None)
    weighted_pct = (tot_debt / tot_gdp * 100.0) if tot_gdp else None
    return f"""  <div class="tw">
  <table class="board mw-sort">
    <thead>
      <tr>
        <th>Economy</th>
        <th data-sort="gdp" title="GDP, current prices — IMF World Economic Outlook, {esc(dg['rows'][0]['year']) if dg['rows'] else ''} estimate">GDP</th>
        <th data-sort="pct" title="General government gross debt, as a share of that economy's own GDP">Govt. debt (% of GDP)</th>
        <th data-sort="debt" title="GDP × debt-to-GDP — an implied dollar figure, not separately published by the IMF">Govt. debt ($, implied)</th>
      </tr>
    </thead>
    <tbody>
{body}
    </tbody>
    <tfoot>
      <tr>
        <td class="mw-nm trstot-l">Total — all {dg['n_countries_total']} economies IMF covers</td>
        <td>{money_full(tot_gdp * 1e9)}</td>
        <td>{('%.1f%% (weighted avg.)' % weighted_pct) if weighted_pct is not None else '—'}</td>
        <td>{money_full(tot_debt * 1e9)}</td>
      </tr>
    </tfoot>
  </table>
  </div>
  <p class="mwbarnote">Every economy the IMF's World Economic Outlook covers is listed above —
  no top-N cutoff (2026-09-08, Michael's call). The totals row is a straight sum of the
  {dg['n_countries_total']} rows shown; it may not land exactly on the World GDP figure
  quoted elsewhere on this board ({money_full(dg['world_gdp_usd_b'] * 1e9)}), because that
  figure prefers the IMF's own official WEOWORLD aggregate over a sum of member economies
  when the IMF publishes one — a small, expected methodology difference, not a bug.</p>"""


def _mw_scarcity_bar(item, max_usd, colour):
    width_pct = max(1.5, (item["usd"] / max_usd) * 100.0) if max_usd else 1.5
    return f"""    <div class="mwbarrow">
      <div class="mwbl">{esc(item['label'])}</div>
      <div class="mwbartrack"><div class="mwbarfill" style="width:{width_pct:.2f}%;background:{colour}"></div></div>
      <div class="mwbv">{money_full(item['usd'])}</div>
      <div class="mwbarnote">{esc(item['note'])}</div>
    </div>"""


# NOTE: this dict is built at import time when ACCENT is already a plain
# string constant, not the "__ACCENT__" placeholder — that placeholder only
# gets substituted inside CSS/JS blocks by _shell(), never inside body HTML,
# so a bar drawn directly in the body must use the real value here.
# Matched by PREFIX, not exact string — the "Broad money" label carries a
# live economy count since 2026-09-08 ("Broad money — 7 economies with live
# data"), which would otherwise never match an exact key and silently fall
# through to the default grey.
_MW_LINEUP_COLOURS = (
    ("Broad money", "#5eb3d6"),
    ("Gold — all above-ground supply", "#c9b45e"),
    ("Bitcoin — total market cap", ACCENT),
)


def _mw_lineup_colour(label):
    return next((c for prefix, c in _MW_LINEUP_COLOURS if label.startswith(prefix)), "#8f8fd6")


def _mw_scarcity_chart(bitcoin):
    lineup = bitcoin.get("lineup") or []
    if not lineup:
        return ""
    max_usd = max(item["usd"] for item in lineup)
    bars = "\n".join(
        _mw_scarcity_bar(item, max_usd, _mw_lineup_colour(item["label"]))
        for item in lineup)
    return f"""  <h2 class="mwh2">The scarcity lineup</h2>
  <p class="mwsub">Three figures, side by side, at the same scale — deliberately NOT summed
  into one number, because the whole point is the CONTRAST between them. Fiat money supply can
  be and regularly is expanded by policy choice. Gold's supply grows too, just slowly — new
  mining adds roughly 1.5% to the above-ground stock in a typical year. Bitcoin's supply is
  fixed by its own consensus rule at 21 million coins, full stop, growing toward that cap on a
  published, unchangeable schedule and never past it. (World GDP appears elsewhere on this
  page, not here — it measures a YEAR of economic output, not a stock of money or value, so
  mixing it into this particular comparison would answer a different question than the one
  this chart is asking.)</p>
  <div class="mwscarcity">
{bars}
  </div>
  <p class="mwcaveat">⚠️ The "Broad money" bar is a sum across different countries' own
  currencies, converted to dollars at TODAY's exchange rate. That means it moves for two
  completely different reasons that look identical on this chart: real growth in the money
  supply, AND swings in the dollar's own exchange rate against the euro. A stronger dollar
  alone would shrink this bar even if not one additional euro or dollar were ever printed —
  don't read a change here as evidence of printing without checking the FX rate first.</p>"""


def _mw_methods_panel(board):
    gold = board.get("gold") or {}
    ms_resolved, ms_total = _mw_ms_counts(board.get("money_supply") or {})
    return f"""  <div class="panel" id="how-this-board-is-made">
    <h2>How this board is made, and what it deliberately is not</h2>
    <p><b>Exchange rates</b> are the European Central Bank's own daily reference rates,
    reached through a free keyless proxy (Frankfurter) rather than a third-party estimate —
    the same rates the IMF itself references when it revalues the Special Drawing Right every
    five years (see <a href="untangling-bis-imf-world-bank.html">the Ledger's own entry on
    what the IMF, the BIS and the World Bank each actually do</a>).</p>
    <p><b>Money supply</b> covers {ms_resolved} economies with real, current, live-queried
    figures — the United States (Federal Reserve H.6), the Euro area (European Central Bank),
    Canada (Bank of Canada Valet API), Switzerland (SNB Data Portal), Brazil (Banco Central do
    Brasil SGS API), the United Kingdom (Bank of England IADB) and Norway (Statistics Norway
    StatBank) — not all ~190 IMF members, and coverage per economy is genuinely uneven (Norway
    publishes all four aggregates; the US and UK publish only some). That unevenness is a real
    limitation, not laziness: a real, hands-on hunt for one templated source that mirrors many
    countries' money supply at once (the obvious next step after FRED's own templated reserve-
    series mirror worked) found the pattern genuinely exists on FRED (OECD's discontinued Main
    Economic Indicators series) — but every country in that family stopped updating years ago
    (most in 2023, some back to 2018), so none of it is used here. A further
    {ms_total - ms_resolved} economies (China, India, Japan, South Korea, Mexico, Turkey, South
    Africa, Australia, Denmark) were seriously investigated and are shown with blank cells and
    their own source-note rather than silently dropped — each hit a real, named obstacle (a
    discontinued mirror, an API that requires a registered key, a genuinely live source only
    available as a spreadsheet). The Euro area's monetary base ("Base money" in the ECB's own
    terminology) is the one figure on
    this whole board that is hand-curated rather than live-queried — it genuinely exists and the
    ECB states it in plain English every week, but in a different ECB dataset than the one used
    for its own M1/M2/M3 (which, unlike M0, ARE reachable the same live keyless way as everything
    else here) — see the Money Supply page's own note for the full trail, and
    <code>tools/fetch_money_worldwide.py</code>'s own dated research log for every economy's
    individual story.</p>
    <p><b>Reserves (excl. gold)</b> are curated to the {len(board.get('reserves_fx', {}).get('rows', []))}
    largest holders that a real, live, keyless mirror of IMF's own International Financial
    Statistics reserve series actually covers — several economies that would belong on this
    list (the Euro area as a bloc, Switzerland, Hong Kong, Singapore) either have no matching
    mirror or one that stopped updating years ago, and are left off rather than shown stale.</p>
    <p><b>Gold reserves</b> are a curated, dated list of the {len(gold.get('rows', []))} largest
    official holders (World Gold Council, compiled from IMF reporting) — central banks report
    this quarterly at best, so this is refreshed by hand periodically rather than pulled live
    every build. It is priced at today's live gold quote (shared with <a href="board.html">the
    Asset Board</a>).</p>
    <p><b>Global debt &amp; GDP</b> is the one section pulled directly from an IMF system that
    actually serves real data — the DataMapper API behind imf.org's own public data
    visualizations — across essentially every economy the IMF's World Economic Outlook covers.
    The dollar debt figures are IMPLIED (GDP × the IMF's own published debt-to-GDP ratio), not
    a separately published dollar series.</p>
    <p>Nothing here is investment advice, and none of the institutions named on this page have
    endorsed it or are affiliated with it.</p>
  </div>"""


def _mw_load_currency_flags():
    seed_path = os.path.join(ROOT, "source", "finance", "money_worldwide_seed.json")
    if os.path.exists(seed_path):
        try:
            with open(seed_path, encoding="utf-8") as fh:
                return (json.load(fh) or {}).get("currency_flags", {})
        except (ValueError, OSError):
            pass
    return {}


def _mw_broad_money_usd(ms):
    """Sum of each economy's own broadest published aggregate (`broad_usd`,
    already in billions of dollars) — the same figure the scarcity chart's
    "Broad money" bar uses, recomputed here so the hub card doesn't need
    `bitcoin` to exist just to show a money-supply headline."""
    return sum(r.get("broad_usd") or 0.0 for r in ms.get("rows", [])) * 1e9


def _mw_ms_counts(ms):
    """(resolved, total) economy counts — `n_resolved`/`n_total` when the
    fetcher wrote them (2026-09-08+), else derived from the rows themselves
    (a row with every m0-m3 cell None is one of the honest blank-cell
    placeholders — see `_unresolved_money_row` in the fetcher)."""
    if "n_resolved" in ms and "n_total" in ms:
        return ms["n_resolved"], ms["n_total"]
    rows = ms.get("rows", [])
    resolved = sum(1 for r in rows if any(r.get(k) is not None for k in ("m0", "m1", "m2", "m3")))
    return resolved, len(rows)


def _mw_hub_card(key, value_html, sub_html):
    meta = MW_SECTIONS[key]
    return (f'    <a class="trsbox" href="{meta["file"]}">'
            f'<div class="tb-top"><span class="tb-i">{meta["icon"]}</span>'
            f'<span class="tb-t">{esc(meta["title"])} →</span></div>'
            f'<div class="tb-v">{value_html}</div>'
            f'<div class="tb-s">{sub_html}</div>'
            f'<p class="tb-d">{esc(meta["blurb"])}</p></a>')


def _mw_hub_cards(board):
    fx, ms = board.get("fx"), board.get("money_supply")
    reserves_fx, gold = board.get("reserves_fx"), board.get("gold")
    debt_gdp = board.get("debt_gdp")
    cards = []
    if fx:
        cards.append(_mw_hub_card(
            "exchange-rates", f'{len(fx["rates"])} currencies',
            f'vs. US dollar · {esc(fx.get("date") or "today")}'))
    if ms:
        n_resolved, n_total = _mw_ms_counts(ms)
        sub = (f'{n_resolved} economies with live data · {n_total} tracked · combined broad money'
               if n_resolved < n_total else f'{n_total} economies · combined broad money')
        cards.append(_mw_hub_card("money-supply", money_full(_mw_broad_money_usd(ms)), sub))
    if reserves_fx:
        cards.append(_mw_hub_card(
            "reserves", money_full(reserves_fx["total_usd_m"] * 1e6),
            f'{len(reserves_fx["rows"])} economies'))
    if gold:
        cards.append(_mw_hub_card(
            "gold", money_full(gold["total_usd"]),
            f'{gold["total_tonnes"]:,} tons across {len(gold["rows"])} countries'))
    if debt_gdp:
        world_pct = debt_gdp.get("world_debt_pct_gdp")
        cards.append(_mw_hub_card(
            "debt-gdp", money_full(debt_gdp["world_gdp_usd_b"] * 1e9),
            f'world debt-to-GDP {("%.1f%%" % world_pct) if world_pct is not None else "—"} '
            f'· all {debt_gdp["n_countries_total"]} economies shown'))
    return "\n".join(cards)


def build_money_worldwide_hub(board):
    """The top of the tree: one card per section (linking into that section's
    own full page — see build_money_worldwide_section), plus the scarcity
    lineup chart and the methodology panel — SPLIT 2026-09-08 (Michael's
    call: "too much data on that one page"), same hub/sub-page pattern as
    the Treasuries board (build_treasuries_hub).

    The chart and the methods panel deliberately stay HERE rather than
    moving onto any one section's page: the chart is a cross-section
    synthesis (money supply, gold AND Bitcoin, side by side, on purpose —
    see _mw_scarcity_chart) that doesn't belong to a single section, and the
    methods panel documents every section's sourcing at once — splitting
    either across five pages would mean repeating it five times or picking
    one arbitrary page to own it. Each section page still gets its own
    caveats inline (the fx table's "no totals row" note, the gold table's
    world-estimate note, etc.) and a link back to this fuller methodology.
    """
    bitcoin = board.get("bitcoin")
    cards = _mw_hub_cards(board)

    btc_line = ""
    if bitcoin and bitcoin.get("market_cap_usd"):
        btc_line = (f' Bitcoin\'s own market cap today is '
                     f'<span class="mwlede-hl">{money_full(bitcoin["market_cap_usd"])}</span>'
                     f' — currently #{bitcoin.get("btc_rank", "?")} on '
                     f'<a href="board.html">the Asset Board</a>.')

    scarcity = _mw_scarcity_chart(bitcoin) if bitcoin else ""

    desc = ("Exchange rates, money supply, reserves and gold, and global debt & GDP — "
            "with Bitcoin's own market cap set against every one of them.")
    body = f"""  <p class="trskicker"><a href="untangling-bis-imf-world-bank.html">See also: Untangling
    the BIS, the IMF, and the World Bank →</a></p>
  <h1 class="btitle">Money Worldwide</h1>
  <p class="lede">Four numbers that don't normally sit on the same page: what a dollar buys
  elsewhere, how much money actually exists, who holds the world's reserves, and how big the
  world's economy and its government debt actually are.{btc_line}</p>
  <p class="stamp">Updated {esc(board.get('generated', '—'))}</p>
  <div class="trsboxes">
{cards}
  </div>
{scarcity}
{_mw_methods_panel(board)}
{_comment_box("Money Worldwide", "%smoney-worldwide.html" % BASE_URL)}
  <p class="backlink"><a href="index.html">← Back to the front page</a></p>
"""
    return _shell(title="Money Worldwide — exchange rates, money supply, reserves, debt & GDP — %s" % SITE_NAME,
                  desc=desc, url="%smoney-worldwide.html" % BASE_URL, active="money-worldwide",
                  body=body, extra_css=TREASURY_CSS + MW_CSS, extra_js=MW_JS)


def build_money_worldwide_section(board, key):
    """One section's own full table, on its own page — the Money Worldwide
    counterpart to build_treasuries_category. `key` is one of
    MW_SECTION_ORDER. The board-wide methodology panel stays on the hub
    (see build_money_worldwide_hub's docstring); this page links back to it
    rather than repeating all five sections' sourcing notes here."""
    meta = MW_SECTIONS[key]
    fx, ms = board.get("fx"), board.get("money_supply")
    reserves_fx, gold = board.get("reserves_fx"), board.get("gold")
    debt_gdp = board.get("debt_gdp")

    if key == "exchange-rates":
        intro = (f'  <p class="mwsub">{len(fx["rates"])} currencies against the US '
                  f'dollar, {esc(fx.get("date") or "today")} — European Central Bank '
                  'reference rates, plus what each currency is worth in bitcoin, both '
                  'ways. Click any column to sort.</p>')
        bitcoin = board.get("bitcoin")
        btc_price = (bitcoin or {}).get("price_usd")
        table = _mw_fx_table(fx, _mw_load_currency_flags(), btc_price)
        if ms:
            table += "\n" + _mw_marketcap_table(ms, bitcoin, fx)
    elif key == "money-supply":
        ms_resolved, ms_total = _mw_ms_counts(ms or {})
        intro = (f'  <p class="mwsub">How much money actually exists, by aggregate — '
                  f'narrowest (M0-class) to broadest each economy publishes. '
                  f'{ms_resolved} of {ms_total} economies tracked here have a real, live figure '
                  f'today; the rest show "—" with their own source-note under the area name — '
                  f'a genuinely investigated economy with no working live source yet, not a '
                  f'guess or a silent drop. Click any column to sort.</p>')
        table = _mw_money_supply_table(ms)
    elif key == "reserves":
        intro = ('  <p class="mwsub">Foreign exchange + SDRs + IMF reserve position, by '
                  'economy — shown separately from gold (its own page) so a reserve '
                  'stockpile\'s hard-asset share never gets obscured by summing the two '
                  'together. Click any column to sort.</p>')
        table = _mw_reserves_fx_table(reserves_fx)
    elif key == "gold":
        intro = ('  <p class="mwsub">Official-sector gold reserves by country, priced at '
                  'today\'s live gold quote — shown separately from foreign-exchange '
                  'reserves (its own page). Click any column to sort.</p>')
        table = _mw_gold_table(gold)
    else:  # debt-gdp
        intro = (f'  <p class="mwsub">All {debt_gdp["n_countries_total"]} economies the IMF '
                  'covers, ranked by GDP — with each one\'s general government gross debt as '
                  'a share of its own GDP. Click any column to sort.</p>')
        table = _mw_debt_gdp_table(debt_gdp)

    desc = f"{meta['title']} — {meta['blurb']} Part of the Money Worldwide board."
    kicker = ('  <p class="trskicker"><a href="money-worldwide.html">'
              '<span class="mw-kicker-icon">💰</span> Money Worldwide</a></p>')
    body = f"""{kicker}
  <h1 class="btitle"><span class="mw-page-icon">{meta['icon']}</span> {esc(meta['title'])}</h1>
{intro}
  <p class="stamp">Updated {esc(board.get('generated', '—'))} · see <a
    href="money-worldwide.html#how-this-board-is-made">how this whole board is made →</a></p>
{table}
{_comment_box(meta["title"] + " — Money Worldwide", "%s%s" % (BASE_URL, meta["file"]))}
  <p class="backlink"><a href="money-worldwide.html">← All Money Worldwide sections</a></p>
"""
    return _shell(title=f"{meta['title']} — Money Worldwide — {SITE_NAME}",
                  desc=desc, url="%s%s" % (BASE_URL, meta["file"]), active="money-worldwide",
                  body=body, extra_css=TREASURY_CSS + MW_CSS, extra_js=MW_JS)


def build_sitemap(entries, tags):
    """A sitemap is not optional here — it IS the discovery plan.

    Nothing links to this publication from outside, so a crawler has no path in.
    robots.txt advertises this file. Tag pages appear only once they carry
    TAG_INDEX_MIN entries; submitting a page we have marked noindex would be
    asking Google to index something we told it not to.
    """
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    urls = [(BASE_URL, today), ("%sboard.html" % BASE_URL, today),
            ("%sbitcoin.html" % BASE_URL, today), ("%streasuries.html" % BASE_URL, today),
            ("%scrypto.html" % BASE_URL, today), ("%scrypto-screener.html" % BASE_URL, today),
            ("%smoney-worldwide.html" % BASE_URL, today),
            ("%sask.html" % BASE_URL, today)]
    urls += [("%s%s" % (BASE_URL, meta["file"]), today)
             for meta in TREASURY_CATEGORIES.values()]
    urls += [("%s%s" % (BASE_URL, meta["file"]), today)
             for meta in MW_SECTIONS.values()]
    # Everything listed so far bar the front page and ask.html is a live-data
    # board rebuilt every day — flagged daily in the sitemap hints.
    daily = {u for u, _ in urls[1:] if not u.endswith("ask.html")}
    for e in entries:
        urls.append(("%s%s" % (BASE_URL, e["file"]), e["date"].isoformat()))
    for tag, es in sorted(tags.items()):
        if len(es) >= TAG_INDEX_MIN:
            urls.append(("%stag-%s.html" % (BASE_URL, blogkit.tag_slug(tag)),
                         max(x["date"] for x in es).isoformat()))
    body = "\n".join(
        "  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n  </url>" % u
        for u in urls)
    return blogkit.add_sitemap_hints(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + body + "\n</urlset>\n", daily=daily)


def main():
    include_drafts = "--drafts" in sys.argv

    if not os.path.exists(SRC):
        sys.exit("no source/finance/asset_board.json — run tools/fetch_asset_board.py first")
    with open(SRC, encoding="utf-8") as fh:
        board = json.load(fh)
    if not (board.get("assets") or []):
        sys.exit("asset_board.json has no assets — refusing to build an empty board")

    # The Bitcoin board is optional by design. A missing or unreadable stats file
    # costs exactly one page and leaves the rest of the publication building —
    # the alternative, failing the whole build because mempool.space had a bad
    # night, would take the writing offline over a dashboard.
    stats = None
    if os.path.exists(BTC_SRC):
        try:
            with open(BTC_SRC, encoding="utf-8") as fh:
                stats = json.load(fh)
        except (ValueError, OSError) as exc:
            print("  ! bitcoin_stats.json unreadable (%s) — skipping the Bitcoin "
                  "board" % exc, file=sys.stderr)

    entries = load_entries(include_drafts=include_drafts)
    live = [e for e in entries if not e["draft"]]
    check_entries(entries)

    # The Treasuries board is optional by the same contract as the Bitcoin board:
    # missing or unreadable JSON costs exactly its own pages, never the rest of
    # the publication. Loaded before the front page so its card can appear there.
    treasuries = None
    if os.path.exists(TREASURIES_SRC):
        try:
            with open(TREASURIES_SRC, encoding="utf-8") as fh:
                treasuries = json.load(fh)
        except (ValueError, OSError) as exc:
            print("  ! treasuries.json unreadable (%s) — skipping the Treasuries "
                  "board" % exc, file=sys.stderr)

    # The Crypto Heat Map is optional by the same contract as the other boards.
    # Loaded before the front page so its card can appear there, same as Treasuries.
    crypto = None
    if os.path.exists(CRYPTO_SRC):
        try:
            with open(CRYPTO_SRC, encoding="utf-8") as fh:
                crypto = json.load(fh)
        except (ValueError, OSError) as exc:
            print("  ! crypto_heatmap.json unreadable (%s) — skipping the Crypto "
                  "Heat Map" % exc, file=sys.stderr)

    # The Money Worldwide board is optional by the same contract as the other
    # boards. Loaded before the front page so its card can appear there.
    money_worldwide = None
    if os.path.exists(MONEY_WORLDWIDE_SRC):
        try:
            with open(MONEY_WORLDWIDE_SRC, encoding="utf-8") as fh:
                money_worldwide = json.load(fh)
        except (ValueError, OSError) as exc:
            print("  ! money_worldwide.json unreadable (%s) — skipping the Money "
                  "Worldwide board" % exc, file=sys.stderr)

    tags = tag_index(live)
    os.makedirs(os.path.join(OUT, "img"), exist_ok=True)
    _render_default_card(os.path.join(OUT, "img", "og-default.png"))

    def write(name, text):
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
            fh.write(text)

    write("index.html", build_front(live, board, stats, treasuries, crypto, money_worldwide))
    write("ask.html", build_ask())
    write("thanks.html", build_thanks())
    write("board.html", build_board(board))

    # The CEBE board is optional by the same contract as the other boards:
    # missing/unreadable JSON costs exactly its own page. Loaded before the
    # treasuries hub so its card can appear there (build_treasuries_hub takes
    # it as an optional arg).
    cebe = None
    if os.path.exists(CEBE_SRC):
        try:
            with open(CEBE_SRC, encoding="utf-8") as fh:
                cebe = json.load(fh)
        except (ValueError, OSError) as exc:
            print("  ! cebe.json unreadable (%s) — skipping the CEBE board" % exc,
                  file=sys.stderr)

    if treasuries and treasuries.get("rows"):
        write("treasuries.html", build_treasuries_hub(treasuries, cebe))
        for category in TREASURY_CATEGORIES:
            write(TREASURY_CATEGORIES[category]["file"],
                  build_treasuries_category(treasuries, category))
    else:
        print("  ! no treasuries board — leaving the last Treasuries pages in place",
              file=sys.stderr)

    if cebe and cebe.get("rows"):
        write("cebe.html", build_cebe(cebe))
    else:
        print("  ! no CEBE board — leaving the last CEBE page in place", file=sys.stderr)

    if crypto and crypto.get("rows"):
        write("crypto.html", build_crypto_heatmap(crypto))
    else:
        print("  ! no crypto heat map — leaving the last Crypto Heat Map page in place",
              file=sys.stderr)

    # The Crypto Screener is optional by the same contract as every other board:
    # missing/unreadable JSON costs exactly its own page. Unlike the others it can
    # render meaningfully with an EMPTY `rows` list (every coin still mid-crawl on
    # a brand-new checkout) — that's a real, honest state (see _screener_unscored),
    # not a reason to skip the page, so this only checks the file loaded, not that
    # it already has scored rows.
    screener = None
    if os.path.exists(SCREENER_SRC):
        try:
            with open(SCREENER_SRC, encoding="utf-8") as fh:
                screener = json.load(fh)
        except (ValueError, OSError) as exc:
            print("  ! crypto_screener.json unreadable (%s) — skipping the Crypto "
                  "Screener" % exc, file=sys.stderr)
    if screener:
        write("crypto-screener.html", build_crypto_screener(screener))
    else:
        print("  ! no crypto screener — leaving the last Crypto Screener page in place",
              file=sys.stderr)

    btc_page = build_bitcoin_board(stats, board) if stats else None
    if btc_page:
        write("bitcoin.html", btc_page)
    else:
        print("  ! no live block height — leaving the last Bitcoin board in place",
              file=sys.stderr)

    # Bitcoin vs. Humanity is optional by the same contract as the Bitcoin
    # Board it shares bitcoin_stats.json with — missing/unreadable stats
    # costs exactly this one page.
    humanity_page = build_humanity_board(stats) if stats else None
    if humanity_page:
        write("humanity.html", humanity_page)
    else:
        print("  ! no live supply figure — leaving the last Bitcoin vs. "
              "Humanity board in place", file=sys.stderr)

    # Money Worldwide is optional by the same contract as every other board:
    # missing/unreadable JSON costs exactly its own pages (the hub, split
    # 2026-09-08 into a hub + one page per section — see MW_SECTIONS).
    if money_worldwide:
        write("money-worldwide.html", build_money_worldwide_hub(money_worldwide))
        _mw_need = {"exchange-rates": "fx", "money-supply": "money_supply",
                    "reserves": "reserves_fx", "gold": "gold", "debt-gdp": "debt_gdp"}
        for key in MW_SECTION_ORDER:
            if _mw_need.get(key) and not money_worldwide.get(_mw_need[key]):
                print("  ! money-worldwide '%s' has no data — leaving its last page "
                      "in place" % key, file=sys.stderr)
                continue
            write(MW_SECTIONS[key]["file"],
                  build_money_worldwide_section(money_worldwide, key))
    else:
        print("  ! no money-worldwide board — leaving the last Money Worldwide "
              "board in place", file=sys.stderr)

    for e in entries:
        # `live`, not `entries`: "Keep reading" may only advertise published
        # entries, never a draft (unlisted + noindexed by contract).
        page = build_entry_page(e, board, live)
        if page is None:
            print("  ! %s: no live block height in this run — leaving the "
                  "last successful build in place" % e["file"], file=sys.stderr)
            continue
        write(e["file"], page)
    for tag, es in tags.items():
        write("tag-%s.html" % blogkit.tag_slug(tag),
              build_tag_page(tag, es, len(es) >= TAG_INDEX_MIN))
    tl = build_tag_list(tags)
    if tl:
        write("tags.html", tl)
    write("feed.xml", blogkit.build_feed(live, site_name=SITE_NAME, site_url=SITE_URL,
                                         base=BASE, blurb=WRITING_BLURB))
    write("sitemap.xml", build_sitemap(live, tags))

    _prune_stale_tag_pages(tags)

    indexable = sum(1 for v in tags.values() if len(v) >= TAG_INDEX_MIN)
    print("built /finance/ — %d assets, Bitcoin #%s, data %s"
          % (len(board["assets"]), board.get("btc_rank"), board.get("generated")))
    print("  %d entr%s (%d live), %d tag page%s (%d indexable, %d held back at <%d entries)"
          % (len(entries), "y" if len(entries) == 1 else "ies", len(live),
             len(tags), "" if len(tags) == 1 else "s", indexable,
             len(tags) - indexable, TAG_INDEX_MIN))
    for e in entries:
        print("  %s  %-38s %s" % (e["date"], e["file"], "[DRAFT]" if e["draft"] else ""))
    return 0


def _prune_stale_tag_pages(tags):
    """Delete tag pages whose tag no longer appears on any entry.

    Without this, renaming a tag leaves the old page on disk forever — still
    reachable, still in search, listing entries that have moved on. Scoped hard
    to finance/tag-*.html so it can never reach another publication's output.
    """
    keep = {"tag-%s.html" % blogkit.tag_slug(t) for t in tags}
    for fn in os.listdir(OUT):
        if fn.startswith("tag-") and fn.endswith(".html") and fn not in keep:
            os.remove(os.path.join(OUT, fn))
            print("  (removed stale tag page: %s)" % fn)


def check_entries(entries):
    """Refuse to build on the SEO mistakes that are invisible once shipped.

    Deliberately a hard failure rather than a warning, for the same reason the
    travel builder does it: a warning printed during a build nobody reads is not
    a check. Scoped to what a build can actually judge.
    """
    problems = []
    seen = {}
    for e in entries:
        d = _entry_desc(e)
        if len(d) > META_DESC_MAX:
            problems.append("%s: description is %d chars (max %d) — it would be "
                            "truncated mid-sentence in search results"
                            % (e["slug"], len(d), META_DESC_MAX))
        if not e["tags"]:
            problems.append("%s: no tags" % e["slug"])
        if e["hero"] and not e["hero_alt"]:
            problems.append("%s: hero image has no hero_alt" % e["slug"])
        if d in seen:
            problems.append("%s: identical search description to %s" % (e["slug"], seen[d]))
        seen[d] = e["slug"]
        if blogkit.affiliate_note_missing(e["body"]):
            problems.append("%s: links to Amazon but never says 'affiliate' in its own "
                            "text — the travel blog's opening entry promised a paid link "
                            "would say so where it happens" % e["slug"])
    if problems:
        sys.exit("build refused:\n  " + "\n  ".join(problems))


if __name__ == "__main__":
    _rc = main()
    sys.exit(_rc)
