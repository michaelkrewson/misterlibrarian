// The A to Z index and search box on the Dictionary and Encyclopedia pages, English and Spanish (Michael, 2026-12-24).
// The page itself lists every entry as a plain link; this only shows some of them, so without script nothing is missing.
(function () {
  "use strict";
  var box = document.getElementById("az-index");
  if (!box) return;
  var es = (document.documentElement.lang || "").slice(0, 2) === "es";
  var L = es ? { find: "Busca un nombre o un significado", all: "Todas", one: "entrada", many: "entradas", none: "No hay entradas para esa búsqueda.", az: "Índice de la A a la Z" }
             : { find: "Search by name or meaning", all: "All", one: "entry", many: "entries", none: "No entries match that search.", az: "Index, A to Z" };
  // Accents and the marks for alef and ayin don't count: ‘agalah is under A, and "jehova" finds "Jehová".
  var plain = function (s) { return s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[\u02b0-\u02ff\u2018\u2019'`\u00b4]/g, "").toLowerCase(); };
  var rows = [].map.call(document.querySelectorAll(".eilist > .eirow"), function (el) {
    var name = plain(el.querySelector(".ei-name").textContent), m = name.match(/[a-z]/);
    return { el: el, name: name, text: plain(el.querySelector(".ei-teaser").textContent), letter: m ? m[0] : "" };
  });
  if (!rows.length) return;

  // Each list with the heading and words above it; anything after the last list (the video queue) shows only with everything.
  var groups = [], rest = [], held = [], started = false;
  for (var n = box.nextElementSibling; n && !n.matches("footer,.notebtns"); n = n.nextElementSibling) {
    if (n.matches("script,style")) continue;
    if (n.matches(".eilist")) { groups.push({ list: n, parts: held.concat(n) }); held = []; started = true; }
    else held.push(n);
  }
  if (started) rest = held;

  box.innerHTML = '<input type="search" class="az-q" autocomplete="off" placeholder="' + L.find + '" aria-label="' + L.find + '">' +
    '<div class="az-l" role="group" aria-label="' + L.az + '"><button type="button" data-az="" class="az-all">' + L.all + "</button>" +
    "abcdefghijklmnopqrstuvwxyz".split("").map(function (c) {
      return rows.some(function (r) { return r.letter === c; }) ? '<button type="button" data-az="' + c + '">' + c.toUpperCase() + "</button>" : "";
    }).join("") + '</div><p class="az-n" role="status" aria-live="polite"></p>';
  var q = box.querySelector(".az-q"), count = box.querySelector(".az-n"), letter = "";

  function show() {
    var find = plain(q.value).trim(), shown = 0;
    rows.forEach(function (r) {
      var rank = 0, on = true;
      if (find) {
        var at = r.name.indexOf(find);
        rank = at === 0 ? 1 : at > 0 ? 2 : (" " + r.text.replace(/[^a-z0-9]+/g, " ")).indexOf(" " + find) >= 0 ? 3 : 0;
        on = rank > 0;
      } else if (letter) on = r.letter === letter;
      r.el.hidden = !on; r.el.style.order = rank || ""; r.on = on;
      if (on) shown++;
    });
    groups.forEach(function (g) {
      var any = [].some.call(g.list.children, function (el) { return !el.hidden; });
      g.parts.forEach(function (p) { p.hidden = !any; });
    });
    rest.forEach(function (p) { p.hidden = !!(find || letter); });
    count.textContent = shown ? shown.toLocaleString(es ? "es" : "en") + " " + (shown === 1 ? L.one : L.many) : L.none;
    box.querySelectorAll("[data-az]").forEach(function (b) { b.setAttribute("aria-pressed", String(!find && b.getAttribute("data-az") === letter)); });
  }
  box.addEventListener("click", function (e) {
    var b = e.target.closest("[data-az]");
    if (!b) return;
    letter = b.getAttribute("data-az"); q.value = ""; show();
  });
  q.addEventListener("input", function () { letter = ""; show(); });
  // A link to one entry (dictionary.html#panim) always finds it.
  window.addEventListener("hashchange", function () {
    var t = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (t && t.hidden) { letter = ""; q.value = ""; show(); t.scrollIntoView(); }
  });
  q.value = (new URLSearchParams(location.search).get("q") || "").slice(0, 120);   // from the Spanish search page
  show();
  if (location.hash.length > 1) { var t = document.getElementById(decodeURIComponent(location.hash.slice(1))); if (t) t.scrollIntoView(); }
})();
