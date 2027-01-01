// The German search page, search.de.html (build_de.py: search). "Johannes 1:14" goes to that place; anything else finds the
// verses that have every word. It reads verses-de/<book>.json, which build_de.py writes from the chapters themselves.
(function () {
  "use strict";
  var root = document.getElementById("suche");
  if (!root) return;
  var BOOKS = JSON.parse(root.getAttribute("data-buecher"));   // [[slug, German name, chapters, [chapters in German]]]
  var STEP = 10, q = (new URLSearchParams(location.search).get("q") || "").trim().slice(0, 120);
  document.getElementById("sucheQ").value = q;

  function fold(s) { return s.toLowerCase().replace(/ß/g, "ss").normalize("NFD").replace(/[\u0300-\u036f]/g, ""); }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function key(s) { return fold(s).replace(/[^a-z0-9]/g, ""); }

  // ---- a place in the Bible
  var ALIAS = { gen: "1mose", genesis: "1mose", ex: "2mose", exodus: "2mose", lev: "3mose", num: "4mose", dtn: "5mose", deut: "5mose",
    jos: "josua", ri: "richter", rt: "ruth", ijob: "hiob", ps: "psalmen", psalm: "psalmen", spr: "spruche", pred: "prediger", koh: "prediger",
    hl: "hoheslied", hld: "hoheslied", jes: "jesaja", jer: "jeremia", klgl: "klagelieder", hes: "hesekiel", ez: "hesekiel", ezechiel: "hesekiel",
    dan: "daniel", hos: "hosea", am: "amos", ob: "obadja", mi: "micha", nah: "nahum", hab: "habakuk", zef: "zephanja", zeph: "zephanja",
    hag: "haggai", sach: "sacharja", mal: "maleachi", mt: "matthaus", mk: "markus", lk: "lukas", joh: "johannes", apg: "apostelgeschichte",
    rom: "romer", gal: "galater", eph: "epheser", phil: "philipper", kol: "kolosser", tit: "titus", phlm: "philemon", hebr: "hebraer",
    jak: "jakobus", jud: "judas", offb: "offenbarung", apk: "offenbarung" };
  function place(text) {
    var m = fold(text).trim().match(/^((?:[12345])\.?\s*)?([a-z][a-z. ]*?)\.?\s*(\d{1,3})?(?:\s*[:.,]\s*(\d{1,3}))?(?:\s*[-–]\s*\d{1,3})?$/);
    if (!m) return null;
    var n = (m[1] || "").replace(/\D/g, ""), k, book;
    k = key(n + m[2]); k = ALIAS[k] || k;
    book = BOOKS.filter(function (b) { return key(b[1]) === k; })[0];
    if (!book && m[3] && k.length >= 3) book = BOOKS.filter(function (b) { return key(b[1]).indexOf(k) === 0; })[0];
    if (!book) return null;
    var ch = +m[3] || 0, v = +m[4] || 0;
    if (book[2] === 1 && ch && !v) { v = ch; ch = 1; }          // "Judas 3" is verse 3 of its one chapter
    return ch > book[2] ? null : { book: book, ch: ch, v: v };
  }

  var files = {};
  function verses(slug) {
    return files[slug] || (files[slug] = fetch("verses-de/" + slug + ".json").then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }));
  }
  // Chapter 1 of a book, and Lamentations, use #v5; the others #v3-5.
  function anchor(slug, ch, v) { return "#v" + (ch === 1 || slug === "lamentations" ? "" : ch + "-") + v; }

  if (!q) { document.getElementById("sucheQ").focus(); return; }
  document.title = q + " — Suchen — Die Mister-Übersetzung";
  var at = place(q);
  if (at) {
    var slug = at.book[0], here = at.book[3], name = (at.ch && slug === "psalms" ? "Psalm" : at.book[1]) + (at.ch ? " " + at.ch : ""), has = at.ch ? here.indexOf(at.ch) >= 0 : here.length > 0;
    var card = el("a", "bq-go");
    if (has) {
      card.href = at.ch ? slug + "-" + at.ch + ".de.html" : "toc.de.html#buch-" + slug;
      card.appendChild(el("strong", "", "Zu " + name + (at.v ? ":" + at.v : "") + " →"));
      if (at.v) verses(slug).then(function (d) {
        var hit = d[at.ch].filter(function (x) { return x[0] === at.v; })[0];
        if (hit) { card.href += anchor(slug, at.ch, at.v); card.appendChild(el("span", "", hit[1])); }
        else card.firstChild.textContent = "Zu " + name + " →";
      }).catch(function () {});
    } else {
      card.href = at.ch ? slug + "-" + at.ch + ".html" : "book-" + slug + ".html";
      card.hreflang = "en";
      card.appendChild(el("strong", "", name + " ist noch nicht ins Deutsche übersetzt."));
      card.appendChild(el("span", "", "Auf Englisch lesen →"));
    }
    root.appendChild(card);
    if (at.ch) return;
  }

  function split(s) { return fold(s).split(/[^a-z0-9]+/).filter(Boolean); }
  var words = split(q).filter(function (w, i, a) { return (w.length > 2 || a.length === 1) && a.indexOf(w) === i; }).slice(0, 8);
  if (!words.length) return;
  function mark(p, text) {
    text.split(/([0-9A-Za-zÀ-ÖØ-öø-ÿ]+)/).forEach(function (s) {
      p.appendChild(s && words.indexOf(fold(s)) >= 0 ? el("mark", "", s) : document.createTextNode(s));
    });
  }
  var note = el("p", "bq-n", "Suche läuft…"), list = el("ol", "bq-list"), hold = el("div");
  note.setAttribute("role", "status");
  hold.appendChild(list); root.appendChild(note); root.appendChild(hold);
  var open = BOOKS.filter(function (b) { return b[3].length; });
  Promise.all(open.map(function (b) { return verses(b[0]); })).then(function (all) {
    var found = [];
    all.forEach(function (d, i) {
      Object.keys(d).map(Number).sort(function (a, b) { return a - b; }).forEach(function (ch) {
        d[ch].forEach(function (x) {
          var t = split(x[1]);
          if (words.every(function (w) { return t.indexOf(w) >= 0; })) found.push([open[i], ch, x[0], x[1]]);
        });
      });
    });
    if (!found.length && at) { note.remove(); return; }
    if (!found.length) { note.textContent = "Kein Vers in den schon übersetzten Kapiteln enthält „" + q + "“."; return; }
    note.textContent = found.length.toLocaleString("de-DE") + (found.length > 1 ? " Verse" : " Vers");
    (function more() {
      found.splice(0, STEP).forEach(function (r) {
        var li = el("li"), a = el("a", "", r[0][1] + " " + r[1] + ":" + r[2]), p = el("p");
        a.href = r[0][0] + "-" + r[1] + ".de.html" + anchor(r[0][0], r[1], r[2]);
        mark(p, r[3]); li.appendChild(a); li.appendChild(p); list.appendChild(li);
      });
      if (!found.length) return;
      var b = el("button", "bq-more", "Mehr Verse (" + found.length + ")");
      b.type = "button";
      b.addEventListener("click", function () { b.remove(); more(); });
      hold.appendChild(b);
    })();
  }, function () { note.textContent = "Die Suche ist gerade nicht verfügbar. Versuch es gleich noch einmal."; });
})();
