// reader-notes.js — the reader's own margin.
//
// Lets a visitor highlight verses in colour, keep a private note on any verse or
// on the whole chapter, and share/copy a verse (link or text, native share sheet
// on mobile). EVERYTHING lives in the reader's own browser via localStorage —
// nothing is uploaded, no account, no server. An "Export / Import" pair backs the
// notes up to a file, since localStorage is per-browser and dies if site data is
// cleared.
//
// It runs on every page but no-ops instantly unless the page actually has verses
// (`.vrs[id]`), so the Library/Encyclopedia/About pages are untouched.
//
// It speaks whichever language the page is in: `<html lang="es">` swaps the whole
// string table (see T) AND the verse-line selector (`.esp` rather than `.eng`).
// A verse is one verse in both editions, so a note taken on either side of the
// 🌐 toggle is the same note (see KEY_PATH).
//
// All storage goes through the tiny load/save/get/set interface below; the UI never
// touches localStorage directly.
//
// Selecting words in a verse opens a small card (2026-12-24, AR-1630): highlight or note exactly those words, ask Micwyn, or
// discuss the verse. Such a row sits beside the verse's own, under a key of its own, and never touches it.
//
// Since 2026-12-24 (AR-1627) a reader MAY press "Sign in with Micwyn" in a verse's ⋯
// menu: their notes and highlights are then also kept in their Micwyn account, on every
// device they connect. That code is a file of its own, micwyn-sync.js, fetched only when
// a reader connects or already has: for everyone else nothing here sends anything. It
// reaches the notebook only through window.mlNotes (below), and this browser's copy
// stays, whatever happens to the account.
(function () {
  "use strict";

  var verses = document.querySelectorAll(".vrs[id]");
  if (!verses.length) return; // not a chapter page — do nothing

  // ---------------------------------------------------------------- storage ---
  var STORE_KEY = "ml-annotations-v1";
  var PATH = location.pathname; // e.g. "/genesis-1.html" — portable, matches the share URL

  // ⚠ PATH is the page; KEY_PATH is the VERSE. Sharing must link to the edition
  // you are actually reading, but a note belongs to the verse, not to the
  // language you happened to read it in — so storage drops the ".es". Until
  // 2026-08-19 the key was PATH itself, which gave the same verse two separate
  // notebooks and made the 🌐 toggle look like it had wiped the reader's margin.
  var KEY_PATH = PATH.replace(/\.es\.html$/, ".html");

  function loadAll() {
    try { return JSON.parse(localStorage.getItem(STORE_KEY)) || {}; }
    catch (e) { return {}; }
  }
  var unsaved = false;   // the last write didn't fit: what's in memory is newer than what's stored
  function saveAll(obj) {
    try { localStorage.setItem(STORE_KEY, JSON.stringify(obj)); unsaved = false; return true; }
    catch (e) { unsaved = true; return false; } // quota / private-mode — fail quietly, never throw
  }
  var data = loadAll();
  // The notebook as it is now: another tab (or a sync) may have written since this page
  // opened, and saving this page's older copy over it would lose those notes.
  function latest() {
    try {
      var raw = unsaved ? null : localStorage.getItem(STORE_KEY);
      if (raw) return JSON.parse(raw) || data;
    } catch (e) {}
    return data;
  }

  function keyFor(verseId) { return KEY_PATH + "#" + verseId; }
  function get(verseId) { return data[keyFor(verseId)] || null; }
  function set(verseId, patch) {
    var k = keyFor(verseId);
    data = latest();
    var next = Object.assign({}, data[k] || {}, patch, { updated: Date.now() });
    if (!next.note) delete next.note;
    if (!next.color) delete next.color;
    if (!next.note && !next.color) { delete data[k]; } // fully cleared → drop the row
    else data[k] = next;
    saveAll(data);
    document.dispatchEvent(new CustomEvent("ml:notes-changed"));
  }
  // ---- one-time migration: two per-edition notebooks -> one per verse -------
  // LOSSLESS BY CONSTRUCTION. Where only one edition holds a row it simply moves
  // across. Where BOTH do, the newer one leads and the older is kept underneath
  // it rather than dropped — a reader must never lose words they wrote to a
  // migration they did not ask for. Nothing is deleted from the merged store, so
  // reverting this commit only hides the Spanish rows behind the English key
  // again; it cannot destroy them.
  function mergeRows(a, b) {
    var newer = (a.updated || 0) >= (b.updated || 0) ? a : b;
    var older = newer === a ? b : a;
    var out = Object.assign({}, older, newer);   // newer wins field by field
    if (older.note && newer.note && older.note !== newer.note) {
      out.note = newer.note + "\n\n" + older.note;
    }
    return out;
  }
  (function migrateEditionKeys() {
    var legacy = Object.keys(data).filter(function (k) { return k.indexOf(".es.html#") > -1; });
    if (!legacy.length) return;
    legacy.forEach(function (k) {
      var to = k.replace(".es.html#", ".html#");
      var row = data[k];
      data[to] = data[to] ? mergeRows(row, data[to]) : row;
      delete data[k];
    });
    saveAll(data);   // a failed write (quota / private mode) just retries next load
  })();

  // ------------------------------------------------------------------ i18n ---
  // The Spanish edition sets <html lang="es">; every other page on either site
  // is lang="en" (share.js branches on this same one line). The Spanish site is
  // a first-class page, not a courtesy translation, so EVERYTHING a reader can
  // see here is in T — labels, toasts, aria-labels, the shared text and the image
  // card's wordmark. What deliberately does NOT branch: the localStorage keys,
  // the /v/ stub URLs and the download filenames, which stay language-neutral so
  // the two editions can never disagree about an identity.
  var ES = (document.documentElement.lang || "").toLowerCase().indexOf("es") === 0;

  var STRINGS = {
    en: {
      brand: "Mister Translation",
      markA: "MiSTeR ", markB: "Translation",
      colors: [
        { id: "amber",  label: "Gold" },
        { id: "green",  label: "Green" },
        { id: "blue",   label: "Blue" },
        { id: "rose",   label: "Rose" },
        { id: "purple", label: "Violet" }
      ],
      highlightAs: function (c) { return "Highlight " + c; },
      noHighlight: "No highlight",
      removeHighlight: "Remove highlight",
      toolsFor: function (r) { return "Notes & sharing for " + r; },
      edit: "edit",
      noteOn: function (r) { return "Your note on " + r + ". Only you can see it."; },
      save: "Save", del: "Delete", cancel: "Cancel",
      noteSaved: "Note saved", noteDeleted: "Note deleted",
      addNote: "Private note", editNote: "Edit private note",
      chapterNote: "📝 Private note on this chapter",
      post: "💬 Post this note publicly…", discuss: "💬 Discuss publicly",
      selected: "What to do with the selected words",
      ask: "✨ Ask Micwyn",
      connect: "Sign in with Micwyn", connectWhy: "to have your notes on every device",
      connected: "✓ Kept in your Micwyn account", disconnect: "Disconnect",
      offline: "Couldn't reach Micwyn. Your notes are safe in this browser.",
      share: "🔗 Share",
      shareImage: "🖼 Share as image",
      copyVerse: "📋 Copy verse",
      highlighted: "Highlighted", highlightCleared: "Highlight removed",
      copied: "Copied", verseCopied: "Verse copied", linkCopied: "Link copied",
      chapterLinkCopied: "Chapter link copied",
      cardAlt: function (r) { return r + " — shareable card"; },
      cardCap: function (r) { return r + " · save or share this card"; },
      shareBtn: "Share", download: "Download", close: "Close",
      imageDownloaded: "Image downloaded"
    },
    es: {
      brand: "La Traducción Mister",
      markA: "La Traducción ", markB: "Mister",
      colors: [
        { id: "amber",  label: "Oro" },
        { id: "green",  label: "Verde" },
        { id: "blue",   label: "Azul" },
        { id: "rose",   label: "Rosa" },
        { id: "purple", label: "Violeta" }
      ],
      highlightAs: function (c) { return "Resaltar en " + c.toLowerCase(); },
      noHighlight: "Sin resaltado",
      removeHighlight: "Quitar el resaltado",
      toolsFor: function (r) { return "Notas y compartir: " + r; },
      edit: "editar",
      noteOn: function (r) { return "Tu nota sobre " + r + ". Solo tú puedes verla."; },
      save: "Guardar", del: "Borrar", cancel: "Cancelar",
      noteSaved: "Nota guardada", noteDeleted: "Nota borrada",
      addNote: "Nota privada", editNote: "Editar la nota privada",
      chapterNote: "📝 Nota privada sobre este capítulo",
      post: "💬 Publicar esta nota…", discuss: "💬 Comentar en público",
      selected: "Qué hacer con las palabras seleccionadas",
      ask: "✨ Preguntar a Micwyn",
      connect: "Iniciar sesión con Micwyn", connectWhy: "para tener tus notas en todos tus dispositivos",
      connected: "✓ En tu cuenta de Micwyn", disconnect: "Desconectar",
      offline: "No se pudo conectar con Micwyn. Tus notas siguen a salvo en este navegador.",
      share: "🔗 Compartir",
      shareImage: "🖼 Compartir como imagen",
      copyVerse: "📋 Copiar el versículo",
      highlighted: "Resaltado", highlightCleared: "Resaltado quitado",
      copied: "Copiado", verseCopied: "Versículo copiado",
      linkCopied: "Enlace copiado",
      chapterLinkCopied: "Enlace del capítulo copiado",
      cardAlt: function (r) { return r + " — tarjeta para compartir"; },
      cardCap: function (r) { return r + " · guarda o comparte esta tarjeta"; },
      shareBtn: "Compartir", download: "Descargar", close: "Cerrar",
      imageDownloaded: "Imagen descargada"
    }
  };
  var T = ES ? STRINGS.es : STRINGS.en;

  // The verse line: ".eng" on the English edition, ".esp" on the Spanish one.
  // Before this existed the widget looked only for ".eng", so on EVERY Spanish
  // page "Copy verse" copied a reference with no verse attached to it and
  // "Share as image" rendered an empty card (found 2026-08-19).
  var LINE_SEL = ES ? ".esp" : ".eng";
  function verseLine(vrs) {
    return vrs.querySelector(LINE_SEL) || vrs.querySelector(".eng, .esp");
  }

  // ------------------------------------------------------------- references ---
  var COLORS = T.colors;

  // "/genesis-1.html" -> { book:"Genesis", ch:1 }; the verse number comes from the id.
  // The Spanish twin of a chapter is served as "<stem>.es.html", so the raw
  // filename stem is "jeremiah-23.es". Strip that suffix before parsing: without
  // it every Spanish page read its chapter as "23.es" (wrong ref on every note
  // label and share title) AND built its per-verse share link as
  // /v/jeremiah-23.es-5.html, which is a 404 — the real stubs are language-neutral
  // (/v/jeremiah-23-5.html). Found 2026-07-29 by looking at a rendered ES page.
  function baseStem() {
    return PATH.replace(/^.*\//, "").replace(/\.html$/, "").replace(/\.es$/, "");
  }
  function bookChapter() {
    var stem = baseStem();                                       // "genesis-1"
    var i = stem.lastIndexOf("-");
    var bookSlug = i < 0 ? stem : stem.slice(0, i);
    var ch = i < 0 ? "" : stem.slice(i + 1);
    var book = bookSlug.replace(/(^|-)([a-z])/g, function (_, sep, c) {
      return (sep ? " " : "") + c.toUpperCase();
    });
    return { book: book, ch: ch };
  }
  var BC = bookChapter();
  // The reference a reader SEES. The Spanish page's own <title> already carries
  // the localized book name ("Números 14 — La Traducción Mister"), so read it from
  // there rather than duplicating build.py's 66-entry ES_BOOK map in JS, where a
  // copy could silently drift. BC stays the source of truth for URLs and storage
  // keys. Falls back to BC unless the title's head really does end in this
  // chapter's number — which also quietly fixes the English side's slug-derived
  // "Song Of Solomon" to the title's own "Song of Solomon".
  var REF = (function () {
    var fallback = BC.book + " " + BC.ch;
    var head = (document.title || "").split("—")[0].trim();
    if (!head || !/^\d+$/.test(BC.ch)) return fallback;
    return new RegExp("(^|\\s)" + BC.ch + "$").test(head) ? head : fallback;
  })();
  function verseNum(verseId) {
    var m = /(\d+)$/.exec(verseId); // "v3" -> 3, "v11-5" -> 5
    return m ? m[1] : "";
  }
  function refOf(verseId) {
    var v = verseNum(baseOf(verseId)), to = isWords(verseId) && (get(verseId) || {}).to;
    return REF + (v ? ":" + v + (to ? "–" + to : "") : "");
  }
  // A row on words selected in a verse (see "words selected" below) is named "v3-16~e1a2b3c4d"; its verse is "v3-16".
  function isWords(id) { return id.indexOf("~") > 0; }
  function baseOf(id) { return id.split("~")[0]; }
  // Share the /v/ stub, not the raw #fragment: the stub carries this verse's own
  // Open Graph tags so the link unfurls with the verse text, then redirects a human
  // straight to the chapter anchor. STEM matches build.py's chapter_filename stem.
  var STEM = baseStem();                                       // "genesis-1"
  // ⚠ The STEM is language-neutral, but the STUB is not. Each edition has its own
  // (`numbers-14-1.html` / `numbers-14-1.es.html`) carrying that edition's verse in
  // its Open Graph card and redirecting to that edition's chapter. Sharing the
  // neutral one from a Spanish page — which is what happened until 2026-08-19 —
  // handed the recipient the English verse and dropped them on the English page.
  var STUB_SFX = ES ? ".es" : "";
  function urlFor(verseId) {
    return location.origin + "/v/" + STEM + "-" + verseNum(verseId) + STUB_SFX + ".html";
  }

  // Clean text of a verse, in whichever language this edition is — drops the
  // "note" link, any cross-ref chips and the 💬/🔗 counts of agorai-verses.js, keeps the words (including linked
  // entity words), collapses whitespace.
  var CHROME = ".notelink, .xrefs, .vclip, .v-tools, .v-note, .v-editor, .agv-bub";
  function verseText(vrs) {
    var line = verseLine(vrs);
    if (!line) return "";
    var clone = line.cloneNode(true);
    clone.querySelectorAll(CHROME)
      .forEach(function (n) { n.remove(); });
    return (clone.textContent || "").replace(/\s+/g, " ").trim();
  }

  // ---------------------------------------------------------------- toast ----
  var toastEl = null, toastTimer = null;
  function toast(msg) {
    if (!toastEl) {
      toastEl = document.createElement("div");
      toastEl.className = "ml-toast";
      document.body.appendChild(toastEl);
    }
    toastEl.textContent = msg;
    toastEl.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toastEl.classList.remove("show"); }, 1700);
  }
  function copyText(text, okMsg) {
    var done = function () { toast(okMsg || T.copied); };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () { legacyCopy(text, done); });
    } else { legacyCopy(text, done); }
  }
  function legacyCopy(text, done) {
    var ta = document.createElement("textarea");
    ta.value = text; ta.style.position = "fixed"; ta.style.opacity = "0";
    document.body.appendChild(ta); ta.select();
    try { document.execCommand("copy"); done(); } catch (e) {}
    document.body.removeChild(ta);
  }

  // ------------------------------------------------------- per-verse UI ------
  function applyColor(vrs, color) {
    if (color) vrs.setAttribute("data-hl", color);
    else vrs.removeAttribute("data-hl");
  }

  // Render (or refresh) the saved-note block that shows under a verse.
  function renderNote(vrs, verseId) {
    var body = vrs.querySelector(".vbody") || vrs;
    if (isWords(verseId)) return paintWords();
    var existing = vrs.querySelector(".v-note:not(.v-wn)");
    var rec = get(verseId);
    var noteText = rec && rec.note;
    if (!noteText) { if (existing) existing.remove(); refreshTrigger(vrs, verseId); return; }
    if (!existing) {
      existing = document.createElement("div");
      existing.className = "v-note";
      existing.addEventListener("click", function () { openEditor(vrs, verseId); });
      body.insertBefore(existing, body.querySelector(".v-wn"));
    }
    existing.innerHTML = '<span class="v-note-ic">📝</span><span class="v-note-tx"></span>' +
      '<span class="v-note-edit">' + T.edit + "</span>";
    existing.querySelector(".v-note-tx").textContent = noteText;
    refreshTrigger(vrs, verseId);
  }

  // The little "⋯" opener button appended to each verse.
  function refreshTrigger(vrs, verseId) {
    var t = vrs.querySelector(".v-tools");
    if (!t) return;
    var rec = get(verseId);
    t.classList.toggle("has-note", !!(rec && rec.note));
    t.classList.toggle("has-hl", !!(rec && rec.color));
  }

  // The inline note editor (textarea + save / delete).
  // words: for a new note on selected words, what the row must say about them ({ quote, before, after } or { quote, to }).
  function openEditor(vrs, verseId, words) {
    closeMenu();
    var body = vrs.querySelector(".vbody") || vrs;
    if (vrs.querySelector(".v-editor")) { vrs.querySelector(".v-ta").focus(); return; }
    var rec = get(verseId) || {};
    words = words || (isWords(verseId) ? rec : null);
    var wrap = document.createElement("div"), ref = words && words.to ? REF + ":" + verseNum(baseOf(verseId)) + "–" + words.to : refOf(verseId);
    wrap.className = "v-editor";
    wrap.innerHTML =
      '<textarea class="v-ta" rows="3" placeholder="' +
        T.noteOn(ref).replace(/"/g, "&quot;") + '"></textarea>' +
      '<div class="v-ed-row">' +
        '<button class="v-btn v-save">' + T.save + "</button>" +
        '<button class="v-btn v-del">' + T.del + "</button>" +
        '<button class="v-btn v-cancel">' + T.cancel + "</button>" +
        // Only where the page has a public conversation (agorai-verses.js), and never automatic: Micwyn opens with the note in the box, and the
        // reader posts it there, by name or anonymously, or not at all.
        (window.mlAgorai ? '<button class="v-btn v-cancel v-pub">' + T.post + "</button>" : "") +
      "</div>";
    if (words) {
      var on = document.createElement("div");
      on.className = "v-wq"; on.textContent = words.to ? ref : "“" + words.quote + "”";
      wrap.insertBefore(on, wrap.firstChild);
    }
    body.appendChild(wrap);
    var ta = wrap.querySelector(".v-ta");
    ta.value = rec.note || "";
    ta.focus();
    ta.setSelectionRange(ta.value.length, ta.value.length);
    wrap.querySelector(".v-save").addEventListener("click", function () {
      set(verseId, Object.assign({}, get(verseId) ? null : words, { note: ta.value.trim() }));
      wrap.remove(); renderNote(vrs, verseId); toast(T.noteSaved);
    });
    wrap.querySelector(".v-del").addEventListener("click", function () {
      set(verseId, { note: "" });
      wrap.remove(); renderNote(vrs, verseId); toast(T.noteDeleted);
    });
    wrap.querySelector(".v-cancel").addEventListener("click", function () { wrap.remove(); });
    var pub = wrap.querySelector(".v-pub");
    if (pub) pub.addEventListener("click", function () {
      var text = ta.value.trim();
      if (!text) { ta.focus(); return; }
      wrap.querySelector(".v-save").click();
      document.dispatchEvent(new CustomEvent("ml:discuss", { detail: { verseId: baseOf(verseId), to: words && words.to,
        draft: words && !words.to ? "“" + words.quote + "”\n\n" + text : text } }));
    });
    ta.addEventListener("keydown", function (e) {
      if (e.key === "Escape") wrap.remove();
      if ((e.metaKey || e.ctrlKey) && e.key === "Enter") wrap.querySelector(".v-save").click();
    });
  }

  // ----------------------------------------------------- shared popover ------
  var menu = null;
  function closeMenu() {
    if (menu) { menu.remove(); menu = null; }
    document.removeEventListener("keydown", onMenuKey, true);
    document.removeEventListener("click", onOutside, true);
  }
  function onMenuKey(e) { if (e.key === "Escape") closeMenu(); }
  function onOutside(e) { if (menu && !menu.contains(e.target) && !e.target.closest(".v-tools")) closeMenu(); }

  function openMenu(trigger, vrs, verseId) {
    closeMenu();
    var rec = get(verseId) || {};
    menu = document.createElement("div");
    menu.className = "v-menu";

    // colour swatches
    var swatches = COLORS.map(function (c) {
      var on = rec.color === c.id ? " on" : "";
      return '<button class="v-sw v-sw-' + c.id + on + '" data-color="' + c.id +
        '" title="' + c.label + '" aria-label="' + T.highlightAs(c.label) + '"></button>';
    }).join("");
    var clearOn = rec.color ? "" : " v-sw-off";
    swatches += '<button class="v-sw v-sw-clear' + clearOn + '" data-color="" title="' +
      T.noHighlight + '" aria-label="' + T.removeHighlight + '">✕</button>';

    menu.innerHTML =
      '<div class="v-menu-ref">' + refOf(verseId).replace(/</g, "&lt;") + "</div>" +
      '<div class="v-sw-row">' + swatches + "</div>" +
      '<div class="v-menu-acts">' +
        '<button class="v-mi" data-act="note">📝 ' + (rec.note ? T.editNote : T.addNote) + "</button>" +
        '<button class="v-mi" data-act="ask">' + T.ask + "</button>" +
        // Public discussion lives on Micwyn (agorai-verses.js), not here. Offered only where that script is active.
        (window.mlAgorai ? '<button class="v-mi" data-act="discuss">' + T.discuss + "</button>" : "") +
        '<button class="v-mi" data-act="share">' + T.share + "</button>" +
        '<button class="v-mi" data-act="image">' + T.shareImage + "</button>" +
        '<button class="v-mi" data-act="copytext">' + T.copyVerse + "</button>" +
      "</div>" +
      '<div class="v-menu-acts" style="margin-top:6px">' + (isConnected()
        ? '<div style="font-size:12px;color:var(--muted);padding:4px 8px">' + T.connected + "</div>" +
          '<button class="v-mi" data-act="disconnect">' + T.disconnect + "</button>"
        : '<button class="v-mi" data-act="connect">☁️ ' + T.connect +
          '<span style="display:block;font-size:11.5px;color:var(--muted)">' + T.connectWhy + "</span></button>") +
      "</div>";

    document.body.appendChild(menu);
    positionMenu(trigger);

    menu.querySelectorAll(".v-sw").forEach(function (b) {
      b.addEventListener("click", function () {
        var color = b.getAttribute("data-color");
        set(verseId, { color: color });
        applyColor(vrs, color); refreshTrigger(vrs, verseId);
        closeMenu();
        toast(color ? T.highlighted : T.highlightCleared);
      });
    });
    menu.querySelectorAll(".v-mi").forEach(function (b) {
      b.addEventListener("click", function () {
        var act = b.getAttribute("data-act");
        closeMenu();
        if (act === "note") openEditor(vrs, verseId);
        else if (act === "ask") askMicwyn(verseText(vrs), refOf(verseId), verseId);
        else if (act === "connect") {
          // The window opens in the click itself (later, browsers block it); micwyn-sync.js then takes it to Micwyn.
          var win = window.open("", "micwyn-connect", "popup,width=500,height=720");
          loadSync(function (sync) { sync.connect(win); }, function () { if (win) win.close(); toast(T.offline); });
        }
        else if (act === "disconnect") loadSync(function (sync) { sync.disconnect(); }, function () { toast(T.offline); });
        else if (act === "share") shareVerse(vrs, verseId);
        else if (act === "image") shareImage(vrs, verseId);
        else if (act === "discuss") {
          document.dispatchEvent(new CustomEvent("ml:discuss", { detail: { verseId: verseId } }));
        }
        else if (act === "copytext") {
          copyText(verseText(vrs) + "\n— " + refOf(verseId) + ", " + T.brand + "\n" + urlFor(verseId),
            T.verseCopied);
        }
      });
    });

    setTimeout(function () {
      document.addEventListener("keydown", onMenuKey, true);
      document.addEventListener("click", onOutside, true);
    }, 0);
  }

  function positionMenu(trigger) {
    var r = trigger.getBoundingClientRect();
    var mw = menu.offsetWidth, mh = menu.offsetHeight;
    var top = window.scrollY + r.bottom + 6;
    var left = window.scrollX + r.right - mw;
    if (left < 8) left = 8;
    var maxLeft = window.scrollX + document.documentElement.clientWidth - mw - 8;
    if (left > maxLeft) left = maxLeft;
    // flip above if it would run off the bottom of the viewport
    if (r.bottom + mh + 10 > window.innerHeight && r.top - mh - 6 > 0) {
      top = window.scrollY + r.top - mh - 6;
    }
    menu.style.top = top + "px";
    menu.style.left = left + "px";
  }

  // Micwyn's Ask page with the verse filled in; nothing is asked until the reader sends it there.
  function askMicwyn(words, ref, verseId) {
    var q = "\n\n“" + words.slice(0, 1200) + "”\n\n[" + ref + "](" + location.origin + PATH + "#" + verseId + ")";
    window.open("https://micwyn.com/ask?q=" + encodeURIComponent(q), "_blank", "noopener");
  }

  function shareVerse(vrs, verseId) {
    var url = urlFor(verseId);
    var ref = refOf(verseId);
    var txt = verseText(vrs);
    if (navigator.share) {
      navigator.share({
        title: ref + " — " + T.brand,
        text: txt + "\n— " + ref,
        url: url
      }).catch(function () {}); // user cancelled — ignore
    } else {
      copyText(url, T.linkCopied);
    }
  }

  // ---------------------------------------------- words selected in a verse --
  // A highlight or note on selected words (AR-1630) is a row of its own: "/john-3.html#v3-16~e1a2b3c4d" is the verse, the language of
  // the words (e English, s Spanish, o the Hebrew or Greek) and a random name. The row says which words: { quote, before, after }. A
  // selection that runs over several verses belongs to those verses, not to words: { quote, to: 18 }, kept under the first of them.
  // The other edition has other words, and a translation can be revised: where a row's words aren't on the page, nothing is marked by
  // guesswork; the row shows under its verse, with its words quoted. It is never dropped.
  var LINES = { e: ".eng", s: ".esp", o: ".heb, .grk" }, MAX_RUN = 40;
  // A line's words with the spaces evened out, and where in the page each letter stands.
  function readLine(line) {
    var text = "", at = [], w = document.createTreeWalker(line, NodeFilter.SHOW_TEXT), n;
    while ((n = w.nextNode())) {
      var chrome = n.parentNode.closest(CHROME);
      if (chrome && line.contains(chrome)) continue;
      for (var i = 0; i < n.data.length; i++) {
        var c = /\s/.test(n.data[i]) ? " " : n.data[i];
        if (c === " " && (!text || text[text.length - 1] === " ")) continue;
        text += c; at.push([n, i]);
      }
    }
    return { text: text, at: at };
  }
  // Where a row's words stand in their line now, or null. The same words twice in a verse: the letters around them say which.
  function findWords(vrs, id, rec) {
    var line = !rec.to && rec.quote && vrs.querySelector(LINES[id.split("~")[1][0]]);
    if (!line) return null;
    var L = readLine(line), best = null, top = -1;
    for (var i = L.text.indexOf(rec.quote); i >= 0; i = L.text.indexOf(rec.quote, i + 1)) {
      var b = rec.before || "", a = rec.after || "", n = 0, m = 0;
      while (n < b.length && L.text[i - 1 - n] === b[b.length - 1 - n]) n++;
      while (m < a.length && L.text[i + rec.quote.length + m] === a[m]) m++;
      if (n + m > top) { top = n + m; best = { at: L.at, from: i, end: i + rec.quote.length }; }
    }
    return best;
  }
  function markWords(place, id, color) {
    var runs = [];
    for (var i = place.from; i < place.end; i++) {
      var p = place.at[i], last = runs[runs.length - 1];
      if (last && last.n === p[0]) last.b = p[1] + 1; else runs.push({ n: p[0], a: p[1], b: p[1] + 1 });
    }
    runs.forEach(function (r) {
      var m = document.createElement("mark"), range = document.createRange();
      m.className = "v-w"; m.setAttribute("data-w", id); if (color) m.setAttribute("data-c", color);
      range.setStart(r.n, r.a); range.setEnd(r.n, r.b); range.surroundContents(m);
    });
  }
  function lastOf(id, rec) { return rec && rec.to ? baseOf(id).replace(/\d+$/, rec.to) : baseOf(id); }   // a run's note shows under its last verse
  function hostOf(id, rec) { return document.getElementById(isWords(id) ? lastOf(id, rec) : id) || document.getElementById(baseOf(id)); }
  function wordRows() {   // this chapter's, by the verse they show under, oldest first (the newest colour on top)
    var by = {};
    Object.keys(data).forEach(function (k) {
      if (!isWords(k) || k.indexOf(KEY_PATH + "#") !== 0) return;
      var id = k.slice(KEY_PATH.length + 1), at = hostOf(id, data[k]);
      if (at) (by[at.id] = by[at.id] || []).push({ id: id, rec: data[k] });
    });
    Object.keys(by).forEach(function (v) { by[v].sort(function (a, b) { return (a.rec.updated || 0) - (b.rec.updated || 0); }); });
    return by;
  }
  var painted = {};
  function paintWords() {
    var by = wordRows();
    Object.keys(Object.assign({}, painted, by)).forEach(function (v) {
      var rows = by[v] || [], now = JSON.stringify(rows), vrs = document.getElementById(v), body = vrs.querySelector(".vbody") || vrs;
      if (painted[v] === now) return;   // nothing new here: leave the page (and a selection in it) alone
      if (rows.length) painted[v] = now; else delete painted[v];
      vrs.querySelectorAll(".v-wn").forEach(function (n) { n.remove(); });
      vrs.querySelectorAll("mark.v-w").forEach(function (m) {
        var up = m.parentNode;
        while (m.firstChild) up.insertBefore(m.firstChild, m);
        m.remove(); up.normalize();
      });
      rows.forEach(function (r) {
        var place = findWords(vrs, r.id, r.rec);
        if (place) markWords(place, r.id, r.rec.color);
        if (!r.rec.note && place && place.at[place.from][0].parentNode.offsetParent) return;   // marked, and in plain sight (an English page holds the Spanish line too, hidden)
        var el = document.createElement("div");
        el.className = "v-note v-wn"; el.tabIndex = 0; el.setAttribute("role", "button");
        if (r.rec.color) el.setAttribute("data-c", r.rec.color);
        el.innerHTML = '<span class="v-note-ic">' + (r.rec.note ? "📝" : "🖍") + '</span><span class="v-note-tx"><span class="v-wq"></span></span><span class="v-note-edit">' + T.edit + "</span>";
        el.querySelector(".v-wq").textContent = r.rec.to ? refOf(r.id) : "“" + r.rec.quote + "”";
        if (r.rec.note) el.querySelector(".v-note-tx").appendChild(document.createTextNode(r.rec.note));
        var open = function () { if (r.rec.note) openEditor(vrs, r.id); else openCard(savedWords(r.id), el.getBoundingClientRect(), false); };
        el.addEventListener("click", open);
        el.addEventListener("keydown", function (e) { if (e.key === "Enter" && e.target === el) { e.preventDefault(); open(); } });
        body.appendChild(el);
      });
    });
  }
  function savedWords(id) {
    var rec = get(id);
    return { first: baseOf(id), id: id, ids: [baseOf(id)], row: { quote: rec.quote, before: rec.before, after: rec.after }, text: rec.quote };
  }
  // What a selection covers: { first, ids: the verses, text: the words }, and for words inside one line of one verse, row (what to keep)
  // and id (the row already on exactly those words, or a new name). null: no verse text in it.
  function selectedWords(range) {
    var from = range.startContainer.nodeType === 1 ? range.startContainer : range.startContainer.parentNode;
    if (!from.closest(".vrs[id]")) return null;   // Select All, or a drag from elsewhere on the page
    var parts = [], ids = [];
    verses.forEach(function (vrs) {
      if (!range.intersectsNode(vrs)) return;
      Object.keys(LINES).forEach(function (k) {
        var line = vrs.querySelector(LINES[k]);
        if (!line || !line.offsetParent || !range.intersectsNode(line)) return;
        var L = readLine(line), a = -1, b = -1;
        L.at.forEach(function (p, i) {
          var n = p[0];
          if (!range.intersectsNode(n) || (n === range.startContainer && p[1] < range.startOffset) || (n === range.endContainer && p[1] >= range.endOffset)) return;
          if (a < 0) a = i;
          b = i + 1;
        });
        while (a >= 0 && a < b && L.text[a] === " ") a++;
        while (b > a && L.text[b - 1] === " ") b--;
        if (a < 0 || a >= b) return;
        parts.push({ vrs: vrs, k: k, a: a, b: b, L: L });
        if (ids.indexOf(vrs.id) < 0) ids.push(vrs.id);
      });
    });
    if (!parts.length || ids.length > MAX_RUN) return null;
    var p = parts[0], L = p.L, w = { first: ids[0], ids: ids };
    if (parts.length > 1 || (p.a === 0 && p.b >= L.text.trim().length)) {   // whole verses
      w.text = ids.map(function (id) { return verseText(document.getElementById(id)); }).join(" ");
      return w;
    }
    w.text = L.text.slice(p.a, p.b);
    w.row = { quote: w.text, before: L.text.slice(Math.max(0, p.a - 40), p.a), after: L.text.slice(p.b, p.b + 40) };
    w.over = [];   // rows already on some of these words
    Object.keys(data).forEach(function (key) {
      if (key.indexOf(keyFor(w.first) + "~" + p.k) !== 0) return;
      var id = key.slice(KEY_PATH.length + 1), at = findWords(p.vrs, id, data[key]);
      if (!at || at.from >= p.b || at.end <= p.a) return;
      w.over.push(id);
      if (at.from === p.a && at.end === p.b) w.id = id;
    });
    w.id = w.id || w.first + "~" + p.k + newName();
    return w;
  }
  function newName() { var s = ""; while (s.length < 8) s += Math.floor(Math.random() * 36).toString(36); return s; }

  // The card: colours, a private note, Ask Micwyn, Discuss. sel: opened by a selection (so it goes when the selection does).
  var card = null, cardTouched = 0;
  function closeCard() {
    if (!card) return;
    card.el.remove(); card = null;
    document.removeEventListener("click", onCardOutside, true);
  }
  function onCardOutside(e) { if (card && !card.sel && !card.el.contains(e.target)) closeCard(); }
  function colorOf(w) {   // the colour on these words now; "mixed" when they have several
    var all = (w.row ? [w.id] : w.ids).map(function (id) { return (get(id) || {}).color || ""; });
    return all.every(function (c) { return c === all[0]; }) ? all[0] : "mixed";
  }
  function setColor(w, color) {
    if (!w.row) w.ids.forEach(function (id) { set(id, { color: color }); applyColor(document.getElementById(id), color); refreshTrigger(document.getElementById(id), id); });
    else if (color) set(w.id, Object.assign({}, get(w.id) ? null : w.row, { color: color }));
    else {   // off every highlight these words touch; none, but the verse is coloured: off the verse
      var on = (w.over || [w.id]).filter(function (id) { return (get(id) || {}).color; });
      on.forEach(function (id) { set(id, { color: "" }); });
      if (!on.length) { var v = document.getElementById(w.first); set(w.first, { color: "" }); applyColor(v, ""); refreshTrigger(v, w.first); }
    }
    paintWords();
  }
  function noteOnWords(w) {
    if (w.row) return openEditor(document.getElementById(w.first), w.id, get(w.id) ? null : w.row);
    if (w.ids.length === 1) return openEditor(document.getElementById(w.first), w.first);
    var to = +verseNum(w.ids[w.ids.length - 1]), at = document.getElementById(w.ids[w.ids.length - 1]);
    var had = Object.keys(data).filter(function (k) { return k.indexOf(keyFor(w.first) + "~") === 0 && data[k].to === to; })[0];
    if (had) return openEditor(at, had.slice(KEY_PATH.length + 1));
    openEditor(at, w.first + "~" + (ES ? "s" : "e") + newName(), { quote: w.text.slice(0, 1000), to: to });
  }
  function openCard(w, rect, sel) {
    closeMenu(); closeCard();
    var last = w.ids[w.ids.length - 1], ref = REF + ":" + verseNum(w.first) + (last !== w.first ? "–" + verseNum(last) : "");
    var now = colorOf(w), lit = now || (w.over || []).some(function (id) { return (get(id) || {}).color; }) || (w.row && (get(w.first) || {}).color);
    var el = document.createElement("div");
    el.className = "v-menu v-pop"; el.setAttribute("role", "dialog"); el.setAttribute("aria-label", T.selected);
    el.innerHTML = '<div class="v-menu-ref"><span></span> <q class="v-pop-q"></q></div><div class="v-sw-row">' + COLORS.map(function (c) {
        return '<button type="button" class="v-sw v-sw-' + c.id + (now === c.id ? " on" : "") + '" data-color="' + c.id + '" title="' + c.label + '" aria-label="' + T.highlightAs(c.label) + '"></button>';
      }).join("") + (lit ? '<button type="button" class="v-sw v-sw-clear" data-color="" title="' + T.noHighlight + '" aria-label="' + T.removeHighlight + '">✕</button>' : "") + "</div>" +
      '<div class="v-menu-acts"><button type="button" class="v-mi" data-act="note">📝 ' + ((get(w.id || w.first) || {}).note && w.ids.length === 1 ? T.editNote : T.addNote) + "</button>" +
      '<button type="button" class="v-mi" data-act="ask">' + T.ask + "</button>" +
      (window.mlAgorai ? '<button type="button" class="v-mi" data-act="discuss">' + T.discuss + "</button>" : "") + "</div>";
    el.querySelector("span").textContent = ref;
    if (w.row) el.querySelector("q").textContent = w.text.length > 60 ? w.text.slice(0, 58).trim() + "…" : w.text; else el.querySelector("q").remove();
    var touch = function () { cardTouched = Date.now(); };   // a tap here may drop the selection first: the card stays for the tap
    el.addEventListener("pointerdown", touch); el.addEventListener("touchstart", touch, { passive: true });
    el.addEventListener("mousedown", function (e) { e.preventDefault(); });
    el.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      var act = b.getAttribute("data-act"), color = b.getAttribute("data-color");
      closeCard();
      try { window.getSelection().removeAllRanges(); } catch (x) {}
      if (act === "note") noteOnWords(w);
      else if (act === "ask") askMicwyn(w.text, ref, w.first);
      else if (act === "discuss") document.dispatchEvent(new CustomEvent("ml:discuss", { detail: { verseId: w.first, to: +verseNum(last), go: true, draft: w.row ? "“" + w.text + "”\n\n" : "" } }));
      else { setColor(w, color); toast(color ? T.highlighted : T.highlightCleared); }
    });
    document.body.appendChild(el);
    card = { el: el, sel: sel, words: w };
    placeCard(el, rect);
    if (!sel) setTimeout(function () { document.addEventListener("click", onCardOutside, true); }, 0);
  }
  // Beside the words with a mouse. On a phone or tablet the system's own Copy menu sits there, so the card keeps to an edge of the
  // screen: the bottom, or the top when the words (and that menu) are down there.
  function placeCard(el, r) {
    var h = el.offsetHeight, wide = document.documentElement.clientWidth;
    if ((window.matchMedia && matchMedia("(pointer: coarse)").matches) || window.innerWidth <= 640) {
      el.classList.add("v-pop-dock");
      h = el.offsetHeight;
      if (r.bottom + 70 > window.innerHeight - h - 80 && r.top - 70 > h + 12) el.classList.add("v-pop-top");
      return;
    }
    var top = r.bottom + h + 14 > window.innerHeight && r.top - h - 8 > 0 ? r.top - h - 8 : r.bottom + 8;
    el.style.top = window.scrollY + top + "px";
    el.style.left = window.scrollX + Math.max(8, Math.min(r.left, wide - el.offsetWidth - 8)) + "px";
  }
  (function watchSelection() {
    var css = document.createElement("style");
    css.textContent = "mark.v-w{background:none;color:inherit;border-bottom:2px dotted rgba(167,139,250,.8);border-radius:3px;cursor:pointer;padding:1px 0}" +
      [["amber", "232,201,104"], ["green", "52,211,153"], ["blue", "74,159,212"], ["rose", "244,114,114"], ["purple", "167,139,250"]].map(function (c) {
        return "mark.v-w[data-c=" + c[0] + "]{background:rgba(" + c[1] + ",.3);border-bottom-color:transparent}.v-wn[data-c=" + c[0] + "]{border-left:3px solid rgba(" + c[1] + ",.85)}";
      }).join("") +
      ".v-wq{display:block;color:var(--muted);font-style:italic;font-size:12.5px;margin-bottom:3px}.v-editor .v-wq{margin:0 0 6px}" +
      ".v-pop{z-index:70}.v-pop-q{color:var(--muted);font-weight:400;letter-spacing:0;font-style:italic;quotes:'“' '”'}" +
      ".v-pop-dock{position:fixed;left:10px;right:10px;bottom:calc(12px + env(safe-area-inset-bottom));max-width:460px;margin:0 auto;-webkit-user-select:none;user-select:none}" +
      ".v-pop-dock.v-pop-top{bottom:auto;top:calc(10px + env(safe-area-inset-top))}" +
      ".v-pop-dock .v-sw-row{gap:12px}.v-pop-dock .v-sw{width:36px;height:36px}.v-pop-dock .v-menu-acts{flex-direction:row;flex-wrap:wrap;gap:6px}" +
      ".v-pop-dock .v-mi{width:auto;flex:1 1 auto;min-height:44px;text-align:center;font-size:14px;background:rgba(255,255,255,.05)}" +
      ".v-ed-row{flex-wrap:wrap}" +
      "@media (max-width:700px){.v-pop-dock{bottom:calc(76px + env(safe-area-inset-bottom))}}";
    document.head.appendChild(css);
    var wait = null, pressing = false, touched = false;
    function look() {
      if (card && Date.now() - cardTouched < 700) return soon();
      var s = window.getSelection(), r = s && s.rangeCount && !s.isCollapsed ? s.getRangeAt(0) : null;
      var w = r && !document.documentElement.classList.contains("agv-on") ? selectedWords(r) : null;   // agv-on: picking verses to discuss
      if (!w) { if (card && card.sel) closeCard(); return; }
      if (card && card.sel && card.words.text === w.text && card.words.first === w.first) return;
      openCard(w, r.getBoundingClientRect(), true);
    }
    function soon() { clearTimeout(wait); wait = setTimeout(look, 320); }
    document.addEventListener("selectionchange", function () { if (!pressing) soon(); });
    // A mouse holds the card back until its button is up; a finger has no such moment.
    document.addEventListener("touchstart", function () { touched = true; pressing = false; }, { passive: true, capture: true });
    document.addEventListener("mousedown", function (e) { if (!touched && !(card && card.el.contains(e.target))) pressing = true; });
    document.addEventListener("mousemove", function (e) { if (e.movementX || e.movementY) touched = false; }, { passive: true });
    document.addEventListener("mouseup", function () { if (pressing) { pressing = false; soon(); } });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeCard(); });
    // A tap on marked words opens the card on them; a link among them is still a link.
    document.addEventListener("click", function (e) {
      var m = e.target.closest && e.target.closest("mark.v-w"), s = window.getSelection();
      if (!m || m.closest("a") || (s && !s.isCollapsed) || document.documentElement.classList.contains("agv-on")) return;
      var id = m.getAttribute("data-w");
      if (get(id)) openCard(savedWords(id), m.getBoundingClientRect(), false);
    });
  })();

  // ------------------------------------------------- share as an image card --
  function wrapLines(ctx, text, maxW) {
    var words = text.split(/\s+/), lines = [], cur = "";
    for (var i = 0; i < words.length; i++) {
      var t = cur ? cur + " " + words[i] : words[i];
      if (cur && ctx.measureText(t).width > maxW) { lines.push(cur); cur = words[i]; }
      else cur = t;
    }
    if (cur) lines.push(cur);
    return lines;
  }
  function roundRect(ctx, x, y, w, h, r) {
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }

  // Draw the verse + reference onto a themed canvas card (dark bg, gold accent,
  // this edition's own wordmark + the shared domain) sized to the verse's length.
  function renderCard(text, ref) {
    var S = 2, W = 1080, pad = 96, cw = W - pad * 2;
    var len = text.length;
    var vf = len <= 90 ? 54 : len <= 170 ? 48 : len <= 300 ? 42 : len <= 460 ? 36 : 32;
    var lh = Math.round(vf * 1.46);
    var canvas = document.createElement("canvas");
    var ctx = canvas.getContext("2d");
    var verseFont = vf + 'px Georgia, "Times New Roman", serif';
    ctx.font = verseFont;
    var lines = wrapLines(ctx, text, cw);

    var topPad = 104, verseH = lines.length * lh, afterVerse = 34, dividerH = 3,
        afterDivider = 30, refH = 42, footerGap = 74, brandH = 46, afterBrand = 10,
        domainH = 30, bottomPad = 84;
    var H = topPad + verseH + afterVerse + dividerH + afterDivider + refH +
            footerGap + brandH + afterBrand + domainH + bottomPad;
    if (H < 760) { topPad += (760 - H) / 2; H = 760; }
    H = Math.round(H);
    canvas.width = W * S; canvas.height = H * S;
    ctx.scale(S, S);

    // background + gold glow + frame
    var bg = ctx.createLinearGradient(0, 0, 0, H);
    bg.addColorStop(0, "#0d1520"); bg.addColorStop(1, "#060b14");
    ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H);
    var glow = ctx.createRadialGradient(W / 2, -40, 30, W / 2, -40, W * 0.85);
    glow.addColorStop(0, "rgba(232,201,104,0.14)"); glow.addColorStop(1, "rgba(232,201,104,0)");
    ctx.fillStyle = glow; ctx.fillRect(0, 0, W, H);
    ctx.strokeStyle = "rgba(232,201,104,0.28)"; ctx.lineWidth = 2;
    roundRect(ctx, 26, 26, W - 52, H - 52, 22); ctx.stroke();

    // verse
    ctx.fillStyle = "#f2ecda";
    ctx.font = verseFont;
    ctx.textAlign = "center"; ctx.textBaseline = "top";
    var y = topPad;
    lines.forEach(function (ln) { ctx.fillText(ln, W / 2, y); y += lh; });

    // gold divider
    y += afterVerse;
    ctx.fillStyle = "rgba(232,201,104,0.75)";
    ctx.fillRect(W / 2 - 34, y, 68, dividerH);
    y += dividerH + afterDivider;

    // reference
    ctx.fillStyle = "#e8c968";
    ctx.font = '700 30px -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif';
    try { ctx.letterSpacing = "3px"; } catch (e) {}
    ctx.fillText(ref.toUpperCase(), W / 2, y);
    try { ctx.letterSpacing = "0px"; } catch (e) {}

    // brand wordmark (two-tone) + domain, pinned to the bottom
    var domainTop = H - bottomPad - domainH;
    var brandTop = domainTop - afterBrand - brandH;
    ctx.font = '700 34px Georgia, "Times New Roman", serif';
    var p1 = T.markA, p2 = T.markB;
    var w1 = ctx.measureText(p1).width, w2 = ctx.measureText(p2).width;
    var startX = W / 2 - (w1 + w2) / 2;
    ctx.textAlign = "left"; ctx.textBaseline = "top";
    ctx.fillStyle = "#f7f2e2"; ctx.fillText(p1, startX, brandTop);
    ctx.fillStyle = "#e8c968"; ctx.fillText(p2, startX + w1, brandTop);
    ctx.textAlign = "center";
    ctx.fillStyle = "#7c8aa0";
    ctx.font = '400 22px -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif';
    ctx.fillText("mistertranslation.com", W / 2, domainTop + 4);

    return canvas;
  }

  function shareImage(vrs, verseId) {
    var ref = refOf(verseId);
    var canvas = renderCard(verseText(vrs), ref);
    // Name the download off the language-neutral stem, not the visible
    // reference: byte-identical to the old English filenames
    // ("genesis-1-1.png"), and it stops a Spanish card saving as
    // "n-meros-14-1.png" once the accents are stripped.
    showImageModal(canvas, ref, STEM + "-" + verseNum(verseId) + STUB_SFX + ".png");
  }

  // A small preview overlay: shows the rendered card with share / download / close.
  function showImageModal(canvas, ref, fname) {
    var overlay = document.createElement("div");
    overlay.className = "ml-modal";
    var box = document.createElement("div");
    box.className = "ml-modal-box";
    var img = document.createElement("img");
    img.className = "ml-modal-img";
    img.alt = T.cardAlt(ref);
    img.src = canvas.toDataURL("image/png");
    var cap = document.createElement("div");
    cap.className = "ml-modal-cap";
    cap.textContent = T.cardCap(ref);
    var row = document.createElement("div");
    row.className = "ml-modal-row";
    function withBlob(cb) { canvas.toBlob(function (b) { if (b) cb(b); }, "image/png"); }

    var canShareFiles = false;
    try {
      canShareFiles = !!(navigator.canShare && navigator.share &&
        navigator.canShare({ files: [new File([new Blob()], fname, { type: "image/png" })] }));
    } catch (e) {}
    if (canShareFiles) {
      var shareBtn = document.createElement("button");
      shareBtn.className = "v-btn"; shareBtn.textContent = T.shareBtn;
      shareBtn.addEventListener("click", function () {
        withBlob(function (b) {
          navigator.share({ files: [new File([b], fname, { type: "image/png" })],
            title: ref + " — " + T.brand }).catch(function () {});
        });
      });
      row.appendChild(shareBtn);
    }
    var dl = document.createElement("button");
    dl.className = "v-btn"; dl.textContent = T.download;
    dl.addEventListener("click", function () {
      withBlob(function (b) {
        var a = document.createElement("a");
        a.href = URL.createObjectURL(b); a.download = fname;
        document.body.appendChild(a); a.click(); a.remove();
        setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
        toast(T.imageDownloaded);
      });
    });
    row.appendChild(dl);
    var close = document.createElement("button");
    close.className = "v-btn v-cancel"; close.textContent = T.close;
    close.addEventListener("click", function () { teardown(); });
    row.appendChild(close);

    box.appendChild(img); box.appendChild(cap); box.appendChild(row);
    overlay.appendChild(box);
    document.body.appendChild(overlay);
    function teardown() { overlay.remove(); document.removeEventListener("keydown", onKey, true); }
    function onKey(e) { if (e.key === "Escape") teardown(); }
    overlay.addEventListener("click", function (e) { if (e.target === overlay) teardown(); });
    document.addEventListener("keydown", onKey, true);
  }

  // -------------------------------------------------- build per-verse tools --
  verses.forEach(function (vrs) {
    var verseId = vrs.id;
    // The opener flows INLINE at the end of the verse line (after any "note"
    // link) so it never overlaps the right-aligned Hebrew above it.
    var anchor = verseLine(vrs) || vrs.querySelector(".vbody") || vrs;
    var t = document.createElement("button");
    t.className = "v-tools";
    t.type = "button";
    t.setAttribute("aria-label", T.toolsFor(refOf(verseId)));
    t.innerHTML = "⋯";
    t.addEventListener("click", function (e) {
      e.stopPropagation();
      if (menu) { closeMenu(); return; }
      openMenu(t, vrs, verseId);
    });
    anchor.appendChild(t);

    var rec = get(verseId);
    if (rec && rec.color) applyColor(vrs, rec.color);
    if (rec && rec.note) renderNote(vrs, verseId);
    else refreshTrigger(vrs, verseId);
  });

  paintWords();

  // ------------------------------------------------- a note on the chapter --
  // One button above verse 1, beside "Discuss this chapter" (AR-1627). It opens the same
  // editor on the key the old "My notes" panel used until 2026-09-09 ("#chapter"), so a
  // note written there then, unseen since, is back under it. (The export/import backup
  // that went with that panel is still gone; a Micwyn account is the way to keep a copy.)
  var CHAPTER_ID = "chapter";
  var chap = document.createElement("div");
  (function chapterNote() {
    var row = document.querySelector(".notebtns-top");
    if (!row) {   // the Spanish pages have no Discuss button yet
      row = document.createElement("div");
      row.className = "notebtns notebtns-top";
      verses[0].parentNode.insertBefore(row, verses[0]);
    }
    var b = document.createElement("button");
    b.type = "button";
    b.className = "respond-btn respond-btn-secondary";
    b.style.cssText = "font-family:inherit;cursor:pointer";
    b.textContent = T.chapterNote;
    b.addEventListener("click", function () { openEditor(chap, CHAPTER_ID); });
    row.insertBefore(b, row.firstChild);
    chap.className = "ml-chap";
    chap.style.cssText = "max-width:760px;margin:0 auto 16px";
    row.insertAdjacentElement("afterend", chap);
    renderNote(chap, CHAPTER_ID);
  })();

  // ---------------------------------------- when the notebook changes elsewhere --
  function show(key) {   // one row of the notebook, if it is on this page
    if (key.indexOf(KEY_PATH + "#") !== 0) return;
    if (isWords(key)) return paintWords();
    var id = key.slice(KEY_PATH.length + 1), at = id === CHAPTER_ID ? chap : document.getElementById(id);
    if (!at) return;
    var rec = get(id);
    if (at !== chap) applyColor(at, rec && rec.color);
    renderNote(at, id);
  }
  window.addEventListener("storage", function (e) {   // another tab of this browser
    if (e.key !== STORE_KEY) return;
    var before = data;
    data = latest();
    Object.keys(Object.assign({}, before, data)).forEach(show);
  });

  // ------------------------------------------------------ Micwyn (optional) --
  function isConnected() { try { return !!localStorage.getItem("ml-micwyn-v1"); } catch (e) { return false; } }
  function same(a, b) { a = a || {}; b = b || {}; return (a.note || "") === (b.note || "") && (a.color || "") === (b.color || ""); }
  // All that micwyn-sync.js may do to the notebook: read it, and change one row, provided the
  // row still says what it said when the change was worked out and isn't being edited here.
  window.mlNotes = {
    es: ES, back: PATH, toast: toast,
    all: function () { data = latest(); return JSON.parse(JSON.stringify(data)); },
    apply: function (key, expected, rec) {
      data = latest();
      if (!same(data[key], expected)) return false;
      var id = key.indexOf(KEY_PATH + "#") === 0 ? key.slice(KEY_PATH.length + 1) : "";
      var at = id === CHAPTER_ID ? chap : id && hostOf(id, data[key] || rec);
      if (at && at.querySelector(".v-editor")) return false;
      var old = data[key];
      if (rec) data[key] = rec; else delete data[key];
      if (!saveAll(data)) { if (old) data[key] = old; else delete data[key]; saveAll(data); return false; }
      show(key);
      return true;
    },
    text: function (key) {   // the verse's words, for a verse on this page
      var v = key.indexOf(KEY_PATH + "#v") === 0 && document.getElementById(key.slice(KEY_PATH.length + 1));
      return v ? verseText(v) : "";
    }
  };
  // The address changes daily, so a fix there reaches readers without rebuilding every page.
  function loadSync(ready, failed) {
    if (window.mlSync) return ready(window.mlSync);
    var s = document.createElement("script");
    s.src = "micwyn-sync.js?d=" + new Date().toISOString().slice(0, 10);
    s.onload = function () { if (window.mlSync) ready(window.mlSync); else if (failed) failed(); };
    s.onerror = function () { s.remove(); if (failed) failed(); };
    document.head.appendChild(s);
  }
  if (isConnected() || /^#micwyn=/.test(location.hash)) loadSync(function (sync) { sync.start(); });
})();
