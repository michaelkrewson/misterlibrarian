// micwyn-sync.js — a reader's notes and highlights, also kept in their Micwyn account (AR-1627, 2026-12-24).
//
// reader-notes.js fetches this only for a reader who pressed "Sign in with Micwyn", or already has. It never touches the notebook
// ("ml-annotations-v1") except through window.mlNotes, a row at a time.
//
// Connecting: Micwyn opens in a small window, asks the reader, and hands back a one-time code: by a message to this page, or, if a sign-in
// page cut the tie between the windows, by coming back here with #micwyn=<state>.<code>. The code is traded for a token with a secret that
// never left this browser. The token opens these notes on Micwyn and nothing else there; Micwyn's cookies play no part.
//
// Syncing compares three things for each verse: this browser's row, the account's, and what the two agreed on last time ("base").
// Changed on one side only: the other side takes it. Changed on both: both notes are kept, one under the other. A row here is replaced or
// removed only when it is exactly what the account already had, so words written here can't be lost by a sync, however often it is cut short.
//
// Notes and highlights made in the Bibles of Micwyn's Library (AR-1630) are shown on their verses too, with a link back. They are Micwyn's:
// only drawn on the page, never put in the notebook or in storage, and gone when the account is disconnected.
(function () {
  "use strict";
  var N = window.mlNotes;
  if (!N || window.mlSync) return;
  var HOME = "https://micwyn.com", ME = "ml-micwyn-v1", BASE = "ml-micwyn-base-v1", ASKED = "ml-micwyn-ask", COPY = "ml-annotations-before-micwyn";
  var KEY_OK = /^\/(?:[1-3]-)?[a-z]+(?:-[a-z]+)*-\d{1,3}\.html#(?:chapter|v(?:\d{1,3}-)?\d{1,3}(?:~[eso][a-z0-9]{6,12})?)$/;   // the rows Micwyn knows how to file; "~…": words selected in a verse (reader-notes.js)
  var T = N.es ? {
    moved: function (n, h) { return n + (n === 1 ? " nota y " : " notas y ") + h + (h === 1 ? " resaltado" : " resaltados") + " ahora también en tu cuenta de Micwyn"; },
    connected: "Conectado a Micwyn", off: "Desconectado. Tus notas siguen en este navegador.", ended: "Micwyn se desconectó. Tus notas siguen en este navegador.",
    later: "Micwyn no terminó de guardar tus notas. Siguen a salvo en este navegador; se volverá a intentar.", expired: "Esa conexión caducó. Inténtalo de nuevo.",
    part: function (n) { return n + (n === 1 ? " nota no cupo" : " notas no cupieron") + " en Micwyn; sigue a salvo en este navegador."; },
    lib: "De la Biblioteca de Micwyn", colored: "Resaltado en la Biblioteca de Micwyn", go: "Abrir"
  } : {
    moved: function (n, h) { return n + (n === 1 ? " note and " : " notes and ") + h + (h === 1 ? " highlight" : " highlights") + " moved to your account"; },
    connected: "Connected to Micwyn", off: "Disconnected. Your notes are still in this browser.", ended: "Micwyn was disconnected. Your notes are still in this browser.",
    later: "Micwyn hasn't saved all your notes yet. They're safe in this browser, and it will try again.", expired: "That took too long. Please connect again.",
    part: function (n) { return n + (n === 1 ? " note didn't" : " notes didn't") + " fit in Micwyn; it's safe in this browser."; },
    lib: "From Micwyn's Library", colored: "Highlighted in Micwyn's Library", go: "Open"
  };
  function read(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }
  function write(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch (e) { return false; } }
  function drop(k) { try { localStorage.removeItem(k); } catch (e) {} }
  function random() { return btoa(String.fromCharCode.apply(null, crypto.getRandomValues(new Uint8Array(32)))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, ""); }
  async function sha(s) { return Array.from(new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s)))).map(function (x) { return x.toString(16).padStart(2, "0"); }).join(""); }

  // ------------------------------------------------------------------ rows ---
  // which: for selected words, what says which words they are. It never changes, so only the note and the colour are compared.
  function which(r, o) { ["quote", "before", "after", "to"].forEach(function (k) { if (r[k]) o[k] = r[k]; }); return o; }
  function row(r) { return r && (r.note || r.color) ? which(r, { note: r.note || "", color: r.color || "", updated: r.updated || 0 }) : null; }
  function eq(a, b) { return a && b ? a.note === b.note && a.color === b.color : !a && !b; }
  function mark(r) {   // stands for a row's words and colour in "base", without keeping a second copy of the notes
    if (!r) return "";
    var s = r.color + "\n" + r.note, a = 0xdeadbeef, b = 0x41c6ce57;
    for (var i = 0; i < s.length; i++) { a = Math.imul(a ^ s.charCodeAt(i), 2654435761); b = Math.imul(b ^ s.charCodeAt(i), 1597334677); }
    return s.length + "." + (a >>> 0).toString(36) + "." + (b >>> 0).toString(36);
  }
  function local(r) { var o = { updated: r.updated || Date.now() }; if (r.note) o.note = r.note; if (r.color) o.color = r.color; return which(r, o); }   // as reader-notes.js writes it
  // Both sides changed: the newer first, the older under it, unless one already holds the other (a merge whose answer got lost).
  function merge(a, b) {
    if (!a || !b) return a || b;
    var hi = a.updated >= b.updated ? a : b, lo = hi === a ? b : a, note = hi.note;
    if (lo.note && lo.note !== hi.note) note = !hi.note || lo.note.indexOf(hi.note) >= 0 ? lo.note : hi.note.indexOf(lo.note) >= 0 ? hi.note : hi.note + "\n\n" + lo.note;
    return which(hi, { note: note, color: hi.color || lo.color, updated: hi.updated });
  }

  // ------------------------------------------------------------------ sync ---
  async function call(path, body, token) {
    var h = {}; if (token) h.Authorization = "Bearer " + token; if (body) h["Content-Type"] = "application/json";
    var r = await fetch(HOME + "/api/mt/" + path, { method: body ? "POST" : "GET", headers: h, credentials: "omit", cache: "no-store", body: body ? JSON.stringify(body) : undefined });
    if (r.status === 401) throw new Error("ended");
    if (!r.ok) throw new Error("status " + r.status);
    return r.json();
  }
  // One pass. true: something moved meanwhile, go again.
  async function pass(me, count) {
    var acct = (await call("notes", null, me.token)).notes, mine = N.all(), base = read(BASE) || {}, ops = [], sent = {}, again = false;
    if (!acct || typeof acct !== "object") throw new Error("no notes");
    var keys = Object.keys(Object.assign({}, mine, acct, base)).filter(function (k) { return KEY_OK.test(k); });
    var gone = keys.filter(function (k) { return base[k] && !acct[k] && row(mine[k]); }).length;
    if (gone > 20 && gone > keys.length / 2) base = {};   // an account suddenly without most of it: more likely a fault than a wish, so nothing here is removed
    keys.forEach(function (k) {
      var L = row(mine[k]), S = row(acct[k]), rev = acct[k] ? acct[k].rev : 0, b = base[k];
      if (eq(L, S)) { if (S) base[k] = { r: rev, m: mark(S) }; else delete base[k]; return; }
      if (b ? mark(L) === b.m : !L) {                                      // unchanged here: take the account's
        if (N.apply(k, L, S && local(S))) { if (S) base[k] = { r: rev, m: mark(S) }; else delete base[k]; }
        return;
      }
      var put = (b ? S && rev === b.r : !S) ? L : merge(L, S);              // changed here only, or on both sides
      if (put && put !== L && eq(put, S)) { if (N.apply(k, L, local(S))) base[k] = { r: rev, m: mark(S) }; return; }
      put = put || { note: "", color: "", updated: Date.now() };
      sent[k] = { L: L, put: put };
      ops.push({ key: k, note: put.note, color: put.color, updated: put.updated, was: rev, quote: put.quote || N.text(k), before: put.before, after: put.after, to: put.to });
    });
    write(BASE, base);
    while (ops.length) {
      var part = [], size = 0;
      while (ops.length && part.length < 50 && (!part.length || size + ops[0].note.length < 800000)) { size += ops[0].note.length; part.push(ops.shift()); }
      var got = (await call("notes", { ops: part }, me.token)).results || [];
      got.forEach(function (g) {
        var s = sent[g.key]; if (!s) return;
        if (g.conflict) { again = true; return; }
        if (g.error) { count.left++; return; }
        var put = row(s.put);
        if (put && !eq(put, s.L) && !N.apply(g.key, s.L, local(put))) { again = true; return; }   // both notes, now here too; base only once they are
        if (put) base[g.key] = { r: g.rev, m: mark(put) }; else delete base[g.key];
      });
      write(BASE, base);
    }
    return again;
  }
  // --------------------------------------- from Micwyn's Library, to read ---
  var AT = /^\/((?:[1-3]-)?[a-z]+(?:-[a-z]+)*)-(\d{1,3})(?:\.es)?\.html$/.exec(N.back), libAt = 0;
  function clearLibrary() {
    libAt = 0;
    document.querySelectorAll(".v-lib").forEach(function (n) { n.remove(); });
    document.querySelectorAll(".vrs[data-lib]").forEach(function (v) { v.removeAttribute("data-lib"); });
  }
  function verseEl(n) { return document.getElementById("v" + AT[2] + "-" + n) || document.getElementById("v" + n); }
  function drawLibrary(items) {
    clearLibrary(); libAt = Date.now();
    if (!document.getElementById("v-lib-css")) {
      var css = document.createElement("style"); css.id = "v-lib-css";
      css.textContent = ".v-lib{display:flex;flex-wrap:wrap;gap:2px 10px;margin:8px 0 2px;padding:7px 11px;border:1px dashed rgba(167,139,250,.35);border-radius:9px;font-size:14px;line-height:1.5;text-align:left}" +
        ".v-lib-tx{flex:1 1 100%;white-space:pre-wrap;overflow-wrap:anywhere}.v-lib-from{flex:1 1 auto;font-size:12px;color:var(--muted)}.v-lib a{font-size:12px}" +
        ".vrs[data-lib]:not([data-hl]){border-radius:10px}" +
        [["amber", "232,201,104"], ["green", "52,211,153"], ["blue", "74,159,212"], ["rose", "244,114,114"]].map(function (c) { return ".vrs[data-lib=" + c[0] + "]:not([data-hl]){background:rgba(" + c[1] + ",.1);box-shadow:inset 3px 0 0 rgba(" + c[1] + ",.5)}"; }).join("");
      document.head.appendChild(css);
    }
    items.forEach(function (i) {
      var end = i.verse && verseEl(i.to), chap = document.querySelector(".ml-chap");
      if (i.color && i.verse) for (var n = i.verse; n <= i.to; n++) { var v = verseEl(n); if (v) v.setAttribute("data-lib", i.color); }
      var box = document.createElement("div"), from = document.createElement("span"), a = document.createElement("a");
      box.className = "v-lib";
      if (i.note) { var tx = document.createElement("span"); tx.className = "v-lib-tx"; tx.textContent = i.note; box.appendChild(tx); }
      from.className = "v-lib-from"; from.textContent = (i.note ? T.lib : T.colored) + (end && i.verse === i.to ? "" : " · " + i.ref.replace(/^.*\s(?=\d+(:|$))/, "") + (end ? "" : " · " + i.title));   // which verses, when it isn't just this one
      from.title = i.title + (i.quote ? ": “" + i.quote + "”" : "");
      a.href = i.href; a.target = "_blank"; a.rel = "noopener"; a.textContent = T.go + " ↗";
      box.appendChild(from); box.appendChild(a);
      if (end) (end.querySelector(".vbody") || end).appendChild(box); else if (chap) chap.appendChild(box);   // a Bible that numbers this chapter differently: with the chapter
    });
  }
  async function library() {
    var me = read(ME);
    if (!me || !me.token) return clearLibrary();
    if (!AT || Date.now() - libAt < 30000) return;
    try {
      var got = (await call("library?book=" + AT[1] + "&chapter=" + AT[2], null, me.token)).items, now = read(ME);
      if (Array.isArray(got) && now && now.token === me.token) drawLibrary(got);
    } catch (e) {}   // only an extra: what is on the page stays
  }
  window.addEventListener("storage", function (e) { if (e.key === ME) library(); });   // disconnected in another tab

  var running = null, wanted = false;
  function sync() {
    if (running) { wanted = true; return running; }
    running = (async function () {
      var me = read(ME), count = { left: 0 };
      if (!me || !me.token) return;
      try {
        for (var i = 0; i < 4; i++) { wanted = false; count.left = 0; if (!(await pass(me, count)) && !wanted) break; }
        library();
        if (me.first) {   // the notes that were in this browser when it was connected
          var f = me.first, now = read(ME);
          if (now && now.token === me.token) { delete now.first; write(ME, now); }
          N.toast(count.left ? T.part(count.left) : f.notes || f.colors ? T.moved(f.notes, f.colors) : T.connected);
        }
      } catch (e) {
        if (e.message === "ended") { var still = read(ME); if (still && still.token === me.token) { drop(ME); drop(BASE); clearLibrary(); N.toast(T.ended); } }
        else if (me.first) N.toast(T.later);
      }
    })().finally(function () { running = null; });
    return running;
  }

  // --------------------------------------------------------------- connect ---
  var win = null;
  async function connect(w) {
    var ask = { state: random(), verifier: random(), at: Date.now() };
    win = w;
    if (!write(ASKED, ask)) { if (w) w.close(); N.toast(T.expired); return; }
    var url = HOME + "/connect/mister-translation?state=" + ask.state + "&challenge=" + await sha(ask.verifier) + "&back=" + encodeURIComponent(N.back) + "&in=" + (N.es ? "es" : "en");   // in: that box speaks this page's language
    if (w && !w.closed) w.location.href = url; else location.href = url;
  }
  async function finish(state, code) {
    var ask = read(ASKED);
    if (!ask || ask.state !== state) return false;   // not asked for here, or already done
    drop(ASKED);
    if (Date.now() - ask.at > 3600000) { N.toast(T.expired); return false; }
    var got;
    try { got = await call("token", { code: code, verifier: ask.verifier }); } catch (e) { N.toast(T.expired); return false; }
    var all = N.all(), keys = Object.keys(all);
    try { if (!localStorage.getItem(COPY) && keys.length) localStorage.setItem(COPY, localStorage.getItem("ml-annotations-v1")); } catch (e) {}   // the notebook as it was, just in case
    drop(BASE);   // what another account agreed on says nothing about this one
    write(ME, { token: got.token, name: got.name, first: { notes: keys.filter(function (k) { return all[k].note; }).length, colors: keys.filter(function (k) { return all[k].color; }).length } });
    await sync();
    return true;
  }
  window.addEventListener("message", function (e) {
    if (e.origin !== HOME || !e.data || typeof e.data.micwyn !== "string" || typeof e.data.code !== "string") return;
    finish(e.data.micwyn, e.data.code);
    if (win) { try { win.close(); } catch (x) {} win = null; }
  });
  async function disconnect() {
    var me = read(ME);
    if (running) await running;
    drop(ME); drop(BASE); clearLibrary();
    if (me && me.token) { try { await call("disconnect", {}, me.token); } catch (e) {} }
    N.toast(T.off);
  }

  var soon = null;
  document.addEventListener("ml:notes-changed", function () { clearTimeout(soon); soon = setTimeout(sync, 1200); });
  document.addEventListener("visibilitychange", function () { if (read(ME)) sync(); });   // leaving: send what's waiting; back: see what's new
  window.addEventListener("online", function () { sync(); });

  window.mlSync = {
    connect: connect, disconnect: disconnect, sync: sync,
    start: async function () {
      var m = /^#micwyn=([A-Za-z0-9_-]+)\.([A-Za-z0-9_-]+)$/.exec(location.hash);
      if (m) { history.replaceState(null, "", location.pathname + location.search); if (await finish(m[1], m[2])) return; }
      sync();
    }
  };
})();
