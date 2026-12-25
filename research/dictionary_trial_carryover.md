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

## Spanish copies of the Hebrew entries (2026-12-24)

1,658 entries have live Spanish text on Micwyn, and 1,721 old dict/<slug>.es.html pages redirect to them.
Tools: ~/.cache/micwyn_entries/heb_es/ (auto2.py builds, bulk.mjs uploads, redirect_es.py redirects).
In the longer entries, quotations with no verse link or footnote are our own Spanish, not checked against the MT verse.

Left without Spanish (87 entries; their old Spanish pages stay up):

| Entry | Link | Why |
|---|---|---|
| Brit (Hebrew word) | https://micwyn.com/t/4153 | a quotation could not be matched |
| Mishpat (Hebrew word) | https://micwyn.com/t/6067 | a quotation could not be matched |
| Nacham (Hebrew word) | https://micwyn.com/t/6108 | a word on it has no Spanish Mister Translation dictionary text |
| Aman (Hebrew word) | https://micwyn.com/t/6549 | leftover markup in the Spanish dictionary text |
| Zakhar (Hebrew word) | https://micwyn.com/t/6752 | a word on it has no Spanish Mister Translation dictionary text |
| Chelek (Hebrew word) | https://micwyn.com/t/6921 | leftover markup in the Spanish dictionary text |
| Asham (Hebrew word) | https://micwyn.com/t/6968 | a word on it has no Spanish Mister Translation dictionary text |
| Sela (Hebrew word) | https://micwyn.com/t/6971 | a quotation could not be matched |
| Saq (Hebrew word) | https://micwyn.com/t/7337 | a quotation could not be matched |
| Nazir (Hebrew word) | https://micwyn.com/t/7466 | quotes the same verse twice |
| Arav (Hebrew word) | https://micwyn.com/t/7473 | quotes the same verse twice |
| Moqesh (Hebrew word) | https://micwyn.com/t/7488 | a word on it has no Spanish Mister Translation dictionary text |
| Shem (Hebrew word) | https://micwyn.com/t/7532 | a verse link has no target |
| Kofer (Hebrew word) | https://micwyn.com/t/7588 | a word on it has no Spanish Mister Translation dictionary text |
| Chidah (Hebrew word) | https://micwyn.com/t/7887 | quotes the same verse twice |
| Qedeshah (Hebrew word) | https://micwyn.com/t/8433 | quotes the same verse twice |
| Daqar (Hebrew word) | https://micwyn.com/t/8677 | quotes the same verse twice |
| Akhbar (Hebrew word) | https://micwyn.com/t/8705 | a quotation could not be matched |
| Kemarim (Hebrew word) | https://micwyn.com/t/8771 | a word on it has no Spanish Mister Translation dictionary text |
| Atad (Hebrew word) | https://micwyn.com/t/8790 | a word on it has no Spanish Mister Translation dictionary text |
| Michyah (Hebrew word) | https://micwyn.com/t/8793 | a word on it has no Spanish Mister Translation dictionary text |
| Devash (Hebrew word) | https://micwyn.com/t/8836 | quotes the same verse twice |
| Shifchah (Hebrew word) | https://micwyn.com/t/8870 | a word on it has no Spanish Mister Translation dictionary text |
| Seor (Hebrew word) | https://micwyn.com/t/8879 | a word on it has no Spanish Mister Translation dictionary text |
| Pitron (Hebrew word) | https://micwyn.com/t/8930 | a word on it has no Spanish Mister Translation dictionary text |
| Gofrit (Hebrew word) | https://micwyn.com/t/8932 | a word on it has no Spanish Mister Translation dictionary text |
| Qeshet (Hebrew word) | https://micwyn.com/t/8968 | a word on it has no Spanish Mister Translation dictionary text |
| Radam (Hebrew word) | https://micwyn.com/t/8971 | a word on it has no Spanish Mister Translation dictionary text |
| Motz (Hebrew word) | https://micwyn.com/t/9028 | a word on it has no Spanish Mister Translation dictionary text |
| Yarekh (Hebrew word) | https://micwyn.com/t/9039 | a word on it has no Spanish Mister Translation dictionary text |
| Teven (Hebrew word) | https://micwyn.com/t/9071 | a word on it has no Spanish Mister Translation dictionary text |
| Makhov (Hebrew word) | https://micwyn.com/t/9075 | a word on it has no Spanish Mister Translation dictionary text |
| Aqad (Hebrew word) | https://micwyn.com/t/9077 | a word on it has no Spanish Mister Translation dictionary text |
| Chesron (Hebrew word) | https://micwyn.com/t/9117 | a word on it has no Spanish Mister Translation dictionary text |
| Merkavah (Hebrew word) | https://micwyn.com/t/9139 | a word on it has no Spanish Mister Translation dictionary text |
| Chemlah (Hebrew word) | https://micwyn.com/t/9150 | a word on it has no Spanish Mister Translation dictionary text |
| Ednah (Hebrew word) | https://micwyn.com/t/9151 | a word on it has no Spanish Mister Translation dictionary text |
| Metsar (Hebrew word) | https://micwyn.com/t/9168 | a word on it has no Spanish Mister Translation dictionary text |
| Tseaqah (Hebrew word) | https://micwyn.com/t/9188 | a word on it has no Spanish Mister Translation dictionary text |
| Anokhi (Hebrew word) | https://micwyn.com/t/9215 | a word on it has no Spanish Mister Translation dictionary text |
| Miqneh (Hebrew word) | https://micwyn.com/t/9225 | a word on it has no Spanish Mister Translation dictionary text |
| Ariri (Hebrew word) | https://micwyn.com/t/9231 | a word on it has no Spanish Mister Translation dictionary text |
| Sivlot (Hebrew word) | https://micwyn.com/t/9236 | a word on it has no Spanish Mister Translation dictionary text |
| Chashmal (Hebrew word) | https://micwyn.com/t/9258 | a word on it has no Spanish Mister Translation dictionary text |
| Avrekh (Hebrew word) | https://micwyn.com/t/9270 | a word on it has no Spanish Mister Translation dictionary text |
| Safun (Hebrew word) | https://micwyn.com/t/9275 | a word on it has no Spanish Mister Translation dictionary text |
| Sokhenet (Hebrew word) | https://micwyn.com/t/9285 | a word on it has no Spanish Mister Translation dictionary text |
| Charev (Hebrew word) | https://micwyn.com/t/9295 | a word on it has no Spanish Mister Translation dictionary text |
| Yemim (Hebrew word) | https://micwyn.com/t/9346 | a word on it has no Spanish Mister Translation dictionary text |
| Nerd (Hebrew word) | https://micwyn.com/t/9348 | a word on it has no Spanish Mister Translation dictionary text |
| Mashqeh (Hebrew word) | https://micwyn.com/t/9361 | a word on it has no Spanish Mister Translation dictionary text |
| Peshar (Hebrew word) | https://micwyn.com/t/9368 | a word on it has no Spanish Mister Translation dictionary text |
| Kinnim (Hebrew word) | https://micwyn.com/t/9502 | a word on it has no Spanish Mister Translation dictionary text |
| Malkhu (Hebrew word) | https://micwyn.com/t/9506 | a word on it has no Spanish Mister Translation dictionary text |
| Mara (Hebrew word) | https://micwyn.com/t/9508 | a word on it has no Spanish Mister Translation dictionary text |
| Shiloh (Hebrew word) | https://micwyn.com/t/9603 | a word on it has no Spanish Mister Translation dictionary text |
| Kittim (Hebrew word) | https://micwyn.com/t/9604 | a word on it has no Spanish Mister Translation dictionary text |
| Choshech (Hebrew word) | https://micwyn.com/t/9606 | a word on it has no Spanish Mister Translation dictionary text |
| Gazam (Hebrew word) | https://micwyn.com/t/9610 | a word on it has no Spanish Mister Translation dictionary text |
| Yarad (Hebrew word) | https://micwyn.com/t/9611 | a word on it has no Spanish Mister Translation dictionary text |
| Atar crown (Hebrew word) | https://micwyn.com/t/9633 | footnote used only in the Corrections section |
| Chevel middah (Hebrew phrase) | https://micwyn.com/t/9725 | footnote used only in the Corrections section |
| Tohu vavohu (Hebrew phrase) | https://micwyn.com/t/9734 | a word on it has no Spanish Mister Translation dictionary text |
| Yom (Hebrew word) | https://micwyn.com/t/9736 | a word on it has no Spanish Mister Translation dictionary text |
| El bethel (Hebrew phrase) | https://micwyn.com/t/9742 | a word on it has no Spanish Mister Translation dictionary text |
| Ketonet passim (Hebrew phrase) | https://micwyn.com/t/9743 | a word on it has no Spanish Mister Translation dictionary text |
| Devarim (Hebrew word) | https://micwyn.com/t/9747 | a word on it has no Spanish Mister Translation dictionary text |
| Megurim (Hebrew word) | https://micwyn.com/t/9748 | a word on it has no Spanish Mister Translation dictionary text |
| El roi (Hebrew phrase) | https://micwyn.com/t/9751 | a word on it has no Spanish Mister Translation dictionary text |
| Shalshelet (Hebrew word) | https://micwyn.com/t/9752 | a word on it has no Spanish Mister Translation dictionary text |
| Tsvi (Hebrew phrase) | https://micwyn.com/t/9753 | a word on it has no Spanish Mister Translation dictionary text |
| Maskilim (Hebrew word) | https://micwyn.com/t/9755 | a word on it has no Spanish Mister Translation dictionary text |
| Gid hanasheh (Hebrew phrase) | https://micwyn.com/t/9766 | a word on it has no Spanish Mister Translation dictionary text |
| Yhwh yireh (Hebrew phrase) | https://micwyn.com/t/9771 | a word on it has no Spanish Mister Translation dictionary text |
| El olam (Hebrew phrase) | https://micwyn.com/t/9772 | a word on it has no Spanish Mister Translation dictionary text |
| Sheva (Hebrew phrase) | https://micwyn.com/t/9773 | a word on it has no Spanish Mister Translation dictionary text |
| Magor missaviv (Hebrew phrase) | https://micwyn.com/t/9774 | a word on it has no Spanish Mister Translation dictionary text |
| Nogesim (Hebrew phrase) | https://micwyn.com/t/9779 | a word on it has no Spanish Mister Translation dictionary text |
| Hifla (Hebrew word) | https://micwyn.com/t/9782 | a word on it has no Spanish Mister Translation dictionary text |
| Erev rav (Hebrew phrase) | https://micwyn.com/t/9783 | a word on it has no Spanish Mister Translation dictionary text |
| Shimmurim (Hebrew phrase) | https://micwyn.com/t/9784 | a word on it has no Spanish Mister Translation dictionary text |
| Ammud anan (Hebrew phrase) | https://micwyn.com/t/9785 | a word on it has no Spanish Mister Translation dictionary text |
| Tiqqun soferim (Hebrew phrase) | https://micwyn.com/t/9787 | a word on it has no Spanish Mister Translation dictionary text |
| Tachat hashemesh (Hebrew phrase) | https://micwyn.com/t/9788 | a word on it has no Spanish Mister Translation dictionary text |
| Sikkel, crossing the hands (Hebrew word) | https://micwyn.com/t/10406 | a word on it has no Spanish Mister Translation dictionary text |
| Arov, the swarm (Hebrew word) | https://micwyn.com/t/10419 | a word on it has no Spanish Mister Translation dictionary text |
| Alah, to go up (Hebrew word) | https://micwyn.com/t/10423 | a word on it has no Spanish Mister Translation dictionary text |
