// The Spanish search page, search.es.html (build.py: build_search_es). Michael, 2026-12-24.
// "Juan 3:16", "1 Co 13" or "Salmo 23" goes to that place; anything else finds the verses that have the words. The words
// come from the concordance's files (conc/es/<letter>.json); the text of each verse shown is read from its chapter
// page, so it always says what the chapter says.
(function () {
  "use strict";
  var root = document.getElementById("busca");
  if (!root) return;
  var D = JSON.parse(root.getAttribute("data-busca"));   // {books: [[slug, name, chapters]], stop: [...], keys: [...]}
  var STEP = 10;
  var q = (new URLSearchParams(location.search).get("q") || "").trim().slice(0, 120);
  document.getElementById("buscaQ").value = q;

  function fold(s) { return s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, ""); }
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function link(href, text) { var a = el("a", "", text); a.href = href; return a; }
  function num(n) { return String(n).replace(/\B(?=(\d{3})+$)/g, "."); }

  // ---- a place in the Bible
  var ALIAS = { gn: "genesis", ex: "exodo", lv: "levitico", nm: "numeros", dt: "deuteronomio", jos: "josue", jue: "jueces", jc: "jueces", rt: "rut",
    "1sm": "1samuel", "2sm": "2samuel", "1s": "1samuel", "2s": "2samuel", "1re": "1reyes", "2re": "2reyes", "1r": "1reyes", "2r": "2reyes", "1cr": "1cronicas", "2cr": "2cronicas",
    esd: "esdras", neh: "nehemias", ne: "nehemias", est: "ester", jb: "job", sal: "salmos", salmo: "salmos", sl: "salmos", pr: "proverbios", prov: "proverbios",
    ec: "eclesiastes", ecl: "eclesiastes", cnt: "cantardeloscantares", ct: "cantardeloscantares", cantares: "cantardeloscantares", cantar: "cantardeloscantares",
    is: "isaias", jr: "jeremias", jer: "jeremias", lm: "lamentaciones", lam: "lamentaciones", ez: "ezequiel", dn: "daniel", os: "oseas", jl: "joel", am: "amos", abd: "abdias",
    jon: "jonas", mi: "miqueas", miq: "miqueas", nah: "nahum", na: "nahum", hab: "habacuc", sof: "sofonias", hag: "hageo", zac: "zacarias", mal: "malaquias",
    mt: "mateo", mr: "marcos", mc: "marcos", lc: "lucas", jn: "juan", hch: "hechos", hech: "hechos", ro: "romanos", rm: "romanos", rom: "romanos",
    "1co": "1corintios", "2co": "2corintios", ga: "galatas", gal: "galatas", ef: "efesios", fil: "filipenses", flp: "filipenses", col: "colosenses",
    "1ts": "1tesalonicenses", "2ts": "2tesalonicenses", "1tes": "1tesalonicenses", "2tes": "2tesalonicenses", "1ti": "1timoteo", "2ti": "2timoteo", "1tm": "1timoteo", "2tm": "2timoteo",
    tit: "tito", tt: "tito", flm: "filemon", heb: "hebreos", hb: "hebreos", stg: "santiago", st: "santiago", "1p": "1pedro", "2p": "2pedro", "1pe": "1pedro", "2pe": "2pedro",
    "1jn": "1juan", "2jn": "2juan", "3jn": "3juan", jud: "judas", ap: "apocalipsis", apoc: "apocalipsis" };
  function key(s) { return fold(s).replace(/[^a-z0-9]/g, ""); }
  function place(text) {
    var m = fold(text).trim().match(/^((?:[123]|i{1,3})\s*[ªa]?\s+|[123])?([a-z][a-z. ]*?)\.?\s*(\d{1,3})?(?:\s*[:.,]\s*(\d{1,3}))?(?:\s*[-–]\s*\d{1,3})?$/);
    if (!m) return null;
    var n = (m[1] || "").trim().replace(/\s*[ªa]$/, "");
    if (/^i+$/.test(n)) n = String(n.length);
    var k = key(n + m[2]), book = null;
    k = ALIAS[k] || k;
    D.books.forEach(function (b) { if (key(b[1]) === k) book = b; });
    if (!book && m[3] && k.length >= 3) D.books.some(function (b) { return key(b[1]).indexOf(k) === 0 && (book = b); });
    if (!book) return null;
    var ch = +m[3] || 0, v = +m[4] || 0;
    if (book[2] === 1 && ch && !v) { v = ch; ch = 1; }          // "Judas 3" is verse 3 of its one chapter
    if (ch > book[2]) return null;
    return { slug: book[0], name: book[1], ch: ch, v: v };
  }

  // ---- the chapter pages, for the words of a verse
  var pages = {};
  function chapter(slug, ch) {
    var f = slug + "-" + ch + ".es.html";
    if (!pages[f]) {
      pages[f] = fetch(f).then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); })
        .then(function (t) { return new DOMParser().parseFromString(t, "text/html"); })
        .catch(function (err) { delete pages[f]; throw err; });
    }
    return pages[f];
  }
  function verse(slug, ch, v) {
    return chapter(slug, ch).then(function (doc) {
      var id = "v" + ch + "-" + v, box = doc.getElementById(id);
      if (!box) { id = "v" + v; box = doc.getElementById(id); }
      if (!box) return null;
      var esp = box.querySelector(".esp") || (box.closest(".verse, .v, .vrow") || box.parentNode).querySelector(".esp");
      if (!esp) return { id: id, text: "" };
      esp = esp.cloneNode(true);
      esp.querySelectorAll(".notelink, sup, button, script").forEach(function (x) { x.remove(); });
      esp.querySelectorAll("br").forEach(function (x) { x.replaceWith(" "); });
      return { id: id, text: esp.textContent.replace(/\{[\u0590-\u05ff]\}/g, "").replace(/\s+/g, " ").trim() };
    });
  }
  function mark(p, text, hits) {
    p.textContent = "";
    text.split(/([A-Za-zÁÉÍÓÚÜÑáéíóúüñ][A-Za-zÁÉÍÓÚÜÑáéíóúüñ'’\-]*)/).forEach(function (s) {
      p.appendChild(hits && hits[fold(s).replace(/^['’\-]+|['’\-]+$/g, "")] ? el("mark", "", s) : document.createTextNode(s));
    });
  }

  // ---- words
  var files = {};
  function letters(k) {
    if (!files[k]) {
      files[k] = fetch("conc/es/" + k + ".json").then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
        .catch(function (err) { delete files[k]; throw err; });
    }
    return files[k];
  }
  var ACCENT = { a: "u00c1", e: "u00c9", i: "u00cd", o: "u00d3", u: "u00da" };
  function forms(w) {                                    // the word, and its plain singular or plural
    var f = {}; f[w] = 1; f[w + "s"] = 1; f[w + "es"] = 1;
    if (w.length > 4 && /s$/.test(w)) f[w.slice(0, -1)] = 1;
    if (w.length > 5 && /es$/.test(w)) f[w.slice(0, -2)] = 1;
    return f;
  }
  var order = {};
  D.books.forEach(function (b, i) { order[b[0]] = i; });
  function find(w) {                                     // -> {verse key: [slug, name, chapter, verse]}
    var f = forms(w), ks = [w[0], ACCENT[w[0]]].filter(function (k) { return k && D.keys.indexOf(k) >= 0; });
    return Promise.all(ks.map(letters)).then(function (all) {
      var out = {};
      all.forEach(function (d) {
        Object.keys(d.w).forEach(function (x) {
          if (!f[fold(x)]) return;
          d.w[x].forEach(function (g) {
            var c = d.c[g[0]];
            for (var i = 1; i < g.length; i++) out[order[c[0]] * 1e6 + c[2] * 1e3 + g[i]] = [c[0], c[1], c[2], g[i]];
          });
        });
      });
      return out;
    });
  }

  function show(list, found, hits) {
    var keys = Object.keys(found).map(Number).sort(function (a, b) { return a - b; }), done = 0;
    (function more() {
      keys.slice(done, done + STEP).forEach(function (k) {
        var r = found[k], li = el("li"), a = link(r[0] + "-" + r[2] + ".es.html", r[1] + " " + r[2] + ":" + r[3]), p = el("p", "", "…");
        li.appendChild(a); li.appendChild(p); list.appendChild(li);
        verse(r[0], r[2], r[3]).then(function (v) {
          if (v) { a.href += "#" + v.id; mark(p, v.text, hits); } else p.remove();
        }, function () { p.remove(); });
      });
      done += STEP;
      if (done < keys.length) {
        var b = el("button", "bq-more", "Más versículos (" + num(keys.length - done) + ")");
        b.type = "button";
        b.addEventListener("click", function () { b.remove(); more(); });
        list.parentNode.appendChild(b);
      }
    })();
  }

  if (!q) { document.getElementById("buscaQ").focus(); return; }
  document.title = q + " — Buscar — La Traducción Mister";

  var at = place(q);
  if (at) {
    var card = el("a", "bq-go");
    card.href = at.ch ? at.slug + "-" + at.ch + ".es.html" : "book-" + at.slug + ".es.html";
    card.appendChild(el("strong", "", "Ir a " + at.name + (at.ch ? " " + at.ch : "") + (at.v ? ":" + at.v : "") + " →"));
    root.appendChild(card);
    if (at.v) {
      verse(at.slug, at.ch, at.v).then(function (v) {
        if (v) { card.href += "#" + v.id; if (v.text) card.appendChild(el("span", "", v.text)); }
        else card.firstChild.textContent = "Ir a " + at.name + " " + at.ch + " →";
      }, function () {});
    }
  }

  var words = (q.match(/[A-Za-zÁÉÍÓÚÜÑáéíóúüñ][A-Za-zÁÉÍÓÚÜÑáéíóúüñ'’\-]*/g) || []).map(function (w) { return fold(w).replace(/['’\-]+$/, ""); })
    .filter(function (w, i, a) { return w.length > 2 && D.stop.indexOf(w) < 0 && a.indexOf(w) === i; }).slice(0, 8);
  if (at && at.ch) words = [];                           // "Juan 3:16" is a place, not a search for the word
  var also = el("p", "bq-also", "Busque también «" + q + "» en: ");
  also.appendChild(link("diccionario.html?q=" + encodeURIComponent(q), "Diccionario"));
  also.appendChild(document.createTextNode(" · "));
  also.appendChild(link("enciclopedia.html?q=" + encodeURIComponent(q), "Enciclopedia"));

  if (!words.length) {
    if (!at) { root.appendChild(el("p", "bq-n", "Escriba una palabra más larga o menos común, o un pasaje como Juan 3:16.")); root.appendChild(also); }
    return;
  }
  var note = el("p", "bq-n", "Buscando…"), list = el("ol", "bq-list"), hold = el("div");
  note.setAttribute("role", "status");
  hold.appendChild(list);
  root.appendChild(note); root.appendChild(also); root.appendChild(hold);
  Promise.all(words.map(find)).then(function (sets) {
    var all = {}, any = {}, hits = {}, n;
    words.forEach(function (w) { Object.keys(forms(w)).forEach(function (f) { hits[f] = 1; }); });
    sets.forEach(function (s) { Object.keys(s).forEach(function (k) { any[k] = s[k]; }); });
    Object.keys(any).forEach(function (k) { if (sets.every(function (s) { return s[k]; })) all[k] = any[k]; });
    n = Object.keys(all).length;
    if (n) note.textContent = num(n) + (n === 1 ? " versículo" : " versículos") + (words.length > 1 ? " con todas las palabras" : "");
    else if (Object.keys(any).length) { all = any; note.textContent = "Ningún versículo tiene todas las palabras. Estos " + num(Object.keys(any).length) + " tienen alguna."; }
    else { note.textContent = "Ningún versículo tiene «" + q + "»."; return; }
    show(list, all, hits);
  }, function () { note.textContent = "La búsqueda no está disponible ahora. Inténtelo de nuevo en un momento."; });
})();
