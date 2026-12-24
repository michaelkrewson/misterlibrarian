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
      noteOn: function (r) { return "Your note on " + r + "…"; },
      save: "Save", del: "Delete", cancel: "Cancel",
      noteSaved: "Note saved", noteDeleted: "Note deleted",
      addNote: "Add note", editNote: "Edit note",
      chapterNote: "📝 Note on this chapter",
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
      noteOn: function (r) { return "Tu nota sobre " + r + "…"; },
      save: "Guardar", del: "Borrar", cancel: "Cancelar",
      noteSaved: "Nota guardada", noteDeleted: "Nota borrada",
      addNote: "Añadir una nota", editNote: "Editar la nota",
      chapterNote: "📝 Nota sobre este capítulo",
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
    var v = verseNum(verseId);
    return REF + (v ? ":" + v : "");
  }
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
  function verseText(vrs) {
    var line = verseLine(vrs);
    if (!line) return "";
    var clone = line.cloneNode(true);
    clone.querySelectorAll(".notelink, .xrefs, .vclip, .v-tools, .v-note, .v-editor, .agv-bub")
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
    var existing = vrs.querySelector(".v-note");
    var rec = get(verseId);
    var noteText = rec && rec.note;
    if (!noteText) { if (existing) existing.remove(); refreshTrigger(vrs, verseId); return; }
    if (!existing) {
      existing = document.createElement("div");
      existing.className = "v-note";
      existing.addEventListener("click", function () { openEditor(vrs, verseId); });
      body.appendChild(existing);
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
  function openEditor(vrs, verseId) {
    closeMenu();
    var body = vrs.querySelector(".vbody") || vrs;
    if (vrs.querySelector(".v-editor")) return;
    var rec = get(verseId) || {};
    var wrap = document.createElement("div");
    wrap.className = "v-editor";
    wrap.innerHTML =
      '<textarea class="v-ta" rows="3" placeholder="' +
        T.noteOn(refOf(verseId)).replace(/"/g, "&quot;") + '"></textarea>' +
      '<div class="v-ed-row">' +
        '<button class="v-btn v-save">' + T.save + "</button>" +
        '<button class="v-btn v-del">' + T.del + "</button>" +
        '<button class="v-btn v-cancel">' + T.cancel + "</button>" +
        // Only where the page has a public conversation (agorai-verses.js), and never automatic: Micwyn opens with the note in the box, and the
        // reader posts it there, by name or anonymously, or not at all.
        (window.mlAgorai ? '<button class="v-btn v-cancel v-pub">💬 Share in the discussion</button>' : "") +
      "</div>";
    body.appendChild(wrap);
    var ta = wrap.querySelector(".v-ta");
    ta.value = rec.note || "";
    ta.focus();
    ta.setSelectionRange(ta.value.length, ta.value.length);
    wrap.querySelector(".v-save").addEventListener("click", function () {
      set(verseId, { note: ta.value.trim() });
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
      document.dispatchEvent(new CustomEvent("ml:discuss", { detail: { verseId: verseId, draft: text } }));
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
        (window.mlAgorai ? '<button class="v-mi" data-act="discuss">💬 Discuss</button>' : "") +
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
        else if (act === "ask") askMicwyn(vrs, verseId);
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
  function askMicwyn(vrs, verseId) {
    var q = "\n\n“" + verseText(vrs).slice(0, 1200) + "”\n\n[" + refOf(verseId) + "](" + location.origin + PATH + "#" + verseId + ")";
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
      var at = id === CHAPTER_ID ? chap : id && document.getElementById(id);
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
