# Ten-word dictionary trial: what was carried over

The ten old English pages `dict/<word>.html` now redirect to Micwyn entries. On 2026-12-24 each entry was given the old page's **whole dictionary text** under "How Mister Translation translates it".
The old pages are recoverable at commit `8d67eaeb64`; the text also stays in `library_data.DICTIONARY`.

## Not carried over (all ten)

- The line "→ first discussed at <chapter>": navigation. The chapter is linked in the text or in the entry's verse list.
- The "(now on these pages)" / "(already on these pages)" asides: they only make sense on Mister Translation.
- The hidden `data-heb` search strings behind the counts: markup, not reading text.

No sentence of dictionary text was dropped.

## Checks made before carrying it

- Verse counts: re-run against the archived Hebrew (`tools/count_check.py` and a full-text search); all matched.
- Wording attributed to other Bibles: fetched and compared (NWT, ASV, KJV, ESV, NIV, Douay, TLB, RVR1960, TNM). Claims about the Septuagint (ekklēsia, nomos, holokauston, Hades, Rahlfs at 2 Samuel 15:20), the Latin, and Radak were not fetched; they are carried as the old pages state them.

## Wording changed, per word

### nazir (https://micwyn.com/t/7466)

- old: `it is here a LIFELONG dedication` → new: `in Samuel’s case it is a lifelong dedication`
- old: `(the exact same four-word phrase, the only two verses in the Hebrew Bible that carry it)` → new: `(the same phrase, in the only two verses of the Hebrew Bible that carry it)`
- old: `this entry's own technical law` → new: `the technical law of Numbers 6`
- old: `like Samson's and John the Baptist's` → new: `like Samson's and, as often read, John the Baptist's`
- old: `(the sign Hannah pledges for Samuel, 1:11,` → new: `(the sign Hannah pledges for Samuel, 1 Samuel 1:11,`
- Why: the phrase shared by Genesis 49:26 and Deuteronomy 33:16 is five Hebrew words, not four; Luke 1:15 does not call John a Nazirite, so that is now marked as a reading.

### olah (https://micwyn.com/t/6100)

- old: `a verb the shelf reads` → new: `a verb that versions read`

### qahal (https://micwyn.com/t/6919)

- old: `this translation’s fixed` → new: `Mister Translation’s fixed`
- old: `stands three times in this book` → new: `stands three times in Deuteronomy`
- old: `the shelf levels the two in places, and this translation does not` → new: `other versions level the two in places, and Mister Translation does not`
- old: `CALLED` → new: `*called*`
- old: `an *edah* is` → new: `an [*edah*](https://micwyn.com/t/7297) is`

### torah (https://micwyn.com/t/4167)

- old: `TORAH plain` → new: `torah plain`
- old: `TORAH is what` → new: `torah is what`
- old: `NOMOS` → new: `*nomos*`
- old: `BE'ER` → new: `*be’er*`
- old: `SEFER HA-TORAH` → new: `*sefer ha-torah*`
- old: `YARAH` → new: `*yarah*`
- old: `MOREH` → new: `*moreh*`

### ruach (https://micwyn.com/t/6105)

- old: `one RUACH for all of them` → new: `one ruach for all of them`
- old: `the shelf prints` → new: `other versions print`
- old: `(the shelf also has` → new: `(other versions also have`
- old: `a clause the shelf reads four ways` → new: `a clause that versions read four ways`

### shalom (https://micwyn.com/t/6113)

- old: `the sharpest case in the library` → new: `the sharpest case`
- old: `SHALOM` → new: `shalom`
- old: `ITS shalom` → new: `its shalom`

### sheol (https://micwyn.com/t/6106)

- old: `appearing here for the FIRST time in the Bible, in` → new: `appearing for the first time in the Bible in`
- old: `'the grave' here,` → new: `'the grave' at Genesis 37:35,`
- old: `'into hell' right here` → new: `'into hell' at Genesis 37:35`
- old: `this translation follows them` → new: `Mister Translation follows them`

### qadosh (https://micwyn.com/t/4170)

No wording changes.

### nefesh (https://micwyn.com/t/6104)

