// Tap a word to see its match across Hebrew and the English, Spanish and French translations, with the
// Great Isaiah Scroll beside it. A script tag with data-book names another manuscript: Codex Sinaiticus
// (Greek) on New Testament pages, a Hebrew Bible of 1280 on the rest of the Old Testament. Only on the chapters that have data in manuscript/ (built by
// tools/manuscript/). The verse lines are never rewritten: words are found where the reader taps and
// tinted with the CSS Highlight API, so highlights, notes and audio are unaffected.
(function () {
  "use strict";
  // A page saved before data-chapter existed still works: the chapter is in its verse anchors.
  var TAG = document.currentScript, VER = TAG.getAttribute("data-v") || "";
  var BOOK = TAG.getAttribute("data-book") || "";         // a codex page, e.g. "john-1" or "genesis-1"
  var NAMES = { john: ["John", "Juan", "Jean"], genesis: ["Genesis", "Génesis", "Genèse"],
    matthew: ["Matthew", "Mateo", "Matthieu"], romans: ["Romans", "Romanos", "Romains"],
    exodus: ["Exodus", "Éxodo", "Exode"],
    psalms: ["Psalm", "Salmo", "Psaume"], proverbs: ["Proverbs", "Proverbios", "Proverbes"],
    hebrews: ["Hebrews", "Hebreos", "Hébreux"],
    "1-corinthians": ["1 Corinthians", "1 Corintios", "1 Corinthiens"],
    colossians: ["Colossians","Colosenses","Colossiens"], revelation: ["Revelation","Apocalipsis","Apocalypse"], ephesians: ["Ephesians","Efesios","Éphésiens"], philippians: ["Philippians", "Filipenses", "Philippiens"], titus: ["Titus", "Tito", "Tite"] }[BOOK.replace(/-\d+$/, "")];
  var GREEK = /^(john|matthew|romans|1-corinthians|hebrews|philippians|colossians|revelation|ephesians|titus)-/.test(BOOK);     // the other codex pages are Hebrew
  var CH = TAG.getAttribute("data-chapter") || ((document.querySelector("article.chapter .vrs[id]") || {}).id || "v53-").slice(1).split("-")[0];
  var LANG = (document.documentElement.lang || "en").slice(0, 2).toLowerCase();
  var L = LANG === "es" ? 1 : LANG === "fr" ? 2 : 0;     // which of the three texts this page is in
  var K = ["e", "s", "f"], TEXT = ["en", "es", "fr"];
  var T = [{
    hint: "Tap a Hebrew word to see its match.",
    open: "📜 See it in the scroll", close: "Close", ref: "Isaiah " + CH + ":", names: ["English", "Spanish", "French"], heb: "Hebrew",
    nothing: "no word stands for it", added: function (w) { return "No Hebrew word stands behind “" + w + "”: it was added so the sentence reads."; },
    unsure: "This match is a judgement call.",
    scroll: "Great Isaiah Scroll (1QIsaᵃ) · about 125 BC",
    theirs: "The scroll", ours: "Ours", absent: "not there", disputed: "disputed", find: "Show this on the photo",
    column: function (c, a, b) { return "column " + c + ", " + (a === b ? "line " + a : "lines " + a + "–" + b); },
    lines: function (s) { return "This verse: " + s + " of the scroll. Hebrew reads right to left, and a verse can start or end partway along a line. Swipe the picture sideways to follow the lines."; },
    whole: "Whole column", picture: "Whole picture", zoom: "Zoom to the verse", alt: "A column of the Great Isaiah Scroll holding this verse",
    photo: function (by) { return "Photo: " + by + ", public domain, via "; }, words: "Word data adapted from: ",
    boxes: " Boxes show where the words differ.",
    trial: "The word matches and the reading of the scroll are our own; a Hebrew specialist has not yet checked them. The scroll’s Hebrew is typed from the photo."
  }, {
    hint: "Toca una palabra hebrea para ver su equivalente.",
    open: "📜 Ver en el rollo", close: "Cerrar", ref: "Isaías " + CH + ":", names: ["Inglés", "Español", "Francés"], heb: "Hebreo",
    nothing: "ninguna palabra la traduce", added: function (w) { return "Ninguna palabra hebrea está detrás de «" + w + "»: se añadió para que la frase se lea bien."; },
    unsure: "Esta correspondencia es una decisión discutible.",
    scroll: "Gran Rollo de Isaías (1QIsa-a) · hacia 125 a. C.",
    theirs: "El rollo", ours: "El nuestro", absent: "no está", disputed: "discutido", find: "Ver esto en la foto",
    column: function (c, a, b) { return "columna " + c + ", " + (a === b ? "línea " + a : "líneas " + a + "–" + b); },
    lines: function (s) { return "Este versículo: " + s + " del rollo. El hebreo se lee de derecha a izquierda, y un versículo puede empezar o acabar a media línea. Desliza la imagen hacia los lados para seguir las líneas."; },
    whole: "Columna entera", picture: "Imagen entera", zoom: "Acercar el versículo", alt: "Columna del Gran Rollo de Isaías con este versículo",
    photo: function (by) { return "Foto: " + by + ", dominio público, vía "; }, words: "Datos de palabras adaptados de: ",
    boxes: " Los recuadros señalan dónde cambian las palabras.",
    trial: "Las correspondencias entre palabras y la lectura del rollo son nuestras; todavía no las ha revisado ningún especialista en hebreo. El hebreo del rollo se ha copiado de la foto."
  }, {
    hint: "Touchez un mot hébreu pour voir son équivalent.",
    open: "📜 Voir dans le rouleau", close: "Fermer", ref: "Ésaïe " + CH + ":", names: ["Anglais", "Espagnol", "Français"], heb: "Hébreu",
    nothing: "aucun mot ne le traduit", added: function (w) { return "Aucun mot hébreu ne se trouve derrière « " + w + " » : il a été ajouté pour que la phrase se lise bien."; },
    unsure: "Cette correspondance relève d’un choix discutable.",
    scroll: "Grand rouleau d’Isaïe (1QIsaᵃ) · vers 125 av. J.-C.",
    theirs: "Le rouleau", ours: "Le nôtre", absent: "absent", disputed: "discuté", find: "Voir ceci sur la photo",
    column: function (c, a, b) { return "colonne " + c + ", " + (a === b ? "ligne " + a : "lignes " + a + " à " + b); },
    lines: function (s) { return "Ce verset : " + s + " du rouleau. L’hébreu se lit de droite à gauche, et un verset peut commencer ou finir au milieu d’une ligne. Faites glisser l’image sur les côtés pour suivre les lignes."; },
    whole: "Colonne entière", picture: "Image entière", zoom: "Zoomer sur le verset", alt: "Colonne du grand rouleau d’Isaïe contenant ce verset",
    photo: function (by) { return "Photo : " + by + ", domaine public, via "; }, words: "Données sur les mots adaptées de : ",
    boxes: " Les cadres indiquent où les mots diffèrent.",
    trial: "Les correspondances entre les mots et la lecture du rouleau sont les nôtres ; aucun spécialiste de l’hébreu ne les a encore vérifiées. L’hébreu du rouleau a été recopié d’après la photo."
  }][L];
  // A codex is not a scroll, and Greek reads left to right: the words that differ from the above.
  if (GREEK) {
    Object.assign(T, [{
      hint: "Tap a Greek word to see its match.",
      open: "📜 See it in the manuscript", heb: "Greek",
      added: function (w) { return "No Greek word stands behind “" + w + "”: it was added so the sentence reads."; },
      scroll: "Codex Sinaiticus · a parchment book of the 4th century", theirs: "The manuscript",
      column: function (c, a, b) { return data.images[c].label[0] + ", " + (a === b ? "line " + a : "lines " + a + "–" + b); },
      lines: function (s) { return "This verse: " + s + ". A verse can start or end partway along a line, and a word can break across two lines."; },
      gone: function (s) { return "This verse is not in the manuscript. The picture shows the lines where its text goes straight on without it: " + s + "."; },
      alt: "A column of Codex Sinaiticus holding this verse",
      facsimile: "Turn the pages of this copy in Micwyn’s library",
      photo: "Codex Sinaiticus (4th century), photographs by Helen and Kirsopp Lake, Oxford, 1911; scan: ",
      about: "The scribe writes some holy names short, with a line above them (ΘΣ for God, ΙΣ for Jesus, ΧΣ for Christ). That is a custom of the copyists, not a difference. Later hands corrected the book; the boxes compare what the first scribe wrote with our Greek, and say where a later hand changed it.",
      trial: "The word matches and the reading of the manuscript are our own; a specialist in Greek manuscripts has not yet checked them. The manuscript’s Greek is typed from the photo."
    }, {
      hint: "Toca una palabra griega para ver su equivalente.",
      open: "📜 Ver en el manuscrito", heb: "Griego",
      added: function (w) { return "Ninguna palabra griega está detrás de «" + w + "»: se añadió para que la frase se lea bien."; },
      scroll: "Códice Sinaítico · un libro de pergamino del siglo IV", theirs: "El manuscrito",
      column: function (c, a, b) { return data.images[c].label[1] + ", " + (a === b ? "línea " + a : "líneas " + a + "–" + b); },
      lines: function (s) { return "Este versículo: " + s + ". Un versículo puede empezar o acabar a media línea, y una palabra puede partirse entre dos líneas."; },
      gone: function (s) { return "Este versículo no está en el manuscrito. La imagen muestra las líneas donde el texto sigue directamente sin él: " + s + "."; },
      alt: "Columna del Códice Sinaítico con este versículo",
      facsimile: "Hojear esta copia en la biblioteca de Micwyn",
      photo: "Códice Sinaítico (siglo IV), fotografías de Helen y Kirsopp Lake, Oxford, 1911; escaneo: ",
      about: "El escriba abrevia algunos nombres sagrados, con una raya encima (ΘΣ por Dios, ΙΣ por Jesús, ΧΣ por Cristo). Es una costumbre de los copistas, no una diferencia. Manos posteriores corrigieron el libro; los recuadros comparan lo que escribió el primer escriba con nuestro griego, y dicen dónde lo cambió una mano posterior.",
      trial: "Las correspondencias entre palabras y la lectura del manuscrito son nuestras; todavía no las ha revisado ningún especialista en manuscritos griegos. El griego del manuscrito se ha copiado de la foto."
    }, {
      hint: "Touchez un mot grec pour voir son équivalent.",
      open: "📜 Voir dans le manuscrit", heb: "Grec",
      added: function (w) { return "Aucun mot grec ne se trouve derrière « " + w + " » : il a été ajouté pour que la phrase se lise bien."; },
      scroll: "Codex Sinaiticus · un livre en parchemin du IVᵉ siècle", theirs: "Le manuscrit",
      column: function (c, a, b) { return data.images[c].label[2] + ", " + (a === b ? "ligne " + a : "lignes " + a + " à " + b); },
      lines: function (s) { return "Ce verset : " + s + ". Un verset peut commencer ou finir au milieu d’une ligne, et un mot peut être coupé entre deux lignes."; },
      gone: function (s) { return "Ce verset n’est pas dans le manuscrit. L’image montre les lignes où le texte continue directement sans lui : " + s + "."; },
      alt: "Colonne du Codex Sinaiticus contenant ce verset",
      facsimile: "Feuilleter cette copie dans la bibliothèque de Micwyn",
      photo: "Codex Sinaiticus (IVᵉ siècle), photographies de Helen et Kirsopp Lake, Oxford, 1911 ; numérisation : ",
      about: "Le scribe abrège certains noms sacrés, avec un trait au-dessus (ΘΣ pour Dieu, ΙΣ pour Jésus, ΧΣ pour Christ). C’est une habitude des copistes, pas une différence. Des mains plus tardives ont corrigé le livre ; les cadres comparent ce qu’a écrit le premier scribe avec notre grec, et disent où une main plus tardive l’a changé.",
      trial: "Les correspondances entre les mots et la lecture du manuscrit sont les nôtres ; aucun spécialiste des manuscrits grecs ne les a encore vérifiées. Le grec du manuscrit a été recopié d’après la photo."
    }][L]);
  }
  if (BOOK && !GREEK) {                                  // the Madrid Hebrew Bible, BH MSS 1
    Object.assign(T, [{
      hint: "Tap a Hebrew word to see its match.",
      open: "📜 See it in the manuscript", theirs: "The manuscript",
      scroll: "Hebrew Bible, Spain, 1280 (BH MSS 1)",
      column: function (c, a, b) { return "the " + data.images[c].label[0] + ", " + (a === b ? "line " + a : "lines " + a + "–" + b); },
      lines: function (s) { return "This verse: " + s + ". Hebrew reads right to left, and so do the columns. A verse can start or end partway along a line. Swipe the picture sideways to follow the lines."; },
      alt: "A column of the Hebrew Bible of 1280 holding this verse",
      about: "Written in 1280, some 1,400 years after the Great Isaiah Scroll: a medieval copy, not an ancient one. It has vowel points and accents. We compared its letters with ours; we did not compare the vowel points and accents one by one. Some lines end with a lone or unfinished letter: the scribe used it to fill out the line, and the word is written in full on the next one.",
      credit: "Hebrew Bible, Spain, 1280 (BH MSS 1). Images property of the Complutense University of Madrid", cut: " Cut into columns and marked by us. ",
      trial: "The word matches and the reading of the manuscript are our own; a Hebrew specialist has not yet checked them."
    }, {
      hint: "Toca una palabra hebrea para ver su equivalente.",
      open: "📜 Ver en el manuscrito", theirs: "El manuscrito",
      scroll: "Biblia hebrea, España, 1280 (BH MSS 1)",
      column: function (c, a, b) { return data.images[c].label[1] + ", " + (a === b ? "línea " + a : "líneas " + a + "–" + b); },
      lines: function (s) { return "Este versículo: " + s + ". El hebreo se lee de derecha a izquierda, y las columnas también. Un versículo puede empezar o acabar a media línea. Desliza la imagen hacia los lados para seguir las líneas."; },
      alt: "Columna de la Biblia hebrea de 1280 con este versículo",
      about: "Se escribió en 1280, unos 1400 años después del Gran Rollo de Isaías: es una copia medieval, no antigua. Tiene puntos vocálicos y acentos. Hemos comparado sus letras con las nuestras; los puntos vocálicos y los acentos no se han comparado uno por uno. Algunas líneas terminan con una letra suelta o a medio hacer: el escriba la usó para rellenar la línea, y la palabra está escrita entera en la siguiente.",
      credit: "Biblia hebrea, España, 1280 (BH MSS 1). Imágenes propiedad de la Universidad Complutense de Madrid", cut: " Recortadas en columnas y marcadas por nosotros. ",
      trial: "Las correspondencias entre palabras y la lectura del manuscrito son nuestras; todavía no las ha revisado ningún especialista en hebreo."
    }, {
      hint: "Touchez un mot hébreu pour voir son équivalent.",
      open: "📜 Voir dans le manuscrit", theirs: "Le manuscrit",
      scroll: "Bible hébraïque, Espagne, 1280 (BH MSS 1)",
      column: function (c, a, b) { return data.images[c].label[2] + ", " + (a === b ? "ligne " + a : "lignes " + a + " à " + b); },
      lines: function (s) { return "Ce verset : " + s + ". L’hébreu se lit de droite à gauche, et les colonnes aussi. Un verset peut commencer ou finir au milieu d’une ligne. Faites glisser l’image sur les côtés pour suivre les lignes."; },
      alt: "Colonne de la Bible hébraïque de 1280 contenant ce verset",
      about: "Elle a été écrite en 1280, quelque 1 400 ans après le grand rouleau d’Isaïe : c’est une copie médiévale, pas antique. Elle porte les points-voyelles et les accents. Nous avons comparé ses lettres avec les nôtres ; nous n’avons pas comparé les points-voyelles et les accents un à un. Certaines lignes se terminent par une lettre isolée ou inachevée : le scribe s’en est servi pour remplir la ligne, et le mot est écrit en entier à la ligne suivante.",
      credit: "Bible hébraïque, Espagne, 1280 (BH MSS 1). Images propriété de l’université Complutense de Madrid", cut: " Découpées en colonnes et annotées par nous. ",
      trial: "Les correspondances entre les mots et la lecture du manuscrit sont les nôtres ; aucun spécialiste de l’hébreu ne les a encore vérifiées."
    }][L]);
  }
  if (BOOK) T.ref = NAMES[L] + " " + BOOK.replace(/^.*-/, "") + ":";
  var ORIG = GREEK ? { lang: "grc", dir: "ltr", line: "grk", letter: /[\u0370-\u03ff\u1f00-\u1fff]/, zoom: 1 }
                  : { lang: "he", dir: "rtl", line: "heb", letter: /[א-ת]/, zoom: BOOK ? 0.4 : 0.5 };
  var VERSES = 'article.chapter .vrs[id^="v' + (BOOK ? "" : CH + "-") + '"]';
  function num(vrs) { return vrs.id.split("-").pop().replace(/^v/, ""); }
  var SEL = { h: "." + ORIG.line, e: ".eng:not(.fra)", s: ".esp", f: ".fra" };
  var SKIP = ".notelink, .xrefs, .pe, .v-tools, .v-note, .v-editor";
  var LETTERS = /[\p{L}\p{M}]+(?:’\p{L}+)?/gu;
  var PATTERN = { h: GREEK ? /[^\s.,;·:!?()\[\]«»“”"—\-]+/g : /[^\s\-־]+/g, e: LETTERS, s: LETTERS, f: LETTERS };
  var CAN_TINT = !!(window.CSS && CSS.highlights && window.Highlight);
  var NS = "http://www.w3.org/2000/svg";
  var data = null, panel = null, state = null;

  // The words of one verse line, each with the DOM range it occupies.
  function words(vrs, k) {
    var line = vrs.querySelector(SEL[k]);
    if (!line) return [];
    var text = "", at = [], w = document.createTreeWalker(line, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT), n, m, out = [];
    while ((n = w.nextNode())) {
      if (n.nodeType === 1) {                           // a line break (poetry) parts the words on either side
        if (n.tagName === "BR") { text += " "; at.push(null); }
        continue;
      }
      var skip = n.parentNode.closest(SKIP);
      if (skip && line.contains(skip)) continue;
      for (var i = 0; i < n.data.length; i++) { text += n.data[i]; at.push([n, i]); }
    }
    var re = new RegExp(PATTERN[k].source, PATTERN[k].flags);
    while ((m = re.exec(text))) {
      if (k === "h" && !ORIG.letter.test(m[0])) continue;
      var a = at[m.index], b = at[m.index + m[0].length - 1], range = document.createRange();
      range.setStart(a[0], a[1]); range.setEnd(b[0], b[1] + 1);
      out.push({ text: m[0], range: range });
    }
    return out;
  }
  function verseData(vrs) { return data.verses[num(vrs)]; }
  // False when the page's text is no longer the text the matches were made from: then nothing lights.
  function fits(vrs, k, list) {
    var v = verseData(vrs);
    var want = k === "h" ? v.w.map(function (w) { return w.h; }).join(" ") : v[TEXT[K.indexOf(k)]];
    return list.map(function (w) { return w.text; }).join(" ") === want;
  }

  function tint(vrs, hebrew, tapped) {
    if (!CAN_TINT) return;
    var hit = new Highlight(), tap = new Highlight(), v = verseData(vrs);
    ["h", K[L]].forEach(function (k) {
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
    var list = v[TEXT[K.indexOf(k)]].split(" "), out = "", last = -2;
    ix.forEach(function (j) { out += (out ? (j === last + 1 ? " " : " … ") : "") + list[j]; last = j; });
    return out;
  }
  function bare(h) { return h.replace(/[.,;:]+$/, ""); }
  function wordCard(v, hebrew, word) {
    var box = el("div", "ms-word");
    if (!hebrew.length) { box.appendChild(el("p", "ms-added", T.added(word))); return box; }
    hebrew.forEach(function (i) {
      var w = v.w[i], item = el("div", "ms-item"), h = el("div", "ms-heb", bare(w.h));
      h.lang = ORIG.lang; h.dir = ORIG.dir;
      item.appendChild(h);
      item.appendChild(el("div", "ms-gloss", w.g[L]));
      [L, 0, 1, 2].forEach(function (n, at) {      // this page's language first
        if (at && n === L) return;
        var row = el("div", "ms-row"), has = w[K[n]].length;
        row.appendChild(el("span", "ms-lang", T.names[n]));
        row.appendChild(el("span", has ? "ms-phrase" : "ms-none", has ? phrase(v, K[n], w[K[n]]) : T.nothing));
        item.appendChild(row);
      });
      if (w.u) item.appendChild(el("p", "ms-unsure", T.unsure));
      box.appendChild(item);
    });
    return box;
  }

  // The height of a line's centre at x, on the sloping line `box` = [column, line, ...].
  function lineAt(box, x) {
    var l = data.images[box[0]].lines[box[1] - 1];
    return l[1] + (l[3] - l[1]) * (x - l[0]) / (l[2] - l[0]) + (box[4] || 0);
  }
  // A word's outline on the slanted line: box = [column, line, left x, right x, lift] in photo pixels.
  function outline(box) {
    var half = data.images[box[0]].half - 2, x0 = box[2], x1 = box[3];
    var y0 = lineAt(box, x0), y1 = lineAt(box, x1);
    return { x0: x0, x1: x1, top: Math.min(y0, y1) - half, bot: Math.max(y0, y1) + half,
      points: [x0, y0 - half, x1, y1 - half, x1, y1 + half, x0, y0 + half].join(" ") };
  }
  function picture(image) {
    var img = document.createElementNS(NS, "image");
    img.setAttribute("href", image.img); img.setAttribute("width", image.w); img.setAttribute("height", image.h);
    return img;
  }
  function crop(box) {
    var o = outline(box), w = o.x1 - o.x0 + 16, h = o.bot - o.top;
    var svg = document.createElementNS(NS, "svg"), scale = Math.min(ORIG.zoom, 140 / w);
    svg.setAttribute("viewBox", [o.x0 - 8, o.top, w, h].join(" "));
    svg.setAttribute("width", Math.round(w * scale)); svg.setAttribute("height", Math.round(h * scale));
    svg.setAttribute("class", "ms-crop"); svg.setAttribute("aria-hidden", "true");
    svg.appendChild(picture(data.images[box[0]]));
    return svg;
  }
  // What differs, biggest first: the scroll's word and ours side by side.
  function differences(v, pick) {
    var box = el("div", "ms-diffs");
    box.appendChild(el("div", "ms-headline", v.head[L]));
    if (v.damage) box.appendChild(el("p", "ms-damage", v.damage[L]));
    v.diffs.forEach(function (d) {
      var row = el("button", "ms-diff");
      row.type = "button"; row.title = T.find;
      var side = function (label, heb, gloss, image) {
        var c = el("span", "ms-side");
        c.appendChild(el("span", "ms-lang", label));
        if (heb) { var h = el("span", "ms-dheb", heb); h.lang = ORIG.lang; h.dir = ORIG.dir;
          // one very long word is set smaller, so it stays inside its half of the card
          if (heb.normalize("NFD").replace(/[\u0300-\u036f\u0591-\u05c7]/g, "").split(/\s+/).some(function (w) { return w.length > 10; })) h.style.fontSize = "17px";
          c.appendChild(h); }
        c.appendChild(el("span", heb ? "ms-dgloss" : "ms-none", gloss));
        if (image) [].concat(image).forEach(function (one) { c.appendChild(one); });
        row.appendChild(c);
      };
      if (d.sh == null) side(T.theirs, "", T.absent);   // no picture: the word at that spot is a different one
      else side(T.theirs, d.sh, d.sg[L], d.more ? [crop(d.box), crop(d.more)] : crop(d.box));   // a word broken over two lines
      if (!d.o) side(T.ours, "", T.absent);
      else side(T.ours, d.o.map(function (i) { return bare(v.w[i].h); }).join(" "), d.og[L]);
      var why = el("span", "ms-why", d.n[L]);
      if (d.q) why.insertBefore(el("span", "ms-q", T.disputed), why.firstChild);
      row.appendChild(why);
      row.addEventListener("click", function () { pick(d); });
      box.appendChild(row);
    });
    box.appendChild(el("p", "ms-minor", v.minor[L]));
    return box;
  }

  // The columns a verse stands in, in reading order, each with its line numbers.
  function columns(v) {
    var out = [];
    v.lines.forEach(function (p) {
      var last = out[out.length - 1];
      if (!last || last.col !== p[0]) out.push(last = { col: p[0], lines: [] });
      last.lines.push(p[1]);
    });
    return out;
  }
  // One column's photograph, zoomed to the verse's lines (or whole), with those lines marked.
  function drawColumn(holder, v, c, whole, focus) {
    var image = data.images[c.col], room = holder.clientWidth || 320, half = image.half, ys = [];
    c.lines.forEach(function (n) { var l = image.lines[n - 1]; ys.push(l[1], l[3]); });
    var y0 = whole ? 0 : Math.max(0, Math.min.apply(null, ys) - half - 22);
    var y1 = whole ? image.h : Math.min(image.h, Math.max.apply(null, ys) + half + 22);
    var scale = whole ? room / image.w : Math.max(room / image.w, 0.42);
    var svg = document.createElementNS(NS, "svg");
    svg.setAttribute("viewBox", "0 " + y0 + " " + image.w + " " + (y1 - y0));
    svg.setAttribute("width", Math.round(image.w * scale));
    svg.setAttribute("height", Math.round((y1 - y0) * scale));
    svg.setAttribute("role", "img");
    svg.setAttribute("aria-label", T.alt);
    svg.appendChild(picture(image));
    c.lines.forEach(function (n) {
      var l = image.lines[n - 1], p = document.createElementNS(NS, "polygon");
      p.setAttribute("points", [l[0], l[1] - half, l[2], l[3] - half, l[2], l[3] + half, l[0], l[1] + half].join(" "));
      p.setAttribute("class", "ms-line");
      svg.appendChild(p);
    });
    v.diffs.forEach(function (d) {
      [d.box, d.more].forEach(function (box) {
        if (!box || box[0] !== c.col) return;
        var p = document.createElementNS(NS, "polygon");
        p.setAttribute("points", outline(box).points);
        p.setAttribute("class", d === focus ? "ms-mark ms-focus" : "ms-mark");
        svg.appendChild(p);
      });
    });
    holder.appendChild(svg);
    // Centre the word being shown; with none, start at the right, where Hebrew starts.
    holder.scrollLeft = focus && focus.box[0] === c.col ? (focus.box[2] + focus.box[3]) / 2 * scale - room / 2 : ORIG.dir === "rtl" ? holder.scrollWidth : 0;
  }
  // Returns the holder of the focused word, to scroll to.
  function drawPhotos(area, v, whole, focus) {
    area.textContent = "";
    var shown = null;
    columns(v).forEach(function (c) {
      var holder = el("div", "ms-photo");
      area.appendChild(holder);
      drawColumn(holder, v, c, whole, focus);
      if (!shown || (focus && focus.box[0] === c.col)) shown = holder;
    });
    return shown;
  }

  function close() {
    if (!panel) return;
    panel.remove(); panel = null; state = null;
    untint();
    document.body.classList.remove("ms-open");
  }

  function show(vrs, hebrew, tapped, word) {
    var v = verseData(vrs);
    if (!panel) {
      panel = el("aside", "ms-panel" + (ORIG.dir === "ltr" ? " ms-ltr" : ""));
      panel.setAttribute("aria-label", T.scroll);
      document.body.appendChild(panel);
      document.body.classList.add("ms-open");
    }
    state = { vrs: vrs, whole: false, focus: v.diffs[0], area: el("div") };
    panel.textContent = "";
    var head = el("div", "ms-head");
    head.appendChild(el("strong", null, T.ref + num(vrs)));
    var x = el("button", "ms-x", "×");
    x.type = "button"; x.setAttribute("aria-label", T.close); x.addEventListener("click", close);
    head.appendChild(x);
    panel.appendChild(head);
    if (word != null) panel.appendChild(wordCard(v, hebrew, word));

    panel.appendChild(el("div", "ms-title", T.scroll));
    var area = state.area;
    panel.appendChild(differences(v, function (d) {
      state.focus = d;
      drawPhotos(area, v, state.whole, d).scrollIntoView({ block: "nearest", behavior: "smooth" });
    }));
    panel.appendChild(area);
    var whole = data.images[v.lines[0][0]].part ? T.picture : T.whole;   // one picture is only part of a column
    var toggle = el("button", "ms-btn", whole);
    toggle.type = "button";
    toggle.addEventListener("click", function () {
      state.whole = !state.whole;
      toggle.textContent = state.whole ? T.zoom : whole;
      drawPhotos(area, v, state.whole, state.focus);
    });
    panel.appendChild(toggle);
    var where = columns(v).map(function (c) {
      var first = data.images[c.col].first || 1;   // a picture may begin partway down its column
      return T.column(c.col, c.lines[0] + first - 1, c.lines[c.lines.length - 1] + first - 1);
    }).join(L === "fr" ? "\u00a0; " : "; ");
    panel.appendChild(el("p", "ms-small", v.absent ? T.gone(where) : T.lines(where) + (v.diffs.length ? T.boxes : "")));

    var credit = el("p", "ms-small"), image = data.images[v.lines[0][0]];
    var link = function (href, text) { var a = el("a", null, text); a.href = href; a.target = "_blank"; a.rel = "noopener"; return a; };
    if (BOOK && !GREEK) {
      panel.appendChild(el("p", "ms-small", T.about));
      credit.appendChild(link(image.file, T.credit));
      credit.appendChild(document.createTextNode(", "));
      credit.appendChild(link("https://creativecommons.org/licenses/by/4.0/", "CC BY 4.0"));
      credit.appendChild(document.createTextNode("." + T.cut + T.trial));
    } else if (BOOK) {
      panel.appendChild(el("p", "ms-small", T.about));
      credit.appendChild(document.createTextNode(T.photo));
      credit.appendChild(link(image.file, image.by));
      credit.appendChild(document.createTextNode(". " + T.trial));
      if (image.scan) {
        var pages = el("p", "ms-small");
        pages.appendChild(link("https://micwyn.com/read/200694258?p=" + image.scan, T.facsimile + " →"));
        panel.appendChild(pages);
      }
    } else {
      credit.appendChild(document.createTextNode(T.photo(image.by)));
      credit.appendChild(link(image.file, "Wikimedia Commons"));
      credit.appendChild(document.createTextNode(". " + T.words + "MACULA Hebrew Linguistic Datasets, "));
      credit.appendChild(link("https://github.com/Clear-Bible/macula-hebrew/", "github.com/Clear-Bible/macula-hebrew"));
      credit.appendChild(document.createTextNode(" ("));
      credit.appendChild(link("https://creativecommons.org/licenses/by/4.0/", "CC BY 4.0"));
      credit.appendChild(document.createTextNode("). " + T.trial));
    }
    panel.appendChild(credit);

    drawPhotos(area, v, false, state.focus);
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
    if (document.body.classList.contains("hide-heb")) return;   // the original is hidden: plain reading
    if (e.target.closest("a, button, input, textarea, mark.v-w, .v-pop, .v-menu, .ms-panel") || document.querySelector(".v-pop, .v-menu:not([hidden])")) return;
    var line = e.target.closest(SEL.h + ", .eng, .esp"), vrs = line && line.closest(".vrs[id]");
    if (!vrs || !verseData(vrs)) return;
    var k = line.classList.contains(ORIG.line) ? "h" : line.classList.contains("fra") ? "f" : line.classList.contains("eng") ? "e" : "s";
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
      ".ms-on .vrs .heb,.ms-on .vrs .grk,.ms-on .vrs .eng,.ms-on .vrs .esp{cursor:pointer;-webkit-tap-highlight-color:transparent}" +
      ".ms-hint{margin:2px 4px 10px;font-size:13px;color:var(--muted)}" +
      "body.ms-open .mt-app-bar{display:none}" +        // the app card would cover the manuscript picture
      ".ms-open-row{display:flex;justify-content:" + (ORIG.dir === "rtl" ? "flex-end" : "flex-start") + ";margin:3px 0 7px;-webkit-user-select:none;user-select:none}" +
      "body.hide-heb .ms-open-row,body.hide-heb .ms-hint{display:none}" +
      "body.hide-heb .ms-on .vrs .eng,body.hide-heb .ms-on .vrs .esp{cursor:auto}" +
      ".ms-open-btn{min-height:32px;font:inherit;font-size:12px;color:var(--muted);background:none;border:1px solid var(--border);border-radius:999px;padding:4px 11px;cursor:pointer}" +
      ".ms-open-btn:hover,.ms-btn:hover{color:var(--text);border-color:var(--gold)}" +
      ".ms-panel{position:fixed;z-index:55;box-sizing:border-box;overflow-y:auto;overscroll-behavior:contain;background:var(--bg1);color:var(--text);border:1px solid var(--border);padding:0 16px 16px;top:12px;bottom:12px;right:12px;width:420px;border-radius:14px;box-shadow:0 10px 36px rgba(0,0,0,.35)}" +
      ".ms-head{position:sticky;top:0;z-index:1;display:flex;justify-content:space-between;align-items:center;background:var(--bg1);padding:8px 0 6px}" +
      ".ms-x{font-size:24px;line-height:1;min-width:44px;min-height:40px;background:none;border:0;color:var(--muted);cursor:pointer}" +
      ".ms-word{border-bottom:1px solid var(--border);margin-bottom:12px;padding-bottom:6px}" +
      ".ms-item{margin-bottom:8px}.ms-heb{font-family:'SBL Hebrew','Ezra SIL','Frank Ruehl','Times New Roman',serif;font-size:28px;line-height:1.5;text-align:right}" +
      ".ms-gloss{font-size:13px;color:var(--muted);margin-bottom:6px}.ms-row{display:flex;gap:10px;font-size:15px;line-height:1.6}" +
      ".ms-lang{flex:0 0 62px;font-size:12px;color:var(--muted);padding-top:2px}.ms-phrase{font-weight:600}.ms-none{color:var(--muted);font-style:italic}" +
      ".ms-unsure,.ms-added{font-size:13px;margin:6px 0}.ms-unsure{color:var(--muted)}" +
      ".ms-title{font-size:12.5px;color:var(--muted);margin-bottom:4px}" +
      ".ms-headline{font-size:16.5px;line-height:1.35;font-weight:700;margin:0 0 8px}" +
      ".ms-damage{font-size:13px;line-height:1.5;margin:0 0 8px;padding:6px 10px;border-left:3px solid var(--gold)}" +
      ".ms-diff{display:grid;grid-template-columns:1fr 1fr;gap:4px 10px;width:100%;margin:0 0 8px;padding:8px 10px;font:inherit;text-align:left;color:var(--text);background:var(--bg2);border:1px solid var(--border);border-radius:10px;cursor:pointer}" +
      ".ms-diff:hover{border-color:var(--gold)}.ms-side{display:flex;flex-direction:column;gap:2px;align-items:flex-start;min-width:0}.ms-side .ms-lang{flex:none;padding:0}" +
      ".ms-crop{display:block;border-radius:4px}.ms-dheb{font-family:'SBL Hebrew','Ezra SIL','Frank Ruehl','Times New Roman',serif;font-size:23px;line-height:1.35;max-width:100%;overflow-wrap:anywhere}" +
      ".ms-dgloss{font-size:14px;line-height:1.35;font-weight:600}.ms-why{grid-column:1/-1;font-size:13px;line-height:1.5}" +
      ".ms-q{font-size:11px;font-weight:700;border:1px solid var(--gold);color:var(--gold);border-radius:999px;padding:0 7px;margin-right:6px}" +
      ".ms-minor{font-size:13px;line-height:1.5;color:var(--muted);margin:0 0 6px}" +
      ".ms-photo{margin-top:8px;overflow:auto;border-radius:8px;border:1px solid var(--border);direction:ltr}.ms-photo svg{display:block}" +
      ".ms-line{fill:rgba(232,180,40,.10);stroke:#b07a00;stroke-width:3}" +
      ".ms-mark{fill:none;stroke:#b3261e;stroke-width:6}.ms-focus{fill:rgba(179,38,30,.10);stroke-width:10}" +
      ".ms-btn{margin-top:8px;font:inherit;font-size:13px;color:var(--muted);background:var(--bg2);border:1px solid var(--border);border-radius:999px;padding:7px 14px;cursor:pointer}" +
      ".ms-small{font-size:11.5px;line-height:1.55;color:var(--muted);margin:8px 0 0;overflow-wrap:anywhere}" +
      "@media (min-width:1000px){body.ms-open .wrap{margin-left:max(12px,calc((100% - 444px - 760px)/2));margin-right:444px}}" +
      "@media (max-width:999px){.ms-panel{left:0;right:0;top:auto;bottom:0;width:auto;max-height:62vh;border-radius:16px 16px 0 0;padding-bottom:calc(16px + env(safe-area-inset-bottom))}body.ms-open{padding-bottom:62vh}}" +
      "@media (max-width:700px){.ms-panel{bottom:calc(62px + env(safe-area-inset-bottom));max-height:58vh;padding:0 12px 16px}" +
      ".ms-head{padding:2px 0}.ms-item{margin-bottom:4px}.ms-heb{float:right;font-size:26px;margin-left:12px}.ms-gloss{padding-top:6px;margin-bottom:2px}" +
      ".ms-row{font-size:14px;line-height:1.45}.ms-word{display:flow-root;margin-bottom:8px}.ms-title{font-size:12px;margin-bottom:2px}.ms-headline{font-size:15.5px;margin-bottom:6px}}" +
      ".ms-ltr .ms-heb{text-align:left}@media (max-width:700px){.ms-ltr .ms-heb{float:left;margin:0 12px 0 0}}";
    document.head.appendChild(css);
  }

  function start(d) {
    data = d;
    var verses = document.querySelectorAll(VERSES);
    if (!verses.length) return;
    styles();
    verses[0].closest("article.chapter").classList.add("ms-on");
    // For tools/manuscript/check.py: the lines whose wording no longer matches the data (nothing lights there).
    window.msMisfits = function () {
      var bad = [];
      verses.forEach(function (vrs) {
        ["h", K[L]].forEach(function (k) {
          if (!verseData(vrs) || !fits(vrs, k, words(vrs, k))) bad.push(vrs.id + " " + k);
        });
      });
      return bad;
    };
    var hint = el("p", "ms-hint", T.hint);
    verses[0].parentNode.insertBefore(hint, verses[0]);
    verses.forEach(function (vrs) {
      if (!verseData(vrs)) return;
      var b = el("button", "ms-open-btn", T.open);
      b.type = "button";
      b.addEventListener("click", function () { show(vrs, [], null, null); });
      // Directly under the original line, above the translation; outside the line itself, so that
      // Listen, copy and share (which read only the line) never take its words.
      var row = el("div", "ms-open-row"), orig = vrs.querySelector("." + ORIG.line);
      row.dir = "ltr";
      row.appendChild(b);
      if (orig) orig.parentNode.insertBefore(row, orig.nextSibling);
      else (vrs.querySelector(".vbody") || vrs).appendChild(row);
    });
    // Hiding the original hides the hint and these buttons (the style below) and shuts an open panel.
    new MutationObserver(function () {
      if (panel && document.body.classList.contains("hide-heb")) close();
    }).observe(document.body, { attributes: true, attributeFilter: ["class"] });
    document.addEventListener("click", onClick);
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
    var wait;
    window.addEventListener("resize", function () {
      clearTimeout(wait);
      wait = setTimeout(function () {
        if (panel) drawPhotos(state.area, verseData(state.vrs), state.whole, state.focus);
      }, 200);
    });
  }

  fetch("manuscript/" + (BOOK || "scroll-" + CH) + ".json?v=" + VER)
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(start)
    .catch(function () {});   // no data, nothing added: the page reads as before
})();
