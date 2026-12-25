// The concordance and concordancia pages (build.py: _write_concordance). The page ships every word with its
// count as plain text (that is what a reader without JavaScript sees). This script reads that text, shows one
// letter at a time or the words matching a search, and fetches a letter's verses (conc/<lang>/<letter>.json)
// only when a word is opened. A letter file is {c:[[book-slug, book-name, chapter, prefixed]], w:{word:[[c, v, v…]]}}.
(function () {
  "use strict";
  var root = document.getElementById("conc-app");
  if (!root) return;
  var es = root.getAttribute("data-lang") === "es";
  var vers = JSON.parse(root.getAttribute("data-files"));   // {file key: content hash}
  var T = es ? {
    search: "Buscar una palabra…", none: "Ninguna palabra coincide.", loading: "Cargando versículos…",
    fail: "No se pudieron cargar los versículos.", retry: "Reintentar", more: "Más", of: "de",
    words: "palabras", stale: "La lista ha cambiado: recargue la página."
  } : {
    search: "Search for a word…", none: "No words match.", loading: "Loading verses…",
    fail: "The verses could not be loaded.", retry: "Try again", more: "More", of: "of",
    words: "words", stale: "The list has changed: please reload the page."
  };
  var STEP = 100, WORDSTEP = 400;

  function fold(s) { return s.normalize("NFD").replace(/[\u0300-\u036f]/g, ""); }
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }

  var letters = [], all = [];
  var fall = document.getElementById("conc-words");
  Array.prototype.forEach.call(fall.querySelectorAll("p[data-k]"), function (p) {
    var L = { name: p.getAttribute("data-l"), key: p.getAttribute("data-k"), words: [] };
    p.textContent.split(", ").forEach(function (item) {
      var i = item.lastIndexOf(" ");
      var w = { w: item.slice(0, i), n: +item.slice(i + 1), key: L.key };
      w.f = fold(w.w);
      L.words.push(w);
      all.push(w);
    });
    letters.push(L);
  });
  fall.parentNode.removeChild(fall);

  var input = el("input", "conc-q");
  input.type = "search";
  input.placeholder = T.search;
  input.setAttribute("aria-label", T.search);
  input.autocomplete = "off";
  var bar = el("div", "conc-az");
  var head = el("h2", "conc-h");
  var list = el("div", "conc-list");
  root.appendChild(input);
  root.appendChild(bar);
  root.appendChild(head);
  root.appendChild(list);

  var current = letters[0];
  letters.forEach(function (L) {
    var b = el("button", "", L.name);
    b.type = "button";
    b.addEventListener("click", function () {
      input.value = "";
      pick(L);
      history.replaceState(null, "", "#L" + encodeURIComponent(L.name));
    });
    L.button = b;
    bar.appendChild(b);
  });

  function pick(L) {
    current = L;
    letters.forEach(function (x) { x.button.setAttribute("aria-pressed", x === L ? "true" : "false"); });
    head.textContent = L.name + " · " + L.words.length + " " + T.words;
    show(L.words);
  }

  function moreButton(label, fn) {
    var b = el("button", "conc-more", label);
    b.type = "button";
    b.addEventListener("click", function () { b.parentNode.removeChild(b); fn(); });
    return b;
  }

  function show(words) {
    list.textContent = "";
    if (!words.length) { list.appendChild(el("p", "conc-msg", T.none)); return; }
    var done = 0;
    (function page() {
      var frag = document.createDocumentFragment();
      words.slice(done, done + WORDSTEP).forEach(function (w) {
        var b = el("button", "conc-w");
        b.type = "button";
        b.setAttribute("aria-expanded", "false");
        b.appendChild(el("span", "conc-t", w.w));
        b.appendChild(el("span", "conc-n", "×" + w.n));
        b.addEventListener("click", function () { toggle(b, w); });
        frag.appendChild(b);
      });
      done += WORDSTEP;
      list.appendChild(frag);
      if (done < words.length) list.appendChild(moreButton(T.more + " (" + (words.length - done) + ")", page));
    })();
  }

  var cache = {};
  function letterData(key) {
    if (!cache[key]) {
      cache[key] = fetch("conc/" + (es ? "es" : "en") + "/" + key + ".json?v=" + vers[key])
        .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
        .catch(function (err) { delete cache[key]; throw err; });
    }
    return cache[key];
  }

  function toggle(b, w) {
    if (b.panel) {
      b.panel.parentNode.removeChild(b.panel);
      b.panel = null;
      b.setAttribute("aria-expanded", "false");
      return;
    }
    var panel = b.panel = el("div", "conc-v");
    b.setAttribute("aria-expanded", "true");
    list.insertBefore(panel, b.nextSibling);
    load(panel, w);
  }

  function load(panel, w) {
    panel.textContent = T.loading;
    letterData(w.key).then(function (d) { verses(panel, w, d); }, function () {
      panel.textContent = T.fail + " ";
      panel.appendChild(moreButton(T.retry, function () { load(panel, w); }));
    });
  }

  function verses(panel, w, d) {
    panel.textContent = "";
    if (!Object.prototype.hasOwnProperty.call(d.w, w.w)) { panel.textContent = T.stale; return; }
    var refs = [];
    d.w[w.w].forEach(function (g) {
      for (var i = 1; i < g.length; i++) refs.push([d.c[g[0]], g[i]]);
    });
    panel.appendChild(el("div", "conc-ph", w.w + " · " + refs.length));
    var links = el("div", "conc-links");
    panel.appendChild(links);
    var done = 0;
    (function page() {
      refs.slice(done, done + STEP).forEach(function (r) {
        var c = r[0], v = r[1];
        var a = el("a", "", c[1] + " " + c[2] + ":" + v);
        a.href = c[0] + "-" + c[2] + (es ? ".es" : "") + ".html#v" + (c[3] ? c[2] + "-" : "") + v;
        links.appendChild(a);
      });
      done = Math.min(done + STEP, refs.length);
      if (done < refs.length) panel.appendChild(moreButton(T.more + " (" + done + " " + T.of + " " + refs.length + ")", page));
    })();
  }

  var timer;
  input.addEventListener("input", function () {
    // On a phone the keyboard covers the results unless the search box is near the top.
    if (window.innerWidth < 500 && input.getBoundingClientRect().top > 80) input.scrollIntoView();
    clearTimeout(timer);
    timer = setTimeout(search, 120);
  });
  function search() {
    var q = fold(input.value.trim().toLowerCase());
    if (!q) { pick(current); return; }
    var first = [], rest = [];
    all.forEach(function (w) {
      var i = w.f.indexOf(q);
      if (i === 0) first.push(w);
      else if (i > 0) rest.push(w);
    });
    letters.forEach(function (x) { x.button.setAttribute("aria-pressed", "false"); });
    head.textContent = (first.length + rest.length) + " " + T.words;
    show(first.concat(rest));
  }

  function fromHash() {
    var name = "";
    try { name = decodeURIComponent(location.hash.slice(2)); } catch (e) {}
    var L = letters.filter(function (x) { return location.hash.charAt(1) === "L" && x.name === name; })[0];
    input.value = "";
    pick(L || current);
  }
  window.addEventListener("hashchange", fromHash);
  fromHash();
})();
