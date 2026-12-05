// Chapter audio reader for The MisterLibrarian Bible Project.
//
// Two ways to hear a chapter read aloud, tried in this order:
//
//   1. A pre-generated narration MP3, when one exists for this chapter. The
//      build stamps the Listen button with data-audio="audio/genesis-N.mp3"
//      only when that file is actually present, so every reader hears the same
//      single warm-narrator voice. Generate those files with gen_audio.py.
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
