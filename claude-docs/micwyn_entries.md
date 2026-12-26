# Encyclopedia and dictionary entries live on Micwyn (decided 2026-12-06)

**Michael's decision:** one encyclopedia entry and one dictionary entry per subject, written ONCE on Micwyn, "very exhaustive", and shown on
mistertranslation.com (since 2026-12-23) in a new tab: one click on a link opens the full Micwyn entry; no side panel. Mister Translation's own short entries (`ency/<slug>.html`,
`dict/<slug>.html`) stay as the fallback (opened in the new tab when Micwyn has no entry). Pilot: 10 encyclopedia + 10 dictionary entries, then rolled out to every English
chapter page the same day. Read this whole file before writing or editing a Micwyn entry.

## Dictionary words: two rules for every word moved or created (Michael, 2026-12-14)

1. **Micwyn's page is for an English reader.** Headed with the English spelling, then one plain line of meaning, then the Hebrew,
   smaller, then the whole entry. In agorai `functions/_lib/word_entries.js` every word has `en` and `gloss` (a test fails without
   them), `at: "<en>-hebrew"` when the spelling is also an ordinary English word (River Avon, "ed", a Brit), and `WORD_POINTERS`
   for other spellings.
2. **The two entries do different jobs, so keep both.** This site's `dict/<slug>.html` says **why the chapters translate the word as
   they do**; Micwyn's says **what the word means**. Never shorten, stub or replace this site's dictionary pages. There is no side panel any more (new tab since 12-23), so the
   Micwyn word entry points to ours: **every Micwyn word entry ends with ONE link line, after its Sources list** (Michael 12-23: not a section):
   `[Translator's note on Mister Translation](https://mistertranslation.com/dict/<slug>.html)`. Add it to every NEW word entry; the 383 existing ones were backfilled 12-23
   (`dict/yesha.html` does not exist, so Yesha has none).

**Publishing the queue (Mac sessions only: the Scribe key and the agorai deploy are there).** `tools/micwyn_entries/queue/` holds
entries written by chapter sessions (see its README). For each: check the sources, add "Every verse" from the Strong's number
(`dictionary/lemma.py`, saved to a file), build with `queue/build_queue.py <file> <outdir> <every-verse.md>`, publish with `publish.py`, add the word to agorai `mt_entries.js` (`dict:`) and `word_entries.js`, land,
then `git mv` the file into `queue/done/`. **Publish the queue before starting older words.**

## What a new chapter gets without any work, and what it does not

- **Automatic:** `build.py` adds `ref-panel.js` to every English chapter page (`_refpanel_tag`). A click on an Encyclopedia or Dictionary
  link opens a new tab. If the subject has a Micwyn entry that tab shows it; if not (HTTP 404 from Micwyn, or Micwyn down) it shows the
  site's own `ency/` or `dict/` page. `tools/check_ref_panel.py` (run by `build.py` and by `.github/workflows/ref-panel-guard.yml`) fails if
  `ref-panel.js` loses its tracking/new-tab code or a chapter page loses the tag. A stale-branch merge reverted `ref-panel.js` twice in one day; **after landing, check that
  `git show origin/main:ref-panel.js` is the copy you committed and that the guard passes.**
- **NOT automatic:** writing the Micwyn entry for a subject the new chapter introduces. The chapter checklist still creates the short entry
  (that is the fallback and stays). To also give a subject a full Micwyn entry, follow the steps below. Only subjects with a Micwyn entry
  and a mapping show the full text; every other subject shows the short one, which is fine.
- Spanish pages do not load the panel yet. English only.

## Which subjects get a full entry

This paragraph is about ENCYCLOPEDIA names; every new Hebrew or Aramaic dictionary word gets one (the queue, above). Do not write one for every name. Write one when the chapter you are shipping makes the subject central (a person, place or Hebrew word
that readers will click), and when you can source every claim. The 20 done so far: Aaron, Joshua, Eleazar, Phinehas, Isaac, Jacob,
Abraham, Balaam, Joseph, Moses, and (added 12-06, converting older short entries) Esau, Terah, Nahor, then the most-linked subjects: Jesus (4193), David (4194), Jehovah (4195), Paul (4196), Philistines (4197), then Pharisees (4199), Saul (4200), Judah (4201), Peter (4202), Solomon (4203), then Amorites (4205), Benjamin (4206), Reuben (4207), Timothy (4208), John the Baptist (4209), then Elijah (4213), Gad (4210), Ammon (4212), Satan (3284, an older entry mapped as it stood), Samuel (4214), then Ephraim and Manasseh (4215), Hittites (4216), Joab (4217), Amalek (4218), Pharaoh of the Exodus (4219); brit, torah, emet, tamim, qadosh, qanna, ed, chok, sefer, yam-suf. Check
`functions/_lib/mt_entries.js` in the agorai repo for the current list before starting.

## Converting an older short entry (done for Esau, Terah, Nahor on 12-06)

Michael asked to move the older biblical encyclopedia entries over. The short `ency/<slug>.html` entry is **material, not a source**: read it to see what
the site already says, then write the Micwyn entry from real sources and keep the short entry as the fallback (do not delete it). Pick subjects the
chapters link most (`grep -o 'encyclopedia.html#[a-z0-9-]*' <chapter>.html`, minus what `mt_entries.js` already maps). One entry took roughly an hour
of reading and checking, so do a few at a time. Worked examples with the build scripts: `tools/micwyn_entries/examples/esau_build.py`,
`terah_nahor_build.py`.

## The steps (one entry)