- old: `my LIFE back` → new: `my *life* back`
- old: `This translation renders` → new: `Mister Translation renders`
- old: `alone on that shelf,` → new: `alone among the versions compared,`
- old: `The two shelves split on it` → new: `The two editions split on it`
- old: `the page prints ‘life’` → new: `Mister Translation prints ‘life’`
- old: `the shelf has ‘at their pleasure’` → new: `other versions have ‘at their pleasure’`

### chesed (https://micwyn.com/t/6065)

- old: `first here on Lot’s lips` → new: `first on Lot’s lips`
- old: `first here on Lot's lips` → new: `first on Lot's lips`
- old: `this translation does not choose` → new: `Mister Translation does not choose`
- old: `'a wicked thing' here;` → new: `'a wicked thing' at Leviticus 20:17;`

## The batches (2026-12-24, after the trial)

Michael approved redirecting each remaining old English page once its text was confirmed live. 1,245 pages redirect in all, the ten included.
PRs #1765, #1769, #1773, one small follow-up, and #1776. Each redirect commit names its undo base.

Each entry carries the old page's whole dictionary text. Light edits applied to all of them:

- "(now / already / both on these pages)" asides removed.
- Other "these pages" → "Mister Translation" / "Mister Translation's pages"; "this translation" → "Mister Translation"; "this entry" → "this note".
- "the shelf" is kept, and defined once per entry: "(the Bibles Mister Translation compares)".
- Where one entry covers two spellings of a word, each old page's text stands under its own subheading.
- The source footnote that pointed at the old page now points at the chapter notes.

No claim was changed. Corpus counts were re-run by `tools/count_check.py`; eight it flagged (davaq, barzel, otsar, nechoshet, makkah, nezem, chippazon, anakh) were recounted as whole words with prefixes and are correct.
Wording attributed to other Bibles was fetched and compared for the trial ten only; in the batches it is carried as the old pages state it.

Not redirected: `chemah` (curds) and `saphah` (sweep away) were linked to entries for different words.

## Hebrew finished (2026-12-24)

- Every Hebrew dictionary page except `panim` now 301s to Micwyn. `panim` stays: its entry is too long to take the old text.
- Existing entries that lacked the old text had it added under subheadings (PR #1796). Words that only share spelling with an entry got their own, including `chemah` (curds) and `saphah` (sweep away), now redirected (PR #1798).
- The count checker passes on the homograph pages' text.
- Word links for the Micwyn panel landed in agorai. Two underscore slugs (`rav_lakhem`, `yad_ramah`) cannot be linked by the panel.
- Greek pages are handled by the Greek migration session.
- Review after the fact: `naval` (the fool) had been joined to the verb nabel (to wither); it now has its own entry (PR #1802) and the text was removed from the other. Generated verse lists built on the wrong lemma were rebuilt (chadash, pisseach, shakal) or removed (10 entries). The word pages could not be viewed from a script (bot check).

## Spanish copies of the Hebrew entries (finished 2026-12-25)

All 1,745 entries have live Spanish text on Micwyn, and all 1,748 old Hebrew dict/<slug>.es.html pages redirect to them
(the other 71 Hebrew slugs never had a Spanish page).
Tools: ~/.cache/micwyn_entries/heb_es/ (auto2.py builds; p4.py with tr4/ built the last 87; bulk.mjs uploads;
redirect_es.py redirects; vq1.py checks quotations against the Spanish verse text).
Quotations with no verse link or footnote were then checked (2026-12-25): 170 got the chapter text's wording and a link;
the rest are listed in research/spanish_quotes_unlinked.md. Seven more open entries under the hebrew-word tag, which no
dictionary page points to, got Spanish the same day.

Noticed on the way, not changed:
- Spanish Genesis 50:10 prints "era de Aten" where the place is Atad (Atad entry, /t/8790).
- English entry /t/7532 (Shem) links 2 Chronicles 1:18, which the chapter page does not have (it is 2:1); Spanish copy says 2:1.
- English entry /t/6549 (Aman) cites dict/aman.html, which now redirects to the phrase entry /t/9737; Spanish copy drops the line.
