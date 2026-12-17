// ref-panel.js — encyclopedia and dictionary entries in a side panel (2026-12-06, Michael's call).
//
// One entry per subject, written once on Micwyn: on a chapter page, a click on an Encyclopedia or
// Dictionary link (encyclopedia.html#aaron, dictionary.html#brit) opens a panel from the right, so the
// reader keeps their place in the chapter. The panel is a SHORT CARD (2026-12-13, Michael's call): the
// entry's opening paragraph, its "At a glance" table if it has one, and a button to the full entry on
// Micwyn, where the reader has the Orb, highlight-and-ask and comments. Do not put the whole article
// back in the panel. Micwyn answers at /api/ref-entry; a subject with no Micwyn entry yet (404), or
// Micwyn not answering, shows this site's own short entry (ency/<slug>.html, dict/<slug>.html).
//
// DICTIONARY words are different (2026-12-14, Michael's call). This site's dictionary entry says why the chapters translate
// the word as they do; Micwyn's says what the word means. So the panel shows OURS whole, with a button to Micwyn's page.
// Never shorten or replace this site's dictionary pages. The short card above is for Encyclopedia subjects.
//
// English chapter pages only (build.py _refpanel_tag). Places go to the atlas as before (their links
// are atlas/<slug>.html, not caught here). Ctrl/Cmd/middle click, and the panel's own "Short entry"
// link, still open the old page.
(function () {
  "use strict";
  if ((document.documentElement.lang || "").toLowerCase().indexOf("es") === 0) return;
  var API = "https://micwyn.com/api/ref-entry";
  var LINK = /(?:^|\/)(encyclopedia|dictionary)\.html#([a-z0-9]+(?:-[a-z0-9]+)*)$|(?:^|\/)(ency|dict)\/([a-z0-9]+(?:-[a-z0-9]+)*)\.html$/;
  var cache = {};
  var panel, shade, bodyEl, titleEl, subEl, footEl, lastFocus, cur = "";

  // Counts (GoatCounter events, the site's own counter) so we can see whether the panel is used and whether readers
  // go on to Micwyn: open, shown (micwyn|own), to-micwyn (clicked through), short-entry.
  function track(what) {
    try {
      if (window.goatcounter && window.goatcounter.count)
        window.goatcounter.count({ path: "refpanel/" + what + (cur ? "/" + cur : ""), title: "Ref panel " + what, event: true });
    } catch (e) {}
  }

  function css() {
    var s = document.createElement("style");
    s.textContent =
      ".rp-shade{position:fixed;inset:0;background:rgba(0,0,0,.45);opacity:0;transition:opacity .2s;z-index:9998}" +
      ".rp-shade.on{opacity:1}" +
      ".rp{position:fixed;top:0;right:0;bottom:0;width:min(520px,94vw);background:var(--bg1,#0a0f1a);color:var(--text,#e2e8f0);" +
      "border-left:1px solid var(--border,rgba(255,255,255,.08));box-shadow:-12px 0 32px rgba(0,0,0,.4);transform:translateX(102%);" +
      "transition:transform .22s ease;z-index:9999;display:flex;flex-direction:column}" +
      ".rp.on{transform:none}" +
      ".rp-head{padding:16px 18px 10px;border-bottom:1px solid var(--border,rgba(255,255,255,.08));display:flex;gap:10px;align-items:flex-start}" +
      ".rp-head h2{margin:0;font-size:22px;line-height:1.2;text-transform:none;letter-spacing:normal;color:var(--text,#e2e8f0)}" +
      ".rp-sub{margin:4px 0 0;color:var(--muted,#94a3b8);font-size:14px}" +
      ".rp-x{margin-left:auto;background:none;border:1px solid var(--border,rgba(255,255,255,.15));color:inherit;border-radius:8px;" +
      "font-size:18px;line-height:1;padding:6px 10px;cursor:pointer}" +
      ".rp-body{overflow-y:auto;padding:4px 18px 18px;font-size:16px;line-height:1.6;flex:1}" +
      ".rp-body h2,.rp-body h3,.rp-body h4{font-size:18px;margin:22px 0 6px;text-transform:none;letter-spacing:normal}" +
      ".rp-body img{display:block;max-width:100%;max-height:340px;width:auto;height:auto;margin:0 auto;border-radius:6px}" +
      ".rp-body table{border-collapse:collapse;width:100%;font-size:14px;margin:10px 0}" +
      ".rp-body td,.rp-body th{border:1px solid var(--border,rgba(255,255,255,.12));padding:6px 8px;text-align:left;vertical-align:top}" +
      ".rp-body a{color:var(--b,#22d3ee)}.rp-body sup a{text-decoration:none}" +
      ".rp-body ol li,.rp-body ul li{margin:4px 0}" +
      ".rp-foot{padding:10px 18px;border-top:1px solid var(--border,rgba(255,255,255,.08));font-size:14px;display:flex;gap:16px;flex-wrap:wrap}" +
      ".rp-foot a{color:var(--gold,#e8c968)}" +
      ".rp-more{margin:20px 0 6px}.rp-body a.rp-go{display:inline-block;padding:11px 16px;border-radius:8px;" +
      "background:var(--b,#22d3ee);color:var(--bg1,#0a0f1a);font-weight:700;text-decoration:none}" +
      ".rp-note{margin:0;font-size:13px;color:var(--muted,#94a3b8)}" +
      ".rp-wait{color:var(--muted,#94a3b8);padding:20px 0}" +
      "@media (prefers-reduced-motion:reduce){.rp,.rp-shade{transition:none}}";
    document.head.appendChild(s);
  }

  function build() {
    css();
    shade = document.createElement("div");
    shade.className = "rp-shade";
    shade.hidden = true;
    shade.addEventListener("click", close);
    panel = document.createElement("aside");
    panel.className = "rp";
    panel.setAttribute("role", "dialog");
    panel.setAttribute("aria-modal", "true");
    panel.setAttribute("aria-labelledby", "rp-title");
    panel.hidden = true;
    panel.innerHTML = '<div class="rp-head"><div><h2 id="rp-title"></h2><p class="rp-sub"></p></div>' +
      '<button type="button" class="rp-x" aria-label="Close">✕</button></div><div class="rp-body"></div><div class="rp-foot"></div>';
    titleEl = panel.querySelector("#rp-title");
    subEl = panel.querySelector(".rp-sub");
    bodyEl = panel.querySelector(".rp-body");
    footEl = panel.querySelector(".rp-foot");
    panel.querySelector(".rp-x").addEventListener("click", close);
    document.body.appendChild(shade);
    document.body.appendChild(panel);
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !panel.hidden) close(); });
  }

  function open() {
    lastFocus = document.activeElement;
    shade.hidden = false;
    panel.hidden = false;
    requestAnimationFrame(function () { shade.classList.add("on"); panel.classList.add("on"); });
    document.documentElement.style.overflow = "hidden";
    panel.querySelector(".rp-x").focus();
  }

  function close() {
    shade.classList.remove("on");
    panel.classList.remove("on");
    document.documentElement.style.overflow = "";
    setTimeout(function () { shade.hidden = true; panel.hidden = true; }, 230);
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  // Micwyn's HTML is Micwyn's own rendering of its entry, but it still goes through a strict pass
  // before it lands on this page: no scripts, frames, forms or inline handlers, and outside links open apart.
  function clean(html) {
    var doc = new DOMParser().parseFromString("<div>" + html + "</div>", "text/html");
    var root = doc.body.firstChild;
    root.querySelectorAll("script,style,iframe,object,embed,form,input,button,link,meta").forEach(function (n) { n.remove(); });
    // A table written with an empty header row ("| | |") shows a blank band: drop it.
    root.querySelectorAll("thead").forEach(function (n) { if (!n.textContent.trim()) n.remove(); });
    root.querySelectorAll("*").forEach(function (n) {
      for (var i = n.attributes.length - 1; i >= 0; i--) {
        var a = n.attributes[i].name.toLowerCase();
        if (a.indexOf("on") === 0 || a === "style" || a === "srcset") n.removeAttribute(n.attributes[i].name);
        else if ((a === "href" || a === "src") && /^\s*javascript:/i.test(n.getAttribute(a))) n.removeAttribute(n.attributes[i].name);
      }
      if (n.tagName === "A") {
        var h = n.getAttribute("href") || "";
        if (/^https?:/i.test(h) && h.indexOf(location.origin) !== 0) { n.setAttribute("target", "_blank"); n.setAttribute("rel", "noopener"); }
      }
    });
    return root;
  }

  // The short card: the opening paragraph (never a picture credit) and the "At a glance" table. Source
  // numbers come off, since the Sources list they point to is in the full entry.
  function shortCard(root) {
    var kids = Array.prototype.slice.call(root.children), keep = [], glance = false;
    kids.some(function (n) {
      var t = n.textContent.trim();
      if (n.tagName !== "P" || !t || n.querySelector("img") || /^via /i.test(t)) return false;
      keep.push(n);
      return true;
    });
    kids.some(function (n) {
      if (/^H[1-6]$/.test(n.tagName)) {
        if (glance) return true;
        glance = /^at a glance/i.test(n.textContent.trim());
        return false;
      }
      if (!glance || !(n.tagName === "TABLE" || n.querySelector("table"))) return false;
      keep.push(n);
      return true;
    });
    keep.forEach(function (el) {
      var walk = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), t;
      while ((t = walk.nextNode())) t.nodeValue = t.nodeValue.replace(/\[\d+\]/g, "").replace("listed at the end of this entry", "listed in the full entry");
      el.querySelectorAll("sup,a").forEach(function (n) { if (!n.textContent.trim() && !n.querySelector("img")) n.remove(); });
    });
    return keep;
  }

  function foot(links) {
    footEl.innerHTML = "";
    links.forEach(function (l) {
      var a = document.createElement("a");
      a.href = l[1]; a.textContent = l[0];
      if (l[2]) { a.target = "_blank"; a.rel = "noopener"; }
      if (l[3]) a.addEventListener("click", function () { track(l[3]); });
      footEl.appendChild(a);
    });
  }

  function showMicwyn(d, shortHref) {
    titleEl.textContent = d.title;
    subEl.textContent = d.subtitle || "";
    bodyEl.innerHTML = "";
    shortCard(clean(d.html)).forEach(function (n) { bodyEl.appendChild(n); });
    var more = document.createElement("p");
    more.className = "rp-more";
    more.innerHTML = '<a class="rp-go" target="_blank" rel="noopener">Read the full entry, ask or comment ↗</a>';
    var go = more.firstChild;
    go.href = d.url;
    go.addEventListener("click", function () { track("to-micwyn-card"); });
    bodyEl.appendChild(more);
    var note = document.createElement("p");
    note.className = "rp-note";
    note.textContent = "Opens on Micwyn in a new tab. This chapter stays open here.";
    bodyEl.appendChild(note);
    bodyEl.scrollTop = 0;
    foot([["Short entry on this site", shortHref, false, "short-entry"]]);
  }

  // Fallback: this site's own short entry, from its page.
  function showOwn(kind, slug, shortHref, name, fullHref, ifMissing) {
    var page = (kind === "ency" ? "ency/" : "dict/") + slug + ".html";
    return fetch(page).then(function (r) { if (!r.ok) throw 0; return r.text(); }).then(function (txt) {
      var doc = new DOMParser().parseFromString(txt, "text/html");
      var card = doc.querySelector(kind === "ency" ? ".eentry" : ".dentry");
      if (!card) throw 0;
      var head = card.querySelector(".ehead,.dhead");
      // A dictionary head holds the term, the Hebrew and the transliteration: English leads, Hebrew sits beneath.
      // Only for a word with a Micwyn entry (fullHref): other heads (Greek above all) keep their whole heading.
      var term = fullHref && head && head.querySelector(".dterm"), heb = fullHref && head && head.querySelector(".dheb");
      titleEl.textContent = term ? term.textContent.trim() : head ? head.textContent.trim() : name;
      if (head) head.remove();
      subEl.textContent = (kind === "ency" ? "Encyclopedia" : "Dictionary") + (heb ? " · " + heb.textContent.trim() : "");
      bodyEl.innerHTML = "";
      // Links inside the entry are relative to ency/ or dict/; point them at the right page from here.
      card.querySelectorAll("a[href]").forEach(function (a) {
        var h = a.getAttribute("href");
        if (h && !/^(https?:|#|\/|mailto:)/.test(h)) a.setAttribute("href", new URL(h, new URL(page, location.href)).href);
      });
      var root = clean(card.innerHTML);
      while (root.firstChild) bodyEl.appendChild(root.firstChild);
      var links = [["Open the entry's page", shortHref]];
      if (fullHref) {
        var more = document.createElement("p");
        more.className = "rp-more";
        more.innerHTML = '<a class="rp-go" target="_blank" rel="noopener">Read the full dictionary entry on Micwyn ↗</a>';
        more.firstChild.href = fullHref;
        more.firstChild.addEventListener("click", function () { track("to-micwyn-own"); });
        bodyEl.appendChild(more);
        links.unshift(["Full entry on Micwyn ↗", fullHref, true, "to-micwyn-own"]);   // the foot stays in view over a long entry
      }
      bodyEl.scrollTop = 0;
      foot(links);
    }).catch(function () { if (ifMissing) ifMissing(); else location.href = shortHref; });
  }

  function load(kind, slug, shortHref, name) {
    titleEl.textContent = name;
    subEl.textContent = "";
    bodyEl.innerHTML = '<p class="rp-wait">Loading…</p>';
    foot([]);
    open();
    cur = kind + "/" + slug;
    track("open");
    var key = kind + ":" + slug;
    var got = cache[key] || (cache[key] = fetch(API + "?kind=" + kind + "&slug=" + encodeURIComponent(slug) + "&lang=en&v=2")
      .then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; }));
    got.then(function (d) {
      if (d && d.html && kind === "dict") { track("shown-own-first"); showOwn(kind, slug, shortHref, name, d.url, function () { showMicwyn(d, shortHref); }); }
      else if (d && d.html) { track("shown-micwyn"); showMicwyn(d, shortHref); }
      else { track("shown-own"); delete cache[key]; showOwn(kind, slug, shortHref, name); }
    });
  }

  document.addEventListener("click", function (e) {
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var a = e.target.closest && e.target.closest("a[href]");
    if (!a || (panel && panel.contains(a))) return;
    var m = (a.getAttribute("href") || "").match(LINK);
    if (!m) return;
    var kind = m[1] ? (m[1] === "encyclopedia" ? "ency" : "dict") : m[3];
    var slug = m[2] || m[4];
    e.preventDefault();
    if (!panel) build();
    load(kind, slug, a.href, (a.textContent || slug).trim());
  });
})();
