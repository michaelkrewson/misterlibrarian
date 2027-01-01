// Reading-progress line: a 3px line across the top of the window that fills as the chapter (or West entry) is read,
// the same idea as the line on Micwyn's books. It measures the <article class="chapter"> only, so the header, the
// footer and anything below the text don't count. A short page, where it would only flicker, doesn't get one (it must be
// more than 1.5 windows tall). It takes the page's own gold/accent colour, is hidden in print, and holds still for
// readers who ask for reduced motion. No network, no storage.
(function () {
  var art = document.querySelector("article.chapter");
  if (!art) return;
  var cs = getComputedStyle(document.documentElement);
  var color = (cs.getPropertyValue("--gold") || cs.getPropertyValue("--accent") || "").trim() || "#e8c968";
  var css = document.createElement("style");
  css.textContent = ".mt-readline{position:fixed;top:0;left:0;right:0;height:3px;z-index:50;pointer-events:none}" +
    ".mt-readline[hidden]{display:none}" +
    ".mt-readline i{display:block;height:100%;transform:scaleX(0);transform-origin:0 50%}" +
    "@media (prefers-reduced-motion:no-preference){.mt-readline i{transition:transform .12s linear}}" +
    "@media print{.mt-readline{display:none!important}}";
  document.head.appendChild(css);
  var line = document.createElement("div"), fill = document.createElement("i"), frame = 0;
  line.className = "mt-readline"; line.setAttribute("aria-hidden", "true"); line.hidden = true;
  fill.style.background = color;
  line.appendChild(fill); document.body.appendChild(line);
  var paint = function () {
    frame = 0;
    var r = art.getBoundingClientRect(), room = r.height - window.innerHeight;
    line.hidden = room < window.innerHeight * 0.5;
    if (!line.hidden) fill.style.transform = "scaleX(" + Math.max(0, Math.min(1, -r.top / room)).toFixed(4) + ")";
  };
  var ask = function () { if (!frame) frame = requestAnimationFrame(paint); };
  window.addEventListener("scroll", ask, { passive: true });
  window.addEventListener("resize", ask);
  window.addEventListener("load", ask);
  ask();
})();

// Cross-references collapsed (Michael 2026-12-31): each verse shows one small "Cross-refs (8)" button, closed
// until tapped. The links stay in the page's HTML (search engines, readers without JavaScript). Where the
// browser can, the page's own find opens the list it finds a word in (hidden="until-found"); print shows all.
// Lives here because every chapter page already loads this file. For now only chapters with the scroll view:
// to switch it on for every chapter, remove the first "return" line below.
(function () {
  if (!document.querySelector('script[src^="manuscript.js"]')) return;
  var lists = document.querySelectorAll("article.chapter .xrefs");
  if (!lists.length) return;
  var CLOSED = "onbeforematch" in window ? "until-found" : "";
  var css = document.createElement("style");
  css.textContent = ".xrefs.xr-c{display:block}" +
    ".xr-toggle{font:inherit;font-size:10px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);background:none;border:0;padding:0 10px 0 0;min-height:32px;cursor:pointer}" +
    ".xr-toggle::after{content:' ▸'}.xr-toggle[aria-expanded=true]::after{content:' ▾'}.xr-toggle:hover{color:var(--text)}" +
    ".xr-list{display:flex;flex-wrap:wrap;gap:6px;align-items:center}" +
    '.xr-list[hidden=""]{display:none}' +
    "@media print{.xr-list[hidden]{display:flex!important;content-visibility:visible!important}}";
  document.head.appendChild(css);
  Array.prototype.forEach.call(lists, function (box, i) {
    var links = box.querySelectorAll("a.xref"), label = box.querySelector(".xr-label");
    if (!links.length || !label) return;
    var list = document.createElement("div"), b = document.createElement("button"), name = label.textContent;
    list.className = "xr-list";
    list.id = "xr-" + i;
    Array.prototype.forEach.call(links, function (a) { list.appendChild(a); });
    b.type = "button";
    b.className = "xr-toggle";
    b.textContent = name.charAt(0).toUpperCase() + name.slice(1) + " (" + links.length + ")";
    b.setAttribute("aria-controls", list.id);
    var put = function (open) {
      b.setAttribute("aria-expanded", open ? "true" : "false");
      if (open) list.removeAttribute("hidden"); else list.setAttribute("hidden", CLOSED);
    };
    b.addEventListener("click", function () { put(b.getAttribute("aria-expanded") !== "true"); });
    list.addEventListener("beforematch", function () { put(true); });
    put(false);
    box.replaceChild(b, label);
    box.appendChild(list);
    box.classList.add("xr-c");
  });
})();
