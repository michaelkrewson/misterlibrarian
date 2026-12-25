// The French search page, search.fr.html (build_fr.py: search). "Jean 1:14" goes to that place; anything else finds the
// verses that have every word. It reads verses-fr/<book>.json, which build_fr.py writes from the chapters themselves.
(function () {
  "use strict";
  var root = document.getElementById("cherche");
  if (!root) return;
  var BOOKS = JSON.parse(root.getAttribute("data-livres"));   // [[slug, French name, chapters, [chapters in French]]]
  var STEP = 10, q = (new URLSearchParams(location.search).get("q") || "").trim().slice(0, 120);
  document.getElementById("chercheQ").value = q;

  function fold(s) { return s.toLowerCase().replace(/œ/g, "oe").replace(/æ/g, "ae").normalize("NFD").replace(/[\u0300-\u036f]/g, ""); }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function key(s) { return fold(s).replace(/[^a-z0-9]/g, ""); }

  // ---- a place in the Bible
  var ALIAS = { gn: "genese", ex: "exode", lv: "levitique", nb: "nombres", dt: "deuteronome", jos: "josue", jg: "juges", rt: "ruth",
    "1s": "1samuel", "2s": "2samuel", "1r": "1rois", "2r": "2rois", "1ch": "1chroniques", "2ch": "2chroniques", esd: "esdras", ne: "nehemie",
    est: "esther", jb: "job", ps: "psaumes", psaume: "psaumes", pr: "proverbes", ec: "ecclesiaste", qo: "ecclesiaste", ct: "cantiquedescantiques",
    es: "esaie", is: "esaie", isaie: "esaie", jr: "jeremie", lm: "lamentations", ez: "ezechiel", dn: "daniel", os: "osee", jl: "joel", am: "amos",
    ab: "abdias", jon: "jonas", mi: "michee", na: "nahum", ha: "habacuc", so: "sophonie", ag: "aggee", za: "zacharie", ml: "malachie",
    mt: "matthieu", mc: "marc", lc: "luc", jn: "jean", ac: "actes", rm: "romains", ro: "romains", "1co": "1corinthiens", "2co": "2corinthiens",
    ga: "galates", ep: "ephesiens", ph: "philippiens", col: "colossiens", "1th": "1thessaloniciens", "2th": "2thessaloniciens", "1tm": "1timothee",
    "2tm": "2timothee", tt: "tite", phm: "philemon", he: "hebreux", jc: "jacques", "1p": "1pierre", "2p": "2pierre", "1jn": "1jean", "2jn": "2jean",
    "3jn": "3jean", jd: "jude", ap: "apocalypse" };
  function place(text) {
    var m = fold(text).trim().match(/^((?:[123]|i{1,3})\s+|[123])?([a-z][a-z. ]*?)\.?\s*(\d{1,3})?(?:\s*[:.,]\s*(\d{1,3}))?(?:\s*[-–]\s*\d{1,3})?$/);
    if (!m) return null;
    var n = (m[1] || "").trim(), k, book;
    if (/^i+$/.test(n)) n = String(n.length);
    k = key(n + m[2]); k = ALIAS[k] || k;
    book = BOOKS.filter(function (b) { return key(b[1]) === k; })[0];
    if (!book && m[3] && k.length >= 3) book = BOOKS.filter(function (b) { return key(b[1]).indexOf(k) === 0; })[0];
    if (!book) return null;
    var ch = +m[3] || 0, v = +m[4] || 0;
    if (book[2] === 1 && ch && !v) { v = ch; ch = 1; }          // "Jude 3" is verse 3 of its one chapter
    return ch > book[2] ? null : { book: book, ch: ch, v: v };
  }

  var files = {};
  function verses(slug) {
    return files[slug] || (files[slug] = fetch("verses-fr/" + slug + ".json").then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }));
  }
  // Chapter 1 of a book, and Lamentations, use #v5; the others #v3-5.
  function anchor(slug, ch, v) { return "#v" + (ch === 1 || slug === "lamentations" ? "" : ch + "-") + v; }

  if (!q) { document.getElementById("chercheQ").focus(); return; }
  document.title = q + " — Chercher — La Traduction Mister";
  var at = place(q);
  if (at) {
    var slug = at.book[0], here = at.book[3], name = (at.ch && slug === "psalms" ? "Psaume" : at.book[1]) + (at.ch ? " " + at.ch : ""), has = at.ch ? here.indexOf(at.ch) >= 0 : here.length > 0;
    var card = el("a", "bq-go");
    if (has) {
      card.href = at.ch ? slug + "-" + at.ch + ".fr.html" : "toc.fr.html#livre-" + slug;
      card.appendChild(el("strong", "", "Aller à " + name + (at.v ? ":" + at.v : "") + " →"));
      if (at.v) verses(slug).then(function (d) {
        var hit = d[at.ch].filter(function (x) { return x[0] === at.v; })[0];
        if (hit) { card.href += anchor(slug, at.ch, at.v); card.appendChild(el("span", "", hit[1])); }
        else card.firstChild.textContent = "Aller à " + name + " →";
      }).catch(function () {});
    } else {
      card.href = at.ch ? slug + "-" + at.ch + ".html" : "book-" + slug + ".html";
      card.hreflang = "en";
      card.appendChild(el("strong", "", name + " n’est pas encore traduit en français."));
      card.appendChild(el("span", "", "Le lire en anglais →"));
    }
    root.appendChild(card);
    if (at.ch) return;
  }

  function split(s) { return fold(s).split(/[^a-z0-9]+/).filter(Boolean); }     // "l'Esprit" is two words: l, esprit
  function stem(w) { return w.length > 3 ? w.replace(/[sx]$/, "") : w; }
  var words = split(q).filter(function (w, i, a) { return (w.length > 2 || a.length === 1) && a.indexOf(w) === i; }).map(stem).slice(0, 8);
  if (!words.length) return;
  function mark(p, text) {
    text.split(/([0-9A-Za-zÀ-ÖØ-öø-ÿŒœ]+)/).forEach(function (s) {
      p.appendChild(s && words.indexOf(stem(fold(s))) >= 0 ? el("mark", "", s) : document.createTextNode(s));
    });
  }
  var note = el("p", "bq-n", "Recherche…"), list = el("ol", "bq-list"), hold = el("div");
  note.setAttribute("role", "status");
  hold.appendChild(list); root.appendChild(note); root.appendChild(hold);
  var open = BOOKS.filter(function (b) { return b[3].length; });
  Promise.all(open.map(function (b) { return verses(b[0]); })).then(function (all) {
    var found = [];
    all.forEach(function (d, i) {
      Object.keys(d).map(Number).sort(function (a, b) { return a - b; }).forEach(function (ch) {
        d[ch].forEach(function (x) {
          var t = split(x[1]).map(stem);
          if (words.every(function (w) { return t.indexOf(w) >= 0; })) found.push([open[i], ch, x[0], x[1]]);
        });
      });
    });
    if (!found.length && at) { note.remove(); return; }          // "Jn" alone is a book, not a word
    if (!found.length) { note.textContent = "Aucun verset ne contient « " + q + " » dans les chapitres déjà traduits."; return; }
    note.textContent = found.length.toLocaleString("fr-FR") + (found.length > 1 ? " versets" : " verset");
    (function more() {
      found.splice(0, STEP).forEach(function (r) {
        var li = el("li"), a = el("a", "", r[0][1] + " " + r[1] + ":" + r[2]), p = el("p");
        a.href = r[0][0] + "-" + r[1] + ".fr.html" + anchor(r[0][0], r[1], r[2]);
        mark(p, r[3]); li.appendChild(a); li.appendChild(p); list.appendChild(li);
      });
      if (!found.length) return;
      var b = el("button", "bq-more", "Plus de versets (" + found.length + ")");
      b.type = "button";
      b.addEventListener("click", function () { b.remove(); more(); });
      hold.appendChild(b);
    })();
  }, function () { note.textContent = "La recherche n’est pas disponible pour le moment. Réessayez dans un instant."; });
})();
