# French notes: hand-over, 2026-12-31

Read `FRENCH.md` first. This file adds what a new session needs to carry on the translator's notes.

## Where it stands

- Every Bible book has its French verses.
- New Testament notes are live from Matthew through **Hebrews 13** (last PR #2488). Hebrews is complete.
- **Next: James 1.** Then James to Revelation (43 chapters: James 5, 1 Peter 5, 2 Peter 3, 1 John 5, 2 John, 3 John, Jude, Revelation 22).
- Old Testament: notes exist to Genesis 19. Genesis 20-23 are drafted in `source/fr-drafts/` (also on branch `french-ot`; fix the doubled comma in Genesis 20:14 when adding them).
- Division of work (Central Command, 2026-12-31): Q has Genesis 20 through Job 42. The new dev-box session has the rest of the New Testament, then Psalms 1 through Malachi 4, in order.

## Method per chapter

Two chapters make one branch and one PR. Check each batch live.

1. `python3 tools/fr_note_en.py james-1.html` (English note ids and text), `python3 tools/fr_dump.py james JAS 1` (our French beside the shelf).
2. Compare the French verses with the English and Spanish pages (`james-1.es.html`). See "Verse wording" below.
3. Check every cross-reference you quote with `python3 tools/fr_verse.py genesis-22:17 ...`. Quote **our** French, not a translation of the English quotation. This was the most frequent error.
4. Write the notes file: one `<div class="note" id="...">` per English note id, then `<div class="info-block">` (words kept; echoes paid; echoes planted; next chapter). Replace the English shelf readings (KJV, NWT and so on) with French ones in `[[LSG 4|...]]`, `[[DBY 4|...]]`, `[[TMN95 4|...]]` marks. No brackets at the edges of a quoted span. TMN 1995 verse 1 entries on the shelf begin with the chapter heading; do not quote that part.
5. `python3 tools/fr_chapter.py notes james-1 notes.html`, then `python3 tools/fr_note_len.py james-1` and `python3 tools/fr_anchors.py source/fr/james-1.html`.
6. `python3 build.py && python3 build_fr.py && python3 tools/check_fr.py ~/projects/misterlibrarian/source/shelf/fr/fr_shelf.json` must end `ALL OK 0`. The check needs the shelf path as its argument.
7. After a full build, `git checkout atlas.html atlas/kedemoth.html joshua-21.html sitemap.xml` (rebuild noise; keep `atlas.html` if you changed a chapter teaser in `build.py`). Commit, merge `origin/main`, PR, merge, wait about five minutes, curl the `.fr.html` page with a random query string and count `class="note"`.

## Rules

- Divine name "Jéhovah". Reword a verse that is identical only to TMN 1995 or 2018 (identity that a public-domain Bible shares is fine).
- Notes at 90% or more of the English length, never under 85%.
- No remarks on live pages about our checking or about who made the translation.
- Suspected English errors go in `research/english_slips.md`.
- Fix plain slips in our notes as you meet them (typos, wrong "next chapter" pointers, miscounts, leftover writer's notes) and log them (Central Command's standing call).
- No paid API for translating. Report to Central Command only at milestones, sooner only if something breaks or a question needs Michael.

## Verse wording

Verse wording stays as it is, except plain slips. Central Command's rule of 2026-12-31: where the French has smoothed over something our English **and** Spanish both keep (usually an echo: one Greek word rendered two ways), match them, log it in the "French verse wording to decide" table of `research/english_slips.md`, and list the changes at the next milestone. Send Central Command only the cases where English and Spanish disagree or the meaning is in doubt.

Changed today in Hebrews (all logged there): 6:14; 7:7, 14, 20-21, 28; 8:8-9; 9:15; 10:35; 11:10, 35; 12:15; 13:14.

Changed earlier in the French sessions: 1 Corinthians 13:13; 2 Corinthians 5:10 and 13:1; Galatians 3:15; Ephesians 6:20; 1 Thessalonians 2:14, 4:4, 4:14.

Words that carry across chapters: `parrēsia` "hardiesse", `misthapodosia` "rétribution", `menō` "demeurer", `horkōmosia` "serment solennel" (distinct from `horkos` "serment"), "rendre complet" for `teleioō`.

## Helper scripts

`tools/fr_note_en.py`, `fr_dump.py`, `fr_verse.py`, `fr_note_len.py`, `fr_anchors.py` (each says how to run it at the top). `fr_dump.py` and the check read the shelf from `~/projects/misterlibrarian/source/shelf/fr/`.

## Needed and not in git

- `source/shelf/fr/fr_shelf.json` (the private French Bible texts; `tools/fr_shelf_add.py JAS 1 2` adds chapters).
- The downloaded New World Translation editions `source/shelf/fr/dl/b/bi12_F.epub` (1995) and `source/shelf/fr/dl/a/nwt_F.epub` (2018). Without them TMN quotations cannot be added or checked for new chapters.
- `source/shelf/fr/mkshelf.py`, if the shelf ever has to be rebuilt.

None of these may be committed.

## Also around

- A German edition is being built on branch `german-edition`; it changes the language menus on every edition, so expect merges.
- Another session works on the Isaiah 41-66 scroll view (`manuscript.js`, `manuscript/*.json`, Isaiah pages); leave those files to it.
- Local branch `slips-small` on the Mac holds one unpushed, unchecked WIP commit of note-slip fixes (Genesis 21-22 notes, Ezekiel 34 and 36 quotation marks, Acts date-line remarks, English and Spanish). It is marked "do not merge".
