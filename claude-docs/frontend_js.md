# Front-end JS — reader-notes.js / share.js / audio-reader.js and the verse cards

> Relocated verbatim from `CLAUDE.md` on 2026-09-25 to keep that file small (it is loaded into every session). Nothing here was reworded; `CLAUDE.md` keeps a short pointer with the current must-know rules. Add new dated history and incident notes for this surface HERE, not in `CLAUDE.md`.


## Front-end JS — the Spanish edition is a page, not a locale flag

`reader-notes.js`, `share.js` and `audio-reader.js` run on **both** editions off one file,
so anything they render or read has to branch. Two things must; one must not.

- **Language** is `(document.documentElement.lang || "").toLowerCase().indexOf("es") === 0`
  — that single line is the whole detection, identical in `share.js` and `reader-notes.js`.
  Don't sniff the `.es` filename for it (the stem gets stripped for URL-building and would
  lie), and don't leave a reader-visible string outside the string table.
- **The verse line** is `.eng` on the English page and **`.esp` on the Spanish one**. This
  is the trap: a selector written as `.eng` alone still *works* — no error, no blank page —
  it just silently reads nothing on every Spanish chapter. `reader-notes.js` shipped that
  way, so on the whole Spanish site "Copiar el versículo" copied a reference with no verse
  attached and "Compartir como imagen" produced a card with a reference, a divider, and
  empty space where the verse belongs. Both `reader-notes.js` and `audio-reader.js` were
  fixed on 2026-08-19 — the latter pre-emptively, since Spanish pages still ship no Listen
  button, so that adding the button is the only step left rather than the day it is added
  being the day this is found broken. ⚠ Whatever reads a verse must also strip the widget
  chrome reader-notes.js appends *inside* that same line (`.v-tools`, `.v-note`,
  `.v-editor`, `.notelink`, `.xrefs`, `.vclip`) — audio-reader stripped only `.notelink`
  and was therefore reading the "⋯" button glyph aloud after every verse, and would have
  read a reader's own saved note out loud.
- **What must NOT branch:** storage keys, the `/v/` stub URLs, download filenames. Those
  name a *verse*, not a page, so they are language-neutral — `baseStem()` strips `.es`
  precisely so the two editions can never disagree about which verse is which. ⚠ An earlier
  version of this section claimed the localStorage keys were already neutral. They were
  not: until 2026-08-19 the key was `location.pathname`, so one verse held two separate
  notebooks and the 🌐 toggle looked like it had wiped the reader's margin. `KEY_PATH` now
  drops the `.es`, and a one-time migration folds the legacy rows in — **losslessly**: where
  both editions held a note the newer leads and the older is kept beneath it rather than
  dropped. `PATH` itself is still the right thing for the chapter share URL, which must link
  to the edition actually being read; only the *keys* are neutral.

**Each edition has its OWN `/v/` share stub** (`numbers-14-1.html` /
`numbers-14-1.es.html`, fixed 2026-08-19). The STEM stays neutral so the pair sits
together, but the stub is not: it carries that edition's verse in its Open Graph card,
its own `lang`/`og:locale`/site name, and redirects to that edition's chapter. Before
this there was one neutral stub, so a Spanish reader sharing Números 14:1 handed the
recipient the ENGLISH verse and dropped them on the English page — the most public place
the site switched languages on its own readers, since a share link is what a Spanish
reader sends to other Spanish readers.

**Verse cards live in a PUBLIC S3 BUCKET, not in this repo** (moved 2026-08-19).
`mistertranslation-public` / `us-east-1` / prefix `public/verse-cards/`, served from the
plain bucket URL — **no CloudFront, deliberately** (Michael: "less future maintenance and
dependencies"; the bonus is that with no CDN there is no cache to invalidate, so a
re-rendered card is live immediately). Credentials: `~/.mstr-trader/cards.env`, mode 600,
a **different key from `backup.env`** — that one writes the private archive bucket holding
the bank/tax/medical records, and the two must never be shared. The key has PutObject +
ListBucket and deliberately **not** DeleteObject.

⚠ **Why they moved, so nobody moves them back:** cards are ~38 KB each and scale with
VERSES, and **GitHub Pages hard-caps a published site at 1 GB** — a limit, not a warning,
unlike the repo-size numbers usually quoted. At 291 of 1,189 chapters the site was 507 MB;
English alone at full coverage is ~1.1 GB, over the cap by itself. Moving the cards out
took the site to **~174 MB** and, far more importantly, stopped it growing.

⚠ **`img/v/.cards.json` is TRACKED, and that is load-bearing.** It is the record of which
cards are published, and `_ensure_verse_card` consults it BEFORE the network — a matching
hash returns the URL with no S3 call. That is what lets a build on a machine with no
credentials still emit correct `og:image` tags for every published card. Without it, one
credential-less build would silently strip the verse art off every share on the site. Only
a NEW or CHANGED card touches S3, and if that upload fails only that ONE card falls back to
the default.

`ES_VERSE_CARDS` is now **True** — turned on the same day, because it was only ever OFF for
as long as the cards lived in the repo. The bucket has no cap, so there is no reason left to
give the Spanish edition worse art. The **Spanish default card** (`img/og-default.es.png`)
stays as the fallback and is still load-bearing: the English default is an English *image*,
wordmark and tagline both, so falling back to it would put English straight back into the
most visible part of a Spanish share.

