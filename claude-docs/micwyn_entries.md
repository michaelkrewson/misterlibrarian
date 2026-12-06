# Encyclopedia and dictionary entries live on Micwyn (decided 2026-12-06)

**Michael's decision:** one encyclopedia entry and one dictionary entry per subject, written ONCE on Micwyn, "very exhaustive", and shown on
mistertranslation.com in a panel that slides in from the right. Mister Translation's own short entries (`ency/<slug>.html`,
`dict/<slug>.html`) stay as the fallback inside that panel. Pilot: 10 encyclopedia + 10 dictionary entries, then rolled out to every English
chapter page the same day. Read this whole file before writing or editing a Micwyn entry.

## What a new chapter gets without any work, and what it does not

- **Automatic:** `build.py` adds `ref-panel.js` to every English chapter page (`_refpanel_tag`). A click on an Encyclopedia or Dictionary
  link opens the panel. If the subject has a Micwyn entry the panel shows it; if not (HTTP 404 from Micwyn, or Micwyn down) it shows the
  site's own short entry. `tools/check_ref_panel.py` (run by `build.py` and by `.github/workflows/ref-panel-guard.yml`) fails if
  `ref-panel.js` loses its tracking/Discuss code or a chapter page loses the tag. A stale-branch merge reverted `ref-panel.js` twice in one day; **after landing,
  `git show origin/main:ref-panel.js | wc -c` must be 13,900+ bytes.**
- **NOT automatic:** writing the Micwyn entry for a subject the new chapter introduces. The chapter checklist still creates the short entry
  (that is the fallback and stays). To also give a subject a full Micwyn entry, follow the steps below. Only subjects with a Micwyn entry
  and a mapping show the full text; every other subject shows the short one, which is fine.
- Spanish pages do not load the panel yet. English only.

## Which subjects get a full entry

Do not write one for every name. Write one when the chapter you are shipping makes the subject central (a person, place or Hebrew word
that readers will click), and when you can source every claim. The 20 done so far: Aaron, Joshua, Eleazar, Phinehas, Isaac, Jacob,
Abraham, Balaam, Joseph, Moses; brit, torah, emet, tamim, qadosh, qanna, ed, chok, sefer, yam-suf. Check
`functions/_lib/mt_entries.js` in the agorai repo for the current list before starting.

## The steps (one entry)

1. **Check it does not exist.** Search Micwyn for the title and the agorai `mt_entries.js` map. For a Hebrew word, check by Hebrew
   consonants, not only slug (Mister Translation's own dictionary has had duplicates under different spellings).
2. **Open every source and read it** (rule from Michael, no exceptions: every source opened, every claim sourced, nothing written from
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
6. **Pictures** (up to 3): `pictures=[{"search": "<Wikimedia Commons query>", "caption": "<one plain sentence describing the picture>"}]`,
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

## Tracking (GoatCounter on mistertranslation)

`ref-panel.js` sends events at `refpanel/<event>/<kind>/<slug>`: `open`, `shown-micwyn`, `shown-own`, `end` (scrolled to the bottom),
`to-micwyn-top`, `to-micwyn-end`, `to-micwyn-foot`, `short-entry`. A re-check of the numbers was planned for about 2026-12-27: opens vs
`end` vs click-throughs, to decide whether a truncated entry with a "continue on Micwyn" button would do better than the full panel.

## Known loose ends (2026-12-06)

- Moses is titled plainly "Moses" (titles are immutable). Some entries have no pictures. Brit has no pronunciation line.
- No comment count on the Discuss button (would need a change to `ref-entry` in agorai, and the answer is cached a day).
- The tools here read `~/.cache/micwyn_entries/`; nothing is written into the repo except what you commit.
