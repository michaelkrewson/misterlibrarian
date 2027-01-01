// Chapter audio reader for The MisterLibrarian Bible Project.
//
// Two ways to hear a chapter read aloud, tried in this order:
//
//   1. A pre-generated narration MP3, when one exists for this chapter. The
//      build stamps the Listen button with data-audio="audio/genesis-N.mp3"
//      only when that file is actually present, so every reader hears the same
//      single warm-narrator voice. Where timings/<lang>/<slug>.json exists, the
//      word being spoken is lit and the page follows it.
//
//   2. Browser speech (the Web Speech API) as a zero-cost fallback that works
//      on any device with no files to host. It reads each verse in order,
//      highlights the verse being spoken, and lets the reader pick a voice and a
//      speaking speed (both remembered in localStorage). Nothing is sent
//      anywhere — the speech is synthesized on the reader's own device.
//
// It follows the page's own language. `<html lang="es">` swaps the verse-line
// selector (`.esp`, not `.eng`), the offered voices, the utterance's `lang`, and
// every label — the same one-line detection share.js and reader-notes.js use.
// ⚠ Spanish chapter pages currently ship NO Listen button, so none of this is
// reachable yet; it is wired now so that adding the button is the only step
// left, rather than the day it is added being the day this is found broken
// (reader-notes.js shipped the identical `.eng`-only assumption and silently
// blanked every Spanish share card until 2026-08-19).
//
// The Listen button lives in the chapter togglebar as #audiotgl. Nothing loads
// or plays until the reader clicks it.

