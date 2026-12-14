#!/usr/bin/env python3
"""Cache company logos into finance/img/ so the board makes no third-party requests.

    python3 tools/finance_logos.py           # fetch anything missing
    python3 tools/finance_logos.py --force   # re-fetch everything

The About page promises "no tracking beyond an anonymous, cookie-less page counter."
An <img> pointing at Google's favicon service would quietly break that on every page
load — it hands a third party the reader's IP and referrer for free. So the logos are
fetched ONCE, here, and committed; the rendered page only ever loads from our own
origin.

Fetching from Google's s2 service is fine — that request is made by this script, on a
developer's machine or a CI runner, not by a reader. Using a company's mark to
identify that company in a comparative ranking is ordinary nominative use, the same
thing every market-cap site does.

Anything that fails to download is simply absent, and build_finance.py falls back to a
coloured monogram. The board never depends on a logo existing.

The Crypto Heat Map's logos (`fetch_crypto_logos()` below) are a different case worth
calling out: a coin has no "domain" to run through a favicon service, but CoinGecko's own
`/coins/markets` response already carries a direct CDN URL to that coin's real logo
(`tools/fetch_crypto_heatmap.py` persists it as each row's `image` field) — so those are
fetched straight from that URL instead of guessed at, no favicon fallback needed.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOARD = os.path.join(ROOT, "source", "finance", "asset_board.json")
TREASURIES_SEED = os.path.join(ROOT, "source", "finance", "treasuries_seed.json")
CEBE_SEED = os.path.join(ROOT, "source", "finance", "cebe_seed.json")
CRYPTO_BOARD = os.path.join(ROOT, "source", "finance", "crypto_heatmap.json")
# The Crypto Screener's 32 coins (2026-12-13): several (PEPE, BONK, Lido, Tezos…) have
# fallen out of the heat map's top 100, so their logos were never fetched and Micwyn's
# /crypto/screener showed broken images. Same rows, same `id` + `image` fields.
CRYPTO_SCREENER = os.path.join(ROOT, "source", "finance", "crypto_screener.json")
IMGDIR = os.path.join(ROOT, "finance", "img")

# Two sources, tried in order. Neither covers everything: Google 404s on
# berkshirehathaway.com, and returns a generic placeholder for tsmc.com and visa.com
# that DuckDuckGo serves properly. Whatever both miss falls through to a monogram.
#
# ⚠️ The two return DIFFERENT formats despite both URLs ending in an image
# extension: Google's s2 service answers with a real PNG, DuckDuckGo's icon
# service answers with an actual .ico. (Paid for 2026-09-06 — this saved
# every DDG-sourced file as `<slug>.png` regardless, so tsmc.png and visa.png
# have been mislabeled .ico files since the day they were fetched; a browser
# asked to decode PNG bytes that are actually ICO renders nothing.) The
# extension here MUST match what the source actually returns — `ext` is
# the file this logo is saved and served as, not just a URL-matching detail.
SOURCES = [
    ("google", "https://www.google.com/s2/favicons?domain={domain}&sz=128", "png"),
    ("ddg",    "https://icons.duckduckgo.com/ip3/{domain}.ico", "ico"),
]
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 " \
     "(KHTML, like Gecko) Chrome/122.0 Safari/537.36"

# A favicon service answers *something* for a domain it cannot resolve — usually a
# tiny generic globe, and DuckDuckGo serves one with a 404 status. Anything under
# this is treated as a miss so we fall back to a monogram rather than shipping a
# row of identical grey globes.
MIN_BYTES = 400


def slug(domain):
    """apple.com -> apple. Must match _logo_slug() in build_finance.py."""
    return domain.split(".")[0].lower()


def _try(url):
    """Raw bytes from one source, or None. Never raises."""
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            blob = resp.read()
    except Exception:
        return None
    return blob if len(blob) >= MIN_BYTES else None


def fetch(domain, imgdir, force=False):
    """Fetch one domain's logo into imgdir, under whichever extension the
    source that actually answered uses. Checks/cleans BOTH extensions so a
    domain that used to resolve via one source and now resolves via the
    other never leaves a stale file of the wrong format sitting alongside
    the fresh one."""
    base = slug(domain)
    paths = {ext: os.path.join(imgdir, f"{base}.{ext}") for _, _, ext in SOURCES}
    if not force:
        for ext, path in paths.items():
            if os.path.exists(path):
                return "kept"
    for label, tmpl, ext in SOURCES:
        blob = _try(tmpl.format(domain=domain))
        if blob:
            dest = paths[ext]
            tmp = dest + ".tmp"
            with open(tmp, "wb") as fh:
                fh.write(blob)
            os.replace(tmp, dest)
            for other_ext, other_path in paths.items():
                if other_ext != ext and os.path.exists(other_path):
                    os.remove(other_path)
            return f"{len(blob)//1024 or 1} KB ({label})"
    print(f"  ! {domain}: no source had it — monogram fallback", file=sys.stderr)
    return "monogram"


# A coin ID (CoinGecko's own slug, e.g. "bitcoin", "usd-coin") is already a stable,
# collision-free key — no domain-derived slugging needed the way company logos require.
# "crypto-" prefixed so a coin can never collide with a company's own bare-domain slug
# (e.g. a hypothetical "tron.com" logo landing on the same file as the TRON coin's).
CRYPTO_LOGO_EXTS = ("png", "jpg", "jpeg", "webp")


def crypto_slug(coin_id):
    """Must match _crypto_logo_slug() in build_finance.py."""
    return f"crypto-{coin_id}"


def fetch_crypto_logo(coin_id, url, imgdir, force=False):
    """Fetch one coin's own CoinGecko-hosted logo, straight from the URL the
    /coins/markets response gave it — no favicon guessing, no fallback source.
    Missing/broken is simply absent; build_finance.py's monogram covers it."""
    base = crypto_slug(coin_id)
    # The URL's own extension (query string stripped) is what CoinGecko actually
    # serves — trust it rather than assuming .png, so a .jpg coin logo isn't
    # saved under the wrong extension and left undecodable by the browser.
    path = urllib.parse.urlparse(url).path
    ext = (os.path.splitext(path)[1].lstrip(".") or "png").lower()
    if ext not in CRYPTO_LOGO_EXTS:
        ext = "png"
    dest = os.path.join(imgdir, f"{base}.{ext}")
    if not force:
        for other_ext in CRYPTO_LOGO_EXTS:
            if os.path.exists(os.path.join(imgdir, f"{base}.{other_ext}")):
                return "kept"
    blob = _try(url)
    if not blob:
        print(f"  ! {coin_id}: logo fetch failed — monogram fallback", file=sys.stderr)
        return "monogram"
    tmp = dest + ".tmp"
    with open(tmp, "wb") as fh:
        fh.write(blob)
    os.replace(tmp, dest)
    for other_ext in CRYPTO_LOGO_EXTS:
        other_path = os.path.join(imgdir, f"{base}.{other_ext}")
        if other_ext != ext and os.path.exists(other_path):
            os.remove(other_path)
    return f"{len(blob)//1024 or 1} KB"


