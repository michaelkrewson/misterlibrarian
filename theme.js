// The theme picker (Michael, 2026-12-24): Classic (the site's own look, and the default), Light and Dark
// (Micwyn's colors, in themes.css). The choice is kept on this device. A line in every page's <head>
// (build.py THEME_HEAD) puts it on before anything is drawn; this file draws the picker and changes it.
(function () {
  "use strict";
  var root = document.documentElement, KEY = "mt-theme";
  var es = (root.lang || "").slice(0, 2) === "es";
  var L = es ? { label: "Tema", classic: "Clásico", light: "Claro", dark: "Oscuro" }
             : { label: "Theme", classic: "Classic", light: "Light", dark: "Dark" };
  var BAR = { classic: "#060b14", light: "#fbf7f3", dark: "#150d26" };
  var NAMES = ["classic", "light", "dark"];
  var now = function () { return root.getAttribute("data-mt") || "classic"; };
  var draw = function () {
    var t = now();
    document.querySelectorAll("[data-mt-pick]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-mt-pick") === t)); });
    document.querySelectorAll("[data-mt-name]").forEach(function (s) { s.textContent = L[t]; });
    var m = document.querySelector('meta[name="theme-color"]');
    if (m) m.setAttribute("content", BAR[t]);
  };
  var put = function (t) {
    if (t === "classic") root.removeAttribute("data-mt"); else root.setAttribute("data-mt", t);
    draw();
  };
  var set = function (t) {
    if (NAMES.indexOf(t) < 0) t = "classic";
    if (t === "classic" || document.querySelector('link[href="/themes.css"]')) { put(t); return; }
    var l = document.createElement("link");
    l.rel = "stylesheet"; l.href = "/themes.css";
    l.onload = function () { put(t); };
    l.onerror = function () { l.remove(); };   // offline and never loaded: stay as we are
    document.head.appendChild(l);
  };
  var row = function () {
    return NAMES.map(function (t) { return '<button type="button" data-mt-pick="' + t + '">' + L[t] + "</button>"; }).join("");
  };

  var css = document.createElement("style");
  css.textContent =
    ".mt-th button{font-family:inherit;font-size:12.5px;font-weight:600;line-height:1.2;color:var(--muted);background:none;border:0;border-radius:7px;padding:8px 10px;text-align:left;cursor:pointer}" +
    ".mt-th button:hover{color:var(--text)}.mt-th button[aria-pressed=true]{color:var(--gold)}" +
    ".mt-th button:focus-visible{outline:2px solid var(--b);outline-offset:1px}" +
    ".langlist.mt-th button[aria-pressed=true]::after{content:' ✓';font-size:11px;opacity:.85}" +
    ".mt-th-m{padding:4px 8px 8px}.mt-th-m>span{display:block;font-size:12px;font-weight:600;color:var(--muted);padding:4px 6px 6px}" +
    ".mt-th-m>div{display:flex;gap:6px}.mt-th-m button{flex:1 1 0;min-width:0;min-height:44px;padding:0 4px;text-align:center;font-size:14px;border:1px solid var(--border);background:var(--bg2);color:var(--text)}" +
    ".mt-th-m button[aria-pressed=true]{border-color:var(--gold)}" +
    // The controls at the top right: the two pickers filled, the search box a paler shade of the same (Michael, 2026-12-24).
    ":root{--ctl:#22385a;--ctl-h:#2c4873;--ctl-t:#f1f5f9;--ctl-l:#41618f;--box:#121e32;--box-l:#33496b}" +
    ":root[data-mt=light]{--ctl:#f0d3c3;--ctl-h:#eac4b0;--ctl-t:#4a1d0c;--ctl-l:#d9ab93;--box:#fdf1ea;--box-l:#dcbfae}" +
    ":root[data-mt=dark]{--ctl:#432e70;--ctl-h:#523a87;--ctl-t:#fbf8fd;--ctl-l:#6a50a3;--box:#281a45;--box-l:#51397f}" +
    ":root .utilnav .langsel>summary{background:var(--ctl);color:var(--ctl-t);border-color:var(--ctl-l)}" +
    ":root .utilnav .langsel>summary:hover,:root .utilnav .langsel[open]>summary{background:var(--ctl-h);color:var(--ctl-t)}" +
    ":root .headersearch input[type=search]{background:var(--box);border-color:var(--box-l)}" +
    ":root:not([data-mt]) .headersearch input[type=search]::placeholder{color:#a9b8cf;opacity:1}" +
    ":root .headersearch input[type=search]:focus{border-color:var(--gold)}";
  document.head.appendChild(css);

  // Wide screens: beside the language picker.
  var lang = document.querySelector(".utilnav .langsel");
  if (lang) {
    var d = document.createElement("details");
    d.className = "langsel";
    d.innerHTML = '<summary title="' + L.label + '">🎨 <span data-mt-name style="margin-left:4px"></span></summary>' +
      '<div class="langlist mt-th" role="group" aria-label="' + L.label + '">' + row() + "</div>";
    lang.parentNode.insertBefore(d, lang);
    document.addEventListener("click", function (e) { if (!d.contains(e.target)) d.open = false; });
  }
  // Phones: at the top of the menu.
  var menu = document.querySelector(".mobmenu-panel");
  if (menu) {
    var m = document.createElement("div");
    m.className = "mt-th mt-th-m";
    m.setAttribute("role", "group"); m.setAttribute("aria-label", L.label);
    m.innerHTML = "<span>🎨 " + L.label + "</span><div>" + row() + "</div>";
    var sep = document.createElement("div"); sep.className = "mobmenu-sep";
    menu.insertBefore(sep, menu.firstChild); menu.insertBefore(m, sep);
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-mt-pick]");
    if (!b) return;
    var t = b.getAttribute("data-mt-pick");
    try { localStorage.setItem(KEY, t); } catch (x) { /* storage off: this page only */ }
    set(t);
    if (d && d.contains(b)) d.open = false;
  });
  // Another tab changed it.
  window.addEventListener("storage", function (e) { if (e.key === KEY) set(e.newValue || "classic"); });
  // Coming back to a page the browser kept: put on the theme chosen since.
  window.addEventListener("pageshow", function (e) {
    if (!e.persisted) return;
    try { set(localStorage.getItem(KEY) || "classic"); } catch (x) { /* storage off */ }
  });
  // The language menu keeps you on the page you are reading (Michael, 2026-12-24). Its links point at the two home
  // pages; here a click goes to this page in the other language, at the same verse. No such page: the home page.
  var PAIRS = { dictionary: "diccionario", encyclopedia: "enciclopedia", library: "biblioteca",
                concordance: "concordancia", atlas: "atlas-es" };
  var LANGS = { English: "", "Español": ".es", "Français": ".fr" };   // the link's name -> the page suffix
  var twin = function (to) {
    var p = location.pathname, k;
    if (/\/$/.test(p) || /\/(index|es|fr)(\.html)?$/.test(p)) return "";
    var base = p.replace(/\.html$/, "").replace(/\.(es|fr)$/, "");
    // Pages whose Spanish copy has its own name. They have no French copy, so French falls back to its home page.
    for (k in PAIRS) {
      if (base === "/" + k && to === ".es") return "/" + PAIRS[k] + ".html";
      if (base === "/" + PAIRS[k]) return to === "" ? "/" + k + ".html" : "/" + k + to + ".html";
    }
    return base + to + ".html";
  };
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest(".langlist a, .mobmenu-panel a");
    if (!a || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var name = a.textContent.trim();
    if (!LANGS.hasOwnProperty(name)) return;
    var box = a.closest("details");
    if (a.classList.contains("cur")) { e.preventDefault(); if (box) box.open = false; return; }
    var to = twin(LANGS[name]);
    if (!to) return;
    e.preventDefault();
    var home = a.href, hash = location.hash;
    fetch(to, { method: "HEAD" }).then(function (r) { location.href = r.ok ? to + hash : home; },
                                       function () { location.href = home; });
  });
  draw();
})();
