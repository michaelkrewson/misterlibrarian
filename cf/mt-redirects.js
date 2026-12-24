// Permanent (301) redirects for blogs that moved off mistertranslation.com to
// their own m8k.io subdomains (m8k umbrella, 2026-10-10). Bound only to the
// moved folders' routes (see mt-redirects.wrangler.jsonc), so every other path —
// the Bible project, Dear Mr. Librarian — never touches this Worker.
// To move another blog: add its prefix here AND its two routes in the config.
// Also: /bible.html → / (2026-10-10) — the Bible home became the site's front page.
// Micwyn launch (2026-10-14): Dear Mr. Librarian moved to Micwyn. Each answer 301s to
// its article (agorai-redirects.json, "ask"); the question form goes to Micwyn's front
// page (its ask box); every other /ask page goes to the Scripture square. Images, the
// stylesheet and the feed under /ask/ still pass through to GitHub Pages.
// Encyclopedia (2026-12-22, Michael): every English /ency/<slug>.html with a Micwyn entry 301s to that
// entry ("ency" map, written by tools/micwyn_entries/stubs.py). Spanish pages (.es.html), pictures and
// any slug not in the map pass through to GitHub Pages.
import MOVED_TO_AGORAI from "./agorai-redirects.json";

const AGORAI = "https://micwyn.com";
const ASK = MOVED_TO_AGORAI.ask || {};
const ENCY = MOVED_TO_AGORAI.ency || {};
// Dictionary (2026-12-24, Michael: a ten-word trial): the English dict/<slug>.html pages listed in the "dict" map
// 301 to their Micwyn entries. Every other dict page, and every .es.html, passes through.
const DICT = MOVED_TO_AGORAI.dict || {};
const MOVED = {
  "/finance": "https://ledger.m8k.io",
  "/notebook": "https://notebook.m8k.io",
  "/health": "https://regimen.m8k.io",
  "/west": "https://west.m8k.io",
  "/travel": "https://abroad.m8k.io",
};

export default {
  async fetch(request) {
    const url = new URL(request.url);
    if (url.pathname === "/ask.html" || url.pathname === "/ask" || url.pathname.startsWith("/ask/")) {
      const rest = url.pathname.slice(4);                       // "/enoch.html", "/", ""
      if (ASK[rest]) return Response.redirect(AGORAI + ASK[rest], 301);
      if (rest === "/ask.html") return Response.redirect(AGORAI + "/", 301);
      if (url.pathname === "/ask.html" || url.pathname === "/ask" || rest.endsWith("/") || rest.endsWith(".html")) {
        return Response.redirect(AGORAI + "/s/scripture", 301);
      }
      return fetch(request);                                    // images, style.css, feed.xml
    }
    if (url.pathname.startsWith("/ency/")) {
      const to = ENCY[url.pathname.slice(5)];                   // "/noah.html"
      if (to) return Response.redirect(AGORAI + to, 301);
      return fetch(request);
    }
    if (url.pathname.startsWith("/dict/")) {
      const to = DICT[url.pathname.slice(5)];                   // "/chesed.html"
      if (to) return Response.redirect(AGORAI + to, 301);
      return fetch(request);
    }
    if (url.pathname === "/bible.html") {
      return Response.redirect(url.origin + "/" + url.search, 301);
    }
    for (const [prefix, target] of Object.entries(MOVED)) {
      if (url.pathname === prefix || url.pathname.startsWith(prefix + "/")) {
        const rest = url.pathname.slice(prefix.length) || "/";
        return Response.redirect(target + rest + url.search, 301);
      }
    }
    return fetch(request);   // unreachable with the configured routes; pass through if ever hit
  },
};