(function () {
  "use strict";

  var ES = (document.documentElement.lang || "").toLowerCase().indexOf("es") === 0;

  var STRINGS = {
    en: {
      lineSel: ".eng",
      voiceLang: "en", homeRegion: "GB", defaultVoiceLang: "en-US",
      voiceKey: "mtlib_voice",
      // Default to Daniel (British male, en-GB) where available; then warm /
      // natural narrator voices across the other platforms as fallbacks.
      preferred: [
        "Daniel", "Daniel (Enhanced)",
        "Google UK English Male", "Microsoft Ryan Online (Natural)",
        "Samantha", "Ava", "Serena", "Allison", "Nathan", "Karen",
        "Google US English", "Microsoft Aria Online (Natural)", "Microsoft Jenny",
        "Microsoft Guy Online (Natural)"
      ],
      narrated: "🎙️ Narrated reading",
      words: "Highlight words", on: "on", off: "off", followAlong: "↓ Follow along",
      play: "▶ Play", pause: "❙❙ Pause", resume: "▶ Resume", stop: "■ Stop",
      voice: "Voice", speed: "Speed",
      voiceAria: "Reading voice", speedAria: "Reading speed",
      hint: "reads aloud on your device — pick a voice",
      unsupported: "Your browser can’t read this page aloud. " +
        "Try the latest Safari, Chrome, or Edge."
    },
    es: {
      lineSel: ".esp",
      voiceLang: "es", homeRegion: "ES", defaultVoiceLang: "es-ES",
      // A separate key: an English voice pick must not carry over to a Spanish
      // page — and the English key keeps its exact name, so nobody loses theirs.
      voiceKey: "mtlib_voice_es",
      preferred: [
        "Mónica", "Monica", "Jorge", "Marisol",
        "Microsoft Elvira Online (Natural)", "Microsoft Alvaro Online (Natural)",
        "Microsoft Helena", "Microsoft Laura", "Microsoft Pablo",
        "Google español", "Paulina", "Juan", "Diego",
        "Google español de Estados Unidos"
      ],
      narrated: "🎙️ Lectura narrada",
      words: "Resaltar palabras", on: "sí", off: "no", followAlong: "↓ Seguir la voz",
      play: "▶ Reproducir", pause: "❙❙ Pausa", resume: "▶ Reanudar",
      stop: "■ Detener",
      voice: "Voz", speed: "Velocidad",
      voiceAria: "Voz de lectura", speedAria: "Velocidad de lectura",
      hint: "se lee en voz alta en tu dispositivo — elige una voz",
      unsupported: "Tu navegador no puede leer esta página en voz alta. " +
        "Prueba con la última versión de Safari, Chrome o Edge."
    }
  };
  var T = ES ? STRINGS.es : STRINGS.en;
  var PREFERRED_VOICES = T.preferred;

  function $(sel, root) { return (root || document).querySelector(sel); }

  // The text of one verse in whichever language this edition is, minus the
  // little "note" superscript link. ⚠ `.eng` alone reads NOTHING on a Spanish
  // page — silently, with no error (see the header note).
  function verseText(vrs) {
    var line = $(T.lineSel, vrs) || $(".eng, .esp", vrs);
    if (!line) return "";
    var clone = line.cloneNode(true);
    // reader-notes.js appends its "⋯" opener — and a saved note, and the editor —
    // INSIDE this same line, so stripping only ".notelink" left the narrator
    // reading the button glyph aloud at the end of every verse, and would have
    // read a reader's private note out loud once they saved one. Same strip list
    // as reader-notes.js's own verseText(). (Pre-existing in English too; caught
    // 2026-08-19 by a test that captured what was actually being spoken.)
    clone.querySelectorAll(".notelink, .xrefs, .vclip, .v-tools, .v-note, .v-editor")
      .forEach(function (n) { n.remove(); });
    return (clone.textContent || "").replace(/\s+/g, " ").trim();
  }

  function chapterVerses() {
    return Array.prototype.slice.call(
      document.querySelectorAll("article.chapter .vrs")
    );
  }

  // ---- Original-language reading (trial: these two English pages only) -------

  var ORIGINAL_PAGES = /\/(genesis-1|john-1)(\.html)?$/;
  var silencers = []; // one "stop talking" function per player on the page

  function silenceOthers(mine) {
    silencers.forEach(function (f) { if (f !== mine) f(); });
  }

  function lineText(vrs, sel) {
    var line = $(sel, vrs);
    if (!line) return "";
    var clone = line.cloneNode(true);
    clone.querySelectorAll(".pe, .notelink, .xrefs, .vclip, .v-tools, .v-note, .v-editor")
      .forEach(function (n) { n.remove(); });
    return clone.textContent || "";
  }

  // The divine name is read "Yahweh", whatever vowel points the page prints.
  var DIVINE = /י[֑-ׇ]*ה[֑-ׇ]*ו[֑-ׇ]*ה[֑-ׇ]*/g;
  var YAHWEH = "יַהְוֶה";

  function hebrewText(vrs) {
    var words = lineText(vrs, ".heb")
      .replace(/\{[^}]*\}/g, " ")
      .replace(/[־\-]+/g, " ")
      .split(/\s+/).filter(Boolean);
    // Where the written form (no vowel points) sits beside the read form,
    // speak only the pointed, read one.
    return words.filter(function (w) { return /[ְ-ׇּ]/.test(w); })
      .join(" ").replace(DIVINE, YAHWEH);
  }

  // Modern Greek voices expect one accent mark and no breathings.
  function greekText(vrs) {
    return lineText(vrs, ".grk")
      .replace(/[⸀-⸏\[\]⟦⟧]/g, "")
      .normalize("NFD")
      .replace(/[̀͂]/g, "́")
      .replace(/[̓̔ͅ]/g, "")
      .normalize("NFC")
      .replace(/\s+/g, " ").trim();
  }

  var ORIGINALS = [
    { sel: ".heb", button: "🔊 Hebrew", text: hebrewText,
      voiceLang: "(he|iw)", defaultVoiceLang: "he-IL", voiceKey: "mtlib_voice_he",
      preferred: ["Carmit", "Carmit (Enhanced)"],
      noVoice: "This device has no Hebrew voice installed." },
    { sel: ".grk", button: "🔊 Greek", text: greekText,
      voiceLang: "el", defaultVoiceLang: "el-GR", voiceKey: "mtlib_voice_el",
      preferred: ["Melina", "Melina (Enhanced)"],
      noVoice: "This device has no Greek voice installed." }
  ];

  // ---- The control bar (built lazily on first Listen click) -----------------

  function buildBar(btn) {
    var bar = document.createElement("div");
    bar.className = "audiobar";
    bar.hidden = true;
    btn.closest(".togglebar").insertAdjacentElement("afterend", bar);
    return bar;
  }

  // ---- Pre-generated MP3 path -----------------------------------------------

  // Playback speed for a recording, remembered across chapters. Its own key:
  // the browser-speech slider ("mtlib_rate") is on a different scale. The
  // browser keeps the voice at its own pitch when the speed changes.
  var SPEEDS = [0.8, 0.9, 1, 1.1, 1.25, 1.5];
  var SPEED_KEY = "mtlib_mp3_rate";

  function savedSpeed() {
    try {
      var r = parseFloat(localStorage.getItem(SPEED_KEY));
      return SPEEDS.indexOf(r) >= 0 ? r : 1;
    } catch (e) { return 1; }
  }

  function addSpeedButtons(bar, audio) {
    var row = document.createElement("div");
    row.className = "audio-row audio-speeds";
    row.setAttribute("role", "group");
    row.setAttribute("aria-label", T.speedAria);
    row.style.cssText = "margin-top:10px;gap:6px";
    var lab = document.createElement("span");
    lab.className = "audio-lab";
    lab.textContent = T.speed;
    lab.style.flexBasis = "100%";
    row.appendChild(lab);

    var buttons = SPEEDS.map(function (r) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "audio-btn";
      b.textContent = r + "\u00d7";
      // Equal shares of one line, so all six fit on a narrow phone.
      b.style.cssText = "flex:1 1 0;min-width:0;max-width:72px;padding-left:0;padding-right:0";
      b.addEventListener("click", function () { apply(r); });
      row.appendChild(b);
      return b;
    });

    function mark(rate) {
      buttons.forEach(function (b, i) {
        var on = SPEEDS[i] === rate;
        b.setAttribute("aria-pressed", on ? "true" : "false");
        b.style.borderColor = on ? "var(--gold)" : "";
        b.style.color = on ? "var(--gold)" : "";
      });
    }

    function apply(r) {
      // defaultPlaybackRate too: loading a source resets playbackRate to it.
      audio.defaultPlaybackRate = r;
      audio.playbackRate = r;
      mark(r);
      try { localStorage.setItem(SPEED_KEY, String(r)); } catch (e) { /* private mode */ }
    }

    // A speed picked from the browser's own player menu moves the highlight too.
    audio.addEventListener("ratechange", function () {
      mark(audio.playbackRate);
      if (SPEEDS.indexOf(audio.playbackRate) >= 0) {
        try { localStorage.setItem(SPEED_KEY, String(audio.playbackRate)); } catch (e) {}
      }
    });

    apply(savedSpeed());
    bar.appendChild(row);
    return row;
  }

  // ---- Word-by-word highlight for recordings -------------------------------
  //
  // timings/<lang>/<slug>.json (tools/align_audio.py) says when each word of the
  // page is spoken in the recording. Everything follows audio.currentTime, never
  // a clock, so pause, seek and any speed need nothing of their own. Words are
  // painted with the CSS Highlight API: the page's markup is not touched, so
  // notes, cross-references and the scroll view keep working. A word the aligner
  // wasn't sure of (a negative time), a verse whose wording has changed since,
  // or a browser without the API lights the whole verse instead. A recording
  // whose size or length differs from the file's gets no highlight at all.

  var WORD = /[^\s—–]+/g, REAL = /[0-9A-Za-zÀ-ɏ]/;   // align_audio.py splits the same way
  var SKIP = "button, .notelink, .xrefs, .vclip, .v-note, .v-editor";   // other scripts add buttons inside the line
  var FOLLOW_KEY = "mtlib_follow_words";

  function fingerprint(text) {
    var h = 0x811c9dc5;
    for (var i = 0; i < text.length; i++) h = Math.imul(h ^ text.charCodeAt(i), 0x01000193);
    return ("0000000" + (h >>> 0).toString(16)).slice(-8);
  }

  // [{text, range}] for each spoken word of one verse line.
  function wordRanges(line) {
    var walker = document.createTreeWalker(line, NodeFilter.SHOW_TEXT), node, text = "", at = [], out = [], m;
    while ((node = walker.nextNode())) {
      var skip = node.parentElement.closest(SKIP);
      if (skip && line.contains(skip)) continue;
      at.push([text.length, node]);
      text += node.nodeValue;
    }
    function point(pos, isEnd) {
      var i = at.length - 1;
      while (i > 0 && at[i][0] > (isEnd ? pos - 1 : pos)) i--;
      return [at[i][1], pos - at[i][0]];
    }
    WORD.lastIndex = 0;
    while ((m = WORD.exec(text))) {
      if (!REAL.test(m[0])) continue;
      var a = point(m.index, false), b = point(m.index + m[0].length, true), range = document.createRange();
      range.setStart(a[0], a[1]);
      range.setEnd(b[0], b[1]);
      out.push({ text: m[0], range: range });
    }
    return out;
  }

  function addHighlight(bar, audio, src) {
    var m = /\/narration\/(\w+)\/([\w-]+)\.mp3/.exec(src);
    if (!m || !window.fetch) return;
    fetch("timings/" + m[1] + "/" + m[2] + ".json")
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (doc) {
        if (!doc || doc.v !== 1) return;
        // A chapter recorded again has a different size: better no highlight than a wrong one.
        return fetch(src, { method: "HEAD" })
          .then(function (r) { return +r.headers.get("content-length") || 0; }, function () { return 0; })
          .then(function (bytes) { if (!bytes || bytes === doc.bytes) follow(bar, audio, doc); });
      })
      .catch(function () { /* no timings: the recording simply plays */ });
  }

  function follow(bar, audio, doc) {
    var times = [];   // every word in order: when it starts, its verse, its place in it
    Object.keys(doc.verses).forEach(function (id) {
      var vrs = document.getElementById(id);
      if (!vrs || !vrs.classList.contains("vrs")) return;
      doc.verses[id].w.forEach(function (cs, i) {
        times.push({ t: Math.abs(cs) / 100, sure: cs > 0, vrs: vrs, id: id, i: i });
      });
    });
    if (!times.length) return;
    times.sort(function (a, b) { return a.t - b.t; });

    var canPaint = !!(window.CSS && CSS.highlights && window.Highlight);
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)");
    var css = document.createElement("style");
    css.textContent =
      "::highlight(mt-word){background-color:rgba(232,201,104,.38)}" +
      ':root[data-mt="light"] ::highlight(mt-word){background-color:rgba(255,190,0,.42)}' +
      ".mt-follow{position:fixed;right:12px;z-index:55;display:flex;gap:8px;align-items:center}" +
      ".mt-follow[hidden],.mt-follow [hidden]{display:none}" +
      ".mt-follow .audio-btn{min-height:44px;min-width:44px;box-shadow:0 4px 18px rgba(0,0,0,.35)}" +
      "@media print{.mt-follow{display:none}}";
    document.head.appendChild(css);

    function button(parent, cls) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = cls;
      parent.appendChild(b);
      return b;
    }
    var row = document.createElement("div");
    row.className = "audio-row";
    row.style.marginTop = "10px";
    var toggle = button(row, "audio-btn audio-words");
    bar.appendChild(row);

    var pill = document.createElement("div");
    pill.className = "mt-follow";
    pill.hidden = true;
    var pp = button(pill, "audio-btn");
    var again = button(pill, "audio-btn");
    again.textContent = T.followAlong;
    document.body.appendChild(pill);

    var on = true, following = true, started = false, frame = 0, now = -1, holdUntil = 0, later = 0;
    var lit = null, ranges = null, rangesFor = null;
    try { on = localStorage.getItem(FOLLOW_KEY) !== "off"; } catch (e) { /* private mode */ }

    function clear() {
      if (canPaint) CSS.highlights.delete("mt-word");
      if (lit) lit.classList.remove("speaking");
      lit = null;
      now = -1;
    }

    // The verse's word ranges, or null when the page's wording isn't what was timed.
    function rangesOf(w) {
      if (rangesFor !== w.vrs || (ranges && !ranges[0].range.startContainer.isConnected)) {
        rangesFor = w.vrs;
        var line = $(T.lineSel, w.vrs);
        var got = line ? wordRanges(line) : [];
        var same = got.length && fingerprint(got.map(function (g) { return g.text; }).join(" ")) === doc.verses[w.id].h;
        ranges = same ? got : null;
      }
      return ranges;
    }

    function indexAt(t) {
      var lo = 0, hi = times.length - 1, found = -1;
      while (lo <= hi) {
        var mid = (lo + hi) >> 1;
        if (times[mid].t <= t) { found = mid; lo = mid + 1; } else hi = mid - 1;
      }
      return found;
    }

    // Move only when the spoken line leaves the middle of the screen, so the
    // page steps down every few lines instead of creeping with every word.
    function keepInView(w) {
      if (!following || audio.paused || Date.now() < holdUntil) return;
      var r = canPaint && w.sure && rangesOf(w) ? rangesOf(w)[w.i].range.getBoundingClientRect() : null;
      if (!r) {
        var v = w.vrs.getBoundingClientRect();
        // A whole verse is lit: estimate where in it the voice is.
        var n = doc.verses[w.id].w.length, y = v.top + v.height * w.i / n;
        r = { top: y, bottom: y + 24, height: 24 };
      }
      if (!w.vrs.offsetParent) return;
      var h = window.innerHeight;
      if (r.top < h * 0.12 || r.bottom > h * 0.72) {
        holdUntil = Date.now() + 1200;   // let this move finish before asking for another
        window.scrollTo({ top: window.pageYOffset + r.top - h * 0.2, behavior: reduce && reduce.matches ? "auto" : "smooth" });
      }
    }

    function paint(force) {
      if (!on || !started || audio.ended) { clear(); return; }
      var k = indexAt(audio.currentTime + 0.03);
      if (k < 0) { clear(); return; }
      var w = times[k];
      if (k !== now || force) {
        now = k;
        var list = w.sure && canPaint ? rangesOf(w) : null;
        if (canPaint) CSS.highlights.delete("mt-word");
        if (list) CSS.highlights.set("mt-word", new Highlight(list[w.i].range));
        var verse = list ? null : w.vrs;
        if (lit && lit !== verse) lit.classList.remove("speaking");
        if (verse) verse.classList.add("speaking");
        lit = verse;
      }
      keepInView(w);
    }

    function loop() {
      paint();
      frame = audio.paused ? 0 : requestAnimationFrame(loop);
    }

    function controls() {
      var seen = audio.getBoundingClientRect();
      var away = bar.hidden || seen.bottom < 0 || seen.top > window.innerHeight;
      pill.hidden = !on || !started || audio.ended || !(away || !following);
      pp.hidden = !away;
      again.hidden = following;
      pp.textContent = audio.paused ? "▶" : "❙❙";
      pp.setAttribute("aria-label", audio.paused ? T.resume : T.pause);
      var tabs = $(".mt-tabbar");
      var under = tabs && getComputedStyle(tabs).display !== "none" ? tabs.offsetHeight : 0;
      var install = $(".mt-app-bar");   // the get-the-app bar, when it is showing: sit above it
      if (install && install.offsetHeight) under = Math.max(under, window.innerHeight - install.getBoundingClientRect().top);
      pill.style.bottom = "calc(" + (under + 14) + "px + env(safe-area-inset-bottom))";
    }

    function label() {
      toggle.textContent = T.words + ": " + (on ? T.on : T.off);
      toggle.setAttribute("aria-pressed", on ? "true" : "false");
    }

    // The reader scrolls, taps or types: leave the page where they put it.
    function letGo(e) {
      if (!started || !following || (e.target.closest && e.target.closest(".audiobar, .mt-follow, .togglebar"))) return;
      following = false;
      controls();
    }
    window.addEventListener("wheel", letGo, { passive: true });
    window.addEventListener("touchmove", letGo, { passive: true });
    window.addEventListener("keydown", function (e) {
      if (/^(ArrowUp|ArrowDown|PageUp|PageDown|Home|End| )$/.test(e.key) && !/^(INPUT|TEXTAREA|SELECT|BUTTON|AUDIO)$/.test(e.target.tagName)) letGo(e);
    });
    document.addEventListener("mousedown", function (e) {
      if (e.clientX >= document.documentElement.clientWidth) letGo(e);   // the scrollbar
    });
    document.addEventListener("click", function (e) {
      if (e.target.closest("article.chapter, a[href^='#']")) letGo(e);     // a note, a verse, a word to look up
    });

    function start() {
      started = true;
      if (!frame) loop();
      controls();
    }
    audio.addEventListener("play", function () {
      if (audio.currentTime < 0.5) following = true;
      start();
    });
    audio.addEventListener("pause", function () { paint(); controls(); });
    audio.addEventListener("seeking", function () {
      // Don't pull the page out from under a finger still dragging the time bar.
      holdUntil = Date.now() + 700;
      started = true;
      paint();
      clearTimeout(later);
      later = setTimeout(function () { paint(); controls(); }, 750);
    });
    audio.addEventListener("timeupdate", function () { if (!frame) paint(); });
    audio.addEventListener("ended", function () { clear(); following = true; controls(); });
    window.addEventListener("scroll", function () { if (started) controls(); }, { passive: true });
    bar.parentNode.addEventListener("click", function () { setTimeout(controls, 0); });

    pp.addEventListener("click", function () {
      if (audio.paused) audio.play().catch(function () {}); else audio.pause();
    });
    again.addEventListener("click", function () {
      following = true;
      holdUntil = 0;
      paint(true);
      controls();
    });
    toggle.addEventListener("click", function () {
      on = !on;
      following = true;
      try { localStorage.setItem(FOLLOW_KEY, on ? "on" : "off"); } catch (e) { /* private mode */ }
      label();
      if (on) { paint(true); } else clear();
      controls();
    });

    label();
    if (!audio.paused) start();   // Listen was already playing when the timings arrived
  }

  function mountMp3(bar, src, onFail) {
    var note = document.createElement("div");
    note.className = "audio-hint";
    note.textContent = T.narrated;
    var audio = document.createElement("audio");
    audio.className = "audio-el";
    audio.controls = true;
    audio.preload = "none";
    audio.src = src;
    function quiet() { audio.pause(); }
    silencers.push(quiet);
    audio.addEventListener("play", function () { silenceOthers(quiet); });
    bar.appendChild(note);
    bar.appendChild(audio);
    addSpeedButtons(bar, audio);
    addHighlight(bar, audio, src);
    audio.addEventListener("error", function () {
      // File missing or undecodable — fall back to browser speech.
      bar.innerHTML = "";
      onFail();
    });
    audio.play().catch(function () { /* a blocked autoplay is fine; controls remain */ });
    return audio;
  }

  // ---- Browser-speech path --------------------------------------------------

  function SpeechReader(bar, L) {
    L = L || {
      text: verseText, voiceLang: T.voiceLang, defaultVoiceLang: T.defaultVoiceLang,
      voiceKey: T.voiceKey, preferred: PREFERRED_VOICES
    };
    var synth = window.speechSynthesis;
    var verses = chapterVerses();
    var idx = 0;
    var playing = false;
    var voices = [];
    var keepAlive = null;

    function mkBtn(label) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "audio-btn";
      b.textContent = label;
      return b;
    }

    // --- UI ---
    var play = mkBtn(T.play);
    var stop = mkBtn(T.stop);
    var voiceSel = document.createElement("select");
    voiceSel.className = "audio-voice";
    voiceSel.setAttribute("aria-label", T.voiceAria);
    var rate = document.createElement("input");
    rate.type = "range"; rate.min = "0.6"; rate.max = "1.3"; rate.step = "0.05";
    rate.className = "audio-rate";
    rate.value = localStorage.getItem("mtlib_rate") || "0.95";
    rate.setAttribute("aria-label", T.speedAria);
    var hint = document.createElement("span");
    hint.className = "audio-hint";
    hint.textContent = L.noVoice ? "" : T.hint;

    var row = document.createElement("div");
    row.className = "audio-row";
    row.appendChild(play);
    row.appendChild(stop);
    var vlab = document.createElement("label");
    vlab.className = "audio-lab";
    vlab.textContent = T.voice;
    vlab.appendChild(voiceSel);
    row.appendChild(vlab);
    var slab = document.createElement("label");
    slab.className = "audio-lab";
    slab.textContent = T.speed;
    slab.appendChild(rate);
    row.appendChild(slab);
    bar.appendChild(row);
    bar.appendChild(hint);

    // Tag a voice from a region other than this language's home one, so a
    // reader can tell "Mónica (ES)" from "Paulina (MX)". English keeps its
    // long-standing "(UK)" tag and nothing else, exactly as before.
    function regionTag(v) {
      var m = /^[a-z]{2}[-_]([A-Za-z]{2})/.exec(v.lang || "");
      if (!m) return "";
      var r = m[1].toUpperCase();
      if (!ES) return r === "GB" ? " (UK)" : "";   // unchanged English behaviour
      return r === T.homeRegion ? "" : " (" + r + ")";
    }

    function loadVoices() {
      var want = new RegExp("^" + L.voiceLang, "i");
      voices = (synth.getVoices() || []).filter(function (v) {
        return want.test(v.lang);
      });
      // No voice installed for this language: offer every voice rather than an
      // empty list, so the reader can at least pick something that speaks.
      // Never for Hebrew or Greek: another language's voice cannot read them.
      if (!voices.length && !L.noVoice) voices = synth.getVoices() || [];
      if (L.noVoice) hint.textContent = voices.length ? "" : L.noVoice;
      voiceSel.innerHTML = "";
      voices.forEach(function (v, i) {
        var o = document.createElement("option");
        o.value = String(i);
        o.textContent = v.name + regionTag(v);
        voiceSel.appendChild(o);
      });
      var saved = localStorage.getItem(L.voiceKey);
      var pick = -1;
      if (saved) pick = voices.findIndex(function (v) { return v.name === saved; });
      if (pick < 0) {
        for (var p = 0; p < L.preferred.length && pick < 0; p++) {
          pick = voices.findIndex(function (v) { return v.name === L.preferred[p]; });
        }
      }
      if (pick < 0) {
        var home = new RegExp("^" + L.defaultVoiceLang, "i");
        pick = voices.findIndex(function (v) { return home.test(v.lang); });
      }
      if (pick < 0) pick = 0;
      voiceSel.value = String(Math.max(0, pick));
    }

    function currentVoice() {
      return voices[parseInt(voiceSel.value, 10)] || null;
    }

    function highlight(on) {
      verses.forEach(function (v) { v.classList.remove("speaking"); });
      if (on && verses[idx]) {
        verses[idx].classList.add("speaking");
        verses[idx].scrollIntoView({ behavior: "smooth", block: "center" });
      }
    }

    function speakCurrent() {
      if (idx >= verses.length) { finish(); return; }
      var text = L.text(verses[idx]);
      if (!text) { idx++; speakCurrent(); return; }
      var u = new SpeechSynthesisUtterance(text);
      var v = currentVoice();
      // Always stamp a lang: with no matching voice installed the engine still
      // has to be told this is Spanish, or it reads it with English phonetics.
      u.lang = (v && v.lang) || L.defaultVoiceLang;
      if (v) u.voice = v;
      u.rate = parseFloat(rate.value) || 1;
      u.onend = function () { if (playing) { idx++; speakCurrent(); } };
      u.onerror = function () { if (playing) { idx++; speakCurrent(); } };
      highlight(true);
      synth.speak(u);
    }

    function start() {
      if (playing) return;
      silenceOthers(quiet);
      playing = true;
      play.textContent = T.pause;
      if (idx >= verses.length) idx = 0;
      speakCurrent();
      // Chrome silently stops long sessions; nudge it to keep going.
      keepAlive = setInterval(function () {
        if (playing && (synth.speaking || synth.pending)) { synth.pause(); synth.resume(); }
      }, 8000);
    }

    function pause() {
      playing = false;
      play.textContent = T.resume;
      synth.cancel(); // cancel + re-speak-from-idx is more reliable than pause()
      if (keepAlive) { clearInterval(keepAlive); keepAlive = null; }
    }

    function quiet() { if (playing) pause(); }
    silencers.push(quiet);

    function finish() {
      playing = false;
      idx = 0;
      play.textContent = T.play;
      highlight(false);
      if (keepAlive) { clearInterval(keepAlive); keepAlive = null; }
    }

    play.addEventListener("click", function () { playing ? pause() : start(); });
    stop.addEventListener("click", function () { synth.cancel(); finish(); });
    voiceSel.addEventListener("change", function () {
      var v = currentVoice();
      if (v) localStorage.setItem(L.voiceKey, v.name);
      if (playing) { synth.cancel(); speakCurrent(); } // apply the new voice now
    });
    rate.addEventListener("change", function () {
      localStorage.setItem("mtlib_rate", rate.value);
      if (playing) { synth.cancel(); speakCurrent(); }
    });

    loadVoices();
    if (typeof synth.onvoiceschanged !== "undefined") {
      // addEventListener, so a second player does not unhook the first.
      synth.addEventListener("voiceschanged", loadVoices);
    }

    // Stop cleanly if the reader leaves the page.
    window.addEventListener("beforeunload", function () { synth.cancel(); });

    this.autostart = start;
  }

  function unsupported(bar) {
    var d = document.createElement("div");
    d.className = "audio-hint";
    d.textContent = T.unsupported;
    bar.innerHTML = "";
    bar.appendChild(d);
  }

  function addOriginalButtons(listen) {
    if (ES || !ORIGINAL_PAGES.test(location.pathname)) return;
    if (!("speechSynthesis" in window)) return;
    ORIGINALS.forEach(function (L) {
      if (!$("article.chapter .vrs " + L.sel)) return;
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "tgl tgl-audio";
      btn.textContent = L.button;
      listen.insertAdjacentElement("afterend", btn);
      var bar = null;
      btn.addEventListener("click", function () {
        if (bar) {
          bar.hidden = !bar.hidden;
          btn.classList.toggle("done", !bar.hidden);
          return;
        }
        bar = buildBar(btn);
        bar.hidden = false;
        btn.classList.add("done");
        new SpeechReader(bar, L).autostart();
      });
    });
  }

  // ---- Wire the Listen button ----------------------------------------------

  function init() {
    var btn = document.getElementById("audiotgl");
    if (!btn) return; // not a chapter page
    var bar = null;
    var started = false;
    addOriginalButtons(btn);

    btn.addEventListener("click", function () {
      if (!bar) bar = buildBar(btn);

      // Repeat clicks just toggle the bar's visibility.
      if (started) {
        bar.hidden = !bar.hidden;
        btn.classList.toggle("done", !bar.hidden);
        return;
      }

      started = true;
      bar.hidden = false;
      btn.classList.add("done");

      var mp3 = btn.getAttribute("data-audio");
      function toSpeech() {
        if (!("speechSynthesis" in window)) { unsupported(bar); return; }
        new SpeechReader(bar).autostart();
      }
      if (mp3) mountMp3(bar, mp3, toSpeech);
      else toSpeech();
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
