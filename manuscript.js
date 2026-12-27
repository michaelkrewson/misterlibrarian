// Tap a word to see its match across Hebrew, English and Spanish, with the Great Isaiah Scroll
// beside it. A pilot on Isaiah 53. The verse lines are never rewritten: words are found where the
// reader taps and tinted with the CSS Highlight API, so highlights, notes and audio are unaffected.
(function () {
  "use strict";
  var ES = (document.documentElement.lang || "").toLowerCase().indexOf("es") === 0;
  var T = ES ? {
    hint: "Toca una palabra para ver a qué corresponde y dónde está el versículo en el Gran Rollo de Isaías.",
    open: "📜 Ver en el rollo", close: "Cerrar", ref: "Isaías 53:", en: "Inglés", es: "Español", heb: "Hebreo",
    nothing: "ninguna palabra la traduce", added: function (w) { return "Ninguna palabra hebrea está detrás de «" + w + "»: se añadió para que la frase se lea bien."; },
    unsure: "Esta correspondencia es una decisión discutible.",
    scroll: "Gran Rollo de Isaías (1QIsa-a) · hacia 125 a. C.",
    diff: "Cambian las palabras", spell: "Escrito de otro modo",
    lines: function (a, b) { return (a === b ? "Línea " + a : "Líneas " + a + "–" + b) + " de esta columna. El hebreo se lee de derecha a izquierda, y un versículo puede empezar o acabar a media línea. Desliza la imagen hacia los lados para seguirlo."; },
    whole: "Columna entera", zoom: "Acercar el versículo", alt: "Columna del Gran Rollo de Isaías con el capítulo 53",
    photo: "Foto: Ardon Bar-Hama, dominio público, vía ", words: "Datos de palabras adaptados de: ",
    trial: "Versión de prueba: ningún especialista en hebreo ha revisado todavía las correspondencias."
  } : {
    hint: "Tap any word to see what it matches, and where the verse sits in the Great Isaiah Scroll.",
    open: "📜 See it in the scroll", close: "Close", ref: "Isaiah 53:", en: "English", es: "Spanish", heb: "Hebrew",
    nothing: "no word stands for it", added: function (w) { return "No Hebrew word stands behind “" + w + "”: it was added so the sentence reads."; },
    unsure: "This match is a judgement call.",
    scroll: "Great Isaiah Scroll (1QIsaᵃ) · about 125 BC",
    diff: "Words differ", spell: "Spelled differently",
    lines: function (a, b) { return (a === b ? "Line " + a : "Lines " + a + "–" + b) + " of this column. Hebrew reads right to left, and a verse can start or end partway along a line. Swipe the picture sideways to follow it."; },
    whole: "Whole column", zoom: "Zoom to the verse", alt: "The column of the Great Isaiah Scroll holding chapter 53",
    photo: "Photo: Ardon Bar-Hama, public domain, via ", words: "Word data adapted from: ",
    trial: "Trial version: no Hebrew specialist has checked the matches yet."
  };
  var SEL = { h: ".heb", e: ".eng", s: ".esp" };
  var SKIP = ".notelink, .xrefs, .pe, .v-tools, .v-note, .v-editor";
  var PATTERN = { h: /[^\s\-־]+/g, e: /[\p{L}\p{M}]+(?:’\p{L}+)?/gu, s: /[\p{L}\p{M}]+(?:’\p{L}+)?/gu };
  var CAN_TINT = !!(window.CSS && CSS.highlights && window.Highlight);
  var data = null, panel = null, state = null;

  // The words of one verse line, each with the DOM range it occupies.
  function words(vrs, k) {
    var line = vrs.querySelector(SEL[k]);
    if (!line) return [];
    var text = "", at = [], w = document.createTreeWalker(line, NodeFilter.SHOW_TEXT), n, m, out = [];
    while ((n = w.nextNode())) {
      var skip = n.parentNode.closest(SKIP);
      if (skip && line.contains(skip)) continue;
      for (var i = 0; i < n.data.length; i++) { text += n.data[i]; at.push([n, i]); }
    }
    var re = new RegExp(PATTERN[k].source, PATTERN[k].flags);
    while ((m = re.exec(text))) {
      if (k === "h" && !/[א-ת]/.test(m[0])) continue;
      var a = at[m.index], b = at[m.index + m[0].length - 1], range = document.createRange();
      range.setStart(a[0], a[1]); range.setEnd(b[0], b[1] + 1);
      out.push({ text: m[0], range: range });
    }
    return out;
  }
  function verseData(vrs) { return data.verses[vrs.id.split("-")[1]]; }
  // False when the page's text is no longer the text the matches were made from: then nothing lights.
  function fits(vrs, k, list) {
    var v = verseData(vrs);
    var want = k === "h" ? v.w.map(function (w) { return w.h; }).join(" ") : v[k === "e" ? "en" : "es"];
    return list.map(function (w) { return w.text; }).join(" ") === want;
  }

  function tint(vrs, hebrew, tapped) {
    if (!CAN_TINT) return;
    var hit = new Highlight(), tap = new Highlight(), v = verseData(vrs);
    ["h", "e", "s"].forEach(function (k) {
      var list = words(vrs, k);
      if (!list.length || !fits(vrs, k, list)) return;
      hebrew.forEach(function (i) {
        (k === "h" ? [i] : v.w[i][k]).forEach(function (j) { hit.add(list[j].range); });
      });
      if (tapped && tapped.k === k) tap.add(list[tapped.j].range);
    });
    tap.priority = 1;
    CSS.highlights.set("ms-hit", hit);
    CSS.highlights.set("ms-tap", tap);
  }
  function untint() { if (CAN_TINT) { CSS.highlights.delete("ms-hit"); CSS.highlights.delete("ms-tap"); } }

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function phrase(v, k, ix) {
    var list = v[k === "e" ? "en" : "es"].split(" "), out = "", last = -2;
    ix.forEach(function (j) { out += (out ? (j === last + 1 ? " " : " … ") : "") + list[j]; last = j; });
    return out;
  }
  function wordCard(v, hebrew, tapped, word) {
    var box = el("div", "ms-word");
    if (!hebrew.length) { box.appendChild(el("p", "ms-added", T.added(word))); return box; }
    hebrew.forEach(function (i) {
      var w = v.w[i], item = el("div", "ms-item"), h = el("div", "ms-heb", w.h.replace(/[.,;:]+$/, ""));
      h.lang = "he"; h.dir = "rtl";
      item.appendChild(h);
      item.appendChild(el("div", "ms-gloss", ES ? w.gs : w.ge));
      (ES ? [["s", T.es], ["e", T.en]] : [["e", T.en], ["s", T.es]]).forEach(function (p) {
        var row = el("div", "ms-row");
        row.appendChild(el("span", "ms-lang", p[1]));
        var has = w[p[0]].length;
        row.appendChild(el("span", has ? "ms-phrase" : "ms-none", has ? phrase(v, p[0], w[p[0]]) : T.nothing));
        item.appendChild(row);
      });
      if (w.u) item.appendChild(el("p", "ms-unsure", T.unsure));
      box.appendChild(item);
    });
    return box;
  }

  // The photograph, zoomed to the verse's lines (or the whole column), with those lines marked.
  function drawPhoto(holder, v, whole) {
    holder.textContent = "";
    var NS = "http://www.w3.org/2000/svg", room = holder.clientWidth || 320, half = data.half;
    var ys = [];
    v.lines.forEach(function (n) { var l = data.lines[n - 1]; ys.push(l[1], l[3]); });
    var y0 = whole ? 0 : Math.max(0, Math.min.apply(null, ys) - half - 22);
    var y1 = whole ? data.h : Math.min(data.h, Math.max.apply(null, ys) + half + 22);
    var scale = whole ? room / data.w : Math.max(room / data.w, 0.42);
    var svg = document.createElementNS(NS, "svg");
    svg.setAttribute("viewBox", "0 " + y0 + " " + data.w + " " + (y1 - y0));
    svg.setAttribute("width", Math.round(data.w * scale));
    svg.setAttribute("height", Math.round((y1 - y0) * scale));
    svg.setAttribute("role", "img");
    svg.setAttribute("aria-label", T.alt);
    var img = document.createElementNS(NS, "image");
    img.setAttribute("href", data.img);
    img.setAttribute("width", data.w);
    img.setAttribute("height", data.h);
    svg.appendChild(img);
    v.lines.forEach(function (n) {
      var l = data.lines[n - 1], p = document.createElementNS(NS, "polygon");
      p.setAttribute("points", [l[0], l[1] - half, l[2], l[3] - half, l[2], l[3] + half, l[0], l[1] + half].join(" "));
      p.setAttribute("class", "ms-line");
      svg.appendChild(p);
    });
    holder.appendChild(svg);
    holder.scrollLeft = holder.scrollWidth;   // Hebrew starts at the right
  }

  function close() {
    if (!panel) return;
    panel.remove(); panel = null; state = null;
    untint();
    document.body.classList.remove("ms-open");
  }

  function show(vrs, hebrew, tapped, word) {
    var num = vrs.id.split("-")[1], v = verseData(vrs);
    if (!panel) {
      panel = el("aside", "ms-panel");
      panel.setAttribute("aria-label", T.scroll);
      document.body.appendChild(panel);
      document.body.classList.add("ms-open");
    }
    state = { vrs: vrs, whole: false };
    panel.textContent = "";
    var head = el("div", "ms-head");
    head.appendChild(el("strong", null, T.ref + num));
    var x = el("button", "ms-x", "×");
    x.type = "button"; x.setAttribute("aria-label", T.close); x.addEventListener("click", close);
    head.appendChild(x);
    panel.appendChild(head);
    if (word != null) panel.appendChild(wordCard(v, hebrew, tapped, word));

    panel.appendChild(el("div", "ms-title", T.scroll));
    panel.appendChild(el("span", "ms-badge ms-" + v.label, T[v.label]));
    var holder = el("div", "ms-photo");
    panel.appendChild(holder);
    var toggle = el("button", "ms-btn", T.whole);
    toggle.type = "button";
    toggle.addEventListener("click", function () {
      state.whole = !state.whole;
      toggle.textContent = state.whole ? T.zoom : T.whole;
      drawPhoto(holder, v, state.whole);
    });
    panel.appendChild(toggle);
    var note = el("p", "ms-note");
    note.innerHTML = ES ? v.ns : v.ne;   // our own file: only <i> and <b>
    panel.appendChild(note);
    panel.appendChild(el("p", "ms-small", T.lines(v.lines[0], v.lines[v.lines.length - 1])));

    var credit = el("p", "ms-small");
    var link = function (href, text) { var a = el("a", null, text); a.href = href; a.target = "_blank"; a.rel = "noopener"; return a; };
    credit.appendChild(document.createTextNode(T.photo));
    credit.appendChild(link("https://commons.wikimedia.org/wiki/File:Great_Isaiah_Scroll_Ch53.jpg", "Wikimedia Commons"));
    credit.appendChild(document.createTextNode(". " + T.words + "MACULA Hebrew Linguistic Datasets, "));
    credit.appendChild(link("https://github.com/Clear-Bible/macula-hebrew/", "github.com/Clear-Bible/macula-hebrew"));
    credit.appendChild(document.createTextNode(" ("));
    credit.appendChild(link("https://creativecommons.org/licenses/by/4.0/", "CC BY 4.0"));
    credit.appendChild(document.createTextNode("). " + T.trial));
    panel.appendChild(credit);

    drawPhoto(holder, v, false);
    panel.scrollTop = 0;
    if (word != null) tint(vrs, hebrew, tapped); else untint();
    // On a phone the sheet covers the lower screen: bring the verse above it.
    var r = vrs.getBoundingClientRect(), top = panel.getBoundingClientRect().top;
    if (window.innerWidth < 1000 && (r.bottom > top || r.top < 0)) window.scrollBy({ top: r.top - 12, behavior: "smooth" });
  }

  function under(list, x, y) {   // the word whose own box holds the tap
    for (var i = 0; i < list.length; i++) {
      var rects = list[i].range.getClientRects();
      for (var n = 0; n < rects.length; n++) {
        var r = rects[n];
        if (x >= r.left - 2 && x <= r.right + 2 && y >= r.top - 3 && y <= r.bottom + 3) return i;
      }
    }
    return -1;
  }

  function onClick(e) {
    var s = window.getSelection();
    if (e.defaultPrevented || (s && !s.isCollapsed) || document.documentElement.classList.contains("agv-on")) return;
    if (e.target.closest("a, button, input, textarea, mark.v-w, .v-pop, .v-menu, .ms-panel") || document.querySelector(".v-pop, .v-menu:not([hidden])")) return;
    var line = e.target.closest(".heb, .eng, .esp"), vrs = line && line.closest(".vrs[id]");
    if (!vrs || !verseData(vrs)) return;
    var k = line.classList.contains("heb") ? "h" : line.classList.contains("eng") ? "e" : "s";
    var list = words(vrs, k), j = under(list, e.clientX, e.clientY);
    if (j < 0 || !fits(vrs, k, list)) return;
    var v = verseData(vrs), hebrew = [];
    v.w.forEach(function (w, i) { if (k === "h" ? i === j : w[k].indexOf(j) >= 0) hebrew.push(i); });
    show(vrs, hebrew, { k: k, j: j }, list[j].text.replace(/[.,;:]+$/, ""));
  }

  function styles() {
    var css = document.createElement("style");
    css.textContent =
      "::highlight(ms-hit){background-color:rgba(232,201,104,.34)}::highlight(ms-tap){background-color:rgba(232,201,104,.62)}" +
      // iOS only sends a tap's click for plain text when it looks tappable
      '.vrs[id^="v53-"] .heb,.vrs[id^="v53-"] .eng,.vrs[id^="v53-"] .esp{cursor:pointer;-webkit-tap-highlight-color:transparent}' +
      ".ms-hint{margin:2px 4px 10px;font-size:13px;color:var(--muted)}" +
      ".ms-open-btn{margin-top:7px;font:inherit;font-size:12px;color:var(--muted);background:none;border:1px solid var(--border);border-radius:999px;padding:4px 11px;cursor:pointer}" +
      ".ms-open-btn:hover,.ms-btn:hover{color:var(--text);border-color:var(--gold)}" +
      ".ms-panel{position:fixed;z-index:55;box-sizing:border-box;overflow-y:auto;overscroll-behavior:contain;background:var(--bg1);color:var(--text);border:1px solid var(--border);padding:0 16px 16px;top:12px;bottom:12px;right:12px;width:420px;border-radius:14px;box-shadow:0 10px 36px rgba(0,0,0,.35)}" +
      ".ms-head{position:sticky;top:0;z-index:1;display:flex;justify-content:space-between;align-items:center;background:var(--bg1);padding:8px 0 6px}" +
      ".ms-x{font-size:24px;line-height:1;min-width:44px;min-height:40px;background:none;border:0;color:var(--muted);cursor:pointer}" +
      ".ms-word{border-bottom:1px solid var(--border);margin-bottom:12px;padding-bottom:6px}" +
      ".ms-item{margin-bottom:8px}.ms-heb{font-family:'SBL Hebrew','Ezra SIL','Frank Ruehl','Times New Roman',serif;font-size:28px;line-height:1.5;text-align:right}" +
      ".ms-gloss{font-size:13px;color:var(--muted);margin-bottom:6px}.ms-row{display:flex;gap:10px;font-size:15px;line-height:1.6}" +
      ".ms-lang{flex:0 0 62px;font-size:12px;color:var(--muted);padding-top:2px}.ms-phrase{font-weight:600}.ms-none{color:var(--muted);font-style:italic}" +
      ".ms-unsure,.ms-added{font-size:13px;margin:6px 0}.ms-unsure{color:var(--muted)}" +
      ".ms-title{font-size:13px;font-weight:600;margin-bottom:6px}" +
      ".ms-badge{display:inline-block;font-size:12px;font-weight:700;border-radius:999px;padding:2px 10px;border:1px solid var(--gold);color:var(--gold)}" +
      ".ms-spell{border-color:var(--border);color:var(--muted)}" +
      ".ms-note{font-size:14px;line-height:1.6;margin:8px 0 10px}" +
      ".ms-photo{margin-top:8px;overflow:auto;border-radius:8px;border:1px solid var(--border);direction:ltr}.ms-photo svg{display:block}" +
      ".ms-line{fill:rgba(232,180,40,.14);stroke:#b07a00;stroke-width:4}" +
      ".ms-btn{margin-top:8px;font:inherit;font-size:13px;color:var(--muted);background:var(--bg2);border:1px solid var(--border);border-radius:999px;padding:7px 14px;cursor:pointer}" +
      ".ms-small{font-size:11.5px;line-height:1.55;color:var(--muted);margin:8px 0 0;overflow-wrap:anywhere}" +
      "@media (min-width:1000px){body.ms-open .wrap{margin-left:max(12px,calc((100% - 444px - 760px)/2));margin-right:444px}}" +
      "@media (max-width:999px){.ms-panel{left:0;right:0;top:auto;bottom:0;width:auto;max-height:62vh;border-radius:16px 16px 0 0;padding-bottom:calc(16px + env(safe-area-inset-bottom))}body.ms-open{padding-bottom:62vh}}" +
      "@media (max-width:700px){.ms-panel{bottom:calc(62px + env(safe-area-inset-bottom));max-height:58vh;padding:0 12px 16px}" +
      ".ms-head{padding:2px 0}.ms-item{margin-bottom:4px}.ms-heb{float:right;font-size:26px;margin-left:12px}.ms-gloss{padding-top:6px;margin-bottom:2px}" +
      ".ms-row{font-size:14px;line-height:1.45}.ms-word{display:flow-root;margin-bottom:8px}.ms-title{font-size:12.5px;margin-bottom:4px}}";
    document.head.appendChild(css);
  }

  function start(d) {
    data = d;
    var verses = document.querySelectorAll('article.chapter .vrs[id^="v53-"]');
    if (!verses.length) return;
    styles();
    var hint = el("p", "ms-hint", T.hint);
    verses[0].parentNode.insertBefore(hint, verses[0]);
    verses.forEach(function (vrs) {
      if (!verseData(vrs)) return;
      var b = el("button", "ms-open-btn", T.open);
      b.type = "button";
      b.addEventListener("click", function () { show(vrs, [], null, null); });
      (vrs.querySelector(".vbody") || vrs).appendChild(b);
    });
    document.addEventListener("click", onClick);
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
    var wait;
    window.addEventListener("resize", function () {
      clearTimeout(wait);
      wait = setTimeout(function () {
        var holder = panel && panel.querySelector(".ms-photo");
        if (holder) drawPhoto(holder, verseData(state.vrs), state.whole);
      }, 200);
    });
  }

  fetch("manuscript/isaiah-53.json?v=3")
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(start)
    .catch(function () {});   // no data, no pilot: the page reads as before
})();