The Spanish book name is **not** duplicated in JS. `reader-notes.js` takes the reference a
reader sees from the page's own `<title>` ("Números 14 — La Traducción Mister"), falling
back to the slug only if that head doesn't end in the chapter's number — so `build.py`'s
`ES_BOOK` stays the single source and no JS copy can drift from it.

⚠ **`?v=` is a content hash** (`_asset_ver`), baked into all 2,772 pages at build time.
Editing any of these `.js` files does **nothing** for a real reader until you re-run
`build.py`; the browser keeps serving the cached old file under the old stamp.

## Reader's notes and the Micwyn account (AR-1627, 2026-12-24)

- **Storage:** `ml-annotations-v1` in localStorage, `{"/john-3.html#v3-16": {note, color, updated}}`; older chapters use `#v1`, and a
  note on the whole chapter is `#chapter` (the key of the panel removed 2026-09-09; the button above verse 1 opens it again).
  `reader-notes.js` re-reads the store before every save, so two tabs can't wipe each other's notes.
- **Not connected:** nothing is sent and `micwyn-sync.js` isn't even fetched. That is a promise to readers; the checks pin it.
- **Connecting:** the ⋯ menu's button opens `https://micwyn.com/connect/mister-translation` in a small window. A one-time code comes back by
  `postMessage`, or in `#micwyn=<state>.<code>` when a sign-in page cut the windows apart, and is traded (with a secret kept in this
  browser) for a token in `ml-micwyn-v1`. It opens these notes on Micwyn and nothing else. No cookies are involved.
- **Syncing** compares this browser, the account and what both held last time (`ml-micwyn-base-v1`: marks, not words). One side changed: the
  other takes it. Both changed: both notes are kept, newer first. A row is removed here only if it is exactly what the account
  held. `ml-annotations-before-micwyn` is the notebook as it was at the first connect.
- **From Micwyn's Library (AR-1630):** `micwyn-sync.js` also shows what the reader wrote and coloured in the Bibles of Micwyn's Library (`GET /api/mt/library`), on the same verses, with a link back. It is only drawn on the page: never put in `ml-annotations-v1` or any storage, never synced back, gone on disconnect. The reader's own colour on a verse wins.
- `micwyn-sync.js` is loaded by date (`?d=`), not by hash, so a fix to it needs no rebuild. `reader-notes.js` does: its hash is in every page.
- **Post this note publicly…** (under the note box, both editions; "Share in the discussion" until AR-1630): saves the note, then opens Micwyn's `/discuss` for that verse (or the chapter) with
  the words in `#draft=`, which no server sees. Nothing is posted until the reader presses the button there, by name or anonymously. There is no
  "Share on X", by decision (2026-12-24); the verse's own Share button opens the device's share sheet.
- **Words selected in a verse** (AR-1630, 2026-12-24): selecting text in a verse opens a card (`openCard`): colours, private note, Ask Micwyn,
  Discuss. Exact words are a row of their own beside the verse's, `"/john-3.html#v3-16~e1a2b3c4d": {quote, before, after, note?, color?, updated}`:
  after `~` the language of the words (`e` English, `s` Spanish, `o` Hebrew or Greek) and a random name. The words are found again by `quote`, and
  `before`/`after` choose between repeats (`findWords`). Not on this page (the other edition, a revised verse): nothing is marked by guesswork, and
  the row shows under its verse with its words quoted. A selection over several verses belongs to the verses: a colour is set on each verse's own
  row, a note is one row under the first verse with `to` (last verse number), shown under the last. ⚠ A script that deletes keys it doesn't know
  would lose these rows. Marks are `<mark class="v-w">` in the verse line, so the verse's text is unchanged.
- **The card's place:** beside the words with a mouse; on touch screens docked at the bottom above the tab bar (or the top when the words are low),
  because the system's Copy menu sits by the words. Nothing is looked up or sent when words are selected.
- **Spanish pages** (AR-1630): `agorai-verses.js` works out the English twin's address, so both editions share one conversation; `&ed=es` tells
  Micwyn which edition was being read. The box under the chapter is still English pages only.
- **The connect box** speaks the page's language (`&in=en|es`), whatever the member's Micwyn language is, and doesn't change that setting.
- **Checks:** `MICWYN_REPO=<agorai folder> node tools/check_reader_notes.mjs` drives real Chrome over both editions and runs Micwyn's own code.

## Word-by-word highlight with the narration (2026-12-31, trial: English Genesis 1 and John 1)

- `audio-reader.js` lights the spoken word when `timings/<lang>/<slug>.json` exists; no page change is needed to add a chapter.
- `tools/align_audio.py` makes those files (forced alignment of OUR text; its top lists the setup). Run it under the Mac lock.
- **A chapter recorded again, or whose verse wording changes, needs its timings made again** (`--force`). Until then the
  player turns the highlight off (recording size/length differs) or lights whole verses (verse wording differs).
- Browser tests: mute the media element and set volume 0 (`--mute-audio` alone is not trusted), and block service workers
  when swapping a timing file.