def fetch_crypto_logos(imgdir, force=False):
    """Fetch every Crypto Heat Map and Crypto Screener coin's logo that's missing. Absent entirely
    (an older checkout, or the Crypto board not built yet) is fine — same
    "source file, no prior fetch needed" contract as the Treasuries/CEBE seeds."""
    rows, seen = [], set()
    for path in (CRYPTO_BOARD, CRYPTO_SCREENER):
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as fh:
            crypto = json.load(fh)
        for r in crypto.get("rows", []):
            if r.get("id") and r.get("image") and r["id"] not in seen:
                seen.add(r["id"])
                rows.append(r)
    if not rows:
        return 0
    print(f"{len(rows)} crypto logo(s) -> finance/img/")
    for r in rows:
        print(f"  {crypto_slug(r['id']):<24} "
              f"{fetch_crypto_logo(r['id'], r['image'], imgdir, force)}")
    return len(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--force", action="store_true", help="re-fetch logos already present")
    args = ap.parse_args()

    if not os.path.exists(BOARD):
        sys.exit("no source/finance/asset_board.json — run tools/fetch_asset_board.py first")

    with open(BOARD, encoding="utf-8") as fh:
        board = json.load(fh)
    domains = {a["domain"] for a in board.get("assets", []) if a.get("domain")}

    # The Treasuries board's own entities (companies, ETF issuers, DeFi
    # protocols) — a SOURCE file, not a computed one, so this needs no prior
    # fetch step to have run. Missing entirely is fine (an older checkout, or
    # the Treasuries board not built yet): this tool just fetches fewer logos.
    if os.path.exists(TREASURIES_SEED):
        with open(TREASURIES_SEED, encoding="utf-8") as fh:
            seed = json.load(fh)
        domains |= {e["domain"] for e in seed.get("entities", []) if e.get("domain")}

    # The CEBE board's own curated companies (2026-09-06) — same "source file,
    # no prior fetch needed" contract as the Treasuries seed above.
    if os.path.exists(CEBE_SEED):
        with open(CEBE_SEED, encoding="utf-8") as fh:
            cebe_seed = json.load(fh)
        domains |= {c["domain"] for c in cebe_seed.get("companies", []) if c.get("domain")}

    os.makedirs(IMGDIR, exist_ok=True)
    domains = sorted(domains)
    print(f"{len(domains)} logo(s) -> finance/img/")
    for d in domains:
        print(f"  {slug(d):<20} {fetch(d, IMGDIR, args.force)}")

    # Its own pass, after the domain-favicon ones above: a coin has no domain to
    # look up, it's fetched straight from CoinGecko's own CDN URL instead — see
    # fetch_crypto_logos()'s own note on why that needs a different code path.
    fetch_crypto_logos(IMGDIR, args.force)
    return 0


if __name__ == "__main__":
    sys.exit(main())
