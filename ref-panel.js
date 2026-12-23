// ref-panel.js — Encyclopedia and Dictionary links open the full Micwyn entry in a new tab (2026-12-23, Michael's call).
//
// One entry per subject, written once on Micwyn. On an English chapter page, one click on an Encyclopedia or
// Dictionary link (encyclopedia.html#aaron, dictionary.html#brit, ency/<slug>.html, dict/<slug>.html) opens that
// entry's page on Micwyn in a NEW TAB; the chapter stays where the reader left it. There is no side panel any more
// (it replaced the 12-06 panel, the 12-13 short card and the 12-14 dictionary panel). Micwyn answers at
// /api/ref-entry (its "url"). A subject with no Micwyn entry (404), or Micwyn not answering, opens this site's own
// page (ency/<slug>.html, dict/<slug>.html) in the new tab instead. Never shorten this site's dictionary pages.
//
// The tab is opened at once, inside the click, because browsers block a tab opened after a network wait; its
// address is set when Micwyn answers. Ctrl/Cmd/Shift/middle clicks keep the browser's own behaviour (old link).
// English chapter pages only (build.py _refpanel_tag). Places go to the atlas as before (their links are atlas/<slug>.html).
(function () {
  "use strict";
  if ((document.documentElement.lang || "").toLowerCase().indexOf("es") === 0) return;
  var API = "https://micwyn.com/api/ref-entry";
  var LINK = /(?:^|\/)(encyclopedia|dictionary)\.html#([a-z0-9]+(?:-[a-z0-9]+)*)$|(?:^|\/)(ency|dict)\/([a-z0-9]+(?:-[a-z0-9]+)*)\.html$/;
  var cache = {};

  // Counts (GoatCounter events, the site's own counter): open (a click), to-micwyn (the entry opened on Micwyn),
  // to-own (no Micwyn entry: this site's page opened).
  function track(what, key) {
    try {
      if (window.goatcounter && window.goatcounter.count)
        window.goatcounter.count({ path: "refpanel/" + what + (key ? "/" + key : ""), title: "Ref panel " + what, event: true });
    } catch (e) {}
  }

  function entry(kind, slug) {
    var key = kind + ":" + slug;
    return cache[key] || (cache[key] = fetch(API + "?kind=" + kind + "&slug=" + encodeURIComponent(slug) + "&lang=en&v=2")
      .then(function (r) { return r.ok ? r.json() : null; })
      .catch(function () { return null; })
      .then(function (d) { if (!d || !d.url) delete cache[key]; return d; }));
  }

  function go(tab, url) {
    if (tab && !tab.closed) tab.location.href = url;
    else window.location.href = url;   // the browser refused the new tab: use this one
  }

  document.addEventListener("click", function (e) {
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var a = e.target.closest && e.target.closest("a[href]");
    if (!a) return;
    var m = (a.getAttribute("href") || "").match(LINK);
    if (!m) return;
    var kind = m[1] ? (m[1] === "encyclopedia" ? "ency" : "dict") : m[3];
    var slug = m[2] || m[4];
    var key = kind + "/" + slug;
    e.preventDefault();
    var own = new URL(kind + "/" + slug + ".html", location.href).href;
    var tab = window.open("", "_blank");
    if (tab) { try { tab.opener = null; } catch (x) {} }
    track("open", key);
    entry(kind, slug).then(function (d) {
      var url = d && d.url ? new URL(d.url, "https://micwyn.com/").href : "";
      if (url) { track("to-micwyn", key); go(tab, url); }
      else { track("to-own", key); go(tab, own); }
    });
  });
})();