1. **Check it does not exist.** Search Micwyn for the title and the agorai `mt_entries.js` map. For a Hebrew word, check by Hebrew
   consonants, not only slug (Mister Translation's own dictionary has had duplicates under different spellings).
2. **Open every source and read it** (`tools/micwyn_entries/fetch_sources.py je|ej|jefind`, and `verses.py` for Mister Translation's own wording) (rule from Michael, no exceptions: every source opened, every claim sourced, nothing written from
   memory). Sources that work by `curl`: jewishencyclopedia.com (find the article id on its search page), encyclopedia.com
   (*Encyclopaedia Judaica*, 2007), Sefaria API v3 texts and `api/words/<hebrew>` (BDB, Klein, Jastrow), api.alquran.cloud (Saheeh
   International). Britannica returns 403. Quote **Mister Translation's own rendering** of a verse (read the built page), and write
   "Jehovah", never "the LORD". Say "communities", never "squares". Mister Translation uses Hebrew verse numbering (Exodus 20:12 is
   English 20:16): say so when the English number differs.
3. **Draft** in the shape of the examples in `tools/micwyn_entries/examples/` (`aaron.md` = an encyclopedia entry, `yamsuf_build.py` +
   `yamsuf_verses.md` = a dictionary entry). Cite with `«key»` marks: `«bdb» «klein» «jastrow» «mtdict» «mamre»`, `«mt:Exodus 5:14»` (a
   Mister Translation verse), `«src:Title|URL»`. `mk.py` numbers them by first use and builds the Sources list. Do not write an
   invented quotation, an invented Jastrow phrasing, or event details the source does not give; several drafts had these removed in review.
4. **Dictionary entry template:** opening sentence; *At a glance* table (Hebrew, English spellings, part of speech, main meanings, verse
   count, Greek rendering); *Meanings* (BDB); *Origin*; the uses grouped; later Jewish usage (Jastrow / Jewish Encyclopedia); **Every verse**
   (see step 5); *Sources*. **Encyclopedia entry:** opening sentence with `[[picture 1]]` after it; sections by life or topic; Jewish,
   Christian and Islamic tradition where each applies; critical scholarship; *Sources*.
5. **Every verse (dictionary entries).** Build the text cache once: `python3 tools/micwyn_entries/build_cache.py voc` (a few minutes).
   Then `vconc.py forms CONSREGEX [VOCALREGEX] [NOT,tokens]` lists the forms found, and `vconc.py list ...` prints the verse list with
   links only where Mister Translation has translated the verse. **Letter matches catch other words** (emet: *amah*; tamim: *tummim*;
   ed: *mo'ed*, *ad*, the infinitive; chok: Isaiah 30:8; sefer: Kiriath-sepher): filter by vowels, read the odd forms, drop the strangers
   by hand, and say in the entry which look-alikes were excluded and that each matched FORM (not every verse) was checked.
6. **Pictures** (up to 3; **always look at the picture the site chose, then fix the caption** with an edit, because it is read aloud to people who
   cannot see it and the first caption you write is a guess; the image itself did not change when only the caption changed). A Commons search that
   returns scanned book PDFs places nothing (Terah got no picture until the query was a photo of the Ziggurat of Ur): name the actual thing, or a
   painter and title ("Matthias Stom Esau selling his birthright"). Describe the whole scene, not what you wish it showed. **Keep a caption under about 150 characters**: a 164-character one was cut off mid-word in the panel.
   Original instructions: `pictures=[{"search": "<Wikimedia Commons query>", "caption": "<one plain sentence describing the picture>"}]`,
   with `[[picture 1]]` on a line of its own in the body. The site finds, checks and stores a freely licensed image; you never write an
   address. See `~/projects/agorai/house/ENCYCLOPEDIA.md` ("Pictures") for the rules.
7. **Title.** Dictionary entries are titled `<word> (Hebrew word)`. A common first name needs a qualifier so Micwyn's title auto-linking
   does not hit athletes etc.: "Joseph (son of Jacob)", "Isaac (patriarch)". **Titles can NOT be changed after publishing**, so settle it first.
8. **`link_skip`** is capped at 12 communities (the rest are silently dropped); `mk.py` sends the busiest 12 (world, politics, tech,
   places, markets, health, bitcoin, science, culture, history, sports, business).
9. **Publish as Scribe** (Michael's posting account; the key is in the macOS Keychain and is never printed):
   `python3 tools/micwyn_entries/publish.py create payload.json` prints the thread id. To fix an entry afterwards:
   `publish.py edit <id> payload.json`; the payload must carry `body` AND `pictures` again or the images are stripped. **Chain the
   payload-building step and the publish with `&&`, never `;`** (a failed edit script once let an uncorrected entry go live).
10. **Map it** so the panel can find it. In the agorai repo add the slug and thread id to `functions/_lib/mt_entries.js`
    (`ency: { <slug>: <id> }` or `dict: { <slug>: <id> }`; the slug is the Mister Translation slug, `encyclopedia.html#<slug>` /
    `dictionary.html#<slug>`). Land it from its own worktree with that repo's `tools/land.sh` (read that repo's CLAUDE.md first: own worktree,
    never commit in `~/projects/agorai`, wait about a minute after the deploy before live checks). The endpoint is cached for a day at the edge,
    so a mapping made today can take until tomorrow to show on a page that already asked and got a 404.
11. **Verify live.** `curl -s 'https://micwyn.com/api/ref-entry?kind=ency&slug=<slug>&lang=en'` must return JSON with `html`. Then open a chapter
    that links the subject, click it, and confirm the panel shows the Micwyn text with the "Discuss this on Micwyn" link and the folded
    "Every verse" list (headless Chrome, 500px minimum width, per the visual-check rule).

## Picking what to convert next, and source notes from the top-five batch (12-06)

- **Rank by chapter-page links** (a stand-in for visits until GoatCounter numbers are read): count the distinct English chapter pages that link `ency/<slug>.html` or
  `encyclopedia.html#<slug>`, minus what `mt_entries.js` maps. After five batches the next unmapped ones by count were Nebuchadnezzar, the Ark of the Covenant, Canaanite, Judas Iscariot, Sihon, Levi, Caiaphas (recount before picking). `abram` was mapped to the Abraham thread (same person, no new entry).
- **JE ids found:** Jesus of Nazareth `8616-jesus-of-nazareth`, Jehovah `8568-jehovah`, Names of God `11305-names-of-god`, David `4922-david`, Saul of Tarsus (Paul) `13232-saul-of-tarsus`,
  Philistines `12107-philistines`. JE ids run alphabetically, so a missing name can be found by probing ids near its neighbours.
- **EJ paths differ by subject:** Jesus, David, Philistines are under `religion/encyclopedias-almanacs-transcripts-and-maps/<slug>` (pass it as the third argument of `fetch_sources.py ej`);
  there is NO EJ article for Paul or Jehovah on encyclopedia.com. Paul used the Gale *World Religions Reference Library* entry (`paul-saint`) plus JE; Gale has slips
  (it calls Ephesus a region, and gives Paul a brother), so use only what is plainly right.
- **Dated or polemical sources must be attributed, not adopted.** JE's Paul (Kohler, 1906) rejects Galatians and diagnoses epilepsy; the entry reports those as one 1906 scholar's views and says the Gale entry names Galatians undisputed.
- **A picture search can place nothing** (Jehovah: "Great Psalms Scroll 11Q5 Tetragrammaton paleo-Hebrew" found 0 candidates). Retry with `publish.py edit <id>` and a shorter query naming the thing ("Tetragrammaton Dead Sea Scroll Hebrew").
- **Sources to quote for a divine-name or doctrine entry live on Mister Translation itself**: its `ask/<slug>.html` pages (Dear Mr. Librarian) state why a choice was made (e.g. `ask/jehovah.html`). Read them before writing.

## Source notes from the second batch (12-06): Pharisees, Saul, Judah, Peter, Solomon

- **JE ids:** Pharisees `12087-pharisees`, Saul `13224-saul`, Judah `8954-judah`, Solomon `13842-solomon`, Simon Cephas (Peter) `13739-simon-cephas`. EJ (encyclopedia.com, third argument as above) exists for Pharisees, Saul, Solomon;
  its "Judah" page is really the *New Catholic Encyclopedia* (R. Barrett) and must be cited as that (the footer names the real source: always read the end of the fetched text).
- **No EJ for Peter**: used the Catholic Encyclopedia (Kirsch, 1911, `newadvent.org/cathen/11744a.htm`) and JE. They take opposite sides (the CE is apologetic, the JE calls much of Acts legend and Galatians "spurious"): the entry opens with a short "About the sources" section and attributes every judgment.
- **Slugs that name one person twice**: MT has both `peter` and `simon-peter`; both map to the same thread. Check `ency/<slug>.html` for such pairs before mapping. `judah` covers both the son of Jacob and the tribe, and `saul-king` is the slug for Saul.
- **A title for two things**: "Judah (son of Jacob, and his tribe)".
- **Numbering**: Genesis to 1 Kings in MT now use standard (English) verse numbers, so EJ's bracketed English numbers match MT there; elsewhere say when they differ.
- **mk.py `build()` writes `<out>.json` and `<out>.md` itself and returns the cite order**: never `print(build(...))` into the json file (it overwrote one payload with the list of keys).
- **Picture captions were wrong for 4 of 5 again** (church interior, a Madonna by Crivelli for "Saint Peter", a dark Bassano painting): the search verdict "ok" only means a painting of the right title exists. Download the image from the thread page (`curl -sL https://micwyn.com/t/<id>/<slug>` and read the first `<img src="/m/...">`), look at it, and fix by `edit`; to change the picture, change the `search`, not just the caption.

## Source notes from the third batch (12-06): Amorites, Benjamin, Reuben, Timothy, John the Baptist

- **JE ids:** Amorites `1422-amorites`, Benjamin `2947-benjamin`, Reuben `12700-reuben` and `12701-reuben-tribe-of`, John the Baptist `8733-john-the-baptist` (it exists; search `jefind baptist`, not the full name). No JE or EJ article for Timothy.
- **encyclopedia.com slugs** (all under `religion/encyclopedias-almanacs-transcripts-and-maps/`): `amorites`, `reuben`, `john-baptist` are *Encyclopaedia Judaica*; `benjamin-0` is the EJ one, while the other `benjamin` page is the *New Catholic Encyclopedia*; `timothy-st`, `john-baptist-st`, `pastoral-epistles` are *New Catholic Encyclopedia*. The footer of the fetched text names the real source.
- **Other sources that answer curl:** Josephus (Whiston) on Perseus, Easton's Bible Dictionary on Wikisource, the Catholic Encyclopedia on newadvent.org.
- **Both slugs** `amorite` and `amorites` are on the site; both map to 4205.
- **A caption edit re-runs the picture search and can swap the image** (Benjamin turned from a tinted postcard into a black-and-white photo). After the LAST edit, download the picture again and look; compare, do not assume.
- **A picture titled with the right name can be the wrong person**: a "Saint Timothy" fresco showed a bishop beside Cyril of Alexandria, not Paul's companion. Read the labels in the image.

## Source notes from the fourth batch (12-06): Elijah, Gad, Ammon, Satan, Samuel

- **Check that Micwyn does not already have the subject** before reading sources: `curl -s https://micwyn.com/sitemap.xml | grep -i '/t/[0-9]*/<name>'`. Satan already had a long sourced entry (3284); `create` refused with HTTP 409. Map the existing one rather than overwrite it.
- **JE ids:** Satan `13219-satan`, Elijah `5634-elijah`, Samuel `13079-samuel`. **encyclopedia.com:** `satan`, `elijah` are EJ; `samuel-0` is the EJ biblical Samuel, `samuel` is the Babylonian amora, `samuel-1` is the *New Catholic Encyclopedia*.
- **A painting titled with Elijah's chariot showed Saint Francis.** Look at every picture.

## Source notes from the fifth batch (12-06): Ephraim and Manasseh, Hittites, Joab, Amalek, Pharaoh of the Exodus

- **A joint MT page** (`manasseh-ephraim` beside `ephraim` and `manasseh`) got one joint entry mapped to all three slugs.
- **JE ids:** `5793-ephraim`, `10343-manasseh`, `7774-hittites`, `8684-joab`, `1351-amalek-amalekites`, `12086-pharaoh`, `5939-exodus`. **encyclopedia.com:** `ephraim-1` (EJ; `ephraim` is Catholic, `ephraim-0` a Berlin family), `manasseh` (the tribe; `manasseh-0` is the king), `hittites`, `joab`, `amalekites`, `pharaoh`, `exodus-book`.
- **A caption edit swapped two images again** (a whole stele became a traced close-up). Re-look after the last edit, every time.

## Source notes from the sixth batch (12-07): Nebuchadnezzar (4261), Sihon (4262), Ark of the Covenant (4263), Canaanites (4264), Judas Iscariot (4265)

- **JE ids:** `11407-nebuchadnezzar`, `13655-sihon`, `7642-heshbon`, `1777-ark-of-the-covenant`, `3955-canaan`, `3956-canaanites-the`, `9033-judas-iscariot`. **encyclopedia.com:** `nebuchadnezzar`, `sihon`, `ark-covenant`, `canaan-land` are EJ; `canaanites` is the modern Israeli movement; `ugarit` is the *New Catholic Encyclopedia*. No encyclopedia.com article for Judas: Catholic Encyclopedia `08539a.htm` and Easton.
- **Grep the sitemap unanchored** (`grep -oiE '/t/[0-9]+/[a-z0-9-]*(name)[a-z0-9-]*'`): it turned up an existing Gospel of Judas entry (3480), which Judas now links.
- **Some chapter pages have no verse anchors** (acts-1, daniel-1): `verses.py` prints MISSING although they are translated. Cite the chapter page without `#v`.
- `canaan` (the land and its ancestor) was left unmapped on purpose; only `canaanite` points at 4264.
- The review before publishing caught claims taken from the short entry or from memory (captions too). Check each sentence against a source you opened, and read verses in full, not cut off.

## Source notes from the seventh batch (12-07): Jonathan (4266), Levi (4267), Caiaphas (4268), Og (4269), Baal (4270)

- **JE ids:** `8760-jonathan-jehonathan`, `9800-levi`, `3903-caiaphas`, `11672-og`, `2236-baal-and-baal-worship`. **encyclopedia.com:** `jonathan-0` (son of Saul), `levi`, `caiaphas-joseph`, `og`, `baal-worship` are EJ; `baal` is the *New Catholic Encyclopedia*. Catholic Encyclopedia for Caiaphas: `03143b.htm`.
- Verse text: strip the `vnum` span before reading a verse block; for pages without anchors split on `<div class="vrs">`.
- A `[[picture N]]` marker with no matching picture is easy to leave behind: count markers against `pictures` before `create`, and again if a search places nothing (Og).
- EJ text shows accented transliterations as `?`: do not rebuild such a name from the garble.

## Source notes from the eighth batch (12-07)

- Sources: JE `8542-jebusites`, `13178-sanhedrin`, `6658-giants` (Rephaim), `8235-isaiah`, `8236-isaiah-book-of`.
  EJ `sanhedrin` is the Mishnah tractate, `isaiah-book` is the New Catholic Encyclopedia, and EJ `silas` is a
  different, Jewish Silas. No JE/EJ article for Silvanus: Easton's "Silas" on Wikisource was used.
- `valley-of-rephaim` is a separate subject from `rephaim`; it is left unmapped.
- Pictures: long queries often place nothing, so use short ones. Before wording a caption, look up the file the
  search picked (the edit response's `picture_report` names it): "Golan dolmen" gave a drawing, not a photo.

## Subjects with a Micwyn entry redirect there (step 1 2026-12-07, step 2 2026-12-22)

Step 1 cut the English `ency/<slug>.html` of a mapped subject to a summary plus "Read the full entry on Micwyn". Step 2
(Michael, 2026-12-22, after a Micwyn house-AI answer sent a reader to the Noah stub): those pages now go straight to the entry.
A 301 at the edge (`cf/mt-redirects.js`, route `mistertranslation.com/ency/*`, map `"ency"` in `cf/agorai-redirects.json`)
and, as the fallback, a `blogkit.redirect_stub` meta-refresh page whose canonical names the Micwyn URL (so the sitemap skips
it). **After mapping a new batch, run `python3 tools/micwyn_entries/stubs.py`** (after the agorai mapping is on origin/main),
commit `micwyn_stubs.json`, `cf/agorai-redirects.json` and the changed pages, then deploy the Worker:
`npx wrangler deploy -c cf/mt-redirects.wrangler.jsonc` (CI does not deploy it). No full build needed for the pages; run
`build.build_sitemap()` to drop them from the sitemap. Text added to such a subject's `library_data.py` entry shows nowhere in
English: a new fact belongs in the Micwyn entry. The long text is kept in `library_data.py`, so removing a slug restores the
page. Spanish pages are untouched (they keep their own entry; their sitemap hreflang no longer names the English page).

## Source notes from the sixty-third batch (12-13): 20 entries, Shobach to Tacitus

- Threads 6003-6022; map 119.
- Sources: Mount of Beatitudes has Catholic Encyclopedia 02369a (J. F. Fenlon; Karn Hattin) and EJ "Tabgha"; ISBE never uses the name. Pliny: New Catholic Encyclopedia (M. R. P. McGuire) and the Fordham sourcebook text of Letters 10.96-97; Tacitus: New Catholic Encyclopedia (W. R. F. Tongue). The Catholic Encyclopedia has no article under either Roman.
- encyclopedia.com "david" is New Catholic Encyclopedia (F. Buck), not Encyclopaedia Judaica.
- Hosah the doorkeeper has no outside source found: it rests on 1 Chronicles 16 alone (ISBE "Hosah" is the town).
- A scholar's given name can link (Oscar, Thomas, John, Benjamin): cite initials.
- "anointed" links to the Anointed entry; reword.
- Thin: hosah, tabbath, zereth-shahar, goiim-gilgal, shobach.
- Two or more sources: davids-sons-in-jerusalem, mount-of-beatitudes, pliny-the-younger, shobi-son-of-nahash, solomons-dedication-prayer, tamar-south. One source: the other 14 (Tacitus New Catholic Encyclopedia; davids-ten-concubines and solomons-judgment Encyclopaedia Judaica; the rest ISBE). For Susanna and Hosah the outside source covers only the name or a namesake: the person rests on the Bible text.
- Socoh (5569) is the Judah town; in 1 Kings 4:10 link the chapter instead.

## Source notes from the sixty-second batch (12-13): 20 entries, Aeneas to Serah

- Threads 5968-5982, 5987, 5988, 5990-5992; map 118.
- `reuse.py` carries a per-batch table: rewrite it (or run `all.py` on each name) for every batch, or the coverage check is skipped.
- The linker excludes only the entry's own thread, so a title name that another entry holds (Ahimelech, Eliezer, Enoch, Zephaniah, Aijalon) links to the namesake. Fix: make the first mention an explicit link to the MT chapter and do not repeat the bare name, except where the other entry is the one meant.
- Hyphenated names (Sela-hammahlekoth, Baal-shalishah) can link their first part to another entry.
- ISBE "Gizrites" gives Kethibh and Qere the reverse of the Hebrew on 1 Samuel 27:8 (written Girzi, read Gizri). Follow the Hebrew.
- `encyclopedia.com/.../enoch` is New Catholic Encyclopedia (J. Plastaras), not Encyclopaedia Judaica: check the footer before labelling.
- Cainan: ISBE "Chronology of the Old Testament" (Edward Mack) carries the Septuagint insertion. Serah: Jewish Encyclopedia article 13435 (Bacher and Broydé).
- Thin: aeneas, ahinoam-saul, beth-haggan, eliezer-son-of-dodavahu, ramath-mizpeh.
- map.sh's key list must end with a comma; without it `node --check` fails in the new worktree.
- Also seen: a scholar's full name can link (Israel Moses Ta-Shma), so cite initials; 'Beeroth' links inside Beeroth-bene-jaakan.
- A second source beyond ISBE: ahimelech-hittite (EJ), enoch-cain-son (New Catholic Encyclopedia), rogelim (EJ), serah (Jewish Encyclopedia). The other 16 rest on ISBE.

## Source notes from the sixty-first batch (12-13): 20 entries, Moab and Ammon to the Wise Woman of Abel

- Threads 5939-5958; map 117. Six more pages mapped to existing entries: widow-of-nain 5064, widow-of-zarephath 5075, saph 5576 (Sibbecai), sons-of-rizpah 4724, wife-of-jeroboam 5913, jezreel-judah 4805 (its "Another Jezreel" section).
- Before drafting, check the remaining subjects against existing entry bodies; several are already covered. A word count on a whole thread page includes page chrome, so read the body.
- Never cite an article from a search snippet of another Micwyn entry; open the article.
- Junia: ISBE "Andronicus" (H. E. Jacobs) and Chrysostom, Homily 31 on Romans (newadvent.org/fathers/210231.htm). Do not put "New Advent" in a cite label: "Advent" auto-links.
- "the sun set" auto-links the Sun entry.
- Jailer: ISBE "Philippi" (M. N. Tod); "Jailor" is a stub.
- Thin: bamoth-baal, eliezer, jonathan-son-of-shimeah, tishbe, titius-justus, heli.

## Source notes from the sixtieth batch (12-12): 20 entries, Dalmanutha to the Forest of Ephraim

- Threads 5904-5923; map 116. Three more pages were mapped to existing entries that already cover them: perez-uzzah to 5219 (Uzzah), zererah to 5180 (Zarethan), leshem to 5038 (Dan, city). Before writing an entry for a variant name or a second spelling, read the existing thread.
- Many ISBE pages are one-line "See X" stubs. Follow the reference before judging a subject thin.
- A long ISBE article can have a different signer for each numbered section: Jeroboam I is S. K. Mosiman, and W. Shaw Caldecott signs only Jeroboam II. Read the signer at the end of the section used.
- Upper pool: ISBE "Fuller's Field, The" (Masterman) sets out three views; "Cistern; Well; Pool; Aqueduct" (Dickie) says the pool of Siloam.
- Simeon Niger: ISBE "Simeon (2)" (Hunter), section (5). "Symeon" and "Niger" are stubs.
- John of Patmos: ISBE "Revelation of John" (Orr), "Patmos" (Harry), "John the Apostle" (Iverach); Catholic Encyclopedia "Dionysius of Alexandria" (Chapman).
- Thin: dalmanutha, simeon-niger, ethanim, forest-of-ephraim.
- Link trap found: a bare birth name can link to a namesake (Eliakim pointed to Hezekiah's officer). Write "the future Jehoiakim".

## Source notes from the fifty-ninth batch (12-12): 20 entries, Abanah and Pharpar to Sibmah

- Threads 5874-5893. Map 115. Examples: `abanah_to_rimmon_build.py`, `rock_of_rimmon_to_phoenix_build.py`, `naamah_to_horse_gate_build.py`, `captain_to_haran_build.py`.
- Sources: two works for Abanah and Pharpar (ISBE + Jewish Encyclopedia), Rock of Etam and House of Rimmon (ISBE + Judaica), Deborah, Naamah and Haran (mostly ISBE, one Judaica point each). Marcion: Catholic Encyclopedia ("Marcionites", 09645c, J. Arendzen) only. The rest ISBE only.
- Thin: Toi, Zeresh, Naamah, Haran, Salmone.
- Planned and dropped: Serah and Susanna (ISBE gives one line or nothing, Judaica slugs fail); Tacitus and Pliny (encyclopedia.com pages are New Catholic Encyclopedia reprints and newadvent has no article).
- Titles lengthened so a bare name does not auto-link the wrong thing: "Phoenix (harbor of Crete)", "Deborah (nurse of Rebekah)", "Haran son of Terah", "The House of Rimmon".
- Three creates returned HTTP 500 (Naamah, Zeresh, Sibmah). Thread IDs stayed consecutive and search found nothing, so they were safe to retry once.
- Link trap fixed: "vessels of silver, gold" linked both elements (Toi).
- Michael, 12-12: every entry should link back to Mister Translation. An entry with no verse citation gets a last line "**In Mister Translation:** ..." linking the chapter notes that bring the subject up (added live to 5774 Josephus, 5768 Qumran, 5857-5859 and 5887). The example build files do not carry that line.

## Source notes from the fifty-eighth batch (12-12): 20 entries, Adrammelech to the Valley of Beracah

- Threads 5842-5861. Map 114. Examples: `adrammelech_to_kibroth_hattaavah_build.py`, `beautiful_gate_to_seven_churches_build.py`, `rephan_to_amram_build.py`, `polycarp_to_beracah_build.py`.
- Reused: baal-peor -> 4712 (Peor), potiphars-wife -> 4511 (Potiphar, tells Genesis 39). river-of-egypt shares 5845 (Brook of Egypt); amram-jochebed -> 5856 (Amram; Jochebed is 4802).
- Jewish Encyclopedia carries Aram-naharaim (`1701-aram-naharaim`): ISBE only redirects it to Syria, and that fetch had no text on it.
- Catholic Encyclopedia (newadvent) covers Polycarp, Irenaeus and Justin Martyr, where ISBE and Judaica have no article. Attribute its judgments by author (Bacchus, Poncelet, Lebreton).
- Judaica slugs can use "ben": `sheba-ben-bichri` exists, `sheba-son-of-bichri` does not.
- Thin: Kibroth-hattaavah, Lehi, the Valley of Beracah, the Valley of Salt.
- Sources: two works for Aram-naharaim, Sheba and Amram. ISBE only (12): Asia, Brook of Egypt, Kibroth-hattaavah, Beautiful Gate, Solomon's Portico, House of the Forest of Lebanon, Valley of Salt, Seven Churches, Rephan, James, Lehi, Beracah. Judaica only: Adrammelech, Jeduthun. Catholic Encyclopedia only: Polycarp, Irenaeus, Justin Martyr.
- ISBE signers sit just before the last arrow link at the very end of the page, after the McClintock line, which can appear mid-article with more text following it. Read the whole tail.
- Link traps fixed: "Neapolis" (Justin's Flavia Neapolis linked to the Philippi seaport), "Cushan-rishathaim" (linked to Habakkuk's Cushan).

## Source notes from the fifty-seventh batch (12-12): 20 entries, Quirinius to Qoheleth

- Two sources: Quirinius (ISBE chronology article by W. P. Armstrong + Judaica "Judah the Galilean"), Judas the Galilean, Eben-ezer, Stoning (ISBE "Punishments" + Jewish Encyclopedia "Capital Punishment"), Red Sea, Arabia, Jerusalem, the First and Second Temples, Qoheleth.
- ISBE only: Lydia, Jude, Hermes (thin), the Mediterranean, New Jerusalem, Meribah, Artemis, Sela, Egypt. Judaica only: Wilderness of Sin (thin).
- encyclopedia.com pages that are New Catholic Encyclopedia reprints and were not cited: Egypt, Capital Punishment, Marcion, Tacitus. The Egypt page opens like a Judaica article; only the signature at the end shows it. Always check the tail of the page.
- Tacitus and Marcion were planned and dropped for that reason.
- `ts.py` prints only six hits and matches the first word; for common words run an uncapped search before writing.
- Reused threads: james to 4509, canaan to 4264 (Canaanites), gibeonites to 4648 (Gibeon). qohelet and qoheleth share one entry; great-sea maps to the Mediterranean.
- Link traps fixed after publishing: "Mercury" in an ISBE article title linked to the element; "gold" linked to the element; the "Tiberius" of Tiberius Alexander linked to the emperor. "earth" was reworded in two entries but still links to the planet inside the 1 Kings 8:27 quotation in the First Temple entry.

## Source notes from the fifty-sixth batch (12-12): 20 entries, Amos to Eden

Threads 5756-5775. Six more MT slugs map to existing entries: jeremiah-person -> 4446, daniel-person -> 4692, shadrach-meshach-abednego -> 4776, chinnereth and chinneroth -> 5722; sodom shares the new Sodom and Gomorrah thread (5764).
- Two sources (ISBE + Judaica): Amos, Joel, Nahum, Malachi, Obadiah, Hezekiah, Tabernacle, Babel, Rome, Syria, Josephus. Judaica only: Nabonidus, Qumran. ISBE only: Nehemiah, Zechariah, Sodom and Gomorrah (three ISBE articles), Ur, Cush, Phoenicia, Eden.
- "Where the works differ": Amos, Nahum, Malachi, Hezekiah, Josephus.
- The Judaica retry under "<name>-book" found Malachi and Obadiah; the Nehemiah, Ur, Zechariah, Paradise and Eden pages there are New Catholic Encyclopedia reprints and were not cited.
- A title search missed "Hananiah, Mishael, and Azariah" (4776) for the Shadrach page: search the alternate names too, not only the MT title.
- Auto-link traps fixed after publishing: a signer's name (Myra J. Siff, linked to the city Myra), the phrase "east of Eden" (the Steinbeck novel), and Teman in the Qumran Nabonidus text (Edom's Teman).

## Source notes from the fifty-fifth batch (12-12): 20 entries, Baruch to the Gihon spring

Threads 5714-5733. Two more MT pages map to existing entries instead of getting new ones: adoram -> 4898 (Adoniram) and sapphira -> 4676 (Ananias).
- Two sources (ISBE + Judaica): Baruch, Jehu son of Hanani (Judaica Jehu + ISBE Hanani), Damascus, Salt Sea, On. Judaica only: Tarshish. The rest are ISBE only (Antiochus adds a second ISBE article, Abomination of Desolation; thin: Obadiah, Salem, Dionysius, Jehoshaphat, Gihon, Rephaim).
- "Where the works differ": Baruch, Salt Sea, On.
- The Judaica pages for Zion, Simon Magus and Antiochus are New Catholic Encyclopedia reprints and were not cited.
- The ISBE scrape garbles the wadi name in "Elah, Vale of" ("ec CunT"); it is given as Wady es-Sunt.
- ISBE pages for Tarshish, On (2), Salem (2), Mount of Olives, Salt Sea, Tabitha, Quirinius and Gibeonites are cross-references or other people; Quirinius and Gibeonites are still unwritten.
- Some other unmapped MT slugs may already have entries under another name; check before writing.

## Source notes from the fifty-fourth batch (12-12): 18 entries, Asaiah to Hiram the bronze-worker

All ISBE only (no Judaica pages exist for these subjects; the `magi` page on the Judaica site is actually the New Catholic Encyclopedia, so it is not cited). Threads 5664-5681.
- Two-ISBE-page entries (a second matching article padded the lead): Asaiah (Asahiah, Huldah), Cushan (Cushan-rishathaim), Arza (Zimri, Tirzah), Euodia and Syntyche (Syntyche), Hiram the bronze-worker (Huram), Eshcol (both numbered pages).
- Thin or single-source: En-eglaim, Hadad-rimmon, Shamir, Gomer, Demetrius, Magi, Carmel in Judah, Eleazar son of Dodo, Hananiah, Jason, Nadab, Eglon.
- Judges 3, Habakkuk 3, Hosea 1/3, 2 Kings 22/23 have no verse anchors or no files; Cushan-rishathaim is paraphrased from Judges, not quoted.
- Numbered ISBE URLs use `%28n%29`. Skipped on mismatch: Jason (1), Haran (2).
- Tola links to 5465 (5464 was a duplicate; removed 12-12).

## Source notes from the fifty-third batch (12-12): 19 entries, Artaxerxes to Philippi

- Threads 5635-5639 (Artaxerxes, Matthias (apostle), Shebna, Jotham (son of Gideon), Ira the Jairite), 5640-5644 (Kamon, Maktesh, Nod (land of Cain), Fortunatus, Bedan), 5645-5649 (Hanamel, Bochim, Horesh, Tahpenes, Ishbi-benob), 5650-5653 (Bidkar, Betonim, Stoics, Philippi (Macedonia)). Map 109, MT slugs as titles. Thread IDs jumped from 5597 to 5635 because other sessions created threads. Thread 5464 (duplicate Tola) is still undeleted and unmapped.
- All 19 are ISBE only; no second source exists. Judaica pages found but not usable: `jotham` (the king of Judah, not Gideon's son), `hanamel` (a later high priest). Not tried: compound Judaica slugs and `-0` variants for most; exact slugs only for artaxerxes, matthias, shebna, stoics, philippi, nod, kamon, horesh, tahpenes, ishbi-benob, bidkar, betonim, bedan, bochim, ira.
- Padded one-sentence pages with second ISBE articles: Hanamel + Anathoth (Ewing), Tahpenes + Genubath + Hadad (Hovey), Bidkar + Jehu (Caldecott). Still thin: Ishbi-benob, Betonim, Bochim, Nod, Fortunatus, Bedan, Kamon, Ira (all unsigned except Ira and Maktesh).
- Signers: Wilson (Artaxerxes), Kerr (Matthias), Roberts (Shebna), Easton (Jotham, first section only), Farr (Ira), Masterman (Maktesh), Rees (Stoics), Tod (Philippi). Unsigned: Kamon, Nod, Fortunatus, Bedan, Hanamel, Bochim, Horesh, Tahpenes, Ishbi-benob, Bidkar, Betonim.
- Checks that mattered: ISBE glosses and Septuagint readings are paraphrased, not quoted; Horesh says the encyclopedia argues the Hebrew is probably only the word for forest; Shebna's identity with the Isaiah 22 steward is given as the encyclopedia's argument, not fact; "Silver" (Hanamel) and "Gold" (Philippi) were reworded after links.py showed them; Lydia is avoided in Philippi.
- Skipped: Malachi (ISBE page is the book, MT page questions whether it is a person), Arabia, Bethany (mismatch), and the cross-reference pages from batch 52. The remaining unmapped pool is mostly names with no ISBE page.

## Source notes from the fifty-second batch (12-11): 17 entries, Abaddon to Pashhur son of Malchiah

- Threads 5580-5584 (Abaddon, Antioch of Pisidia, Elkosh, Italy (in the New Testament), Seleucia Pieria), 5585-5589 (Sharon (coastal plain), Ramah, Tiberius, No-amon, Tower of Hananel), 5590-5594 (Nicolaus of Antioch, Upper room, Mizpah (places in the Bible), Tarsus, Epicureans), 5596-5597 (Caesarea Philippi, Pashhur son of Malchiah; thread 5595 went to another session). Map 108; the three MT pages `mizpah-benjamin`, `mizpah-gilead` and `mizpah-hermon` share thread 5592, so 19 stub pages. Thread 5464 (duplicate Tola, batch 48) is still undeleted and unmapped.
- How the pool was cut: of about 38 fetched ISBE pages, most were cross-reference stubs ("See SYRIA", "See PUNISHMENTS", Salmone, Salt Sea, Horse Gate, Beautiful Gate, Meribah, Stoning, Gibeonites, River of Egypt, Forest of Ephraim, Perez-uzza, Rephan, Aram-naharaim) or one-line pages (Goiim, Kibroth-hattaavah, Tarshish, Ur of Eliphal). Skipped on mismatch: Arabia (ISBE covers the whole peninsula, the MT page is Paul's Nabataean Arabia), Phoenix (ISBE covers Fair Havens and Cauda too, and the title is a link trap), Caesarea and Pashhur son of Immer (already mapped in earlier batches).
- Sources: ISBE only except Abaddon, which also cites the ISBE Apollyon article (Louis Matthew Sweet) and the Judaica `abaddon` (unsigned, 570 characters). ISBE `caesarea` is one article for both cities; the Caesarea Philippi entry uses its second part only. ISBE `pashhur-pashur` covers several men; the entry uses its second item. Judaica pages found but not usable: `pashhur` (son of Immer, a different man), `seleucia` (two other cities), `thebes` (Greek city), `italy` (Jews in Italy), `caesarea-philippi` (single headword, not Judaica). Exact slugs were tried for most subjects; the `-0` variants were tried for ramah, mizpah, sharon, elkosh and tarsus (no page).
- Signers: Beecher (Abaddon), Calder (Antioch), Betteridge (Elkosh), Allen (Italy), Christie (Seleucia), Ewing (Sharon, Ramah, Mizpah, Caesarea Philippi), Angus (Tiberius), Kyle (No-amon), Masterman (Hananel), Hunter (Nicolaus), Orr (Upper room), Rees (Epicureans), Wallace (Pashhur). Tarsus: the scraped page (and BibleHub) print "M. N. Top"; the entry cites M. N. Tod, who signs the Philippi article (inferred from that, not read on the Tarsus page).
- Checks that mattered: Ramah, Mizpah and Sharon each cover several same-named places and say so; "best known" and similar unsupported leads were removed; Tarsus states that the city received Caesar, not the reverse; the Acts 14:19 quote is placed at Lystra (Calder) so it does not read as Antioch; Nicolaus is titled "Nicolaus of Antioch" because the bare title would pull in Copernicus threads; Laodicea and Baal-hermon were left out of prose as link traps; the Sharon "narcissus" wording was changed after it linked to the Romans 16 person; after create, "Kir" (Kir-moab, in Mizpah) and "Zephaniah" (son of Maaseiah, in Pashhur) were found to link to the wrong threads and were reworded.
- Scrape quirks, notes only: Tarsus signer "Top"; "Cafed" for Safed in Ramah; Judaica's Abaddon cites "Rev. 11:11" (Revelation 9:11 is meant); Upper Room page has garbled story numbers and places Acts 20:8 at Miletus.

## Source notes from the fifty-first batch (12-11): 19 entries, Beth-shean to Hachilah

- Threads 5559-5563 (Beth-shean, Cana of Galilee, Gennesaret, Maon, Waters of Merom), 5564-5568 (Nacon, Nympha, Pirathon, Valley of Siddim, Siloam), 5569-5573 (Socoh, Zebah and Zalmunna, Field of Zophim, Philadelphia (Asia Minor), Hereth), 5574-5577 (Brook Besor, Hegai, Sibbecai, Hachilah). Map 107; the MT page `zalmunna` shares thread 5570 with `zebah`, so 20 stub pages. Thread IDs jumped from 5513 to 5559 because other sessions were creating threads.
- How the candidates were found: the MT slugs missing from the ISBE index (the "NOHIT" list) often have ISBE pages under compound or numbered slugs: `besor-the-brook`, `beth-shean-beth-shan`, `cana-of-galilee`, `gennesaret-land-of`, `hachilah-hill-of`, `hegai-hege`, `hereth-the-forest-of`, `maon-maonites`, `merom-waters-of`, `nacon-the-threshing-floor-of`, `nymphas`, `pirathon-pirathonite`, `sibbecai-sibbechai`, `siddim-vale-of`, `siloam-siloah-shelah-shiloah`, `socoh-soco`, `zebah-and-zalmunna`, `zophim-the-field-of`, `philadelphia`. Grep `isbidx.txt` for the stem before declaring an MT slug without an ISBE page. Numbered pages (`eglon-(1)`, `salem-(1)`, `shamir-(1)`, `demetrius-(1)`, `jason-(1)`, `hermes-(1)`, `gomer-(1)`) and `phoenicia-phoenicians` (42 KB) were left for a later batch.
- Sources: Judaica second source for Cana (`kefar-kanna`, Avi-Yonah), Siloam (`shiloah-siloam`, Avi-Yonah and Gibson), Zebah and Zalmunna (`zebah-and-zalmunna`, Gershon Bacon, named only in the Sources list because the prose name auto-links Gershon) and Brook Besor (`besor-brook`, Aharoni). Sibbecai also cites the ISBE Saph article (one sentence alone was too thin). The other 15 are ISBE only. Judaica not matching: `philadelphia` (the US city), `ginnosar` (a kibbutz), `jabin` (Merom named only in passing). Judaica tried: exact slug and `-0` plus compounds `beth-shean-scythopolis`, `shiloah`, `ginnosar`, `sokoh`, `kefar-kanna`, `huleh`, `kinneret`, with `baal-gad` as control, and a grep of on-disk `ej_*.txt`.
- Signers: Ewing (Beth-shean, Cana, Gennesaret, Maon, Pirathon), Wright (Merom, Siddim), Masterman (Nacon, Siloam, Socoh, Hereth), Rutherfurd (Nympha, page headed Nymphas), Roberts (Zebah and Zalmunna), Banks (Philadelphia). Unsigned: Zophim, Besor, Hegai, Sibbecai, Hachilah. Hegai, Zophim, Hachilah and Besor are thin.
- Checks that mattered: Cana's quote capitalizes "This" as the verse does; Socoh, Philadelphia and Zebah quotes start lower-case where the verse does; Philadelphia avoids the ISBE's "Lydia" (link trap) and states Banks's 1915-era facts as his day; Siloam's inscription dating rests on the script matching the Samaria ostraca, not on the missing king's name; Isaiah 8 and 2 Kings 20 have no MT file, so they are attributed to the ISBE; Merom drops the scrape's Shimrom-merom for "near Semunieh"; Colossians 4 and Revelation 3 are not [P] chapters (verse anchors work).
- Skipped: Sapphira and the other one-sentence pages from batch 50, Quirinius and Dalmanutha (cross-references), Hosah (mismatch), Phoenicia (42 KB).
- Process: threads were created with no errors; a brief micwyn.com 503 hit links.py once and cleared in seconds.

## Source notes from the fiftieth batch (12-10): 19 entries, Gebal to Artemas

- Threads 5495-5499 (Gebal, Timnath-serah, Jeshimon, Tel-abib, Secu), 5500-5504 (Chimham, Ephes-dammim, Telaim, Geshem, Ezel), 5505-5509 (Josheb-basshebeth, Gaash, Lebonah, Beth-shittah, Mephaath), 5510-5513 (Beth-nimrah, Crescens, Achaicus, Artemas). Map 106, MT slugs as titles; the MT page `timnath-heres` is mapped to the same thread as `timnath-serah` (5496), since the entry covers both names. Threads 5492-5494 belong to another session.
- Two sources: Tel-abib (ISBE Pinches + Judaica `chebar`, Shalom M. Paul), Chimham (ISBE Wolf + Judaica `barzillai`, Israel Moses Ta-Shma), Geshem (ISBE Reeve + Judaica `geshem-gashmu`, Kamrat and Sperling). The other 16 are ISBE only; Timnath-serah also cites the ISBE Timnath-heres article (Ewing). Skipped as not Judaica: `byblos` (single headword, New Catholic style), `timnah` (read, no Timnath-serah/heres). Judaica tried for all 19: exact slug, `-0`, plus `byblos`, `chebar`, `barzillai`, `geshem-gashmu`, `jashobeam`, `nimrah`, `timnah`; grep of all on-disk `ej_*.txt` found nothing for the rest.
- Ten pages are unsigned (Ezel, Josheb-basshebeth, Gaash, Lebonah, Beth-shittah, Mephaath, Beth-nimrah, Crescens, Achaicus, Artemas); Beth-shittah, Lebonah and Crescens rest on two source sentences. Signers: Porter (Gebal), Ewing (Timnath-serah, Timnath-heres, Secu), Masterman (Jeshimon, Ephes-dammim, Telaim), Pinches (Tel-abib), Wolf (Chimham), Reeve (Geshem).
- Checks that mattered: Timnath-serah quotes lower-case "by the mouth of Jehovah"; Joshua 24:30 and Judges 2:9 (Timnath-heres) both quoted; Jeshimon's Numbers 21:20 quote takes the period inside; Ephes-dammim avoids "earth" (link trap) and uses Pas-dammim for the scrape's Pas-dammin; Ezel's "toward the south" is the English version, not the Hebrew; Geshem's Judaica section avoids the silver-bowl wording; Chimham's Ahinoam is a reported suggestion; Gebal's Zakkar-Baal and Eshbaal-style Baal compounds are left out.
- Skipped: Hosah (ISBE is a city of Asher, the MT page a doorkeeper), Zeresh (the ISBE gloss is "gold"), Sapphira, Toi, Lehi, Tabitha, Tahpenes, Sibmah, Moserah, Adoram, Beth-baal-meon, Bedan, Fortunatus, Quirinius (cross-reference only), Dalmanutha (cross-reference to Magadan), and one-sentence pages for Arza, Bidkar, Serah, Shobach, Saph, Ishbi-benob, Horesh, Bochim, Betonim, Beth-haggan, Tabbath.
- Process: threads 5495-5513 were created with no errors; no duplicates.

## Source notes from the forty-ninth batch (12-10): 19 entries, Blastus to Jahaziel

- Threads 5473-5477 (Blastus, Chephirah, Fair Havens, Dioscuri, Damaris), 5478-5482 (Crispus, Theophilus, Beth-rehob, Bezer, Enaim), 5483-5487 (Kabzeel, Beth-hoglah, Helam, Geder, Lappidoth), 5488-5491 (Taberah, Nisroch, Zeboiim, Jahaziel). Map 105, MT slugs as titles. Threads 5468-5472 belong to another session.
- Sources: all 19 rest on the ISBE; Lappidoth adds a short second source, the Aggadah paragraph of Judaica `deborah` (unsigned section; the article's only bracketed signer, Jacob Liver, is not attributed to it). Ten ISBE pages are unsigned (Chephirah, Fair Havens, Damaris, Crispus, Kabzeel, Helam, Geder, Taberah, Nisroch, Zeboiim). Geder, Nisroch and Taberah rest on two or three source sentences. Signers: Hunter (Blastus), Maunder (Dioscuri), Kerr (Theophilus), Thomson (Beth-rehob), Breslich (Bezer), Masterman (Enaim), Wright (Beth-hoglah), Lees (Lappidoth), Roberts (Jahaziel).
- Judaica tried: exact slug and `-0` for all 19, plus `rehob`, `kefirah`, `zeboim`, `castor-and-pollux`, `lapidoth`, `deborah`, `jehoshaphat`, `enam`, `gader`, `beth-gader`, `hoglah`. `theophilus` is the high priest Yedidiah (not a match); `rehob` covers three other Rehobs, not Beth-rehob; `jehoshaphat` was not searched for Jahaziel beyond the page existing.
- Checks that mattered: Fair Havens 27:9 says the Fast had already gone by; Geder avoids naming the Baal-compound overseer; Beth-rehob avoids the word for the Danite city's old name Dan by using Laish; Zeboiim 14:2 makes war against Shemeber, the revolt is verse 4; Nisroch ISBE says "not found elsewhere", not "elsewhere in the Bible"; Bezer's "MS" is the Moabite stone, so only "Mesha is said to have fortified it"; Joshua 21:36-37 are absent from some Masoretic codices (Mister Translation prints them, marked).
- Process lesson: after any 500 on create, search the next thread ID's title before retrying (batch 48 made duplicate 5464 that way).
- Skipped: Sapphira, Toi, Lehi, Tabitha, Adoram, Beth-baal-meon, Moserah, Zeresh, Sibmah, Tahpenes (single-sentence ISBE pages), Cushan (ISBE page covers Habakkuk 3:7 only in two sentences), Hosah and others unread.

## Source notes from the forty-eighth batch (12-10): 19 entries, Jacob's Well to Shemer

- Threads 5448-5452 (Jacob's Well, Sennacherib, Zenas, Pethor, Linus), 5453-5457 (Jesus Justus, Gethsemane, Aristobulus, Rabshakeh, Behemoth), 5458-5462 (Ethiopian eunuch, Shaaraim, Dura, Media, Topheth), 5463 (Kiriathaim), 5465-5467 (Tola, Carpus, Shemer). Map 104. Media's thread title is "Media (land of the Medes)" (slug `media`) because the bare word fills the search with news threads. Thread 5464 is a duplicate Tola created when a request returned HTTP 500 during a micwyn.com outage but had been saved; it is not mapped and the API has no delete, so the host should remove it.
- Two sources: Rabshakeh (ISBE Clippinger + Judaica `rab-shakeh`, Sperling), Behemoth (ISBE Day + Judaica `behemoth`, Feliks and Gaster), Media (ISBE Tisdall + Judaica `medes-and-media`, Abramsky and Sperling). The other 16 are ISBE only. Judaica tried: exact slug and `-0` for all 19, plus compounds `jacob-s-well`, `well-of-jacob`, `justus`, `rabshakeh`, `tophet`, `sharaim`, `media-and-persia`, `medes-and-media`, `ethiopian-eunuch`, `candace`. `aristobulus` returns a Judaica page, but it is about Herod's son (c. 35-7 BCE), not the household of Romans 16:10, so it was skipped; `eunuch` is a general article. Not retried with further guesses: Jacob's Well, Sennacherib, Gethsemane, Topheth, Dura.
- Signers: Ewing (Jacob's Well, Kiriathaim), Clay (Sennacherib), Rutherfurd (Zenas, Linus, Jesus Justus), Pinches (Pethor, Dura), Masterman (Gethsemane, Shaaraim, Topheth), Evans (Aristobulus), Clippinger (Rabshakeh), Day (Behemoth), Kerr (Ethiopian eunuch), Tisdall (Media), Isaacs (Tola), Wolf (Shemer). The scraped Carpus page signs "Henry E. Dosken"; the entry uses Dosker, the contributor's name as usually printed.
- Dropped: Deborah (ISBE page is the prophetess, MT page is the nurse), Stoics, and the other multi-person or thin pages.
- Checks that mattered: Shemer's quote omits the price clause of 1 Kings 16:24 (silver is a link trap); Dura avoids "gold" for the same reason; Sennacherib's tribute is paraphrased as precious metal; Topheth's "defiled Topheth" is attributed, not quoted, because 2 Kings 23 has no MT file; Kiriathaim says the plain was named from the city (Ewing), not the reverse; Shaaraim's Septuagint point is Masterman's own.
- Remaining exact-ISBE-hit slugs: the batch-47 list minus aristobulus, behemoth, carpus, dura and ethiopian-eunuch.

## Source notes from the forty-seventh batch (12-10): 20 entries, Pontus to Dalmatia

- Threads 5427-5431 (Pontus, Areopagus, Beth-shemesh, Smyrna, Puteoli), 5432-5436 (Beth-horon, Lycaonia, Hierapolis, Syracuse, Zin), 5437-5441 (Moresheth-gath, Zedad, Epaenetus, Apollonia, Hethlon), 5442-5446 (Gallim, Beth-haram, Beth-jeshimoth, Beth-barah, Dalmatia). Map 103, MT slugs as titles.
- CORRECTION to the batch-46 note and report: the pool is not thin. A fresh scan (MT ency pages minus stubs) found 362 unmapped pages, 174 with an exact ISBE index hit (list in the scan below). The "about 24 left" line was wrong because it only repeated the old candidate list.
- Two sources: Moresheth-gath (ISBE Porter + Judaica `moresheth-gath`, Avi-Yonah). The other 19 are ISBE only. Judaica tried: exact slug, `-0`, and compounds for all 20. Not Judaica pages (skipped): `areopagus` (New Catholic Encyclopedia, no doubled headword), `hierapolis` (Syria), `syracuse` (New York), `apollonia` (Israel coast). Signers: White (Pontus), Harry (Areopagus), Kyle (Beth-shemesh), Banks (Smyrna, Hierapolis), Allen (Puteoli, Syracuse), Masterman (Beth-horon, Gallim), Calder (Lycaonia), Ewing (Zin, Beth-haram, Beth-jeshimoth), Porter, Christie (Zedad, Hethlon), Hunter (Epaenetus, Beth-barah), Tod (Apollonia, Dalmatia).
- Checks that mattered: Acts 18:23 does not name Lycaonia; Joshua 16:3 is the border of the sons of Joseph; Revelation 2:11 not read, so "urges" for Smyrna; Beth-shemesh lead covers the Judah town, the article lists four; the Beth-shemesh of Naphtali verse (Joshua 19:38) contains "Iron" and was footnoted, not quoted; Moresheth-gath names from the garbled Judaica scrape were dropped.
- Link traps: Taurus and Plutonium (reworded), Earth (reworded in Hierapolis), "sun" in Beth-shemesh (reworded as solar deity).
- Remaining exact-ISBE-hit unmapped slugs (verify subject first): achaicus adoram aeneas apollonia(done) arabia aristobulus artaxerxes artemas artemis arza asaiah baal-shalishah beautiful-gate bedan behemoth beth-baal-meon beth-haggan beth-haram(done) beth-hoglah beth-nimrah beth-rehob beth-shittah betonim bezer bidkar blastus bochim carpus chephirah chimham crescens crispus cushan dalmanutha damascus damaris deborah dioscuri dura eden egypt en-eglaim enaim epicureans ethiopian-eunuch ezel fair-havens forest-of-ephraim fortunatus gaash gebal geder geshem gethsemane gibeonites girzites hanamel helam heldai heli horesh horse-gate hosah ishbi-benob italy jacobs-well jahaziel james jeduthun jeshimon jesus-justus josephus josheb-basshebeth jotham jude kabzeel kamon kibroth-hattaavah kiriathaim lappidoth lebonah lehi leshem linus malachi matthias media mephaath meribah moserah mount-of-olives nahum nehemiah new-jerusalem nisroch no-amon obadiah pethor philippi quirinius rabshakeh ramah ramath-mizpeh rephan river-of-egypt rogelim rome salmone salt-sea saph sapphira sea-of-galilee secu sela sela-hammahlekoth sennacherib serah seven-churches shaaraim sharon shebna shemaiah shemer shobach sibmah simon-magus stoics stoning tabbath taberah tabitha tahpenes tarshish tarsus telaim theophilus tiberius timnath-heres timnath-serah toi tola topheth ur zeboiim zenas zeresh zereth-shahar zion. Many are long (damascus, egypt, rome, zion) or common-noun pages; check the ISBE letter and numbered variants.

## Source notes from the forty-sixth batch (12-10): 17 entries, Golgotha to Eliakim

- Threads 5404-5408 (Golgotha, Hamath, Kir, Zobah, Patmos), 5409-5413 (Shihor, Shur, Zacchaeus, Philemon, Sychar), 5414-5418 (Gibeah, Zorah, Seir, Naioth, Hanun), 5419-5420 (Lasea, Eliakim). Map 102, MT slugs as titles. Short batch: Baalath (garbled ISBE page), Nod (three unsigned sentences whose "land of Eden" contradicts the verse), Sela (Petra/rock, too tangled), Shebna (source-critical essay on Isaiah 22), and the multi-person pages Obadiah, Heli, Malachi were left out.
- Two sources: Gibeah (ISBE Ewing + Judaica `gibeah-geba`, S. S. Brooks, 10.7 KB) and Seir (ISBE Ewing + Judaica `seir-mount`, Avi-Yonah). The other 15 are ISBE only. Signers: Masterman (Golgotha, Zorah), Christie (Hamath, Zobah), Pinches (Kir), Harry (Patmos), Kyle (Shihor), Conder (Shur), Kerr (Zacchaeus), Lewis (Philemon), Ewing (Sychar, Gibeah, Seir, Naioth), Dement (Hanun), Hunter (Eliakim); Lasea has no signer.
- Judaica lookup lesson: the exact-slug scan misses compound slugs. `ej.py baal-gad` is the control (it returns a page). `gibeah-geba` and `seir-mount` hit; `calvary` returns a New Catholic Encyclopedia page (skipped, not Judaica). In batch 45 exact slugs and a few compounds (jahaz-jahzah, michmas, medeba-madaba, iturea, calah-nimrud) returned nothing; those entries were not retried with other guesses.
- Checks that mattered: Jeremiah 2:18 in MT says "the Nile" where the older rendering has Sihor; John 19:17 says "in Hebrew"; Hebrews 13:12 "outside the gate"; 1 Kings 11:23's adversary is against Solomon; Judges 3:26 (Seirah) and Deuteronomy 2:4 for Seir; Origen is only the first mention of the Adam tradition.
- Link traps: Zorah (Dan, reworded), Gibeah ("sun" in the quote and "Iron Age" both reworded), Neptune/Phoebe from batch 45. The Python 3.9 tokenizer rejected `g3.py` once with a bogus "non-UTF-8" error; a `# -*- coding: utf-8 -*-` first line fixed it.
- Remaining ISBE-only candidates: baalath (garbled), bedan, beer, bochim, chimham, crescens, crispus, damaris, eden (long), gaash, heli, jeduthun, malachi (long), meribah, nod (thin), obadiah, philippi (long), quirinius, ramah (long), sela, shebna, tabitha, tarsus (long), zeresh. Most are very short ISBE pages.

## Source notes from the forty-fifth batch (12-10): 20 entries, Calah to Ibzan (all ISBE only)

- Threads 5381-5385 (Calah, Etham, Hobab, Ituraea, Jahaz), 5386-5390 (Medeba, Michmash, Mysia, Narcissus, Neapolis), 5391-5395 (Nicopolis, Phoebe of Cenchreae, Publius, Rhegium, Samothrace), 5396-5400 (Sceva, Tertius, Tyrannus, Zebul, Ibzan). Map 101, MT slugs as titles; Phoebe's thread title is "Phoebe of Cenchreae" (the plain title "Phoebe" is Saturn's moon, thread 3059).
- All 20 are single-source (ISBE). Signers: Pinches (Calah), Conder (Etham), Cotton (Hobab), Ewing (Ituraea, Jahaz, Medeba, Michmash), Banks (Mysia), Hunter (Narcissus, Phoebe, Sceva, Tertius, Tyrannus), Tod (Neapolis), Harry (Nicopolis), Kerr (Publius), Allen (Rhegium), Kinsella (Samothrace), Roberts (Zebul), Isaacs (Ibzan). Judaica was scanned for every title and had no page.
- Checks that mattered: Numbers 10:30 (Hobab refuses) comes before 10:31 ("as eyes"), and no verse says what he decided; Joshua 13:9 is the whole Reuben/Gad grant, 13:16 Reuben's border; Acts 20:1 and 20:6 do not name Neapolis; Cheyne says either Jahaz or Kedemoth is Umm er-Recac; Ewing's Aristobulus date (140 BC) was dropped as likely wrong, Banks's 190 BC kept as his date.
- Link traps: Phoebe (the lead links the Saturn moon, unfixable because the word cannot be avoided; entry titled "Phoebe of Cenchreae"), Neptune (reworded "the sea god"), Lydia (reworded), "Baal" inside Baal-zephon and Beth-baal-meon links the Baal entry.
- Remaining ISBE-only candidates: baalath, bedan, beer, bochim, chimham, crescens, crispus, damaris, eden, eliakim, gaash, gibeah, golgotha, hamath, hanun, heli, jeduthun, kir, lasea, malachi, meribah, naioth, nod, obadiah, patmos, philemon, philippi (long), quirinius, ramah, seir, sela, shebna, shihor, shur, sychar, tabitha, tarsus (long), zacchaeus, zeresh, zobah, zorah. Several are very short ISBE pages (1.4-2 KB).

## Source notes from the forty-fourth batch (12-10): 20 entries, Baal-gad to Zoar (single-source policy)

- Threads 5342-5346 (Baal-gad, Beroea, Bethesda, Bozrah, Candace), 5347-5351 (Cenchreae, Cnidus, Cos, Derbe, Iconium), 5352-5356 (Lystra, Thyatira, Troas, Perga, Paphos), 5357-5361 (Salamis, Myra, Patara, Gabbatha, Zoar). One map (100).
- Two sources: Baal-gad (ISBE + Judaica, Aharoni) and Candace (ISBE `candace` + the Candace passage in ISBE `ethiopia`, Cobern). The other 18 are ISBE only. Judaica has no useful page for the rest; the Judaica Bethesda page lacks a doubled headword (skipped). Signers: Tod (Beroea 1, Amphipolis, Salamis, Paphos), Ewing (Beroea 2 and 3, Bozrah), Masterman (Bethesda, Gabbatha), Banks (Cnidus, Thyatira, Troas, Perga, Myra, Patara), Harry (Cos, Achaia), Calder (Derbe, Iconium, Lystra), Wright (Zoar). Candace, Cenchreae, Baal-gad (ISBE) are unsigned.
- Checks that mattered: MT Acts 18:18 does not say who had his head shorn (the ISBE says Paul), so the lead stays neutral; Candace is "official or dynastic name" in the Ethiopia article, not just "title"; ISBE Beroea is three places (only the Macedonian one is covered); Iconium's Phrygia-or-Lycaonia question kept neutral; the ISBE Iconium text has a garbled distance ("Ac 18:1-28 miles"), taken from the Lystra article instead (18 miles); Patara's ISBE page has spliced Passover text at the end.
- Link traps: "Sun" (sun-dial), "Venus", "Bethsaida" (variant form of Bethesda), "Stephen's Gate", "Jezebel" and "Lydia", "Nature-goddess" (all reworded).
- Remaining ISBE-only candidates (exact slugs, check the MT page first): baalath, bedan, beer, bochim, calah, chimham, crescens, crispus, damaris, eden, eliakim, etham, gaash, gibeah, golgotha, hamath, hanun, heli, hobab, ibzan, ituraea, jahaz, jeduthun, kir, lasea, malachi, medeba, meribah, michmash, mysia, naioth, narcissus, neapolis, nicopolis, nod, obadiah, patmos, philemon, philippi (long), phoebe, publius, quirinius, ramah, rhegium, samothrace, sapphira, sceva, seir, sela, shebna, shihor, shur, sychar, tabitha, tarsus (long), tertius, tyrannus, zacchaeus, zebul, zeresh, zobah, zorah.

## Source notes from the forty-third batch (12-10): 19 entries, Abel-beth-maacah to Baal-hazor (single-source policy)

- Michael decided (12-10) that one good reference source is enough, so batch 43 is the first to use it. Entries with a second source on disk still carry both. Threads 5318-5322 (Abel-beth-maacah, Abel-meholah, Abel-cheramim, Admah, Akrabbim), 5323-5327 (Havvoth-jair, Jachin and Boaz, Pithom and Raamses, Adramyttium, Amphipolis), 5328-5331 (Aenon, Akeldama, Achaia, Attalia), 5332-5336 (Bildad, Zophar, Baal-perazim, Beer-lahai-roi, Baal-hazor). Map 99 (alias `rameses` shares the Pithom and Raamses thread).
- Two sources (ISBE + Judaica): Abel-beth-maacah, Abel-meholah, Havvoth-jair, Jachin and Boaz, Pithom and Raamses (ISBE Pithom + ISBE `raamses-rameses`, Judaica Pithom and the Ramses ruler page), Baal-perazim, Baal-hazor. ISBE only (single-source, no side-by-side section): Abel-cheramim, Admah, Akrabbim, Adramyttium, Amphipolis, Aenon, Akeldama, Achaia, Attalia, Bildad, Zophar, Beer-lahai-roi. Single-source entries say "in the reference work" and have no "Where the works differ".
- Corrections to earlier notes: ISBE does have a Raamses page (`raamses-rameses`), so Pithom and Raamses was not blocked in batch 41; and the "pool exhausted" line in the batch-42 note was wrong, because ISBE alone covers most unmapped titles. ISBE index: fetch https://www.internationalstandardbible.com/<Letter>/ and grep hrefs; numbered pages are stored with literal parentheses (`abel-(1)`), and the `-%281%29` URL form is only for fetching.
- ISBE fetch quirks: `isbf.sh slug...` derives the letter from the slug. ISBE Aenon and Baal-hazor pages have foreign text spliced in by the scraper (Paraclete article; a shrine note); read the tail before the next-page arrows. Baal-hazor's ISBE signer is lost. ISBE Aram-naharaim is a cross-reference to Syria (skipped). ISBE Baal-peor is a cross-reference to Baal (skipped). ISBE Aeneas is one sentence (skipped, MT page left full). ISBE Tarshish is people and a stone; the place is `tarshish-navy-(ships)-of`.
- Checks that mattered: 1 Kings 4:13 and Deut 3:14 (Havvoth-jair) versus Gilead and Bashan; Judges 10:3 names Jair the Gileadite (three Jairs in the Judaica); Matthew 27:7 (priests bought) versus Acts 1:19 (Judas bought); 1 Kings 7:15 MT says bronze while the Judaica says copper; Job 2:11 and 2:13 are available in MT.
- Link traps: "Sun" and "Gold/Silver/Earth" (reword), "Parthian" (reworded), Bashan (the Aggadic name list, batch 42), "Esther Rabbah".
- Remaining ISBE-only candidates seen in the index scan (exact-slug hits): baal-gad, baalath, bedan, beer, beroea, bethesda, bochim, bozrah, calah, candace, cenchreae, chimham, cnidus, cos, crescens, crispus, damaris, derbe, eden, eliakim, etham, gaash, gabbatha, gibeah, golgotha, hamath, hanun, heli, hobab, ibzan, iconium, ituraea, jahaz, jeduthun, kir, lasea, lystra, malachi, medeba, meribah, michmash, myra, mysia, naioth, narcissus, neapolis, nicopolis, nod, obadiah, paphos, patara, perga, philemon, philippi, phoebe, publius, quirinius, ramah, rhegium, salamis, samothrace, sapphira, sceva, seir, sela, shebna, shihor, shur, sychar, tabitha, tarsus, thyatira, troas, zacchaeus, zebul, zeresh, zoar, zobah, zorah. Verify the MT page subject and ISBE numbered variants for each.

## Source notes from the forty-second batch (12-10): 4 entries, Mount Sinai to Maacah

- Threads 5303-5306 (Mount Sinai, Olive tree, Shammah son of Agee, Maacah the queen mother). Map 98: `mount-sinai` and its alias `horeb` share thread 5303 (the Horeb page is the same mountain), plus `olive-tree`, `shammah-son-of-agee`, `maacah-queen-mother`. This is the last of the pool that had two matching, quality reference pages; the batch is short on purpose.
- Sources: ISBE `S/sinai` (Conder), `O/olive-tree` (Masterman), `S/shammah` (Wolf), `M/maacah-maachah` (Ewing, nine men and women of the name; the Asa's-mother Maacah is number 4). Judaica `sinai-mount` (Lipschitz/Sperling; Gibson 2nd-ed. addition; Aggadah Freedman), `olive` (Feliks; Gilboa for modern Israel), `shammah` (Balter, a list), `maacah` (unsigned, a list).
- Checks that mattered: Exodus 3:12 is plural in the Hebrew (the people serve), so not "he would"; the MT 1 Kings 6:31 reads "doors of olive wood" while the Judaica says the olive cannot be that wood, so the quote was dropped; 2 Chronicles 13:2 alone has Micaiah (11 and 15 have Maacah); Rudolph and Noth keep Maacah as Asa's mother, only Yeivin changes it; Abijam (MT) vs Abijah (the works).
- Link traps: Bashan (an Aggadic name of Sinai; reworded).
- Remaining unmapped pool: nothing known with two good pages; the rest need a different source or a decision to cover a title with one reference only.

## Source notes from the forty-first batch (12-10): 9 entries, Adam (city) to Jehoram of Israel

- Short batch on purpose: the pool of unmapped MT titles with two matching, quality reference pages is nearly exhausted (all 450 unmapped slugs and a variant list were scanned against Judaica). Threads 5287-5291 (Adam city, Haran city, Elah son of Baasha, Nephilim, Eliphaz), 5292-5295 (Haman, Mordecai, Esther, Jehoram of Israel). One map (97) for all nine, MT slugs `adam-city`, `haran-city`, `elah-son-of-baasha`, `nephilim-entry`, `eliphaz`, `haman`, `mordecai`, `esther`, `jehoram-israel`. Stray map 94 (last batch) was a one-key landing; always launch once with all keys.
- Sources: ISBE `A/adam-city-of`, `H/haran-%282%29`, `E/elah-%282%29` (+`%281%29`), `N/nephilim`, `E/eliphaz-%282%29` (+`%281%29`), `H/haman`, `M/mordecai`, `E/esther`, `J/jehoram-joram`. Judaica slugs `adam`, `haran`, `elah` (signer bracket broken: cite with no signer), `nephilim`, `eliphaz`, `haman` (Porten/Sperling; Aggadah Grintz; Islam Hirschberg), `mordecai` (Porten; Aggadah unsigned), `esther` (head unsigned; only the Aggadah is signed, Halevy), `jehoram` (signer is a scholar whose surname is also a city entry, so cite it with no signer; Aggadah unsigned).
- Conflicts set side by side: Haman "the Agagite" (ISBE: Agag a territory near Media, name Medo-Persian per Oppert; Judaica: descent from Agag intended), Mordecai's refusal to bow (custom of prostration per ISBE Haman vs the Amalek feud per Judaica), Esther (change of name vs double name), Jehoram (reform sincere or duplicity; co-regency vs compiler's double chronology; Ramoth-gilead recovered vs attempted).
- Skipped: Pithom and Raamses (the MT page covers both cities; ISBE Raamses page is empty and the Judaica Ramses page is about the rulers, so no half-match stub). Pools still unchecked: Mount Sinai (`sinai-mount`), Olive (`olive`), Goiim (covers only Tidal), Shammah (list), Maacah (list).
- Link traps: "Esther Rabbah" (links to Rabbah), "Tel Dan" (bare Dan), "Jair", "Ahaziah", "Tadmor" (the scholar). Reword prose; quotes stay.
- `[P]` chapters used: none beyond Exodus 1 (dropped with Pithom). NOFILE: Esther 8, 9, 10; 2 Kings 10.

## Source notes from the fortieth batch (12-09): 20 entries, Kedar to Zephaniah

- Threads 5226-5230 (Kedar, Kittim, Ethbaal, Kir-hareseth, Paran), 5233-5237 (Argob, Harosheth-goiim, En-harod, Pashhur, Hilkiah), 5238-5242 (Jotham king of Judah, Jannes and Jambres, Jeroboam II, Cherith, Meroz), 5245, 5246, 5248-5250 (Tibni, Abilene, Gershom, Rhodes, Zephaniah). One map (96) for all twenty, with `gershom-son-of-moses` as a second key for the Gershom thread. Do not map `jotham`, `jeroboam`, `kir`, `pashhur-malchiah` or `eglon` (the city) to these threads.
- Judaica pages that are the wrong subject or not Judaica (check the opening line for a doubled headword): Hierapolis (Syria), Apollonia (Israel), Syracuse (New York), Magi, Ur (New Catholic Encyclopedia), Shemaiah (a sage), Jason (high priest), Deborah (the judge, not Rebekah's nurse), Eglon (the king, not the city), Gomer (Japheth's son, not Hosea's wife). ISBE gaps: Nabonidus, Adrammelech, Magi (`magi-the` exists but Judaica is NCE), Tarshish (cross-reference).
- Source notes: ISBE Kir of Moab (K/kir-of-moab) never names Kir-hareseth; only the Judaica heading equates them. ISBE Cherith is `cherith-the-brook`; Argob is `argob-%281%29`/`%282%29`; Harosheth is `harosheth-of-the-gentiles-of-the-nations`; Harod is `harod-well-of`. ISBE Jotham, Hilkiah, Pashhur and Gershom cover several men; each entry follows the one the MT page covers and says the others exist. Rhodes cites only Gafni's ancient-period section of the Judaica. ISBE Zephaniah is only a pointer to the book article by F. C. Eiselen.
- Conflicts set side by side: Abilene (the Abel legend: ISBE says the name survives in it, Judaica calls it spurious), Argob (el-Leja' and Trachonitis rejected by both, different placements), Harosheth (a city at el Charithiyeh vs Mazar's forest region), Hilkiah (father of Gemariah separate vs probably the high priest), Jeroboam II (798 BC vs 789 BCE; the report that Amos prophesied his death by the sword), Kir-hareseth (Crusader dates), Tibni, Kittim (Roman identification only in the Judaica).
- Link traps found: "Reformation" (reform of 621), "Gravity", "Tadmor" (Cogan and Tadmor, the scholar; the Tadmor city entry exists), "Silver", "Iron" (accepted in quotes). Reword prose where possible; quotes stay.
- `[P]` chapters: Habakkuk 3, Deuteronomy 1, Judges 4, 5 and 7, Jeremiah 1, Amos 1, Hosea 1, Isaiah 1, Zephaniah 1. NOFILE: Isaiah 21, 37 and 42, Psalms 88 and 120, Song of Songs 1, 2 Kings 14, 15 and 18, 2 Chronicles 27, 1 Chronicles 23, Amos 7, Ezra 7, Jeremiah 38.
- Left for later: Jotham (Gideon's son, ISBE only), Joel and Nahum (ISBE book articles needed: `joel-%282%29`, `nahum-the-book-of`), Rhodes done, Aristobulus, Demetrius, Jason (ISBE only), Adrammelech, Nabonidus, Kir done. Thin Judaica pages (under 900 characters): Baal-perazim, Gomer (Japheth's son), Zechariah king of Israel, Theophilus.

## Source notes from the thirty-ninth batch (12-09): 20 entries, Tigris to Uzzah

- Threads 5199-5203 (Tigris, Teman, Trachonitis, Misrephoth-maim, En-rogel), 5204-5208 (Ziph, Judea, Tadmor, Methuselah, Sheshbazzar), 5210-5214 (Uz, Tob, Tirhakah, Orpah, Lemuel), 5215-5219 (Shaphan, Theudas, Hiel, Heman, Uzzah). Maps: 94 was a stray one-key landing (Tigris, commit subject "x"; the key format is `slug: thread,`), then 95 for the other nineteen. Keep the commit subject real. Do not map `judean-wilderness`, `zeredah` or `zererah` to these threads.
- Tadmor cites only Artzi's section of the long Judaica page. ISBE Ziph (1) also covers the Negeb Ziph; Ziph (2) is persons. ISBE Uz is two pages (`uz-%281%29`, `uz-%282%29`, URL-encode parentheses); ISBE Uzzah is `uzza-uzzah`; ISBE Jeduthun is only a cross-reference to Asaph, so Jeduthun was skipped.
- Source conflicts caught by the advisor, worth repeating as a check: ISBE calls Orpah the wife of Mahlon, but Ruth 4:10 names Ruth as Mahlon's wife (lead kept neutral, both set side by side). Heman: ISBE splits two men, Judaica makes the Ezrahite the father of the singers. Shaphan: ISBE lists a second Shaphan as perhaps the father of Jaazaniah, Judaica lists Jaazaniah among the scribe's sons. Hiel: ISBE says sacrifice, Judaica says successive deaths; keep the lead on the verse's "at the cost of" wording. ISBE says "king of Edom" for 2 Kings 3:27 but the verse is Moab's king (named no king).
- `[P]` chapters: Job 1, Ruth 1, Lamentations 4. NOFILE: Isaiah 37, Jeremiah 36, 39 and 40, 1 Chronicles 2, 6, 13, 15 and 25, 2 Chronicles 34, Psalms 88.
- q.py is lenient on case and trailing punctuation and also searches the fetched source texts, so check capitalization ("And they set"), end punctuation outside the quote, and nested speech by hand.
- Left for later: Jotham, Hilkiah, Shemaiah (several bearers), Tob done, Tarshish (ISBE place page is a cross-reference to Ships and Boats), Red Sea (`yam-suph`, long ISBE and Judaica with an Aggadah section), Argob, Kir-hareseth (no ISBE slug found), Paran (ISBE `paran-el-paran`, not yet read).

## Source notes from the thirty-eighth batch (12-09): 20 entries, Mount Gilboa to Zoan

- Threads 5154-5158 (Mount Gilboa, Eshtaol, Rephidim, Gath-hepher, Mount Tabor), 5163-5167 (Dibon, Susa, Bethphage, Hazeroth, Hadrach), 5171-5175 (Lo-debar, Minnith, Chebar, Sepharad, Arabah), 5178-5182 (Thebez, Zaphon, Zarethan, Zered, Zoan). One map (93) for all twenty.
- Probing for pairs: run `ej.py` and `isb.sh` over a candidate list from the shell with `${=L}` (zsh does not word-split a variable). Many Judaica pages on encyclopedia.com are other works: Bethesda and Caesarea Philippi are the New Catholic Encyclopedia, Kinneret is the kibbutz, Tabor is the Czech town (the mountain is `tabor-mount`), Philadelphia is the US city. ISBE slugs: Gilboa `G/gilboa-mount`, Tabor `T/tabor-mount` (the plain `tabor` page is a Levitical town), Dibon `D/dibon-dibon-gad`, Susa is a cross-reference to `S/shushan`, Tarshish has no place page (skipped).
- Skipped for compound-title link traps (a hyphenated title whose head or tail matches an existing entry): Abel-meholah and Abel of Beth-maacah (Abel), Moresheth-gath (Gath), Havvoth-jair (Jair), Baal-gad and Baal-hazor (Baal, Gad, Hazor). Gath-hepher links "hepher" to the Hepher entry (accepted, like En-dor).
- Garbled Judaica spellings dropped or replaced by ISBE forms (Qarn/Kafr Fakkua, Zer'in, Jalbun, Shaur names, Tell Umm Hamad, Tell al-Sa'idiyya, Khirbat al-Zurra).
- `[P]` chapters: 2 Samuel 1, Judges 4 and 7, Esther 1, Nehemiah 1, Deuteronomy 1, Ezekiel 1, Obadiah 1. NOFILE: Hosea 5, Psalms 89, Jeremiah 46 and 48, 1 Chronicles 6, 2 Kings 14, Isaiah 23, Amos 6, Esther 9.
- Disagreements side by side: Hazeroth (third vs second camp from Sinai), Tabor (Transfiguration), Zered (Wady el-'Achsa), Zaphon (Tell 'Amateh vs Tell al-Qaws), Thebez (no doubt vs doubtful), Susa (summer vs winter residence), Geba-type pairs elsewhere.
- Skipped, still left: Tarshish (no ISBE place page), Bethesda and Caesarea Philippi (Judaica is NCE), Tadmor (long multi-signer Judaica page), Misrephoth-maim, Teman, Trachonitis (ready if wanted), Arabah done; carry forward the earlier left-for-later lists.

## Source notes from the thirty-seventh batch (12-09): 20 entries, Sardis to Gadara

- Threads 5114-5118 (Sardis, Pamphylia, Ibleam, Ijon, Jarmuth), 5119-5123 (Pergamum, Nob, Bithynia, Miletus, Phrygia), 5124-5128 (Kishon, Riblah, Gibbethon, Kedemoth, Jazer), 5136-5140 (Madon, Punon, Hepher, Geba, Gadara). One map (92) for all twenty.
- ISBE slug oddities: Pergamum is `P/pergamos-pergamum`; Kir-hareseth, Paran, Succoth and Jahaz variants were not found. Judaica via encyclopedia.com returns nothing for many names (Beth-shean, Beth-horon, Bozrah, Ramah, Phoenicia, Pontus, Salamis, Smyrna, Medeba, Michmash, Achaia, Beroea, Cnidus, Lydia, Lycaonia, Perga, Paphos, Patara).
- Judaica Geba is signed in two parts (Aharoni closes the Benjaminite city; Avi-Yonah closes the other two Gebas); Judaica Gadara is signed Avi-Yonah and Gibson (2nd ed.). Garbled spellings (Qarn Hittin, Khirbat Faynan, er-Ram, al-Tayyiba) were omitted or replaced by plain descriptions.
- NOFILE chapters this batch: Isaiah 10, 2 Kings 23, Nehemiah 11 (describe via the source, never quote). The Geba verses in 2 Kings 23 and Isaiah 10 are named in prose only.
- Disagreements side by side: Jarmuth (Gibeon vs Aijalon), Madon (Meiron/Maron vs the Horns of Hittin), Geba (Ewing "no doubt" vs Aharoni unsure of Joshua 18:24), Gadara (Ewing's second Gadara, Jedur).
- Link traps: write Beersheba (not Beer-sheba) and avoid "Samuel" in prose; Gold/Silver (Sardis, Pergamum) and Copper (Punon) accepted as legitimate.
- Skipped, still left: Lystra, Iconium, Hierapolis (single-source), Qumran (no ISBE page), Apollonia (Judaica page is the coastal city), Abilene, Seleucia (Judaica pages are other cities), Paran (no ISBE page), Kedar and Kittim (peoples), Rhodes and Damascus (long multi-signer Judaica pages), Eglon (Judaica is the king of Moab).

## Source notes from the thirty-sixth batch (12-09): 20 entries, Aphek to Succoth

- Threads 5090 (Aphek), 5092-5095 (Arnon, Beeroth, Bezek, Cabul), 5097-5101 (Chorazin, Cilicia, Colossae, Decapolis, Elath), 5102-5106 (Emmaus, En-dor, Galatia, Goshen (in Egypt), Havilah), 5107-5111 (Timnah, Rabbah, Penuel, Ophrah, Succoth). One map (91) for all four groups; it also maps `aphek-of-aram` to Aphek and `succoth-egypt` to Succoth, which cover both places.
- ISBE slugs: elath is `E/elath-eloth`, goshen is `G/goshen-%281%29` (Conder) plus `goshen-%282%29` (Judah, unsigned), peniel is `P/peniel` (the Penuel page is only a cross-reference), succoth is `S/succoth-%281%29` (Ewing) and `succoth-%282%29` (Conder). Judaica "Colossae" and "Galatia" are the New Catholic Encyclopedia (E. H. Maly; L. F. Hartman). Judaica Rabbah is only an index of three towns: the Ammonite city is Judaica "Rabbath-Ammon".
- Garbled Judaica spellings omitted or replaced by ISBE forms (Tell Chum, Khirbet Ibziq, Telul edh-Dhahab, Wady Tumeilat, Tell Deir 'Alla). Judaica's Galatia date for the Gaulish crossing (178 BC) is a misprint for 278, so ISBE's 278-277 BC was used.
- `[P]` chapters this batch: Judges 1 and 6, Galatians 1 and 3, 1 Corinthians 16, 1 Peter 1, Colossians 1, Amos 1. NOFILE: Isaiah 16, Jeremiah 48 and 49, 2 Kings 10, 13, 14 and 16, 2 Chronicles 8, Ezra 2, Psalms 60, 78 and 83.
- Disagreements side by side: Timnah and 2 Chronicles 28:18 (Ahaz captures it vs. Philistines seize it), Colossae (destroyed in the twelfth century vs. abandoned in the eighth), Galatia (south-Galatian Ramsay vs. Hartman's survey), Emmaus of Luke (Quloniyeh vs. 'Amwas), Elath ('Aqaba vs. north of Akaba), En-dor (Sisera's army vs. Gideon).
- Link traps: En-dor's lead links "dor" to the Dor entry (a hyphenated title; no workaround found: a non-breaking hyphen did not help, and `link_skip` covers communities only); "Iron Age" (avoid the phrase); "Gold" in Cabul and Elath accepted as legitimate.
- Skipped, still left: Lystra, Iconium, Hierapolis (single-source ISBE); Eglon (the Judaica page is the king of Moab, so check which one the MT page means); Beth-shean, Beth-horon, Beth-shemesh, Bozrah, Ramah, Phoenicia, Pontus, Salamis, Smyrna, Medeba, Michmash (no Judaica page). Next candidates with both sources: Sardis, Pergamum, Pamphylia, Ibleam, Ijon, Jarmuth, Nob, Qumran, Damascus, Rhodes.

## Source notes from the thirty-fifth batch (12-09): 20 entries, Ezion-geber to Edrei

- Threads 5067-5071 (Ezion-geber, Negev, Nineveh, Ophir, Beersheba), 5072-5076 (Azekah, Shunem, Taanach, Zarephath, Antipatris), 5078-5082 (Makkedah, Libnah, Mareshah, Tekoa, Tiberias), 5083-5087 (Tyre, Nazareth, Shechem, Sidon, Edrei). One map (90) for all four groups.
- The Judaica "Nineveh" and "Shechem" pages on encyclopedia.com are the New Catholic Encyclopedia (L. A. Bushinski; P. J. Kearney); the Judaica "Syracuse" page is the New York city and "Hierapolis" is the Syrian one, so those were skipped. Judaica Tyre and the ancient part of Sidon are unsigned (the bracketed signer closes the medieval section): cite them unsigned.
- ISBE slugs: sidon is `S/sidon-%282%29` (the "(1)" page is only "oldest son of Canaan"). Use `show.py`-style slicing with explicit offsets: show.py truncates at 9,000 characters.
- `[P]` chapters caught in review again and again: write `{P("Book",ch)}` (outside the double angle quotes), never `«mt:Book ch:v»`, for Micah 1, Amos 1, Judges 1/5, Jonah 1, Nahum 1, 1 Kings 1, Obadiah 1, John 1, Luke 1; q.py does not flag the mistake.
- Disagreements given side by side: Nineveh's fall (606 BC ISBE, 612 NCE), Tiberias founding (about AD 26 ISBE, 14-18 Judaica), Nazareth (Christians from Constantine per ISBE, purely Jewish in the fourth century per Judaica), Shechem and Sychar, Libnah and Makkedah sites, Ophir (Arabia, Somalia, India).
- Link traps: "Seba" in Beersheba (Tell es-Seba, Bir es-Seba: say "a tell"), "Laban" (Libnah), "Soul" (Zarephath: quote less of 1 Kings 17:22), "Great crowd" was batch 34.
- Skipped as single-source ISBE: Lystra, Iconium, Hierapolis (Phrygia). Still left: Eden, Bozrah, Beth-shemesh, Damascus, Dibon (ISBE slug not found).

## Source notes from the thirty-fourth batch (12-09): 20 entries, Heshbon to Malta

- Threads 5044-5048 (Heshbon, Jabbok, Joppa, Kidron Valley, Lachish), 5049-5053 (Laodicea (Phrygia), Mamre, Mahanaim, Hauran, Huldah), 5056-5060 (Lydda, Keilah, Jabesh-gilead, Macedonia, Machpelah), 5061-5065 (Lebanon, Megiddo, Moriah, Nain, Malta). Maps 88 (group 1) and 89 (groups 2-4).
- Garbled diacritic spellings from encyclopedia.com (e.g. Q?l?, Maql?b, Amr ibn al-As, Ashurna?irpal) must be omitted or replaced with a clean source spelling (ISBE's Khurbet Kila); do not rebuild them from memory.
- Judaica pages can be a different place than the MT entry: the Judaica "Hierapolis" is the Syrian city, not the one in Colossians; "Laodicea" is the New Catholic Encyclopedia (H. Dressler). ISBE has odd slugs (megiddo-megiddon, moriah-land-of, lod-lydda); Judaica Machpelah is `machpelah-cave`.
- Disagreements given side by side: Megiddo site (Ewing: Khan el-Lejjun; Judaica: Tell al-Mutasallim, with Yadin vs other scholars on the gate, palaces and stables), Jabesh-gilead and Moriah sites, Nain walled or not.
- Link traps: "Iron Age" again (Lachish, reword), "Wady Sitti Miriam" (Kidron), "great crowd" (Nain; quote only the town clause), "Baal Lebanon" (Lebanon; say "a god"). `{P("Book",ch)}` goes outside the double angle quotes.
- Deferred as ISBE-only: Lystra, Iconium, Hierapolis (Phrygia). Others still left: Eden, Bozrah, Beth-shemesh, Damascus.
- Corrections to the live batch 33 entries (Caesarea, Gath, Ephesus, Dor, Euphrates, Galilee, Cyprus, Esarhaddon, Capernaum) were applied by `publish.py edit` after an advisor review: unsourced inferences removed, garbled site names dropped, scholar pronouns replaced by surnames.

## Source notes from the thirty-third batch (12-09): 20 entries, Bethlehem to Galilee

- Micwyn titles are numeric thread ids, so the existing-title check is to grep the search result *link text* (`<a href="/t/N...">Title`), not the URL slug. None of the 20 existed.
- Titles qualified because of MT siblings: "Bethany (near Jerusalem)" (MT also has bethany-jordan; map key `bethany`), "Euphrates (river)", "Gath (Philistine city)" (EJ lists several Gaths), "Caesarea (on the coast)" (MT caesarea-philippi is separate; ISBE covers both, only part 1 used), "Dan (city)" (a person entry "Dan (son of Jacob)" exists; map key `dan-city`), "Mount Carmel" (map key `carmel`; ISBE's second Carmel in Judah is MT carmel-judah).
- The Judaica "Capernaum" page on encyclopedia.com is actually the New Catholic Encyclopedia (S. Musholt and the editors); cite it that way. Judaica Elam/Esarhaddon/Dan/Dor have later signed layers by Snell, Gibson etc.; the ISBE Elam page is only a list of men named Elam (unsigned), so it is not cited.
- Disagreements given side by side: Bethsaida (Julia daughter of Augustus per ISBE; Livia-Julia wife per Judaica), Cyprus (revolt of 116: Hadrian per ISBE, Trajan's generals per Judaica), Esarhaddon reign (680-668 ISBE, 680-669 Judaica), Capernaum site (Tell Hum vs Khan Minyeh).
- Link traps hit: "Iron Age" links to Iron (Bethsaida, Dothan, Gath: reword to "later Israelite period" / "Philistine-period"), "gold" in "calves of gold" (Dan).
- NOFILE chapters this batch: Ezra 4, Isaiah 21, Jeremiah 46/49/50, 2 Kings 12/15, 2 Chronicles 14/26/33, Amos 8/9; describe via the source and cite it, no quote.
- Maps 86 (group 1) and 87 (groups 2-4 in one map). Left out: Eden (ISBE is a long survey of speculative locations, not usable), Bozrah (ISBE only, 8 lines), Beth-shemesh (ISBE only), Damascus (39k Judaica page, needs its own pass).

## Source notes from the thirty-second batch (12-09): 20 entries, Athaliah to Ashtoreth

- Titles that start with another entry's first name or a famous noun need a qualifier: "Alexandria (Egypt)" (a person named Alexandria already had a thread). Words that link wrong: "Baal" in Baal-hanan (rewrite as "a king of Edom"), "Soul" in "bitter of soul", "Moon" in a goddess's epithet (accepted).
- Quotes containing a nested quote (Acts 17:32, 2 Samuel 3:16) and quotes spanning two verses give NOFILE: split into a lead-in plus a separate quote, one cite each.
- The Judaica Arad page has three signed layers (Aharoni, Gibson 2nd ed., Gavron/Gilboa on the modern town); Gibson revises Aharoni (temple abolished under Hezekiah, not Josiah), so give both side by side. The Judaica Bashan, Athens and Antioch pages end with modern political and community history that was left out on purpose.
- ISBE Babylon is three pages (Babel, Babylon (1) Clay, Babylon in the New Testament Fortune); the "Babylon in the Old Testament" page is a one-line redirect.
- Moreh-style double mappings: araunah also maps `araunahs-threshing-floor`. Do not map `babel`, `antioch-pisidia`, `areopagus` to these threads.
- Skipped: Abijah son of Jeroboam (ISBE one line inside a multi-person page; the Judaica Abijah page is the king of Judah), Adoram, Aeneas, Artemas, Achaicus (ISBE about 1.3-1.8k bytes), Alexandria/Babylon/Arabia are large: Arabia was not done.

## Source notes from the thirty-first batch (12-09): 19 entries, Abimelech to Moreh

- Author first names and common nouns auto-link (Samuel, lead, silver, gold, copper, earth, Baal in "Baal-Ezer"): paraphrase or trim the quote, then `edit`.
- A quote containing a nested single quote gives NOFILE: split into a lead-in plus a separate double-quoted quote, each with its own cite.
- The Judaica "Hadad" page is the god; Hadad the Edomite is sourced from ISBE Hadad plus the Edom articles. The Jonadab ISBE page is "Jehonadab". The Mica page is signed "John A. Less" (a misprint for Lees).
- Judaica "Ahasuerus-Xerxes" (Gafni and Ginsberg) carries the Xerxes identification; the "Ahasuerus" page (Gutmann) is the aggadah only.
- Samaria: Ewing and Franklin disagree on dates (Alexander 331/332, Hyrcanus 120/108); give both. Moreh maps to two MT pages (moreh, gibeath-moreh) on one thread.
- Skipped: Jesus called Justus (link trap on "Jesus"), Simeon called Niger (ISBE one line), Jotham king of Judah (2 Kings 15 and 2 Chronicles 27 untranslated), Tahpenes (one unsigned ISBE line, no Judaica page).
- Left for later: moab-ammon, Heli (ISBE thin), Jeroboam II, Susanna, Jehu son of Hanani, Qohelet, Rephan, Joash king of Judah, Nehemiah, James, Canaan, Jerusalem, Haran (Judaica page is the city), Cushan, captain-of-the-temple, house-of-rimmon, the-seven, davids-officials.

## Source notes from the thirtieth batch (12-09): 20 entries, Ehud to Beth-peor

Threads 4878-4884 (Ehud, Barak, Shamgar, Delilah, Heber), 4891-4895 (Rufus, Archippus, Onesimus, Chloe, Bartholomew), 4896-4900 (Micaiah, Ahikam, Adoniram, Zimri, Eliab), 4916-4920 (Gezer, Golan, Ramoth-gilead, Pisgah, Beth-peor); maps 74-77. Mapped under the Mister Translation slugs `heber` (Heber the Kenite) and `ramoth-gilead`. The ranked list of subjects ran thin at this point (three or fewer chapter links each), so subjects were picked by judgment from it.

- **Author first names auto-link again**: "Samuel Cohon" linked the prophet Samuel. Initials for every signer (S. Cohon, E. D. Isaacs, W. J. Beecher, E. B. Pollard, J. A. Lees).
- **Common nouns auto-link to generic entries**: "lead", "lightning", "silver" and "Iron" (in "Iron Age") linked unrelated entries; reword or drop the clause. Run links.py and look at every non-name link.
- **Wrong namesake links**: Abinadab linked the man of Kiriath-jearim, not Jesse's son; end the quote before the name. Micaiah in "Achbor son of Micaiah" would link the prophet; end the quote early.
- **Garbled Judaica names** (Husn Ajlun, Ras al-Siyagha, al-Ramm) are guessed fill-ins; use the source's own fully spelled form or omit.
- **ISBE slugs**: Golan is `G/golan-gaulonitis`; Zimri is `Z/zimri-%281%29`; the Ramoth-gilead page has a stray splice from another entry (ignore the jaw-bone sentence), and prints "Micalab" for Micaiah.
- **Judaica pages missing**: no Eliab, no Beth-peor, no Heber-the-Kenite page of its own (Heber is a combined page).
- **Left for later**: moab-ammon (still unmapped), Heli, Jeroboam II (2 Kings 14), Susanna, Jehu son of Hanani, Qohelet, Rephan, Joash king of Judah, Nehemiah, James, captain-of-the-temple, house-of-rimmon, the-seven, davids-officials, Samaria, Gilead, Canaan, Jerusalem (search Micwyn for an existing entry first).

## Source notes from the twenty-ninth batch (12-09): 20 entries, Seth to Zeus

Threads 4841-4845 (Seth, Abijam, Asa, Bartimaeus, Jehoshaphat), 4847-4851 (Oreb and Zeeb, Emim, Zamzummim, Eliezer of Damascus, Corinth), 4853-4857 (Herod the Great, Michael, Joshua son of Jehozadak, Ephah, Jerahmeelites), 4858-4862 (Edom, Moab, Joash the Abiezrite, Goshen in Judah, Zeus); maps 70-73. Michael is also mapped under the slug `michael`; Oreb and Zeeb under `oreb`, `zeeb`.

- **Run v.py on the key chapters before fetching sources.** 2 Kings 12, 13 and 14, Psalms and Ezra 3 are untranslated, so Jeroboam II and Joash king of Judah were dropped after the reading was done.
- **Read each source to its signature.** A truncated print hid sections (Edom's Assyrian rule, Moab's later history) that the entries then told from the other signer alone.
- **Michael:** the Judaica fetch returned a New Catholic Encyclopedia article (T. L. Fallon); it is cited by that name through its encyclopedia.com URL.
- **Judaica "joash"** is the king of Judah, not Gideon's father; Joash the Abiezrite cites only ISBE "Joash (1)".
- **Auto-link traps:** "Jupiter" links the planet (Zeus was reworded to avoid the word); "Hebrews", "Antipater" and "Jehoram" need a look after create. `[P]` chapters (Judges 7, Ruth 1, Obadiah 1) take page cites.
- **Left for later:** Heli, Jeroboam II (2 Kings 14), Susanna (Luke 8), Jehu son of Hanani, Qohelet, Rephan, Joash king of Judah (2 Kings 12), Nehemiah.

## Source notes from the twenty-eighth batch (12-09): 20 entries, Ashdod to Shimron

Threads 4803-4807 (Ashdod, Hazor, Jezreel, Kiriath-jearim, Midian), 4808-4812 (Bezalel, Shimei son of Gera, Abishag, Mesha, Obed-edom), 4813-4817 (Cornelius, Anna, Lysanias, Shealtiel, Achshaph), 4823-4827 (Simeon of Jerusalem, Judas called Barsabbas, Eliam, Joses, Shimron); maps 66-69.

- **Author first names auto-link.** "Gershon Bacon" linked the Levite Gershon, and a later "Bezalel Porten" would link the new Bezalel entry. Cite authors by initial ("G. Bacon", "B. Porten").
- **ISBE pages with several numbered entries** use `-%28n%29` slugs (`S/simeon-%282%29.html`, `S/shimron-%281%29.html`); read the letter index (`.../S/`) for the real slug instead of guessing. Signed sections (Simeon, Shimron, Judas) carry the signer; unsigned pages (Shealtiel, Achshaph, Eliam, Joses) are cited without one.
- **Picture search traps.** "Anna the Prophetess Rembrandt" returned a painting of Hannah and Samuel; it was removed. Never caption from the search words; open the returned file first. Mesha's "Mesha Stele Louvre" returned the stele itself.
- **Garbled Judaica characters** (`Me?udat`, `S?m?niyya`, `Sim?oniya`) are dropped letters, not apostrophes: use a form the text spells fully or omit the spelling.
- **Namesake links to avoid by ending quotes early:** "Joshua son of Jehozadak" (Haggai 1:1), "Bethlehem" in Joshua 19:15 (Galilee's, not Judah's), "Jehovah's anointed", "the sun shone".
- **Left for later:** Heli (ISBE has only two lines), Herod the Great, Edom, Jeroboam II, Joash the Abiezrite, Asa, Susanna (Luke 8), Jehu son of Hanani, Qohelet, Rephan.

## Source notes from the twenty-seventh batch (12-09): 20 entries, Machir son of Ammiel to Jochebed

- Threads 4765-4769, 4770-4774, 4775-4779, 4798-4802; maps 62-65.
- Skipped Jehu son of Hanani: ISBE has only "Hanani" (the father) and the Judaica has no page; the Chronicles episodes are untranslated.
- Judaica pages that exist: jokneam, debir, othniel, ziklag, elhanan, jochebed, jehoram (Israel's king only), ahaziah (both kings, unsigned), rechab-and-baanah, palti. None for talmai, manoah, tabeel, erastus, gaius, philip the tetrarch. Judaica "machir" is Machir son of Manasseh only.
- Philip the tetrarch is only in ISBE "Herod" (Dosker, section 4); ISBE "Philip (3)" just points there. ISBE separates him from the Philip whom Matthew 14:3 names as Herodias's husband.
- Auto-link trap: an entry whose title starts with another entry's title (here "Machir son of Ammiel" vs "Machir") gets its own lead linked to the shorter entry. Fix: make the lead a self-link, and put one sentence naming the other man before the first quotation.
- Picture search is not repeatable: the same search placed Turner's painting on create and a Priscilla catacomb fresco on edit. Look again after every `edit`, and match the caption to what is shown. Jokneam's "Tel Jokneam" search placed nothing.
- Wrap parentheses in ISBE URLs as %28 and %29 (debir-%282%29.html).
- q.py now closes up " ," before comparing; quotes that span a verse boundary still report NOTFOUND (verse numbers sit between them), so split such quotes at the boundary.

## Source notes from the twenty-sixth batch (12-08): 20 entries, Tappuah to Malchus

- Threads 4710-4729 (4710-4724 and 4725-4729); maps 58-61. Jerubbaal and Cherethites mapped to existing 4597 and 4617.
- Skipped Susanna (Luke 8:3): ISBE and Judaica pages found are about the apocryphal Susanna.
- Judaica "tobiads" covers Tobiah the Ammonite (signed Rosenberg); no "malchus" or "epaphroditus" page.
- Every create returned HTTP 500 for about a minute right after a map deploy; nothing was created. Wait a minute after "Deployed" before creating.
- q.py exits 0 even when it prints NOTFOUND: gate with `tee q.out; grep -q NOTFOUND q.out ||`.

## Source notes from the twenty-fifth batch (12-08): 20 entries, Ananias (husband of Sapphira) to Ashtaroth

- Threads 4676-4685, 4691-4695, 4698-4702; maps 54-57.
- No Judaica page under the slugs rezon, gad-prophet, thessalonica, chaldea(ns), hor-mount, ashtaroth (ISBE used). "salonika" exists (48 KB, not read).
- Removed the Pekah (4661) picture: the Tiglath-pileser III siege relief shows impaled prisoners. View Assyrian siege reliefs at full size; the contact sheet hides this.
- A publish returned HTTP 500 and created nothing (Habakkuk): check the threads table before retrying, and remove its "== name" lines from created.log.
- ISBE index grep in zsh: write ${n} before "[".

## Source notes from the twenty-fourth batch (12-08): 20 entries, Philip the Evangelist to Baal-berith

- Ids 4651-4665, 4671-4675; maps 50-53.
- ISBE file names: check the letter index (`/J/` gives `jairus-(2).html`, `/O/` gives `obed.html`).
- Left for later: Herod the Great, Edom (44 KB), Jeroboam II, Joash the Abiezrite, Asa. `jerubbaal` and `cherethites` could map to 4597 and 4617.

## Source notes from the twenty-third batch (12-08): 20 entries, Hannah to Avvim

- Ids 4630-4634, 4636-4650; maps 46-49 (run `bash ~/.cache/micwyn_entries/map.sh`, from any folder).
- Judaica "In the Aggadah" and "In the Arts" sections follow the main signer's name: cite them separately.
- Left for later: Herod the Great (Judaica "herod-i", 37 KB, read it whole first), Joash the Abiezrite (Judaica "joash" is the king of Judah), Asa.
- Auto-links: "lead" and "earth" linked to unrelated entries; rephrase.

## Source notes from the twenty-second batch (12-08): 20 entries, Gideon to Cherethites and Pelethites

- Ids 4597-4611, 4613-4617; maps 42-45. Tools now live in `~/.cache/micwyn_entries/` (a crash wiped the scratchpad).
- Internet sources that worked: `internationalstandardbible.com/<Letter>/<word>.html` (ISBE 1939, signed sections) when no Judaica article exists; Kedesh is section (2) of the Judaica "Kadesh" article.
- encyclopedia.com garbles Semitic diacritics to "?": use only the readable forms of site names.
- A quoted phrase can pass q.py from a source file while being the wording of an untranslated chapter (Psalm headings): check by eye.
- A plainer picture search often works where a descriptive one finds nothing ("Tel Kedesh"); a bare given name finds modern namesakes ("Tirzah" the artist).

## Source notes from the twenty-first batch (12-08): 20 entries, Ziba to Dagon

Ids 4555-4559, 4564-4573, 4579-4583. Examples: ziba_to_bethel, gehazi_to_dinah, drusilla_to_ahijah, hadadezer_to_dagon.

- Read an article to its end before citing a section: long ones have several signers.
- Where sources disagree (Temple completed in Darius's second or sixth year), say so.
- A Dagon search placed an engraving of plague dead; Dagon has no picture.

## Source notes from the twentieth batch (12-08): 20 entries, Jephunneh to the gods of Egypt

Ids 4524-4533, 4539-4543, 4545-4549. Examples: jephunneh_to_nebaioth, naomi_to_herodias, adam_to_shear_jashub, boaz_to_gods_of_egypt.

- encyclopedia.com `adam` is the town; the first man is `adam-1`. Shiloh has no article of its own (see `cult-places-israelite`).
- q.py only reads saved .txt files: save Jewish Encyclopedia text to a file before checking quotes, and publish only if no NOTFOUND.
- Picture searches placed nudes three times (Eden, Moses at the well, a Gideon battle). Look at every placed picture at once.
- Existing-title check: SELECT on threads.title in the Micwyn database.

## Source notes from the nineteenth batch (12-08): 20 entries, Hophni and Phinehas to Hebron

Ids 4499-4518; map-only: nathan->4426, pilate->4400, zadok->4403. Examples: phinehas_to_samaritans, uriah_to_gilead, james_to_adonijah, annas_to_hebron.

- encyclopedia.com `enoch` is the New Catholic article; the Judaica one is `enoch-0`.
- No usable encyclopedia.com article for Annas, Ahithophel, Ahinoam or James: used the Jewish Encyclopedia (and New Advent for James).
- Cite each signed section by its own author (Judaica "Hebron" and "Enoch", JE "Ahithophel" have several).
- JE "James" quotes Josephus with inner quote marks, so q.py cannot match across them.
- Baasha (4510) has no picture; several searches placed nothing.

## Source notes from the eighteenth batch (12-08): 20 entries, Kadesh to Goliath

- Kadesh to Darius: EJ `kadesh`; EJ `ruth-book-0`; EJ `high-priest`; EJ `abinadab`; EJ `darius-mede`.
- Ezekiel to Ai: EJ `ezekiel`; EJ `gilgal`; EJ `tamar-0`; EJ `samson-0`; JE 1010; https://www.bibleplaces.com/ettell/; https://aish.com/fact-checking-the-bible-the-lost-city-of-ai/.
- Jericho to Bethuel: EJ `jericho`; EJ `ben-hadad`; https://www.biblestudytools.com/encyclopedias/isbe/joanna.html; EJ `hamor`; EJ `bethuel`.
- Ahimelech to Goliath: EJ `ahimelech`; JE 6100; EJ `rehoboam`; EJ `queen-sheba`; EJ `goliath`.
- `anak` maps to the existing Anakim entry (4381); `ben-hadad-son-of-tabrimmon` shares the Ben-hadad entry.
- Art searches return nudes (a Ruth statue, Michelangelo's frame figures, a Zoffany David). Look before keeping.
- A one-candidate name links in every chapter: 1 Samuel 16, 17 and 31 open the ark-keeper Abinadab for other men.

## Source notes from the seventeenth batch (12-08): 20 entries, Uzziah to Nabal

(EJ = encyclopedia.com slug, Judaica or New Catholic.)

- Uzziah to Jeremiah: EJ `uzziah`; EJ `hazael`; EJ `philip-apostle-st`; Catholic Encyclopedia 02531a; Catholic Encyclopedia 09096a; EJ `jeremiah`.
- Melchizedek to Felix: EJ `melchizedek`; EJ `ahaziah`; EJ `kenite`; JE 7865; EJ `seir-mount`; EJ `felix-antoniusdeg`; JE 6067.
- Matthew to Miriam: EJ `matthew-apostle-st`; EJ `claudiusdeg`; JE 4403; EJ `bath-sheba`; EJ `abimelech-0`; EJ `miriam`.
- Gershon to Nabal: EJ `gershon-gershonites`; JE 9866; Catholic Encyclopedia 15106c; EJ `abigail`; EJ `nabal`.
- A search for "Death of Nabal" placed a Jules Verne illustration that passed the picture check. Look at every picture.
- A link alias can point at the wrong namesake (Judges 8 linked Gideon's son Abimelech to the king of Gerar). Add the verse to the right entry's `refs`.

## Source notes from the sixteenth batch (12-08): 20 entries, Ahaz to Micah

- Ahaz to Agrippa I: JE 971, 1469 (Ananias); Judaica `ahaz`, `rahab`, `agrippa-i`; New Catholic `james-son-zebedee-st`.
- Agrippa II to Jehoiachin: JE 913, 10937 (Moloch); Judaica `agrippa-ii`, `jehoiachin`; New Catholic `stephen-protomartyr-st`, `thomas-apostle-st`; Catholic Encyclopedia 01431b (Ammonites), 14658b.
- Kohath to Ithamar: JE 9412, 8675, 8344; Judaica `kohath-heb-qhat-and-kohathites`, `nathan`, `jezebel`, `ithamar`; New Catholic `nathan-0`, `prisca-pricilla-and-aquila`.
- Nahshon to Micah: Judaica `nahshon`, `zipporah`, `mephibosheth`, `micah`; New Catholic `job-book-0`; Catholic Encyclopedia 08413a.
- A coin search for Agrippa I returned a coin of Herod of Chalcis. Read the picture's title in the create output.
- `publish.py edit` searches the pictures again, so view them again after any edit.
- If `land.sh` says "Merged." then fails on `cannot lock ref`, another session moved main: the next landing deploys it.

## Source notes from the fifteenth batch (12-08): 20 entries, Zelophehad to Chemosh

- Zelophehad, John Mark, Jair, Potter, Mary Magdalene: JE 15234, 8504, 12319 (Pottery); Judaica `zelophehad`, `jair`, `pottery`; New Catholic `mark-evangelist-st`, `mary-magdalene-st`; Catholic Encyclopedia 09674b.
- Sons of the Prophets to Girgashites: JE 12389, 6640, 6688, 12430, 14273; Judaica `prophets-and-prophecy`, `zerah`, `girgashites`; New Catholic `publicans`, `aramaeans`.
- Pilate to Josiah: JE 12147, 2046, 2477; Judaica `zadok`, `abiathar`, `josiah-1` (`josiah` is a tanna); New Catholic `pilate-pontius`, `barabbas`, `assyria`.
- Jehoiakim to Chemosh: JE 8562, 15209, 7688, 4296; Judaica `jehoiakim`, `zedekiah`, `chemosh`; New Catholic `titus-st`.
- Not translated yet, so never link: 2 Kings 15, 17, 18, 23-25; Jeremiah 36-39, 48, 52; Isaiah 10, 36.
- The picture search often returns a different work from the one named. Write the caption after looking.
- Three Micwyn land runs at once on the 8 GB Mac make one deploy take 20 minutes. Map two groups in one commit.

## Source notes from the fourteenth batch (12-08): 20 entries, John to Aram

- Batches are now 20 entries (Michael, 12-08). Publish and map in groups of five, so finished entries go live as you go.
- John, Jeroboam, Zebulun, Apollos, Pharaoh: Jewish Encyclopedia 8599, 15197, 1650, 12086; encyclopedia.com `jeroboam`, `zebulun`, `pharaoh` are Judaica, `apollos` and `john-apostle-st` are New Catholic; Catholic Encyclopedia 08492a.
- Dan, Asher, Issachar, Jonah, Abel: JE 4866, 1916, 1917, 8334, 8335, 8750, 3904 (Cain); Judaica `dan-0` (`dan` is the city), `jonah-book` (`jonah` is an amora). JE 217-abel is a place name.
- Eli, Michal, Jesse, Abner, Balak: JE 5572, 10792, 8613, 2397; JE 339-abner is a medieval cabalist, not the general.
- Andrew, Simon, Noah's sons, Anakim, Aram: JE 1507, 4826 (Cyrene), 1453, 1698; Judaica `shem`, `ham-0`, `japheth`, `nations-seventy`, `canaan-curse`, `aram-arameans`; New Catholic `andrew-apostle-st`, `aramaeans`; Catholic Encyclopedia 02326a (Basilides, for the Simon story).
- A Commons archive photo can carry a "not for publication" stamp across it (Tell Halaf). Look at every picture.

## Source notes from the thirteenth batch (12-08)

- JE `3918-caleb`, `9465-korah`; no JE article used for Joseph, Mary or Leah. encyclopedia.com: `caleb-calebites`, `leah`, `korah`
  are EJ; `joseph-st`, `mary-blessed-virgin-i-bible`, `assumption-mary`, `immaculate-conception` are New Catholic Encyclopedia
  (`joseph` is a Canadian family). Catholic Encyclopedia: `08504a` (Joseph), `15464b` (Mary).
- Catholic-heavy subjects need an "About the sources" line and another view: Easton's "Brother" (Wikisource) for the brothers of Jesus.
- Check every quoted phrase against the page text before publishing; two came from the short entry's wording.
- `mary` and `mary-mother` both map to the Mary entry.

## Source notes from the twelfth batch (12-07)

- JE `12610-rebekah`, `11310-naphtali-tribe-of`, `8251-ishmael`, `955-ahab`, `9568-laban`. EJ `ahab` is the false prophet in
  Babylon; the king is `ahab-0`.
- Don't pipe `publish.py create` into anything that doesn't read it: the new thread id is only in that output.

## Source notes from the eleventh batch (12-07)

- JE `2533-barnabas-joses`, `12989-sadducees`, `10122-lot`, `637-absalom`, `12035-perizzites`. EJ has `sadducees`, `lot`,
  `absalom`, `perizzites`; `barnabas-st` there is the New Catholic Encyclopedia. Catholic Encyclopedia: newadvent.org/cathen/02300a.htm.
- A picture search can surface a drawing credited by file name only; don't name the artist in the caption on that alone.

## Source notes from the tenth batch (12-07)

- JE `1597-antipas-herod-antipas`, `7776-hivites`, `12521-rachel`, `10242-machir`, `328-abishai`. EJ `herod` is Herodias's
  first husband; `herod-antipas` there is the New Catholic Encyclopedia; `rachel` is the French actress.
- `machir-son-of-ammiel` has its own MT page and is left unmapped (the Machir entry only has a short section on him).
- A search for a place can return a satellite view or a mural: word the caption from what is shown.

## Source notes from the ninth batch (12-07)

- JE `5682-elisha`, `13676-simeon`, `13677-simeon-tribe-of`, `11571-noah`, `13194-sarah-sarai`, `279-abigail`, `328-abishai`,
  `1872-asahel`, `11276-nahash` (the useful one for Zeruiah, who has no JE or EJ article).
- The encyclopedia.com page at `.../transcripts-and-maps/noah` is the New Catholic Encyclopedia, not EJ.
- `sarai` and `sarah` both map to the Sarah entry. Untranslated on 12-07: 1 Chronicles 2, 2 Kings 13, Isaiah 51.

## Mistakes made on 12-06 (do not repeat)

- A command line that ended with a second `publish.py create` for the same file would have posted a duplicate entry (it was blocked). Run `create`
  exactly once per payload, in a command by itself, and read the thread id it prints; use `edit <id>` for every later change.
- `publish.py edit <id> /dev/null` is NOT a way to "check" an entry. Check with a plain `curl https://micwyn.com/t/<id>`.
- The Jewish Encyclopedia search page is `/search?keywords=<word>`, not `?q=`. Some names have no article of their own (Balak).
- The Encyclopaedia Judaica prints verse numbers in its own way (Surah "6:740" was a garble): do not repeat a number you cannot read cleanly.
- Genesis 32 in Mister Translation uses Hebrew numbering (its 32:4 is 32:3 in many English Bibles): say so when you cite it.

## Tracking (GoatCounter on mistertranslation)

`ref-panel.js` sends events at `refpanel/<event>/<kind>/<slug>`: `open`, `shown-micwyn`, `shown-own`, `end` (scrolled to the bottom),
`to-micwyn-top`, `to-micwyn-end`, `to-micwyn-foot`, `short-entry`. Since 12-14 dictionary words fire `shown-own-first` and
`to-micwyn-own` instead of `shown-micwyn`, so count those separately at the ~12-27 check. A re-check of the numbers was planned for about 2026-12-27: opens vs
`end` vs click-throughs, to decide whether a truncated entry with a "continue on Micwyn" button would do better than the full panel.

## Known loose ends (2026-12-06)

- Moses is titled plainly "Moses" (titles are immutable). Some entries have no pictures. Brit has no pronunciation line.
- No comment count on the Discuss button (would need a change to `ref-entry` in agorai, and the answer is cached a day).
- The tools here read `~/.cache/micwyn_entries/`; nothing is written into the repo except what you commit.

## House style: the entry is about the subject (Michael, 2026-12-07)

This overrides anything earlier in this file about how to word quotations.

- Quote verses in Mister Translation's wording and footnote them to the chapter. Do NOT announce it in the prose ("In Mister Translation's rendering...", "Mister Translation renders...").
- One credit line before Sources: "Bible quotations in this entry are from [Mister Translation](https://mistertranslation.com/)."
- No "Mister Translation says/notes". Rest a point on independent sources; if there is none, leave it out.
- No progress remarks ("not yet translated"). Still never quote or link an untranslated verse.
- Verse numbers follow Mister Translation's current standard (English) numbering; check every anchor against the live page.
- The 2026-12-07 rewrite edited the live text. The example build scripts predate it: to change a published entry, start from its live body (GET /api/v1/threads/<id>) and POST the body without "pictures".


## Batch 64 (2026-12-13): the last four subjects

Threads 6058 Kue, 6059 Ketef Hinnom, 6060 The Instruction of Amenemope, 6061 The Theodotos Inscription. Map 120. With these, every MT
encyclopedia subject in `micwyn_stubs.json` points to a Micwyn entry.

- Sources outside the usual set: Center for Online Judaic Studies (cojs.org), TheTorah.com, Biblical Archaeology Society sidebars,
  Associates for Biblical Research, University of Michigan image database, City of David timeline, New Catholic Encyclopedia and
  Encyclopaedia Judaica on encyclopedia.com.
- Weakest: the Amenemope papyrus facts (EA 10474, copyist, 1888, 1923, length) rest on an unsigned Bible-notes page (deepbible.org)
  and W. van den Dungen's maat.sofiatopia.org. The British Museum record sits behind a Cloudflare bot check
  (refused to plain fetches and to headed Chrome).
- Kue rests on one source (Encyclopaedia Judaica, "Que"); the Bible Encyclopedia has no Kue article.
- Dropped from the old MT pages for lack of a source read: Theodotos stone's size and Rockefeller Museum location; Amenemope
  papyrus "acquired at Thebes" (accounts differ: Akhmim or Thebes).
- TheTorah.com pages give only the abstract and footnotes to a plain fetch of the Schipper article.

## Dictionary batch 1 (2026-12-13): chesed, nachalah, mishpat, kavod, toevah (threads 6065-6069, map 121)

3,101 English `dict/` entries; 15 now have a full Micwyn entry (10 pilot + these). Order: most chapter pages linking first. `dict/` pages
are left whole (no pointer stubs), as in the pilot. Tools: `tools/micwyn_entries/dictionary/` (run from a copy in
`~/.cache/micwyn_entries/<batch>/`; `head.py` and `common.py` sit beside them).

- **Verse lists: use `vmap.py`, not `vconc.py`.** `vconc.py` links by Hebrew verse number, which is wrong on converted pages. `vmap.py`
  matches each verse to the page by its Hebrew text (near-match fallback for written/read pairs).
- Name verse-list files `vl_<word>.md`: a list named `<word>.md` is overwritten by the built entry and then nested inside the next build.
- `mk.build` resolves `«cites»` only in the body: the "Every verse" intro goes in the body, only the list in `verses`.
- Vowel filters must ignore cantillation marks. Review what a filter drops, and also what it keeps (homographs spelled alike with the same
  vowels, e.g. nachalah "to the brook" Ezek 47:19, 48:28 and "sick" Isa 17:11).
- Link traps: "Mechon Mamre" links to the place Mamre, book names in list headings link to people, "earth" links to the planet
  (`nolink()` in `dhead.py`).
- `map.sh` writes into the `ency:` block; dictionary keys need `~/.cache/micwyn_entries/mapdict.sh` (inserts after `dict: {`).
- Not yet solved: the two most-linked subjects (setumah/petuchah, ketiv/qere) are scribal marks, not words, and need an
  encyclopedia-style shape; Greek words need a lexicon source and concordance.

## Dictionary batch 2 (2026-12-13): 20 Hebrew words (threads 6097-6116, map 122)

nasi shuv minchah olah chattat avon pesha nefesh ruach sheol darash nacham cherem ger goel paqad shalom mashal goral hevel. 35 of 3,101 done.

- **Verse lists now come from the Open Scriptures Hebrew Bible** (`lemma.py`, data: `morphhb/wlc/*.xml` downloaded to
  `~/.cache/micwyn_entries/oshb/`; CC BY 4.0, cited in each entry). Use it for every Hebrew word; no more spelling patterns.
  Homographs share a Strong's number with a letter: check `5387a` (chief) vs `5387b` (vapour), `1350a/b`, `2764a/b`, `5930a/b`.
- Builder: `ld.py` (`every`, `pub`); copy `head.py`, `common.py`, `dhead.py`, `vmap.py`, `lemma.py` into the batch folder.
- Calibrating against batch 1 found 3 missed verses (Genesis 32:10 in chesed; Ezekiel 16:47, 23:36 in toevah), now fixed.
- Link traps seen: the verb "lead" links to the metal; "earth" and "sun" in quotations link to astronomy; a heading
  holding "soul" or "Israel" gets a link. `dhead.nolink()` lists the quotation fixes; reword headings and "lead".
- The side panel is a short card: keep the first paragraph self-contained and the `## At a glance` table in every entry.

## Dictionary batch 3 (2026-12-15): 20 Hebrew words (threads 6531, 6537-6560, map 142)

mashiach nagid malakh shevet qeren karat shaal chazaq aman emunah tsalach kaphar shelamim bamah selah shaar ashrei berakhah chamas ratson. 55 of 3,138 done.
Builders: `tools/micwyn_entries/dictionary/b3_g1..g4_build.py` (copy `head/common/dhead/vmap/lemma/ld/sef.py` beside them; run without `-I` so `ld` imports).

- **Check every quotation before publishing**: `qcheck.py` asserts each quoted string before an `«mt:»` cite is inside that verse's MT wording.
  An advisor read found unsupported sentences the build did not catch ("oldest use", "commonest use", a claim a lexicon never made),
  so state only what the cited source says and say "also"/"often" rather than superlatives.
- **Sefaria's BDB is incomplete for some words**: kaphar (only the root note and the pitch verb), berakhah (only two place names; the
  blessing sense is in the entry for the verb `ברך`, cited through `cites={'bdb': ...}`) and ashrei (the entry is cut off). Source
  those from Klein and Jastrow and do not cite BDB for what it does not show.
- **Autolinks come at publish time**: publish one canary (chamas), `curl -sL https://micwyn.com/t/<id>/<slug>-hebrew-word` and list the `/t/` links.
  Quotations with earth, soul, iron, sun, silver, gold were linked to those topics; `dhead.nolink()` now covers them. Names (Moses, Israel,
  Jerusalem) and "anointed" are accepted. A non-quoted "earth" in an opening line also links: reword it.
- **English-word collisions** (checked against the English `words` table): aman, karat, chamas and shaal are other things in English
  (a surname, a gold measure, a plural, a tree) and get `at: "<name>-hebrew"`; berakhah, emunah, nagid, selah and mashiach are the same
  word and keep the plain address like chesed and nefesh.
- Two verses MT has not translated were never quoted (Isaiah 45:1, 2 Kings 20:5 and others); `verses.py` crashes on a missing chapter page, so run each chapter separately.

## Dictionary batch 4 (2026-12-16): 20 Hebrew words (threads 6742-6761)

tsava massa moed cherpah riv chayil anav qinah padah yare zakhar beliyaal matteh tzedaqah tsedeq kaved musar mitzvah almanah zevach. 75 of 3,138 done.
Builders: `tools/micwyn_entries/dictionary/b4_g1..g4_build.py` (same helpers as batch 3). `qcheck.py` now globs `b4_g*_build.py`; change the glob per batch.

- **An advisor read before publishing caught real errors again**: an Isaiah 31:4 paraphrase the verse did not say (the verse text is cut at about 420 characters by `vq.py`; read the whole verse with `verses.py`),
  a *tsedeq* verse filed under *tzedaqah* (Isaiah 45:8 "let the skies pour down righteousness" is *tsedeq* in BDB), singular verses filed under a plural heading, and a lexicon quotation that was not in the source text.
  Second checks worth keeping: every quoted string cited to «bdb»/«klein»/«jastrow» must be a substring of the gathered `w_<slug>.txt`; list every «mt:» cite that has no checked quotation.
- **New nolink phrases** (dhead.py): the meek/humble of the earth, from all the earth, burden of earth, one nation in the earth, redeem my soul, the heavens and the earth were finished, the sun of righteousness, with silver / with gold, keeps his soul.
  Canary was tsava; only names, "Bible" and the topics anointed, planet and thanksgiving linked, all accepted.
- **English-word collisions**: massa (a form of "master"), moed (the Mishnah order), musar (an obsolete musette player), yare (an old English adjective) and zakhar (a Russian given name) get `at: "<name>-hebrew"`; qinah (alternative form of kinnah) and mitzvah (the borrowed word, same meaning) keep the plain address.
- Where MT has no page for a book or verse (Job, Amos, Jeremiah 35, Numbers 1, Judges 4:2), the verse was never quoted.

## The word queue, first publish (2026-12-17): 46 words from `queue/` (threads 6814-6860)

The 43 words Q queued, plus darkemon, netinim and tirshata from Nehemiah 3, were published from the Mac and moved to `queue/done/`.
The thread ids are in `queue/done/published_2026-12-17.txt`. The Mac helpers are in `queue/mac/`: run `lexgather.py`, `lexcheck.py`
and the quote check, then `qbuild.py` to build the payloads and `pubq.sh <slugs>` to publish them. `pubq.sh` publishes each word once
and stops at the first error. The helpers have absolute paths to a worktree; point them at yours.

What the checks caught in queued files (tell the chapter builders):
- **Wording that is not the translation's, cited as `«mt:»`.** Two entries had a "How the versions read it" section that quoted
  other Bibles ("garments of glowing colors", "seeing vain things"); a lexicon gloss was quoted as the verse ("dreaming (?), lying
  down…"); a verse was paraphrased ("who sits secure, who says in her heart"). Quote the chapter page only.
- **Verses quoted and credited to a lexicon** («bdb», «by») with "(Isaiah 24:1)" in brackets. The wording was the translation's,
  so the cite is now `«mt:…»`.
- **Claims credited to BDB where Sefaria's word API has no BDB entry** (darkemon, tirshata). Sefaria's readable BDB page,
  `api/v3/texts/BDB,_<vocalized word>`, sometimes has the text; tirshata's did, darkemon's is only a headline. Cite only what the page shows.
- **Strong's numbers shared by two words** narrowed the verse list: chamutz 2556b, nabel 5034b, baqaq 1238b, tsavvar 6677a.
  Check `lemma.py` output for letters before building (`queue/mac/` has no automatic check for this).
- `verses.py` misses verses on older chapter pages (`id="v1"` and not `id="v1-1"`); `queue/mac/vv.py` reads both.
- OSHB places Psalm 70:2 (Hebrew) badly against Mechon Mamre; `qbuild.py` adds Psalm 70:1 by hand for ezrah.
- **English collisions** (`agorai-dict` `words`): demi, gome, nata and sagad get `at: "<name>-hebrew"`. The English page `nethinim`
  points to netinim (`WORD_POINTERS`).
- One 500 on create (nosheh); a D1 check showed nothing had been made, and the retry was clean.

## The word queue, second publish (2026-12-17): 23 words (threads 6880-6902)

yasad adrazda amir anash asparna dikhrona kelach marzeach metsiltayim mevin mutshav natsar nekochah nevalu nikayon parshegen rir rishyon shemets tohalah tsammim uq yeraqon.
Ids: `queue/done/published_2026-12-17b.txt`. Helpers: `queue/mac/` (`qbuild.py` now takes `KEYS` for words split over two Strong's numbers, marzeach 4797+4798, and `VERB` for a participle whose list is its verb, mevin under *bin*; `seg.py` checks every quotation before every `«mt:»` cite).
What the checks caught: five files had a "How the versions read it" section quoting other Bibles as `«mt:»` (removed); "Psalm" instead of "Psalms" in cites; verses quoted from chapters not yet translated (Jeremiah 16:5); BDB said to offer "totter" for uq, which the source does not show; "preserver of men" credited to Blueletter; quotes of lexicon glosses that were really our own wording.
`-hebrew` addresses: amir (the English name), rir (initialism), uq (University of Queensland). The advisor read caught marzeach's second Strong's number (4798) and the mevin list being the whole verb.

## The word queue, third publish (2026-12-18): 5 words (threads 6958-6962)

anakh chozeh kelub meshomem qayits (Amos 7-8 and Ezra 9). Ids: `queue/done/published_2026-12-18.txt`.
Q's quotes were again not the chapter wording: "How the versions read it" sections, "prophet" cited to the wrong verse, a Jeremiah verse MT has not translated, and Klein/BDB glosses that did not match the gathered text (Klein's "summer fruit" is a separate line from "summer"). Fixes as before. `meshomem` needed `VERB` in `qbuild.py` because its Strong's list is the whole verb *shamem* (80 verses).

## Dictionary batch 5a (2026-12-17): 10 Hebrew words (threads 6912-6921)

amal batach shochad shofar gillulim mizbeach qadash qahal baar chelek. 154 of 3,138 done.
Builders: `tools/micwyn_entries/dictionary/b5_g1_build.py`, `b5_g2_build.py` (same helpers). `qcheck.py` globs `b5_g*_build.py`. `seg.py` checks every quote before every «mt:» cite is in that verse.
Planned but not written: nasa rachamim asham yashar shachar gevul sela terumah olam kanaf (batch 5b). Panim (1,889 verses) is skipped for now.

- **Checks that were vacuous**: the `.md` output has no « » marks, so check lexicon quotes against the builder source, not the `.md`.
  A quote in a lexicon-only sentence must be a substring of `w_<slug>.txt`. Two failed (mizbeach "a place where to sacrifice", chelek "I am your portion", which is MT wording).
- **A heading can autolink**: "Toil under the sun" linked the word *sun* to the Micwyn topic; the heading was renamed. Check headings as well as prose.
- **English collisions**: amal (a given name) and baar (a surname) get `at: "<name>-hebrew"`; shofar, qahal and mizbeach already have English entries with the same meaning.
- Neighbouring homographs sit in the gathered source files (yashar has BDB *shur*, shachar has Jastrow "to be black"): quote only the entry whose headword matches.

## Dictionary batch 5b (2026-12-18): 8 Hebrew words (threads 6966-6973)

yashar rachamim asham shachar gevul sela terumah olam. 167 of 3,138 done (154 + queue round 3's 5 + these 8).
Builders: `dictionary/b5_g3_build.py`, `b5_g4_build.py`. Not written yet: nasa (609 verses), kanaf (85). `-hebrew` addresses: asham (a Jamaican dessert), olam (a form of ollamh), sela (plural of selo).
Checks, run in this order from the scratch folder: `qcheck.py` (quote before each «mt:» cite), `seg.py` (every quote in the segment), `lq3.py` (quotes cited only to a lexicon must be in `w_<slug>.txt`; it splits on cite clusters, which the 5a check `lq.py` did not, so it skipped most paragraphs), `cl.py` (every «mt:» cite must be a verse in the word's own list).
What the advisor read caught with the new checks: a verse quoted for a different Hebrew word (Psalm 78:15 is *tsur*, 78:16 is *sela*; Deuteronomy 32:8 and Psalm 74:17 are *gevulot*, a different noun); "from of old" / "the eternal God" in Micah 5:2 and Deuteronomy 33:27 are *qedem*; "uprightness" in Isaiah 26:7 is not *yashar* ("Upright One" is).
Batch 5a was re-checked with these: baar's *brutish* section quotes verses of the second verb on purpose; shofar linked "moon" to the topic (Psalm 81:3), fixed with a nolink and `publish.py edit 6915`.

## Unmapped-subjects batch (2026-12-22): Ezra–Nehemiah, Isaiah 10, Assyria–Arabia, Amos, Job (threads 7367–7465)

Michael asked for Micwyn entries for the ~60 MT encyclopedia subjects that had no Micwyn thread, written to the full encyclopedic standard, then the MT stub pages redirected. Builders: `examples/{ezra,gates,nebo,moab,march,sargon,memphis,arabia,bel,heph,ophel,persian,places,nethinim,hp,hak,levites,shec,is8,karn,amz,eli,horse}_build.py`; ISBE fetcher `isbe.py` (`isbe.py L/slug`, writes `isbe_L_slug.txt`; check the letter index page for the real slug, e.g. `shethar-bozenai-shethar-boznai`, `joshua-(3)`, `zechariah-(1)`).
Threads: 7367 Ezra; 7369-7376 eight Nehemiah gates; 7382 Nebo; 7387 Moab towns; 7390 Isaiah 10 march; 7391 Calno/Carchemish/Arpad; 7400 Sargon/Merodach-baladan; 7401 Memphis/Hanes; 7402 Dumah/Dedan/Tema; 7405 Bel/Nebo gods; 7407 Hephzibah; 7409 Ophel; 7450 Persian officials; 7451 Ecbatana/Ahava/Casiphia; 7453 Nethinim; 7454 Jeshua and Eliashib; 7456 Hakkoz/Meremoth; 7457 Sherebiah/Kadmiel/Henadad; 7458 Shecaniah; 7459 Isaiah 8 tablet; 7462 Karnaim; 7463 Amaziah; 7465 Elihu. Horse Gate (5885, an older thin entry) was deepened in place with `publish.py edit`. Maps: agorai PRs #2722, #2742, and the Karnaim/Amaziah/Elihu one.
Traps met:
- **Never link a thread that does not exist yet.** Guessed ids were wrong twice (4614 is Kedesh; Esther is 5294); run `ttl.sh <id>` on every id before linking, and add links to later entries by `publish.py edit`.
- **Commons search is flaky and a caption edit re-runs it.** The same query returns 0 usable candidates, then 6. Retry in a loop until `"placed":true`; a more specific caption sometimes drops the image, so fall back to a generic one. Always download and look at the placed image (the page also shows card thumbnails from linked entries; find the article image by its `alt`, which is the caption) and make the caption fit what is on screen.
- **`land.sh` finds PRs by branch name**: a reused branch says "already merged". Use a fresh branch per land. Do not background it inside `( ... ) &` within a background Bash task. A commit chained after a `grep` on the test output silently never ran when the grep printed nothing: run the commit as its own step and check `git log`.
- **MT verses reported MISSING by `en.py` are untranslated**: never quote them (Job 1:1, 31:40, 34:37, 37:24; 1 Samuel 1:1; 2 Chronicles 1-2 often). Where the MT chapter page has the verse (Jeremiah 31:40), quote from the page and cite the page.
- ISBE and MT disagree in places (Nethinim 392, Sherebiah priest or Levite, Shecaniah son of Arah or Arab, Casiphia's location, Ram in Job 32:2): the entries carry a "Where the sources disagree" section.
