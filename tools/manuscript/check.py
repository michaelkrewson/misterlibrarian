#!/usr/bin/env python3
"""Check the scroll view in a phone-sized browser, for the chapters named:

    python3 tools/manuscript/check.py 41 53 [--shots DIR] [--base https://mistertranslation.com]

Without --base it serves this checkout on a private local port. For every page it asks the viewer which
verse lines no longer match the data, taps a Hebrew and a translated word in every verse, opens every
verse's panel and waits for its pictures. It fails on any mismatch, dead tap or script error.

It never makes a sound: this Mac is in use. Playing and speaking are switched off in the page before any
of its scripts run, audio files are blocked, and a recording is only checked to answer 200. Keep it so
in any new script that opens these pages (--mute-audio alone was not trusted).
"""
import argparse, functools, http.server, os, re, sys, threading
from playwright.sync_api import sync_playwright
from common import greek, page as page_name

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


# Run in every page before its own scripts: nothing can play or speak.
SILENCE = """
HTMLMediaElement.prototype.play = function () { this.muted = true; this.volume = 0; return Promise.resolve(); };
if (window.speechSynthesis) { SpeechSynthesis.prototype.speak = function () {}; SpeechSynthesis.prototype.resume = function () {}; }
"""


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def interact(page, name, ch, cls):
    """The reader's own tools beside the viewer: highlighting, discuss mode, Listen."""
    bad, done = [], []
    wait = page.wait_for_timeout
    esc = lambda: (page.evaluate("document.querySelector('.ms-x')?.click()"), page.keyboard.press("Escape"), wait(150))
    opened = lambda: page.locator(".ms-panel .ms-word").count()
    vid, second = page.eval_on_selector_all("article.chapter .vrs[id]", "x => x.slice(0, 2).map(e => e.id)")
    orig = ".grk" if greek(ch) else ".heb"
    # where the middle of the n-th word of a verse line is on screen
    at = """([id, cls, n]) => { const e = document.querySelector('#' + id + ' ' + cls); e.scrollIntoView({block: 'center', behavior: 'instant'});
        const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); let t, i = 0;
        while ((t = w.nextNode())) { if (t.parentNode.closest('a, .notelink')) continue;
          for (const m of t.data.matchAll(/[^\\s\\-־.,;:!?«»“”‘’(){}]{3,}/g)) { if (i++ < n) continue;
            const r = document.createRange(); r.setStart(t, m.index); r.setEnd(t, m.index + m[0].length); window.__r = r;
            const b = r.getClientRects()[0]; return [b.x + b.width / 2, b.y + b.height / 2]; } } return null; }"""
    esc()
    for sel in (orig, cls):
        page.evaluate(at, [vid, sel, 1])
        page.evaluate("() => { const s = getSelection(); s.removeAllRanges(); s.addRange(window.__r); }")
        try:
            page.wait_for_selector(".v-pop .v-sw", timeout=3000)
        except Exception:
            page.evaluate("getSelection().removeAllRanges()")
            continue        # this page has no highlighter
        page.locator(".v-pop .v-sw").first.click()
        page.evaluate("getSelection().removeAllRanges()")
        esc()
        if not page.locator(f"#{vid} {sel} mark.v-w").count():
            bad.append(f"{name}: highlight on {sel} did not stick")
            continue
        done.append("highlight " + sel)
        page.touchscreen.tap(*page.evaluate(at, [vid, sel, 1]))
        wait(300)
        if opened():
            bad.append(f"{name}: tapping a highlighted {sel} word opened the scroll panel")
        esc()
        page.touchscreen.tap(*page.evaluate(at, [vid, sel, 3]))
        wait(300)
        if not opened() or not page.evaluate("CSS.highlights.has('ms-tap')"):
            bad.append(f"{name}: after highlighting, another {sel} word no longer opens and lights")
        esc()
    bad += [f"{name}: misfit after highlighting {m}" for m in page.evaluate("msMisfits()")]
    if page.locator('script[src^="agorai-verses"]').count():
        page.evaluate("id => document.dispatchEvent(new CustomEvent('ml:discuss', {detail: {verseId: id}}))", vid)
        wait(300)
        if not page.evaluate("document.documentElement.classList.contains('agv-on')"):
            bad.append(f"{name}: discuss mode did not start")
        else:
            page.touchscreen.tap(*page.evaluate(at, [second, cls, 1]))
            wait(300)
            if opened():
                bad.append(f"{name}: in discuss mode a tap opened the scroll panel")
            done.append("discuss")
            page.locator(".agv-x").click()
            wait(150)
    if page.locator("#audiotgl").count():
        page.evaluate("document.querySelector('.ms-x')?.click()")
        page.locator(f"#{vid} .ms-open-btn").evaluate("b => b.click()")
        page.locator("#audiotgl").evaluate("b => b.click()")
        try:
            page.wait_for_selector(".audiobar", timeout=5000)
            done.append("listen")
        except Exception:
            bad.append(f"{name}: Listen started nothing with the panel open")
        if page.locator(".audio-el").count():
            el = page.evaluate("(() => { const a = document.querySelector('.audio-el'); return {src: a.src, paused: a.paused}; })()")
            status = page.context.request.head(el["src"]).status     # not routed, so not blocked
            if status == 200:
                done.append("recording answers 200")
            else:
                bad.append(f"{name}: the recording answered {status}")
            if not el["paused"]:
                bad.append(f"{name}: the checker's silencing failed, a recording is playing")
            if not page.locator(".ms-panel .ms-photo svg").count():
                bad.append(f"{name}: the panel closed when Listen started")
    print(name, "reader tools:", done or "none on this page")
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chapters", nargs="+")
    ap.add_argument("--shots")
    ap.add_argument("--base")
    a = ap.parse_args()
    server, base = None, a.base
    if not base:
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=ROOT))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{server.server_port}"
    bad = []
    with sync_playwright() as p:
        exe = os.environ.get("CHROME")     # when Playwright's own browser download is out of step
        browser = p.chromium.launch(executable_path=exe or None, args=["--mute-audio"])
        ctx = browser.new_context(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True)
        if server:   # local run: nothing leaves this machine
            ctx.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) else r.abort())
        ctx.add_init_script(SILENCE)
        ctx.route(re.compile(r"\.(mp3|m4a|ogg|wav)(\?|$)"), lambda r: r.abort())
        for ch in a.chapters:
            for suffix in ("", ".es", ".fr"):
                name = f"{page_name(ch)}{suffix}.html"
                page = ctx.new_page()
                errors = []
                page.on("pageerror", lambda e: errors.append(str(e)))
                page.goto(f"{base}/{name}", wait_until="load")
                page.wait_for_function("window.msMisfits", timeout=20000)
                page.evaluate("document.fonts.ready.then(() => 1)")   # a late web font moves the words
                bad += [f"{name}: misfit {m}" for m in page.evaluate("msMisfits()")]
                pre = f"v{ch}-" if ch.isdigit() else "v"     # John 3 onward: v3-1
                ids = page.eval_on_selector_all(f'article.chapter .vrs[id^="{pre}"]', "x => x.map(e => e.id)")
                cls = {"": ".eng", ".es": ".esp", ".fr": ".fra"}[suffix]
                for vid in ids:
                    for sel in (".grk" if greek(ch) else ".heb", cls):
                        page.evaluate("document.querySelector('.ms-x')?.click()")
                        line = page.locator(f"#{vid} {sel}")
                        line.evaluate("e => e.scrollIntoView({block: 'center', behavior: 'instant'})")
                        # the middle of the line's first plain word
                        xy = line.evaluate("""e => { const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); let n;
                          while ((n = w.nextNode())) { if (n.parentNode.closest('a, mark, .notelink')) continue;
                            const m = /[^\\s\\-־.,;:!?«»“”‘’(){}']{3,}/.exec(n.data); if (!m) continue;
                            const r = document.createRange(); r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length);
                            const b = r.getClientRects()[0]; return [b.x + b.width / 2, b.y + b.height / 2]; } return null; }""")
                        if not xy:
                            continue
                        page.touchscreen.tap(*xy)
                        if not page.locator(".ms-panel .ms-word").count():
                            bad.append(f"{name}: tap on {vid} {sel} opened nothing")
                        elif not page.evaluate("CSS.highlights.has('ms-tap')"):
                            bad.append(f"{name}: tap on {vid} {sel} lit nothing")
                    page.evaluate("document.querySelector('.ms-x')?.click()")
                    page.locator(f"#{vid} .ms-open-btn").evaluate("b => b.click()")
                    info = page.evaluate("""() => ({ cards: document.querySelectorAll('.ms-diff').length,
                        photos: document.querySelectorAll('.ms-photo svg').length,
                        wide: document.querySelector('.ms-panel').scrollWidth - document.querySelector('.ms-panel').clientWidth })""")
                    if not info["photos"] or info["wide"] > 1:
                        bad.append(f"{name}: panel {vid} {info}")
                bad += interact(page, name, ch, cls)
                page.evaluate("document.querySelector('.ms-x')?.click()")
                extra = page.evaluate("""() => ({ audio: !!document.querySelector('[data-audio]'),
                    listen: [...document.querySelectorAll('button')].some(b => /listen|escuchar|écouter/i.test(b.textContent + b.getAttribute('aria-label'))),
                    discuss: !!document.querySelector('script[src^="agorai-verses"]') })""")
                print(name, len(ids), "verses", extra, "errors:", errors or "none")
                bad += [f"{name}: {e}" for e in errors]
                if a.shots:
                    for vid in a.__dict__.get("shot", []) or ids[:1] + ids[11:12]:
                        page.evaluate("document.querySelector('.ms-x')?.click()")
                        page.locator(f"#{vid} .ms-open-btn").evaluate("b => b.click()")
                        page.wait_for_timeout(900)
                        page.screenshot(path=os.path.join(a.shots, f"{name[:-5]}-{vid}.png"))
                page.close()
        browser.close()
    if server:
        server.shutdown()
    print("\n".join(bad) or "all checks passed")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
